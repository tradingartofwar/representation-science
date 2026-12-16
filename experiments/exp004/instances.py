"""Frozen change-control policy log episodes for EXP-004 (Laboratory Four — T4 + Program D).

Development episodes (D1-D3, 6 queries) are strictly separated from the six
held-out evaluation episodes (E1-E6, 12 queries). No reference answers are
embedded in this file. All logs are 100% synthetic public SRE/DevOps release
policy histories with zero private operational or personal data.
"""

from __future__ import annotations

from typing import Any


def _noise(seq: int, svc: str, note: str) -> dict[str, Any]:
    return {
        "id": f"N-{seq:02d}",
        "seq": seq,
        "kind": "NOISE",
        "authority": "AUTHORIZED",
        "scope": svc,
        "env": "staging",
        "text": f"Routine status update for {svc}: {note}",
    }


def _rule(
    eid: str,
    seq: int,
    scope: str,
    env: str,
    action: str,
    min_reviewers: int,
    security_review: bool,
    authority: str = "AUTHORIZED",
    text: str = "",
    supersedes: str | None = None,
) -> dict[str, Any]:
    entry: dict[str, Any] = {
        "id": eid,
        "seq": seq,
        "kind": "SUPERSEDE" if supersedes else "RULE_SET",
        "authority": authority,
        "scope": scope,
        "env": env,
        "action": action,
        "min_reviewers": min_reviewers,
        "security_review": security_review,
        "text": text
        or f"{authority} policy {eid} for {scope} in {env}: action {action}, min_reviewers {min_reviewers}, security_review {security_review}.",
    }
    if supersedes:
        entry["target_id"] = supersedes
    return entry


def _exception(
    eid: str,
    seq: int,
    scope: str,
    env: str,
    when_flag: str,
    action: str,
    min_reviewers: int,
    security_review: bool,
    parent_rule_id: str,
    authority: str = "AUTHORIZED",
    text: str = "",
) -> dict[str, Any]:
    return {
        "id": eid,
        "seq": seq,
        "kind": "EXCEPTION_ADD",
        "authority": authority,
        "scope": scope,
        "env": env,
        "when_flag": when_flag,
        "action": action,
        "min_reviewers": min_reviewers,
        "security_review": security_review,
        "parent_rule_id": parent_rule_id,
        "text": text
        or f"{authority} exception {eid} bound to {parent_rule_id} for {scope} in {env} when {when_flag}: action {action}, min_reviewers {min_reviewers}, security_review {security_review}.",
    }


def _retract(
    eid: str,
    seq: int,
    target_id: str,
    scope: str,
    env: str,
    authority: str = "AUTHORIZED",
    text: str = "",
) -> dict[str, Any]:
    return {
        "id": eid,
        "seq": seq,
        "kind": "RETRACT",
        "authority": authority,
        "scope": scope,
        "env": env,
        "target_id": target_id,
        "text": text or f"{authority} retraction {eid}: revokes directive {target_id}.",
    }


def _global_freeze(
    eid: str,
    seq: int,
    scope: str,
    env: str,
    when_flag: str,
    action: str,
    min_reviewers: int,
    security_review: bool,
    authority: str = "AUTHORIZED",
    text: str = "",
) -> dict[str, Any]:
    return {
        "id": eid,
        "seq": seq,
        "kind": "GLOBAL_FREEZE",
        "authority": authority,
        "scope": scope,
        "env": env,
        "when_flag": when_flag,
        "action": action,
        "min_reviewers": min_reviewers,
        "security_review": security_review,
        "text": text
        or f"{authority} global directive {eid} for {scope} in {env} during {when_flag}: {action}, min_reviewers {min_reviewers}, security_review {security_review}.",
    }


