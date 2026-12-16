# RR-FT-001 — Block-quotienting before truncation transfers to correlated & non-coherent fault trees

**Date:** 2026-12-16  
**Laboratory:** Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability  
**Claim status:** REPRODUCED finite external transfer (`EXP-003`, byte-identical replay verified); runtime superiority over exact global BDD remains OPEN

## Underlying system, question and output

Static boolean fault trees (both monotone coherent and non-coherent with NOT/failover-mode gates) expressed in prime-implicant / minimal-cut-set DNF form $F = \bigvee_{i=1}^m C_i$ over $N \in [12, 15]$ independent binary basic events with exact rational failure probabilities $q_v \in \mathbb{Q} \cap (0, 1)$.

- **Question:** Does the system's survival probability $S_{\text{exact}} = 1 - P(F)$ meet a declared safety SLA threshold $\tau \in \mathbb{Q} \cap (0, 1)$, certified by a sound rational lower bound $L \le S_{\text{exact}}$?
- **Requested output:** Exact rational lower bound $L \in \mathbb{Q}$, decision (`CERTIFY_SAFE` vs. `ABSTAIN_UNPROVEN`), soundness basis, and trigger/recovery audit log.
- **Next operation:** Avoid unnecessary Stage 3 exact global BDD invocation when a sound Stage 1/2 bound already certifies $S_{\text{exact}} \ge \tau$.

## Representation object and retained information

- **Prior insufficient representations (Stage 1 ungrouped bounds):**
  - Ungrouped Hunter–Worsley spanning-tree bound (`B_HW`), which retains only pairwise cut-set overlaps along a maximum spanning forest and omits cyclic intra-cluster overlaps.
  - Ungrouped degree-5 Bonferroni (`B_BONF5`), which treats every prime implicant $C_i$ as a separate atomic event and omits local cluster structure before truncating at degree 5.
  - Unchecked Esary–Proschan (`B_EP_UNCHECKED`), which assumes positive association (monotonicity) and omits polarity/non-coherence structure.
- **Enriched representation (Stage 2 internal reconstruction on the identical frozen payload):**
  - Syntactic **monotonicity gate** (disables Esary–Proschan whenever negated literals appear) + **prospective cyclic-cluster trigger** + **local block-quotienting** (`RR-LR-008` transfer): collapses locally coupled cut-set clusters into exact atomic block union events $U_a = \bigvee_{i \in G_a} C_i$ (conditioned on shared boundary/mode-switch separators) before applying sound inter-block bounds (`T_BLK_HW`, `T_BLK_BONF3`, `T_BLK_BONF5`, and `T_BLK_EP` when coherent).

## Information omitted

Omits full global $2^N$ state tables and omits inter-block intersections beyond degree 5 (and omits internal cut-set identities once collapsed into $P(U_a \mid x_{\text{sep}})$). Also omits general-graph clustering beyond peeled connected components.

## Recovery source and map

- **Recovery source:** The identical frozen fault-tree JSON payload (Stage 2 requires `0` external reads); Stage 3 external recovery invokes exact global Shannon BDD on the same payload when Stage 2 abstains.
- **Recovery / translation map:** Local Shannon BDD solves each bounded block conditioned on shared separator assignments $y \in \{0, 1\}^{|S_{\text{sep}}|}$, yielding exact inter-block intersection probabilities $P(\bigcap_{a \in I} U_a) = \sum_y P(X_{\text{sep}} = y) \prod_{a \in I} P(U_a \mid X_{\text{sep}} = y)$ without global enumeration.
- **Can omitted information be reconstructed exactly?:** Individual cut-set failure attributions are not recoverable from block probabilities alone, but are recoverable from the pinned cut-set file.

## Evidence and counterchecks

