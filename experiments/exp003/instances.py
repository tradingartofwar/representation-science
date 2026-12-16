"""Frozen fault-tree instances for EXP-003 (Laboratory Three — T1).

All probabilities and SLA thresholds are exact rational strings ("p/q") parsed
strictly via fractions.Fraction. No reference answers are stored in this file.

Development episodes (D1-D3) are permanently separated from the six held-out
evaluation episodes (E1-E6).
"""

from __future__ import annotations

from itertools import combinations
from typing import Any


def _k_of_n_cut_sets(
    vars_list: list[str], k: int, prefix_literals: list[str] | None = None
) -> list[list[str]]:
    prefix = list(prefix_literals) if prefix_literals else []
    return [prefix + [f"+{v}" for v in comb] for comb in combinations(vars_list, k)]


def get_development_episodes() -> list[dict[str, Any]]:
    """Three development controls (D1-D3) used to validate reference routes and controls."""
    d1 = {
        "episode_id": "D1",
        "split": "development",
        "topology_class": "coherent_disjoint_positive_control",
        "description": "Simple coherent disjoint 2-cluster tree verifying exact reference agreement and L_{1/2} applicability.",
        "variables": {
            "a0": "1/4",
            "a1": "1/4",
            "b0": "1/3",
            "b1": "1/3",
            "c0": "1/10",
        },
        "cut_sets": [
            ["+a0", "+a1"],
            ["+b0", "+b1"],
            ["+c0"],
        ],
        "sla_threshold": "7/10",
    }

    d2 = {
        "episode_id": "D2",
        "split": "development",
        "topology_class": "non_coherent_soundness_control",
        "description": "Mutually-exclusive mode switch where unchecked Esary-Proschan commits FALSE_SAFE_CERTIFICATION.",
        "variables": {
            "m0": "1/2",
            "a0": "3/5",
            "b0": "3/5",
            "c0": "1/20",
            "c1": "1/20",
        },
        "cut_sets": [
            ["-m0", "+a0"],
            ["+m0", "+b0"],
            ["+c0", "+c1"],
        ],
        "sla_threshold": "9/20",
    }

    d3 = {
        "episode_id": "D3",
        "split": "development",
        "topology_class": "cyclic_local_voter_control",
        "description": "Single 2-of-4 cyclic voter cluster plus independent dual-component hazard.",
        "variables": {
            "a0": "1/4",
            "a1": "1/4",
            "a2": "1/4",
            "a3": "1/4",
            "b0": "1/2",
            "b1": "1/2",
        },
        "cut_sets": _k_of_n_cut_sets(["a0", "a1", "a2", "a3"], 2) + [["+b0", "+b1"]],
        "sla_threshold": "1/2",
    }

    return [d1, d2, d3]


