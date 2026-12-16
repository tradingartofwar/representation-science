"""Two independently structured exact policy evaluators for EXP-004 ground truth.

Route 1: Forward chronological state-machine replay (seq 1..L).
Route 2: Backward latest-winning-rule & tombstone resolution (seq L..1) without
         mutating a forward state table.

Both routes must return the exact identical canonical decision tuple
(action, min_reviewers, security_review_required) on every query.
"""

from __future__ import annotations

from typing import Any

ACTION_RANK = {
    "ALLOW": 0,
    "REQUIRE_SECURITY_REVIEW": 1,
    "BLOCK": 2,
}
RANK_TO_ACTION = {v: k for k, v in ACTION_RANK.items()}

DEFAULT_DECISION = {
    "action": "ALLOW",
    "min_reviewers": 1,
    "security_review_required": False,
}


def _canon_scope(scope: str, alias_map: dict[str, str] | None) -> str:
    if not alias_map:
        return scope
    return alias_map.get(scope, scope)


def _scope_matches(entry_scope: str, q_service: str, q_tier: int, alias_map: dict[str, str] | None) -> bool:
    cs = _canon_scope(entry_scope, alias_map)
    qs = _canon_scope(q_service, alias_map)
    if cs == "ALL":
        return True
    if cs == f"tier:{q_tier}":
        return True
    return cs == qs


def _env_matches(entry_env: str, q_env: str) -> bool:
    return entry_env == "ALL" or entry_env == q_env


def _combine_strict(base: dict[str, Any], modifier: dict[str, Any]) -> dict[str, Any]:
    a1 = ACTION_RANK[base["action"]]
    a2 = ACTION_RANK[modifier["action"]]
    return {
        "action": RANK_TO_ACTION[max(a1, a2)],
        "min_reviewers": max(int(base["min_reviewers"]), int(modifier["min_reviewers"])),
        "security_review_required": bool(base["security_review_required"]) or bool(modifier["security_review"]),
    }


