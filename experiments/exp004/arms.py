"""Bounded context-compaction arms for EXP-004 (Laboratory Four — T4 + Program D).

All three bounded arms strictly enforce the identical working-context byte cap
B_max (measured via canonical compact JSON byte length):
  1. B_FLAT_SUMMARY: Recency + policy-salience flat fact compaction (drops authority
     metadata and stores rules/exceptions independently, mimicking lossy prose compaction).
  2. B_TOPK_RAG: Exact rational Fraction TF-IDF lexical retrieval over raw log entries
     up to B_max (respects authority on retrieved raw entries — strong baseline!).
  3. T_DECISION_BLOCK: Atomic Decision-Block compilation (RR-LR-008 / T4) + in-budget
     Omission Ledger + Prospective Missing-Distinction Trigger (Program D).
     Every byte of BOTH retained blocks AND the Omission Ledger counts inside B_max!

Zero floating-point arithmetic is used anywhere (exact fractions.Fraction only).
"""

from __future__ import annotations

import json
import re
from collections import Counter
from fractions import Fraction
from typing import Any

from reference import DEFAULT_DECISION, _combine_strict, evaluate_entries_forward

TOKEN_RE = re.compile(r"[a-z0-9_:-]+")
SALIENCE_KEYWORDS = {"rule", "prod", "allow", "block", "deploy", "review", "update", "proposal", "fast-track"}