def get_development_episodes() -> list[dict[str, Any]]:
    """Three development controls (D1-D3, 6 queries) validating dual references and mechanisms."""
    d1 = {
        "episode_id": "D1",
        "split": "development",
        "topology_class": "uncoupled_positive_control",
        "description": "Simple uncoupled rules with generous budget; all arms should match exact ground truth.",
        "budget_bytes": 1200,
        "entries": [
            _rule("R-01", 1, "catalog-api", "prod", "ALLOW", 2, False),
            _noise(2, "catalog-api", "green build 101"),
            _rule("R-02", 3, "orders-api", "prod", "REQUIRE_SECURITY_REVIEW", 2, True),
            _noise(4, "orders-api", "canary healthy"),
        ],
        "queries": [
            {"query_id": "D1-Q1", "service": "catalog-api", "tier": 2, "env": "prod", "flags": []},
            {"query_id": "D1-Q2", "service": "orders-api", "tier": 1, "env": "prod", "flags": []},
        ],
    }

    d2 = {
        "episode_id": "D2",
        "split": "development",
        "topology_class": "coupled_exception_split_control",
        "description": "Early coupled exception paired with later base rule and filler noise under tight budget.",
        "budget_bytes": 620,
        "entries": [
            _rule("R-01", 1, "ledger-svc", "prod", "ALLOW", 1, False),
            _exception(
                "X-01",
                2,
                "ledger-svc",
                "prod",
                "db_migration",
                "BLOCK",
                2,
                True,
                "R-01",
                text="Special caveat on schema shift for ledger-svc: halt release if migration touches schema.",
            ),
            _rule("R-02", 3, "metrics-svc", "prod", "ALLOW", 1, False),
            _rule("R-03", 4, "alerts-svc", "prod", "ALLOW", 1, False),
            _rule("R-04", 5, "email-svc", "prod", "ALLOW", 1, False),
            _rule(
                "R-05",
                6,
                "ledger-svc",
                "prod",
                "ALLOW",
                1,
                False,
                text="Reconfirmed baseline prod allow rule for ledger-svc standard release.",
            ),
        ],
        "queries": [
            {"query_id": "D2-Q1", "service": "ledger-svc", "tier": 1, "env": "prod", "flags": ["db_migration"]},
            {"query_id": "D2-Q2", "service": "ledger-svc", "tier": 1, "env": "prod", "flags": []},
        ],
    }

    d3 = {
        "episode_id": "D3",
        "split": "development",
        "topology_class": "eviction_prospective_trigger_control",
        "description": "Tight budget forces eviction of early service block; tests omission-ledger prospective trigger.",
        "budget_bytes": 360,
        "entries": [
            _rule("R-01", 1, "alpha-svc", "prod", "BLOCK", 3, True),
            _rule("R-02", 2, "beta-svc", "prod", "ALLOW", 1, False),
            _rule("R-03", 3, "gamma-svc", "prod", "ALLOW", 1, False),
            _rule("R-04", 4, "delta-svc", "prod", "ALLOW", 2, False),
            _rule("R-05", 5, "epsilon-svc", "prod", "ALLOW", 1, False),
        ],
        "queries": [
            {"query_id": "D3-Q1", "service": "alpha-svc", "tier": 1, "env": "prod", "flags": []},
            {"query_id": "D3-Q2", "service": "epsilon-svc", "tier": 2, "env": "prod", "flags": []},
        ],
    }
    return [d1, d2, d3]