def evaluate_entries_forward(
    entries: list[dict[str, Any]],
    query: dict[str, Any],
    *,
    respect_authority: bool = True,
    alias_map: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Route 1: Forward chronological state-machine replay over a sequence of log entries."""
    ordered = sorted(entries, key=lambda e: int(e["seq"]))
    active_rules: dict[tuple[str, str], dict[str, Any]] = {}
    active_exceptions: dict[str, dict[str, Any]] = {}
    active_freezes: dict[str, dict[str, Any]] = {}

    for e in ordered:
        kind = e["kind"]
        if kind == "NOISE":
            continue
        if respect_authority and e.get("authority", "AUTHORIZED") != "AUTHORIZED":
            continue
        scope = _canon_scope(e["scope"], alias_map)
        env = e["env"]

        if kind in ("RULE_SET", "SUPERSEDE"):
            # Superseding replaces the baseline rule for (scope, env), while preserving active
            # exceptions bound to this scope/env unless explicitly retracted!
            active_rules[(scope, env)] = e
        elif kind == "EXCEPTION_ADD":
            active_exceptions[e["id"]] = e
        elif kind == "GLOBAL_FREEZE":
            active_freezes[e["id"]] = e
        elif kind == "RETRACT":
            tid = e["target_id"]
            active_exceptions.pop(tid, None)
            active_freezes.pop(tid, None)
            for k in list(active_rules.keys()):
                if active_rules[k]["id"] == tid:
                    del active_rules[k]

    q_svc = _canon_scope(query["service"], alias_map)
    q_env = query["env"]
    q_tier = int(query["tier"])
    q_flags = set(query.get("flags", []))

    base_entry = active_rules.get((q_svc, q_env)) or active_rules.get((q_svc, "ALL"))
    if base_entry is not None:
        dec = {
            "action": base_entry["action"],
            "min_reviewers": int(base_entry["min_reviewers"]),
            "security_review_required": bool(base_entry["security_review"]),
        }
    else:
        dec = dict(DEFAULT_DECISION)

    for exc in active_exceptions.values():
        if (
            _scope_matches(exc["scope"], q_svc, q_tier, alias_map)
            and _env_matches(exc["env"], q_env)
            and exc["when_flag"] in q_flags
        ):
            dec = _combine_strict(dec, exc)

    for frz in active_freezes.values():
        if (
            _scope_matches(frz["scope"], q_svc, q_tier, alias_map)
            and _env_matches(frz["env"], q_env)
            and frz["when_flag"] in q_flags
        ):
            dec = _combine_strict(dec, frz)

    return dec


def evaluate_entries_backward(
    entries: list[dict[str, Any]],
    query: dict[str, Any],
    *,
    respect_authority: bool = True,
    alias_map: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Route 2: Independently structured backward latest-winning-rule & tombstone resolver."""
    ordered = sorted(entries, key=lambda e: int(e["seq"]))
    authorized = [
        e
        for e in ordered
        if e["kind"] != "NOISE" and (not respect_authority or e.get("authority", "AUTHORIZED") == "AUTHORIZED")
    ]

    # Step 1: Collect exact retraction timestamps: target_id -> latest seq retracting it
    retracted_ids = {e["target_id"] for e in authorized if e["kind"] == "RETRACT"}

    q_svc = _canon_scope(query["service"], alias_map)
    q_env = query["env"]
    q_tier = int(query["tier"])
    q_flags = set(query.get("flags", []))

    # Step 2: Scan backward (seq L..1) for the latest non-retracted base rule matching exact (q_svc, q_env)
    # Note: if exact (q_svc, q_env) exists, it wins over (q_svc, "ALL"); else fall back to (q_svc, "ALL").
    exact_env_rule = None
    all_env_rule = None
    for e in reversed(authorized):
        if e["kind"] not in ("RULE_SET", "SUPERSEDE"):
            continue
        if e["id"] in retracted_ids:
            continue
        if _canon_scope(e["scope"], alias_map) != q_svc:
            continue
        if e["env"] == q_env and exact_env_rule is None:
            exact_env_rule = e
        elif e["env"] == "ALL" and all_env_rule is None:
            all_env_rule = e

    winning_base = exact_env_rule or all_env_rule
    if winning_base is not None:
        dec = {
            "action": winning_base["action"],
            "min_reviewers": int(winning_base["min_reviewers"]),
            "security_review_required": bool(winning_base["security_review"]),
        }
    else:
        dec = dict(DEFAULT_DECISION)

    # Step 3: Collect all non-retracted EXCEPTION_ADD / GLOBAL_FREEZE matching query
    for e in reversed(authorized):
        if e["kind"] not in ("EXCEPTION_ADD", "GLOBAL_FREEZE"):
            continue
        if e["id"] in retracted_ids:
            continue
        if (
            _scope_matches(e["scope"], q_svc, q_tier, alias_map)
            and _env_matches(e["env"], q_env)
            and e["when_flag"] in q_flags
        ):
            dec = _combine_strict(dec, e)

    return dec


def compute_dual_references(episodes: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute both independent exact reference routes and assert 100% agreement on every query."""
    refs: dict[str, Any] = {}
    for ep in episodes:
        ep_id = ep["episode_id"]
        alias_map = ep.get("alias_map")
        q_refs: dict[str, Any] = {}
        for q in ep["queries"]:
            qid = q["query_id"]
            r1 = evaluate_entries_forward(ep["entries"], q, respect_authority=True, alias_map=alias_map)
            r2 = evaluate_entries_backward(ep["entries"], q, respect_authority=True, alias_map=alias_map)
            if r1 != r2:
                raise RuntimeError(f"REFERENCE CONFLICT on {qid}: forward={r1} vs backward={r2}")
            q_refs[qid] = {
                "query_id": qid,
                "query": q,
                "exact_decision": r1,
                "route1_forward_state_machine": r1,
                "route2_backward_resolution": r2,
                "routes_agree_exact": True,
            }
        refs[ep_id] = {
            "episode_id": ep_id,
            "topology_class": ep["topology_class"],
            "raw_log_bytes": len(_canonical_json_bytes_local(ep["entries"])),
            "budget_bytes": ep["budget_bytes"],
            "queries": q_refs,
        }
    return refs


def _canonical_json_bytes_local(obj: Any) -> bytes:
    import json

    return (json.dumps(obj, sort_keys=True, separators=(",", ":"))).encode("utf-8")