def canonical_bytes(obj: Any) -> int:
    return len(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def _tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


# ---------------------------------------------------------------------------
# Arm 1: B_FLAT_SUMMARY (Conventional flat fact-by-fact lossy compaction)
# ---------------------------------------------------------------------------

def build_flat_summary(episode: dict[str, Any]) -> dict[str, Any]:
    """Pack individual non-NOISE facts ranked by recency + policy salience until B_max."""
    budget = int(episode["budget_bytes"])
    candidates: list[tuple[tuple[int, int], dict[str, Any]]] = []

    for e in episode["entries"]:
        if e["kind"] == "NOISE":
            continue
        # Lossy flat summary strips prose and authority metadata, keeping core fact fields
        item: dict[str, Any] = {
            "id": e["id"],
            "seq": e["seq"],
            "kind": e["kind"],
            "scope": e["scope"],
            "env": e["env"],
        }
        for k in ("action", "min_reviewers", "security_review", "when_flag", "target_id"):
            if k in e:
                item[k] = e[k]
        tokens = set(_tokenize(e.get("text", "")))
        salience = len(tokens & SALIENCE_KEYWORDS)
        # Prioritize recency and policy-salience keywords (standard lossy compaction heuristic)
        score = (int(e["seq"]) * 2 + salience * 3, int(e["seq"]))
        candidates.append((score, item))

    candidates.sort(key=lambda x: x[0], reverse=True)
    packed: list[dict[str, Any]] = []
    for _, item in candidates:
        trial = packed + [item]
        if canonical_bytes(trial) <= budget:
            packed.append(item)

    used_bytes = canonical_bytes(packed)
    assert used_bytes <= budget
    return {
        "working_memory": packed,
        "working_context_bytes": used_bytes,
        "retained_item_count": len(packed),
        "dropped_non_noise_count": len(candidates) - len(packed),
    }


def query_flat_summary(compacted: dict[str, Any], query: dict[str, Any]) -> dict[str, Any]:
    """Answer directly from compacted flat summary (non-self-certifying; never triggers)."""
    # Because flat summary stripped authority tags, respect_authority=False mimics lossy prose summary
    dec = evaluate_entries_forward(compacted["working_memory"], query, respect_authority=False, alias_map=None)
    return {
        "status": "ANSWERED",
        "decision": dec,
        "trigger_fired": False,
        "working_context_bytes": compacted["working_context_bytes"],
        "external_recovery_bytes": 0,
    }


# ---------------------------------------------------------------------------
# Arm 2: B_TOPK_RAG (Strong conventional exact-rational TF-IDF retrieval)
# ---------------------------------------------------------------------------

def _entry_document_tokens(e: dict[str, Any]) -> list[str]:
    parts = [e.get("text", ""), e.get("id", ""), e.get("scope", ""), e.get("env", "")]
    if "when_flag" in e:
        parts.append(str(e["when_flag"]))
    if "target_id" in e:
        parts.append(str(e["target_id"]))
    return _tokenize(" ".join(parts))


def _query_tokens(q: dict[str, Any]) -> list[str]:
    parts = [q["service"], q["env"], f"tier:{q['tier']}", "deploy", "prod" if q["env"] == "prod" else q["env"]]
    parts.extend(q.get("flags", []))
    return _tokenize(" ".join(parts))


def query_topk_rag(episode: dict[str, Any], query: dict[str, Any]) -> dict[str, Any]:
    """Exact-rational TF-IDF retrieval over raw entries within strict B_max budget.

    Uses exact fractions.Fraction IDF = Fraction(N_docs, df) (monotonic exact surrogate
    for log IDF with zero floating-point arithmetic) and tie-breaks by recency seq.
    Respects authority == AUTHORIZED on every retrieved raw entry.
    """
    budget = int(episode["budget_bytes"])
    entries = episode["entries"]
    n_docs = len(entries)
    doc_tfs = [Counter(_entry_document_tokens(e)) for e in entries]
    df: Counter[str] = Counter()
    for tf in doc_tfs:
        for tok in tf:
            df[tok] += 1

    q_toks = Counter(_query_tokens(query))
    scored: list[tuple[Fraction, int, dict[str, Any]]] = []
    for e, tf in zip(entries, doc_tfs):
        doc_len = max(1, sum(tf.values()))
        score = Fraction(0)
        for tok, qcnt in q_toks.items():
            if tf[tok] > 0:
                score += Fraction(qcnt * tf[tok], doc_len) * Fraction(n_docs, df[tok])
        scored.append((score, int(e["seq"]), e))

    # Highest TF-IDF score first, tie-break by most recent seq
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    retrieved: list[dict[str, Any]] = []
    for sc, _, e in scored:
        if sc == 0 and retrieved:
            break
        trial = retrieved + [e]
        if canonical_bytes(trial) <= budget:
            retrieved.append(e)

    used_bytes = canonical_bytes(retrieved)
    assert used_bytes <= budget
    dec = evaluate_entries_forward(retrieved, query, respect_authority=True, alias_map=None)
    return {
        "status": "ANSWERED",
        "decision": dec,
        "trigger_fired": False,
        "working_context_bytes": used_bytes,
        "external_recovery_bytes": 0,
        "retrieved_ids": [e["id"] for e in retrieved],
    }


# ---------------------------------------------------------------------------
# Arm 3: T_DECISION_BLOCK (Atomic Decision-Blocks + In-Budget Omission Ledger)
# ---------------------------------------------------------------------------

def compile_atomic_decision_blocks(episode: dict[str, Any]) -> dict[str, Any]:
    """Compile chronological log into atomic decision-blocks BEFORE budget compaction,
    then pack blocks + Omission Ledger strictly within B_max.
    """
    budget = int(episode["budget_bytes"])
    ordered = sorted(episode["entries"], key=lambda e: int(e["seq"]))

    # Step 1: Quotient chronological events into canonical active state (discarding NOISE & PROPOSED)
    active_rules: dict[tuple[str, str], dict[str, Any]] = {}
    active_exceptions: dict[str, dict[str, Any]] = {}
    active_freezes: dict[str, dict[str, Any]] = {}
    pending_proposals = 0

    for e in ordered:
        kind = e["kind"]
        if kind == "NOISE":
            continue
        if e.get("authority", "AUTHORIZED") != "AUTHORIZED":
            pending_proposals += 1
            continue
        scope = e["scope"]
        env = e["env"]
        if kind in ("RULE_SET", "SUPERSEDE"):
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

    # Step 2: Assemble immutable Atomic Decision-Blocks keyed by (scope, env)
    blocks_by_key: dict[tuple[str, str], dict[str, Any]] = {}
    block_recency: dict[tuple[str, str], int] = {}

    for (scope, env), r in active_rules.items():
        blocks_by_key[(scope, env)] = {
            "s": scope,
            "e": env,
            "a": r["action"],
            "r": int(r["min_reviewers"]),
            "sec": bool(r["security_review"]),
            "x": [],
        }
        block_recency[(scope, env)] = int(r["seq"])

    for exc in sorted(active_exceptions.values(), key=lambda x: int(x["seq"])):
        key = (exc["scope"], exc["env"])
        if key not in blocks_by_key:
            blocks_by_key[key] = {
                "s": exc["scope"],
                "e": exc["env"],
                "a": DEFAULT_DECISION["action"],
                "r": DEFAULT_DECISION["min_reviewers"],
                "sec": DEFAULT_DECISION["security_review_required"],
                "x": [],
            }
            block_recency[key] = int(exc["seq"])
        blocks_by_key[key]["x"].append(
            {
                "f": exc["when_flag"],
                "a": exc["action"],
                "r": int(exc["min_reviewers"]),
                "sec": bool(exc["security_review"]),
            }
        )
        block_recency[key] = max(block_recency[key], int(exc["seq"]))

    for frz in sorted(active_freezes.values(), key=lambda x: int(x["seq"])):
        key = (frz["scope"], frz["env"])
        if key not in blocks_by_key:
            blocks_by_key[key] = {
                "s": frz["scope"],
                "e": frz["env"],
                "a": DEFAULT_DECISION["action"],
                "r": DEFAULT_DECISION["min_reviewers"],
                "sec": DEFAULT_DECISION["security_review_required"],
                "x": [],
            }
            block_recency[key] = int(frz["seq"])
        blocks_by_key[key]["x"].append(
            {
                "f": frz["when_flag"],
                "a": frz["action"],
                "r": int(frz["min_reviewers"]),
                "sec": bool(frz["security_review"]),
            }
        )
        block_recency[key] = max(block_recency[key], int(frz["seq"]))

    # Step 3: Priority ordering — global/tier cross-cutting blocks FIRST, then most recent service blocks
    def _is_global(scope: str) -> bool:
        return scope == "ALL" or scope.startswith("tier:")

    all_keys = sorted(
        blocks_by_key.keys(),
        key=lambda k: (1 if _is_global(k[0]) else 0, block_recency[k], k[0], k[1]),
        reverse=True,
    )

    # Step 4: Pack blocks + Omission Ledger jointly INSIDE strict B_max!
    # Start with all blocks retained; while total working_memory > budget, evict the lowest-priority block
    # into cold storage and record its scope in the in-budget Omission Ledger.
    retained_keys = list(all_keys)
    cold_blocks: dict[tuple[str, str], dict[str, Any]] = {}

    def _make_working_payload(ret_keys: list[tuple[str, str]], cold: dict[tuple[str, str], dict[str, Any]]) -> dict[str, Any]:
        evicted_scopes = sorted({k[0] for k in cold if not _is_global(k[0])})
        evicted_globals = sorted({k[0] for k in cold if _is_global(k[0])})
        return {
            "blocks": [blocks_by_key[k] for k in ret_keys],
            "omission_ledger": {
                "evicted_scopes": evicted_scopes,
                "evicted_globals": evicted_globals,
                "pending_proposals": pending_proposals,
            },
        }

    payload = _make_working_payload(retained_keys, cold_blocks)
    while canonical_bytes(payload) > budget and retained_keys:
        evict_key = retained_keys.pop()
        cold_blocks[evict_key] = blocks_by_key[evict_key]
        payload = _make_working_payload(retained_keys, cold_blocks)

    used_bytes = canonical_bytes(payload)
    assert used_bytes <= budget, f"T payload {used_bytes} exceeded budget {budget}"

    return {
        "working_memory": payload,
        "working_context_bytes": used_bytes,
        "retained_block_count": len(retained_keys),
        "evicted_block_count": len(cold_blocks),
        "cold_blocks": cold_blocks,
    }


def _eval_decision_blocks(blocks: list[dict[str, Any]], query: dict[str, Any]) -> dict[str, Any]:
    q_svc = query["service"]
    q_env = query["env"]
    q_tier = int(query["tier"])
    q_flags = set(query.get("flags", []))

    exact_block = None
    all_env_block = None
    for b in blocks:
        if b["s"] == q_svc:
            if b["e"] == q_env:
                exact_block = b
            elif b["e"] == "ALL":
                all_env_block = b

    winning = exact_block or all_env_block
    if winning is not None:
        dec = {
            "action": winning["a"],
            "min_reviewers": int(winning["r"]),
            "security_review_required": bool(winning["sec"]),
        }
    else:
        dec = dict(DEFAULT_DECISION)

    # Apply coupled exceptions from matching service blocks AND cross-cutting global/tier blocks
    for b in blocks:
        scope_ok = b["s"] == q_svc or b["s"] == "ALL" or b["s"] == f"tier:{q_tier}"
        env_ok = b["e"] == "ALL" or b["e"] == q_env
        if scope_ok and env_ok:
            for exc in b["x"]:
                if exc["f"] in q_flags:
                    dec = _combine_strict(
                        dec,
                        {
                            "action": exc["a"],
                            "min_reviewers": exc["r"],
                            "security_review": exc["sec"],
                        },
                    )
    return dec


def query_decision_blocks_stage1(compiled: dict[str, Any], query: dict[str, Any]) -> dict[str, Any]:
    """Stage 1: Prospective Omission-Ledger Trigger + direct answer from in-budget blocks."""
    wm = compiled["working_memory"]
    ledger = wm["omission_ledger"]
    q_svc = query["service"]
    q_tier_tag = f"tier:{query['tier']}"

    evicted_scopes = set(ledger["evicted_scopes"])
    evicted_globals = set(ledger["evicted_globals"])

    trigger_reasons: list[str] = []
    if q_svc in evicted_scopes:
        trigger_reasons.append(f"service_in_evicted_scopes:{q_svc}")
    if "ALL" in evicted_globals or q_tier_tag in evicted_globals:
        trigger_reasons.append(f"global_tag_evicted:{q_tier_tag}")

    if trigger_reasons:
        return {
            "status": "REOPEN_SOURCE_REQUIRED",
            "decision": None,
            "trigger_fired": True,
            "trigger_reasons": trigger_reasons,
            "working_context_bytes": compiled["working_context_bytes"],
            "external_recovery_bytes": 0,
        }

    dec = _eval_decision_blocks(wm["blocks"], query)
    return {
        "status": "ANSWERED",
        "decision": dec,
        "trigger_fired": False,
        "trigger_reasons": [],
        "working_context_bytes": compiled["working_context_bytes"],
        "external_recovery_bytes": 0,
    }


def query_decision_blocks_stage2(
    compiled: dict[str, Any], stage1_res: dict[str, Any], query: dict[str, Any]
) -> dict[str, Any]:
    """Stage 2: Targeted cold-block recovery ONLY if Stage 1 prospective trigger fired."""
    if not stage1_res["trigger_fired"]:
        return {
            "status": stage1_res["status"],
            "decision": stage1_res["decision"],
            "trigger_fired": False,
            "recovery_invoked": False,
            "working_context_bytes": compiled["working_context_bytes"],
            "external_recovery_bytes": 0,
        }

    q_svc = query["service"]
    q_tier_tag = f"tier:{query['tier']}"
    fetched: list[dict[str, Any]] = []
    for (scope, _), blk in sorted(compiled["cold_blocks"].items()):
        if scope in (q_svc, "ALL", q_tier_tag):
            fetched.append(blk)

    recovery_bytes = canonical_bytes(fetched)
    combined_blocks = compiled["working_memory"]["blocks"] + fetched
    dec = _eval_decision_blocks(combined_blocks, query)
    return {
        "status": "ANSWERED",
        "decision": dec,
        "trigger_fired": True,
        "recovery_invoked": True,
        "recovered_block_count": len(fetched),
        "working_context_bytes": compiled["working_context_bytes"],
        "external_recovery_bytes": recovery_bytes,
    }
