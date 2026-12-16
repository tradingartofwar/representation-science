"""Two independently structured exact rational reference routes for EXP-003.

Route 1: Direct exhaustive bitmask enumeration over all 2^N binary states.
Route 2: Recursive memoized Shannon-expansion / exact BDD cofactoring with
         canonical DNF simplification (subsumption and unit short-circuiting).

Both routes operate exclusively in exact fractions.Fraction arithmetic (zero
floating-point trust). Any disagreement between Route 1 and Route 2 halts
grading immediately.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Any


def parse_episode_exact(episode: dict[str, Any]) -> tuple[list[str], dict[str, Fraction], list[tuple[int, int]]]:
    """Parse episode variables and cut sets into sorted variable names, exact Fractions, and bitmasks."""
    var_names = sorted(episode["variables"].keys())
    var_idx = {name: i for i, name in enumerate(var_names)}
    probs = {name: Fraction(episode["variables"][name]) for name in var_names}
    for name, p in probs.items():
        if not (Fraction(0) < p < Fraction(1)):
            raise ValueError(f"Variable {name} probability {p} must lie strictly in (0, 1)")

    masks: list[tuple[int, int]] = []
    for cs in episode["cut_sets"]:
        pos = 0
        neg = 0
        for lit in cs:
            sign = lit[0]
            v = lit[1:]
            bit = 1 << var_idx[v]
            if sign == "+":
                pos |= bit
            elif sign == "-":
                neg |= bit
            else:
                raise ValueError(f"Invalid literal {lit!r}")
        if pos & neg:
            # Contradictory clause is identically false and omitted
            continue
        masks.append((pos, neg))
    return var_names, probs, masks


def exact_survival_enumeration(episode: dict[str, Any]) -> dict[str, Any]:
    """Route 1: Exhaustive 2^N bitmask enumeration in exact rational arithmetic."""
    var_names, probs, masks = parse_episode_exact(episode)
    n = len(var_names)
    p_list = [probs[v] for v in var_names]
    q_list = [Fraction(1) - p for p in p_list]

    # Precompute common denominator across all variables so state weights use exact integer arithmetic
    # (dramatically faster while remaining 100% mathematically identical to exact Fraction summation).
    denoms = [p.denominator for p in p_list]
    p_nums = [p.numerator for p in p_list]
    q_nums = [d - num for d, num in zip(denoms, p_nums)]

    total_denom = 1
    for d in denoms:
        total_denom *= d

    # Precompute half-table weights (meet-in-the-middle factorized product) for speed without changing enumeration
    half = n // 2
    lo_weights = [1] * (1 << half)
    for bit_i in range(half):
        step = 1 << bit_i
        pn = p_nums[bit_i]
        qn = q_nums[bit_i]
        for s in range(0, 1 << half, step << 1):
            for k in range(step):
                lo_weights[s + k] *= qn
                lo_weights[s + k + step] *= pn

    hi_n = n - half
    hi_weights = [1] * (1 << hi_n)
    for bit_i in range(hi_n):
        step = 1 << bit_i
        pn = p_nums[half + bit_i]
        qn = q_nums[half + bit_i]
        for s in range(0, 1 << hi_n, step << 1):
            for k in range(step):
                hi_weights[s + k] *= qn
                hi_weights[s + k + step] *= pn

    surv_num = 0
    surv_states = 0
    lo_mask = (1 << half) - 1
    total_states = 1 << n

    for state in range(total_states):
        failed = False
        for pos, neg in masks:
            if (state & pos) == pos and (state & neg) == 0:
                failed = True
                break
        if not failed:
            surv_states += 1
            surv_num += lo_weights[state & lo_mask] * hi_weights[state >> half]

    survival = Fraction(surv_num, total_denom)
    return {
        "route": "exhaustive_bitmask_enumeration",
        "survival_probability": str(survival),
        "failure_probability": str(Fraction(1) - survival),
        "num_variables": n,
        "states_enumerated": total_states,
        "surviving_states": surv_states,
    }


def _canonicalize_dnf(clauses: list[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    """Reduce a DNF clause list by deduplication and subsumption removal."""
    if not clauses:
        return ()
    for pos, neg in clauses:
        if pos == 0 and neg == 0:
            return ((0, 0),)
    # Sort shortest clauses first for subsumption check
    unique = sorted(set(clauses), key=lambda c: ((c[0] | c[1]).bit_count(), c[0], c[1]))
    kept: list[tuple[int, int]] = []
    for pos, neg in unique:
        subsumed = False
        for kp, kn in kept:
            if (pos & kp) == kp and (neg & kn) == kn:
                subsumed = True
                break
        if not subsumed:
            kept.append((pos, neg))
    return tuple(kept)


def exact_dnf_failure_bdd(
    clauses: list[tuple[int, int]], probs_by_idx: list[Fraction]
) -> tuple[Fraction, dict[str, int]]:
    """Route 2: Exact recursive Shannon-expansion / memoized BDD for P(DNF = 1)."""
    memo: dict[tuple[tuple[int, int], ...], Fraction] = {}
    stats = {"recursive_calls": 0, "memo_hits": 0, "unique_nodes": 0}

    def solve(dnf: tuple[tuple[int, int], ...]) -> Fraction:
        stats["recursive_calls"] += 1
        if not dnf:
            return Fraction(0)
        if dnf == ((0, 0),):
            return Fraction(1)
        if len(dnf) == 1:
            pos, neg = dnf[0]
            prob = Fraction(1)
            m = pos
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                prob *= probs_by_idx[idx]
                m ^= lsb
            m = neg
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                prob *= Fraction(1) - probs_by_idx[idx]
                m ^= lsb
            return prob

        cached = memo.get(dnf)
        if cached is not None:
            stats["memo_hits"] += 1
            return cached

        # Branch on the highest-frequency variable (tie-broken by smallest index) for clean BDD ordering
        counts: dict[int, int] = {}
        for pos, neg in dnf:
            m = pos | neg
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                counts[idx] = counts.get(idx, 0) + 1
                m ^= lsb
        branch_idx = max(counts.items(), key=lambda kv: (kv[1], -kv[0]))[0]
        bit = 1 << branch_idx

        hi_clauses: list[tuple[int, int]] = []
        lo_clauses: list[tuple[int, int]] = []
        for pos, neg in dnf:
            if neg & bit:
                # X_branch = 1 falsifies this clause; X_branch = 0 satisfies literal -branch
                lo_clauses.append((pos, neg ^ bit))
            elif pos & bit:
                # X_branch = 1 satisfies literal +branch; X_branch = 0 falsifies this clause
                hi_clauses.append((pos ^ bit, neg))
            else:
                hi_clauses.append((pos, neg))
                lo_clauses.append((pos, neg))

        p = probs_by_idx[branch_idx]
        res = p * solve(_canonicalize_dnf(hi_clauses)) + (Fraction(1) - p) * solve(_canonicalize_dnf(lo_clauses))
        memo[dnf] = res
        return res

    canonical_root = _canonicalize_dnf(clauses)
    fail_prob = solve(canonical_root)
    stats["unique_nodes"] = len(memo)
    return fail_prob, stats


def exact_survival_bdd(episode: dict[str, Any]) -> dict[str, Any]:
    """Route 2 wrapper returning exact survival probability and BDD stats."""
    var_names, probs, masks = parse_episode_exact(episode)
    probs_by_idx = [probs[v] for v in var_names]
    fail_prob, stats = exact_dnf_failure_bdd(masks, probs_by_idx)
    survival = Fraction(1) - fail_prob
    return {
        "route": "shannon_bdd_memoized",
        "survival_probability": str(survival),
        "failure_probability": str(fail_prob),
        "num_variables": len(var_names),
        "recursive_calls": stats["recursive_calls"],
        "memo_hits": stats["memo_hits"],
        "unique_nodes": stats["unique_nodes"],
    }
