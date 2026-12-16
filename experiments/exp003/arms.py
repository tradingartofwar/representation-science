"""Arm B (competent conventional bounds) and Arm T (block-quotienting + prospective trigger)
for EXP-003 (Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability).

Every bound uses exact fractions.Fraction arithmetic (zero floating-point trust).
No decoder ever accesses reference outputs or external files in Stage 1 or Stage 2.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from typing import Any

from reference import exact_dnf_failure_bdd, parse_episode_exact

BLOCK_VAR_CAP = 10
SEPARATOR_VAR_CAP = 4


def _clause_prob(pos: int, neg: int, probs_by_idx: list[Fraction]) -> Fraction:
    if pos & neg:
        return Fraction(0)
    p = Fraction(1)
    m = pos
    while m:
        lsb = m & -m
        p *= probs_by_idx[lsb.bit_length() - 1]
        m ^= lsb
    m = neg
    while m:
        lsb = m & -m
        p *= Fraction(1) - probs_by_idx[lsb.bit_length() - 1]
        m ^= lsb
    return p


def _max_spanning_forest_weight(n_nodes: int, weights: list[tuple[Fraction, int, int]]) -> Fraction:
    """Exact Kruskal maximum-weight spanning forest in exact Fraction arithmetic."""
    parent = list(range(n_nodes))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # Sort descending by exact Fraction weight, tie-breaking deterministically by (i, j)
    ordered = sorted(weights, key=lambda e: (-e[0], e[1], e[2]))
    total = Fraction(0)
    edges_used = 0
    for w, u, v in ordered:
        if w <= 0:
            continue
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
            edges_used += 1
            if edges_used == n_nodes - 1:
                break
    return total


def is_syntactically_coherent(masks: list[tuple[int, int]]) -> bool:
    """Return True iff every prime implicant contains only positive literals (neg == 0)."""
    return all(neg == 0 for _, neg in masks)


def compute_ungrouped_bounds(episode: dict[str, Any]) -> dict[str, Any]:
    """Compute Arm B conventional ungrouped bounds directly on the prime-implicant list."""
    var_names, probs, masks = parse_episode_exact(episode)
    probs_by_idx = [probs[v] for v in var_names]
    m = len(masks)
    coherent = is_syntactically_coherent(masks)

    # Single-clause probabilities S1
    single_probs = [_clause_prob(pos, neg, probs_by_idx) for pos, neg in masks]
    s1 = sum(single_probs, Fraction(0))
    b_bonf1 = Fraction(1) - s1

    # Pairwise intersections for Hunter-Worsley (always sound, O(m^2))
    pair_edges: list[tuple[Fraction, int, int]] = []
    pair_evals = 0
    for i in range(m):
        pi, ni = masks[i]
        for j in range(i + 1, m):
            pj, nj = masks[j]
            pair_evals += 1
            if (pi & nj) or (pj & ni):
                continue
            w = _clause_prob(pi | pj, ni | nj, probs_by_idx)
            if w > 0:
                pair_edges.append((w, i, j))

    mst_weight = _max_spanning_forest_weight(m, pair_edges)
    b_hw = Fraction(1) - s1 + mst_weight

    # Ungrouped degree-5 Bonferroni (always sound; pruned backtracking on contradictions)
    s_by_deg = [Fraction(0)] * 6
    tuple_evals = 0

    def dfs(start: int, depth: int, cur_pos: int, cur_neg: int) -> None:
        nonlocal tuple_evals
        for idx in range(start, m):
            p_i, n_i = masks[idx]
            if (cur_pos & n_i) or (cur_neg & p_i):
                continue
            np = cur_pos | p_i
            nn = cur_neg | n_i
            tuple_evals += 1
            s_by_deg[depth] += _clause_prob(np, nn, probs_by_idx)
            if depth < 5:
                dfs(idx + 1, depth + 1, np, nn)

    dfs(0, 1, 0, 0)
    b_bonf3 = Fraction(1) - s_by_deg[1] + s_by_deg[2] - s_by_deg[3]
    b_bonf5 = (
        Fraction(1)
        - s_by_deg[1]
        + s_by_deg[2]
        - s_by_deg[3]
        + s_by_deg[4]
        - s_by_deg[5]
    )

    # Esary-Proschan (unchecked diagnostic vs. monotonicity-guarded competent baseline)
    ep_val = Fraction(1)
    for p in single_probs:
        ep_val *= Fraction(1) - p
    b_ep_guarded = ep_val if coherent else None

    sound_candidates: list[tuple[str, Fraction]] = [
        ("B_BONF1", b_bonf1),
        ("B_HW", b_hw),
        ("B_BONF3", b_bonf3),
        ("B_BONF5", b_bonf5),
    ]
    if b_ep_guarded is not None:
        sound_candidates.append(("B_EP_GUARDED", b_ep_guarded))

    best_name, best_val = max(sound_candidates, key=lambda kv: (kv[1], kv[0]))

    return {
        "is_coherent": coherent,
        "num_cut_sets": m,
        "B_BONF1": str(b_bonf1),
        "B_HW": str(b_hw),
        "B_BONF3": str(b_bonf3),
        "B_BONF5": str(b_bonf5),
        "B_EP_UNCHECKED_DIAGNOSTIC": str(ep_val),
        "B_EP_GUARDED": str(b_ep_guarded) if b_ep_guarded is not None else None,
        "B_COMPETENT_BOUND": str(best_val),
        "B_COMPETENT_SOURCE": best_name,
        "ops": {
            "pair_evals": pair_evals,
            "bonf5_tuple_evals": tuple_evals,
        },
    }


def prospective_structural_trigger(episode: dict[str, Any]) -> dict[str, Any]:
    """Program D cheap pre-flight syntactic trigger (inspects ONLY cut-set graph & polarities).

    1. Detects bipolar mode-switch variables (appearing in both +v and -v polarities).
    2. Builds the residual local variable-sharing graph across cut sets after peeling
       bipolar switch variables.
    3. Fires ENRICH iff at least one local connected component has cyclic / multi-overlap
       structure (|G_a| >= 3 and internal shared-variable edges >= |G_a|), signaling that
       spanning-tree pairwise bounds (HW) lose on cycles and high-overlap Bonferroni (B5)
       risks truncation poisoning.
    """
    var_names, _, masks = parse_episode_exact(episode)
    n = len(var_names)
    m = len(masks)
    coherent = is_syntactically_coherent(masks)

    pos_union = 0
    neg_union = 0
    for p, ng in masks:
        pos_union |= p
        neg_union |= ng
    bipolar_mask = pos_union & neg_union
    bipolar_vars = [var_names[i] for i in range(n) if bipolar_mask & (1 << i)]

    # Local variable support of each cut set after peeling bipolar mode-switch variables
    local_supports = [(p | ng) & ~bipolar_mask for p, ng in masks]

    # Build cut-set sharing graph
    adj: dict[int, set[int]] = {i: set() for i in range(m)}
    for i in range(m):
        for j in range(i + 1, m):
            if local_supports[i] & local_supports[j]:
                adj[i].add(j)
                adj[j].add(i)

    # Connected components of cut sets
    visited = [False] * m
    components: list[dict[str, Any]] = []
    cyclic_clusters = 0

    for i in range(m):
        if visited[i]:
            continue
        comp_nodes: list[int] = []
        stack = [i]
        visited[i] = True
        while stack:
            u = stack.pop()
            comp_nodes.append(u)
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    stack.append(v)
        comp_nodes.sort()
        edge_count = sum(len(adj[u]) for u in comp_nodes) // 2
        local_var_mask = 0
        for u in comp_nodes:
            local_var_mask |= local_supports[u]
        local_var_count = local_var_mask.bit_count()
        is_cyclic = len(comp_nodes) >= 3 and edge_count >= len(comp_nodes)
        if is_cyclic:
            cyclic_clusters += 1
        components.append(
            {
                "cut_set_indices": comp_nodes,
                "num_cut_sets": len(comp_nodes),
                "internal_edges": edge_count,
                "local_var_count": local_var_count,
                "is_cyclic_cluster": is_cyclic,
                "within_block_cap": local_var_count <= BLOCK_VAR_CAP,
            }
        )

    trigger_fired = cyclic_clusters > 0
    return {
        "is_coherent": coherent,
        "monotonicity_blocks_ep": not coherent,
        "bipolar_switch_vars": bipolar_vars,
        "bipolar_mask": bipolar_mask,
        "num_components": len(components),
        "cyclic_cluster_count": cyclic_clusters,
        "trigger_fired": trigger_fired,
        "components": components,
    }


def _l_half_bound(lam: Fraction) -> Fraction:
    """Universal simplex lower bound L_{1/2}(Lambda) from RR-LR-008 (PR #62 Theorem 1A)."""
    if not (Fraction(0) <= lam <= Fraction(2)):
        raise ValueError(f"Lambda={lam} outside [0, 2]")
    k = int(2 * lam)  # floor(2 * lam) for lam >= 0
    return Fraction(1, 1 << k) * (Fraction(1) - (lam - Fraction(k, 2)))


def _restrict_clauses_on_separator(
    clauses: list[tuple[int, int]], sep_indices: list[int], sep_bits: tuple[int, ...]
) -> list[tuple[int, int]]:
    """Condition a DNF clause list on a fixed assignment to separator variables."""
    out: list[tuple[int, int]] = []
    for pos, neg in clauses:
        falsified = False
        np, nn = pos, neg
        for var_i, val in zip(sep_indices, sep_bits):
            bit = 1 << var_i
            if val == 1:
                if nn & bit:
                    falsified = True
                    break
                np &= ~bit
            else:
                if np & bit:
                    falsified = True
                    break
                nn &= ~bit
        if not falsified:
            out.append((np, nn))
    return out


def compute_block_quotiented_bounds(episode: dict[str, Any], trigger_info: dict[str, Any]) -> dict[str, Any]:
    """Stage 2 internal reconstruction for Arm T (RR-LR-008 local block-quotienting).

    Uses ONLY the frozen cut-set payload. Respects strict local complexity caps
    (BLOCK_VAR_CAP = 10, SEPARATOR_VAR_CAP = 4); if any block violates the cap,
    reports BLOCK_PARTITION_INFEASIBLE honestly rather than invoking global BDD.
    """
    var_names, probs, masks = parse_episode_exact(episode)
    probs_by_idx = [probs[v] for v in var_names]
    coherent = trigger_info["is_coherent"]
    components = trigger_info["components"]
    bipolar_mask = trigger_info["bipolar_mask"]

    # Identify separator variables shared across >= 2 blocks
    block_full_masks: list[int] = []
    for comp in components:
        bm = 0
        for idx in comp["cut_set_indices"]:
            bm |= masks[idx][0] | masks[idx][1]
        block_full_masks.append(bm)

    var_block_membership: dict[int, int] = defaultdict(int)
    for bm in block_full_masks:
        m_iter = bm
        while m_iter:
            lsb = m_iter & -m_iter
            var_block_membership[lsb.bit_length() - 1] += 1
            m_iter ^= lsb

    sep_indices = sorted(i for i, cnt in var_block_membership.items() if cnt >= 2)
    oversized_blocks = [c for c in components if c["local_var_count"] > BLOCK_VAR_CAP]

    if oversized_blocks or len(sep_indices) > SEPARATOR_VAR_CAP:
        return {
            "partition_status": "BLOCK_PARTITION_INFEASIBLE",
            "reason": (
                f"oversized_blocks={len(oversized_blocks)} (cap={BLOCK_VAR_CAP}), "
                f"separator_vars={len(sep_indices)} (cap={SEPARATOR_VAR_CAP})"
            ),
            "num_blocks": len(components),
            "separator_vars": [var_names[i] for i in sep_indices],
            "T_BLK_BONF1": None,
            "T_BLK_HW": None,
            "T_BLK_BONF3": None,
            "T_BLK_BONF5": None,
            "T_BLK_EP": None,
            "T_BLK_LHALF": None,
            "T_STAGE2_BOUND": None,
            "T_STAGE2_SOURCE": "BLOCK_PARTITION_INFEASIBLE",
            "local_bdd_calls": 0,
        }

    # Exact conditional local block failure probabilities P(U_a | sep = y)
    q = len(components)
    sep_assignments = list(product((0, 1), repeat=len(sep_indices))) if sep_indices else [()]
    sep_weights: list[Fraction] = []
    for assign in sep_assignments:
        w = Fraction(1)
        for var_i, val in zip(sep_indices, assign):
            w *= probs_by_idx[var_i] if val == 1 else (Fraction(1) - probs_by_idx[var_i])
        sep_weights.append(w)

    # cond_probs[a][y_idx] = P(U_a | sep = sep_assignments[y_idx])
    cond_probs: list[list[Fraction]] = []
    total_local_bdd_calls = 0

    for comp in components:
        comp_clauses = [masks[idx] for idx in comp["cut_set_indices"]]
        row: list[Fraction] = []
        for assign in sep_assignments:
            restricted = _restrict_clauses_on_separator(comp_clauses, sep_indices, assign)
            p_cond, st = exact_dnf_failure_bdd(restricted, probs_by_idx)
            total_local_bdd_calls += st["recursive_calls"]
            row.append(p_cond)
        cond_probs.append(row)

    # Exact block marginals P(U_a)
    block_probs = [
        sum(sep_weights[y] * cond_probs[a][y] for y in range(len(sep_assignments)))
        for a in range(q)
    ]

    # Exact inter-block intersection probabilities P(cap_{a in I} U_a) using separator conditioning
    def inter_prob(subset: tuple[int, ...]) -> Fraction:
        acc = Fraction(0)
        for y, sw in enumerate(sep_weights):
            prod_p = Fraction(1)
            for a in subset:
                pa = cond_probs[a][y]
                if pa == 0:
                    prod_p = Fraction(0)
                    break
                prod_p *= pa
            acc += sw * prod_p
        return acc

    s1 = sum(block_probs, Fraction(0))
    t_blk_bonf1 = Fraction(1) - s1

    # Block Hunter-Worsley
    pair_edges: list[tuple[Fraction, int, int]] = []
    for a in range(q):
        for b in range(a + 1, q):
            w = inter_prob((a, b))
            if w > 0:
                pair_edges.append((w, a, b))
    t_blk_hw = Fraction(1) - s1 + _max_spanning_forest_weight(q, pair_edges)

    # Block degree-3 and degree-5 Bonferroni
    s_blk = [Fraction(0)] * 6
    s_blk[1] = s1
    block_tuple_evals = q
    for deg in range(2, min(5, q) + 1):
        for comb in combinations(range(q), deg):
            block_tuple_evals += 1
            s_blk[deg] += inter_prob(comb)

    t_blk_bonf3 = Fraction(1) - s_blk[1] + s_blk[2] - s_blk[3]
    t_blk_bonf5 = (
        Fraction(1) - s_blk[1] + s_blk[2] - s_blk[3] + s_blk[4] - s_blk[5]
    )

    # Block Esary-Proschan (only sound when coherent!)
    t_blk_ep: Fraction | None = None
    if coherent:
        ep = Fraction(1)
        for p in block_probs:
            ep *= Fraction(1) - p
        t_blk_ep = ep

    # Universal L_{1/2}(Lambda) simplex bound (RR-LR-008): ONLY valid when blocks are
    # mutually independent (no separator variables), max p_a <= 1/2, and sum p_a <= 2.
    blocks_independent = len(sep_indices) == 0
    t_blk_lhalf: Fraction | None = None
    lhalf_status = "NOT_APPLICABLE"
    if not blocks_independent:
        lhalf_status = f"NOT_APPLICABLE_SHARED_SEPARATOR({[var_names[i] for i in sep_indices]})"
    elif block_probs and max(block_probs) > Fraction(1, 2):
        lhalf_status = f"NOT_APPLICABLE_MAX_P_EXCEEDS_HALF({max(block_probs)})"
    elif s1 > Fraction(2):
        lhalf_status = f"NOT_APPLICABLE_LAMBDA_EXCEEDS_2({s1})"
    else:
        t_blk_lhalf = _l_half_bound(s1)
        lhalf_status = "APPLICABLE_AND_SOUND"

    sound_candidates: list[tuple[str, Fraction]] = [
        ("T_BLK_BONF1", t_blk_bonf1),
        ("T_BLK_HW", t_blk_hw),
        ("T_BLK_BONF3", t_blk_bonf3),
        ("T_BLK_BONF5", t_blk_bonf5),
    ]
    if t_blk_ep is not None:
        sound_candidates.append(("T_BLK_EP", t_blk_ep))
    if t_blk_lhalf is not None:
        sound_candidates.append(("T_BLK_LHALF", t_blk_lhalf))

    best_name, best_val = max(sound_candidates, key=lambda kv: (kv[1], kv[0]))

    return {
        "partition_status": "PARTITION_OK",
        "num_blocks": q,
        "separator_vars": [var_names[i] for i in sep_indices],
        "block_probs": [str(p) for p in block_probs],
        "block_load_lambda": str(s1),
        "T_BLK_BONF1": str(t_blk_bonf1),
        "T_BLK_HW": str(t_blk_hw),
        "T_BLK_BONF3": str(t_blk_bonf3),
        "T_BLK_BONF5": str(t_blk_bonf5),
        "T_BLK_EP": str(t_blk_ep) if t_blk_ep is not None else None,
        "T_BLK_LHALF": str(t_blk_lhalf) if t_blk_lhalf is not None else None,
        "T_BLK_LHALF_STATUS": lhalf_status,
        "T_STAGE2_BOUND": str(best_val),
        "T_STAGE2_SOURCE": best_name,
        "local_bdd_calls": total_local_bdd_calls,
        "block_tuple_evals": block_tuple_evals,
    }