- **Freeze & integrity (`REPRODUCED`):** Frozen commit `ebd01959a8e4879b30061aee6918a7dbdd3473db`; standalone read-only verifier (`experiments/exp003_verify_run.py`) confirmed `6/6` manifest hashes, `7/7` artifact hashes, `36/36` primary == `36/36` replay byte-for-byte (`SHA-256: 889a04634e693c4663420b897cf492287ea2c758e4a15299f92dd82b60a9039b`), and exact bit-for-bit agreement between exhaustive $2^N$ enumeration and memoized Shannon BDD across all 6 evaluation episodes (`E1`–`E6`) and 3 development controls (`D1`–`D3`).
- **Observed failure of ungrouped conventional bounds (`REPRODUCED`):**
  - `E1` (non-coherent dual-mode 2-of-5 voters, exact `0.6075`, SLA `0.55`): `B_HW = 0.478125`, `B_BONF5 = 0.461953` (`INADEQUATE_MISSED_CERTIFICATION`).
  - `E2` (monotone coherent 3× 2-of-4 voters, exact `0.377257`, SLA `0.35`): even valid guarded Esary–Proschan (`0.293396`) and `B_BONF5` (`0.187331`) missed SLA.
  - `E6` (26 cut sets, asymmetric non-coherent, exact `0.538777`, SLA `0.50`): ungrouped `B_BONF5` collapsed negatively to **`-0.448632`** (analog of Lonely Runner PR #58's `-7.987`), and `B_HW = 0.355542` missed SLA.
- **Observed silent soundness failure of unchecked Esary–Proschan (`REPRODUCED`):** `B_EP_UNCHECKED` overestimated survival on non-coherent `E4` (`0.412642 > 0.381024`) and committed `FALSE_SAFE_CERTIFICATION` on dev control `D2` (`0.488775 > 0.399000` at SLA `0.45`). Monotonicity gating prevented all unsound bounds (`0/6`).
- **Repaired adequacy via local block-quotienting (`REPRODUCED`):** On `E1`, `E2`, and `E6`, Stage 2 recovered exact survival (`0.607500`, `0.377257`, `0.538777`), certifying all three (`3` `T`-only certifications, `0` regressions, `3` ties on `E3`/`E4`/`E5`) and reducing Stage 3 recovery calls from `4` to `1`.
- **Negative / narrowed transfer finding (`REPRODUCED`):** The universal simplex bound `T_BLK_LHALF` from [RR-LR-008](RR-LR-008-block-quotient-before-truncation.md) did **not** carry the transfer win—it was inapplicable under shared mode-switch separators (`E1`, `E6`) and missed the SLA on `E2` (`0.326172 < 0.35`).

## Consequential distinction and failure condition

**Two distinct representation boundaries govern fault-tree survival certification: (1) syntactic polarity (monotonicity) governs whether product bounds like Esary–Proschan are even sound; (2) collapsing cyclic intra-cluster correlations into exact atomic blocks before global truncation governs whether low-order sound bounds avoid truncation collapse and spanning-tree cycle loss.**

- **Known failure / falsification condition:**
  - Fails when the cut-set sharing graph has no bounded-size local block decomposition (globally tangled high-treewidth meshes exceeding `BLOCK_VAR_CAP` or `SEPARATOR_VAR_CAP`).
  - **Preserved implementation defect (`E5`):** Subtracting bipolar variables before counting `local_var_count` allowed `E5`'s single 12-variable block to slip under `BLOCK_VAR_CAP = 10` (`separator_vars = []`); preserved without retroactive patching and flagged for v2.
  - Program D prospective trigger achieved `3 TP, 2 TN, 0 FN, 1 FP` on `E1`–`E6` (false alarm on `E5`, plus `D3` in dev).

## Costs, supported futures and limits

- **Representation & compute cost:** On `E1`, `E2`, `E6`, Stage 2 block-quotienting took `0.85–0.99 ms` (`28–46` local BDD calls) vs. `27.3–199.2 ms` (`2,045–16,663` tuple evaluations) for ungrouped `B_BONF5`.
- **Generative baseline limit (`OPEN`):** On these small $N \le 15$ domains, Stage 3 exact global Shannon BDD ran in `0.42–2.79 ms`, matching Stage 2 wall time. Speed superiority over exact global BDD on large ($N \ge 30$) high-treewidth systems remains **OPEN**.
- **Future questions still supported:** Bounded H1 external conformance and bounded H2 advantage over ungrouped polynomial/spanning-tree reliability bounds.
- **Future questions requiring reopening/enrichment:** Large-$N$ scaling against optimized BDD/d-DNNF compilers; automated graph-partitioning heuristics (treewidth/min-cut) with corrected single-block variable accounting.

## Source pointers

- Protocol: [EXP-003-fault-tree-transfer-protocol.md](../experiments/EXP-003-fault-tree-transfer-protocol.md)
- Results & audit: [EXP-003-results-2026-12-16.md](../experiments/EXP-003-results-2026-12-16.md)
- Qualification packet: [QUALIFICATION-T1-2026-12-16.md](../labs/fault-tree-reliability/QUALIFICATION-T1-2026-12-16.md)
- Freeze commit: `ebd01959a8e4879b30061aee6918a7dbdd3473db`
- Originating Laboratory One record: [RR-LR-008 — Local block-quotienting repairs global low-order truncation](RR-LR-008-block-quotient-before-truncation.md)