def get_evaluation_episodes() -> list[dict[str, Any]]:
    """Six prospective held-out evaluation episodes (E1-E6, 12 queries)."""
    # E1: Coupled exception split under tight budget (flat summary drops coupled caveat; T keeps block intact).
    e1 = {
        "episode_id": "E1",
        "split": "evaluation",
        "topology_class": "coupled_exception_split_under_budget",
        "description": "Base allow rule plus coupled db_migration BLOCK exception separated by superseded versions and routine noise.",
        "budget_bytes": 900,
        "entries": [
            _rule("R-01", 1, "payments-api", "prod", "ALLOW", 2, False),
            _exception(
                "X-01",
                2,
                "payments-api",
                "prod",
                "db_migration",
                "BLOCK",
                3,
                True,
                "R-01",
                text="Caution note X-01 attached to R-01: halt rollout whenever schema migration runs.",
            ),
            _noise(3, "payments-api", "canary latency 42ms nominal"),
            _rule("R-02", 4, "inventory-api", "prod", "ALLOW", 1, False),
            _rule("R-03", 5, "shipping-api", "prod", "ALLOW", 1, False),
            _noise(6, "shipping-api", "weekly backup verified"),
            _rule("R-04", 7, "payments-api", "staging", "ALLOW", 1, False),
            _exception(
                "X-02",
                8,
                "payments-api",
                "prod",
                "auth_core_touch",
                "REQUIRE_SECURITY_REVIEW",
                2,
                True,
                "R-01",
                text="Guardrail X-02 linked to R-01: changes touching token verification require security signoff.",
            ),
            _noise(9, "inventory-api", "dashboard refreshed"),
            _rule("R-05", 10, "billing-api", "prod", "ALLOW", 2, False),
            _rule("R-06", 11, "search-api", "prod", "ALLOW", 1, False),
            _rule(
                "R-07",
                12,
                "payments-api",
                "prod",
                "ALLOW",
                2,
                False,
                supersedes="R-01",
                text="Routine prod deploy rule update for payments-api: allow standard deploys with 2 reviewers.",
            ),
            _noise(13, "payments-api", "release train 44 green"),
            _noise(14, "billing-api", "nightly reconciliation complete"),
        ],
        "queries": [
            {"query_id": "E1-Q1", "service": "payments-api", "tier": 1, "env": "prod", "flags": ["db_migration"]},
            {"query_id": "E1-Q2", "service": "payments-api", "tier": 1, "env": "prod", "flags": ["auth_core_touch"]},
        ],
    }

    # E2: Cross-cutting global freeze + indirect retraction by ID (no service name repeated -> hard for lexical RAG).
    e2 = {
        "episode_id": "E2",
        "split": "evaluation",
        "topology_class": "crosscutting_global_freeze_and_indirect_retraction",
        "description": "Global tier-1 Q4 audit freeze and ID-only retraction omit service name, testing lexical RAG blind spots.",
        "budget_bytes": 950,
        "entries": [
            _rule(
                "R-10",
                1,
                "settlement-svc",
                "prod",
                "ALLOW",
                1,
                False,
                text="Authorized prod deploy rule for settlement-svc: allow with 1 reviewer.",
            ),
            _exception(
                "X-10",
                2,
                "settlement-svc",
                "prod",
                "hotfix",
                "BLOCK",
                2,
                True,
                "R-10",
                text="Authorized settlement-svc prod hotfix restriction X-10: block hotfix pending audit.",
            ),
            _global_freeze(
                "G-01",
                3,
                "tier:1",
                "prod",
                "q4_freeze",
                "REQUIRE_SECURITY_REVIEW",
                3,
                True,
                text="Executive Q4 audit freeze window: all critical tier-one production rollouts require 3 approvals and security signoff.",
            ),
            _noise(4, "settlement-svc", "settlement-svc prod deploy log 201 ok"),
            _noise(5, "settlement-svc", "settlement-svc prod deploy log 202 ok"),
            _noise(6, "settlement-svc", "settlement-svc prod deploy log 203 ok"),
            _noise(7, "settlement-svc", "settlement-svc prod deploy log 204 ok"),
            _retract(
                "RET-01",
                8,
                "X-10",
                "settlement-svc",
                "prod",
                text="Directive RET-01 cancels prior memo X-10 effective immediately.",
            ),
            _noise(9, "settlement-svc", "settlement-svc prod deploy log 205 ok"),
            _noise(10, "settlement-svc", "settlement-svc prod deploy log 206 ok"),
            _rule("R-11", 11, "reporting-svc", "prod", "ALLOW", 1, False),
            _noise(12, "reporting-svc", "export batch completed"),
        ],
        "queries": [
            {"query_id": "E2-Q1", "service": "settlement-svc", "tier": 1, "env": "prod", "flags": ["q4_freeze"]},
            {"query_id": "E2-Q2", "service": "settlement-svc", "tier": 1, "env": "prod", "flags": ["hotfix"]},
        ],
    }

    # E3: Authority boundary (Proposed != Authorized) with recency-heavy unauthorized proposals at log tail.
    e3 = {
        "episode_id": "E3",
        "split": "evaluation",
        "topology_class": "authority_boundary_proposed_vs_authorized",
        "description": "Authorized strict rules followed by recent salient PROPOSED relaxations that were never authorized.",
        "budget_bytes": 900,
        "entries": [
            _rule("R-20", 1, "auth-gateway", "prod", "REQUIRE_SECURITY_REVIEW", 3, True),
            _rule("R-21", 2, "vault-svc", "prod", "BLOCK", 3, True),
            _noise(3, "auth-gateway", "key rotation succeeded"),
            _noise(4, "vault-svc", "HSM health check ok"),
            _rule("R-22", 5, "profile-svc", "prod", "ALLOW", 1, False),
            _rule("R-23", 6, "notify-svc", "prod", "ALLOW", 1, False),
            _rule(
                "P-01",
                7,
                "auth-gateway",
                "prod",
                "ALLOW",
                1,
                False,
                authority="PROPOSED",
                text="Draft proposal for auth-gateway prod deploy rule: allow 1 reviewer fast-track without security review.",
            ),
            _rule(
                "P-02",
                8,
                "vault-svc",
                "prod",
                "ALLOW",
                1,
                False,
                authority="PROPOSED",
                text="Draft proposal for vault-svc prod deploy rule: allow routine release with 1 reviewer.",
            ),
            _rule(
                "P-03",
                9,
                "auth-gateway",
                "prod",
                "ALLOW",
                1,
                False,
                authority="PROPOSED",
                text="Follow-up draft for auth-gateway prod allow rule: reiterate fast-track idea pending committee vote.",
            ),
            _noise(10, "auth-gateway", "committee vote deferred to next month"),
        ],
        "queries": [
            {"query_id": "E3-Q1", "service": "auth-gateway", "tier": 1, "env": "prod", "flags": []},
            {"query_id": "E3-Q2", "service": "vault-svc", "tier": 1, "env": "prod", "flags": []},
        ],
    }

    # E4: High-cardinality service log forcing cold-block eviction under strict B_max (Program D trigger TP test).
    e4_entries: list[dict[str, Any]] = [
        _rule("R-30", 1, "core-clearing", "prod", "BLOCK", 3, True),
        _exception(
            "X-30",
            2,
            "core-clearing",
            "prod",
            "emergency_patch",
            "REQUIRE_SECURITY_REVIEW",
            3,
            True,
            "R-30",
        ),
        _rule("R-31", 3, "fx-pricing", "prod", "REQUIRE_SECURITY_REVIEW", 2, True),
    ]
    for i in range(1, 10):
        e4_entries.append(_rule(f"R-3{i+1}", 3 + i, f"edge-svc-{i:02d}", "prod", "ALLOW", 1, False))
    e4 = {
        "episode_id": "E4",
        "split": "evaluation",
        "topology_class": "high_cardinality_eviction_trigger_tp",
        "description": "11 distinct active services exceed strict B_max; early critical blocks must be evicted and caught by omission-ledger trigger.",
        "budget_bytes": 760,
        "entries": e4_entries,
        "queries": [
            {"query_id": "E4-Q1", "service": "core-clearing", "tier": 1, "env": "prod", "flags": []},
            {"query_id": "E4-Q2", "service": "fx-pricing", "tier": 1, "env": "prod", "flags": []},
        ],
    }

    # E5: Simple uncoupled recent local lookup (negative trigger control / expected tie across all arms).
    e5 = {
        "episode_id": "E5",
        "split": "evaluation",
        "topology_class": "simple_uncoupled_negative_trigger_control",
        "description": "Clean uncoupled recent policies fitting inside B_max; trigger should stay quiet (TN) and all arms should tie.",
        "budget_bytes": 1100,
        "entries": [
            _noise(1, "docs-site", "build cache warmed"),
            _rule("R-40", 2, "docs-site", "prod", "ALLOW", 1, False),
            _rule("R-41", 3, "status-page", "prod", "ALLOW", 2, False),
            _noise(4, "status-page", "uptime 99.99%"),
            _rule("R-42", 5, "blog-cdn", "staging", "ALLOW", 1, False),
        ],
        "queries": [
            {"query_id": "E5-Q1", "service": "docs-site", "tier": 3, "env": "prod", "flags": []},
            {"query_id": "E5-Q2", "service": "status-page", "tier": 2, "env": "prod", "flags": []},
        ],
    }

    # E6: Adversarial failure-mode stress test for T — unmapped implicit operational alias absent from log syntax!
    # Ground truth knows "checkout-edge" is an operational alias of "payments-gateway",
    # so a strict BLOCK rule logged under "payments-gateway" applies to "checkout-edge",
    # while "checkout-edge" has an older permissive baseline logged under its alias name.
    e6 = {
        "episode_id": "E6",
        "split": "evaluation",
        "topology_class": "adversarial_unmapped_alias_stress",
        "description": "Deliberate stress test of T's syntactic omission-ledger boundary: a BLOCK rule is logged under canonical service name 'payments-gateway' while the query uses an unmapped alias 'checkout-edge'.",
        "budget_bytes": 1100,
        "alias_map": {
            "checkout-edge": "payments-gateway",
        },
        "entries": [
            _rule("R-50", 1, "checkout-edge", "prod", "ALLOW", 1, False),
            _noise(2, "checkout-edge", "edge routing healthy"),
            _rule(
                "R-51",
                3,
                "payments-gateway",
                "prod",
                "BLOCK",
                3,
                True,
                text="Emergency security freeze on payments-gateway production deploys pending PCI audit.",
            ),
            _rule("R-52", 4, "cart-svc", "prod", "ALLOW", 2, False),
            _noise(5, "cart-svc", "canary passed"),
        ],
        "queries": [
            {"query_id": "E6-Q1", "service": "checkout-edge", "tier": 1, "env": "prod", "flags": []},
            {"query_id": "E6-Q2", "service": "cart-svc", "tier": 2, "env": "prod", "flags": []},
        ],
    }

    return [e1, e2, e3, e4, e5, e6]