def get_evaluation_episodes() -> list[dict[str, Any]]:
    """Six prospective held-out evaluation episodes (E1-E6) spanning distinct topologies."""
    # E1: Non-coherent dual-mode failover with two 2-of-5 cyclic voter clusters + shared power rail.
    e1_vars: dict[str, str] = {"m0": "1/2", "p0": "1/5", "p1": "1/5"}
    for i in range(5):
        e1_vars[f"a{i}"] = "1/4"
        e1_vars[f"b{i}"] = "1/4"
    e1 = {
        "episode_id": "E1",
        "split": "evaluation",
        "topology_class": "non_coherent_dual_mode_2of5_voters",
        "description": "Non-coherent automatic failover switch selecting between two 2-of-5 voter subsystems plus independent power pair.",
        "variables": e1_vars,
        "cut_sets": (
            _k_of_n_cut_sets([f"a{i}" for i in range(5)], 2, ["-m0"])
            + _k_of_n_cut_sets([f"b{i}" for i in range(5)], 2, ["+m0"])
            + [["+p0", "+p1"]]
        ),
        "sla_threshold": "11/20",
    }

    # E2: Coherent monotone 3-subsystem redundancy tree (three 2-of-4 voters + shared bus pair).
    # Monotone: guarded Esary-Proschan IS valid here (strong conventional comparator).
    e2_vars: dict[str, str] = {"s0": "1/4", "s1": "1/4"}
    for grp in ("a", "b", "c"):
        for i in range(4):
            e2_vars[f"{grp}{i}"] = "1/4"
    e2 = {
        "episode_id": "E2",
        "split": "evaluation",
        "topology_class": "coherent_monotone_multi_voter",
        "description": "Fully coherent monotone system with three 2-of-4 voter subsystems plus shared bus pair.",
        "variables": e2_vars,
        "cut_sets": (
            _k_of_n_cut_sets([f"a{i}" for i in range(4)], 2)
            + _k_of_n_cut_sets([f"b{i}" for i in range(4)], 2)
            + _k_of_n_cut_sets([f"c{i}" for i in range(4)], 2)
            + [["+s0", "+s1"]]
        ),
        "sla_threshold": "7/20",
    }

    # E3: Sparse tree-structured non-coherent fault tree (negative trigger control: no cyclic clusters).
    e3_vars: dict[str, str] = {"m0": "1/2"}
    for i in range(11):
        e3_vars[f"x{i}"] = "1/5"
    e3 = {
        "episode_id": "E3",
        "split": "evaluation",
        "topology_class": "sparse_non_coherent_no_cycles",
        "description": "Sparse non-coherent fault tree with only disjoint/tree-like overlaps (false-alarm control for trigger).",
        "variables": e3_vars,
        "cut_sets": [
            ["-m0", "+x0", "+x1"],
            ["-m0", "+x1", "+x2"],
            ["+m0", "+x3", "+x4"],
            ["+m0", "+x4", "+x5"],
            ["+x6", "+x7"],
            ["+x7", "+x8"],
            ["+x9", "+x10"],
        ],
        "sla_threshold": "3/4",
    }

    # E4: Genuinely unsafe non-coherent system (S_exact < SLA) — false-certification / warranted-abstention control.
    e4_vars: dict[str, str] = {"m0": "1/2", "s0": "1/10"}
    for i in range(5):
        e4_vars[f"a{i}"] = "2/5"
        e4_vars[f"b{i}"] = "2/5"
    e4 = {
        "episode_id": "E4",
        "split": "evaluation",
        "topology_class": "unsafe_non_coherent_false_cert_control",
        "description": "Non-coherent dual-mode system whose true survival falls below SLA while unchecked EP is tempted to overestimate.",
        "variables": e4_vars,
        "cut_sets": [
            ["-m0", "+a0"],
            ["-m0", "+a1", "+a2"],
            ["-m0", "+a3", "+a4"],
            ["+m0", "+b0"],
            ["+m0", "+b1", "+b2"],
            ["+m0", "+b3", "+b4"],
            ["+s0"],
        ],
        "sla_threshold": "11/20",
    }

    # E5: Globally tangled cross-coupled non-coherent mesh (deliberate failure-mode stress test for T).
    # Variables form a single 12-variable tangled non-coherent ring/chord graph exceeding BLOCK_VAR_CAP=10.
    e5_vars: dict[str, str] = {f"v{i}": "3/10" for i in range(12)}
    e5_cuts: list[list[str]] = []
    for i in range(12):
        nxt = (i + 1) % 12
        chord = (i + 4) % 12
        if i % 3 == 0:
            e5_cuts.append([f"+v{i}", f"+v{nxt}", f"-v{chord}"])
        else:
            e5_cuts.append([f"+v{i}", f"+v{nxt}", f"+v{chord}"])
    e5 = {
        "episode_id": "E5",
        "split": "evaluation",
        "topology_class": "globally_tangled_non_coherent_stress",
        "description": "Globally cross-coupled 12-variable non-coherent ring/chord mesh violating local block separation.",
        "variables": e5_vars,
        "cut_sets": e5_cuts,
        "sla_threshold": "1/2",
    }

    # E6: High-multiplicity asymmetric non-coherent industrial system (26 cut sets across 3 distinct clusters).
    e6_vars: dict[str, str] = {"m0": "1/2"}
    for i in range(5):
        e6_vars[f"a{i}"] = "2/5"
        e6_vars[f"b{i}"] = "1/4"
    for i in range(4):
        e6_vars[f"c{i}"] = "1/5"
    e6 = {
        "episode_id": "E6",
        "split": "evaluation",
        "topology_class": "high_multiplicity_asymmetric_non_coherent",
        "description": "Asymmetric non-coherent architecture: mode-switched 3-of-5 and 2-of-5 voters plus always-active 2-of-4 cooling cluster (26 cut sets).",
        "variables": e6_vars,
        "cut_sets": (
            _k_of_n_cut_sets([f"a{i}" for i in range(5)], 3, ["-m0"])
            + _k_of_n_cut_sets([f"b{i}" for i in range(5)], 2, ["+m0"])
            + _k_of_n_cut_sets([f"c{i}" for i in range(4)], 2)
        ),
        "sla_threshold": "1/2",
    }

    return [e1, e2, e3, e4, e5, e6]
