# EXP-003 — Correlated & Non-Coherent Fault-Tree Survival Certification Transfer Protocol

**Experiment ID:** EXP-003  
**Date:** 2026-12-16  
**Status:** FROZEN EXECUTION CONTRACT (manifest sealed prior to scored evaluation)  
**Laboratory:** [Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability](../labs/fault-tree-reliability/README.md)  
**Qualification packet:** [QUALIFICATION-T1-2026-12-16.md](../labs/fault-tree-reliability/QUALIFICATION-T1-2026-12-16.md)  
**Governing transfer design:** [DESIGN-LAB2-001 v0.1](../labs/laboratory-two/TRANSFER_DESIGN_v0.1.md)

---

## 1. Frozen research questions

1. **H1 (Cross-domain conformance):** Can the representation-adequacy testing contract (`payload + decoder + internal reconstruction + external recovery + independent dual reference + byte-identical replay`) execute cleanly and reproducibly on correlated and non-coherent boolean fault-tree survival certification outside Lonely Runner?
2. **H2 (Incremental usefulness of local block-quotienting, [RR-LR-008](../records/RR-LR-008-block-quotient-before-truncation.md)):** On a prospectively specified 6-episode structural taxonomy (`E1`–`E6`), does collapsing strongly coupled local cut-set clusters into exact atomic block events before applying global sound bounds (`T_ADAPTIVE`, Stage 2) certify genuinely safe systems where a strong multi-method conventional baseline (`B_COMPETENT`: Hunter–Worsley + ungrouped degree-5 Bonferroni + monotonicity-guarded Esary–Proschan) abstains, with zero soundness regressions?
3. **Program D (Prospective structural trigger):** How accurately does a cheap pre-flight syntactic trigger (peeling bipolar mode-switch variables and testing for cyclic local cut-set clusters) predict when Stage 2 enrichment is needed, measured explicitly by true positives, true negatives, missed triggers (false negatives), and false alarms (false positives)?

---

## 2. Frozen development exposure vs. held-out evaluation split

- **Exposed development episodes (`D1`–`D3`):** Executed once via `python3 -W error experiments/exp003/run.py --mode dev` prior to freeze to verify dual-reference exact equality, unchecked Esary–Proschan non-coherent failure (`D2`: `19551/40000 = 0.488775 > 399/1000 = 0.399000`, `FALSE_SAFE_CERTIFICATION`), cyclic local cluster behavior (`D3`), and byte-identical replay. Permanently excluded from evaluation scoring.
- **Held-out evaluation episodes (`E1`–`E6`):** Frozen in `experiments/exp003/payloads_eval.json` and SHA-256 sealed in `experiments/exp003/MANIFEST.json` before any scored execution:
  - `E1`: Non-coherent dual-mode failover with dual 2-of-5 cyclic voters + independent power pair (`N=13`, `m=21`, SLA `11/20`).
  - `E2`: Coherent monotone 3-subsystem redundancy tree (three 2-of-4 voters + shared bus pair; `N=14`, `m=19`, SLA `7/20`).
  - `E3`: Sparse tree-structured non-coherent fault tree with no cyclic clusters (`N=12`, `m=7`, SLA `3/4`) — negative trigger control.
  - `E4`: Unsafe non-coherent dual-mode system (`N=12`, `m=7`, SLA `11/20`) — false-certification / warranted-abstention control.
  - `E5`: Globally tangled 12-variable non-coherent ring/chord mesh (`N=12`, `m=12`, SLA `1/2`) — deliberate failure-mode stress test violating `BLOCK_VAR_CAP=10`.
  - `E6`: High-multiplicity asymmetric non-coherent industrial architecture (mode-switched 3-of-5 & 2-of-5 voters + always-active 2-of-4 cooling cluster; `N=15`, `m=26`, SLA `1/2`).

---

## 3. Frozen arms, stages, caps, and grading rules

- **Exact arithmetic:** 100% `fractions.Fraction` under `python3 -W error` (zero floating-point trust in any bound, reference, or grading comparison).
- **Stage 1 (Direct ungrouped / pre-flight trigger):**
  - `B_COMPETENT`: Computes `B_BONF1`, `B_HW`, `B_BONF3`, `B_BONF5`, and `B_EP_GUARDED` (only if syntactically coherent); returns their exact maximum. Logs `B_EP_UNCHECKED_DIAGNOSTIC` separately without using it in `B_COMPETENT`.
  - `T_ADAPTIVE`: Runs the syntactic prospective structural trigger. If `trigger_fired == False`, executes Stage 1 `B_COMPETENT` directly. If `trigger_fired == True`, emits `ESCALATE_TO_STAGE_2`.
- **Stage 2 (Internal reconstruction on identical frozen payload — 0 external reads):**
  - `B_COMPETENT`: Retains Stage 1 bound.
  - `T_ADAPTIVE`: When triggered, partitions cut sets into residual connected components after peeling bipolar mode-switch variables, subject to hard local caps (`BLOCK_VAR_CAP = 10`, `SEPARATOR_VAR_CAP = 4`). Solves each local block via local Shannon BDD conditioned on separator variables and computes `T_BLK_BONF1`, `T_BLK_HW`, `T_BLK_BONF3`, `T_BLK_BONF5`, `T_BLK_EP` (coherent only), and `T_BLK_LHALF` (independent blocks with $\max p_a \le 1/2, \sum p_a \le 2$ only). Returns their exact maximum. If caps are exceeded, honestly emits `BLOCK_PARTITION_INFEASIBLE` and falls back to the sound ungrouped bound.
- **Stage 3 (Exact global BDD recovery — identical privilege across both arms):**
  - Invoked if and only if Stage 2 decision is `ABSTAIN_UNPROVEN`. Logs exact recursive calls, memo hits, unique nodes, and wall time.
- **Invocation count:** 6 evaluation episodes × 2 arms × 3 stages = **36 primary invocations + 36 independent deterministic replays**.
- **Per-invocation guardrail:** 60 seconds wall time.

---

## 4. Integrity, verification, and stop rules (incorporating EXP-002 lessons)

1. Every frozen code and payload file is hashed in `experiments/exp003/MANIFEST.json` and verified before scored execution begins.
2. Primary and replay passes execute completely and are sealed **before** dual exact references (`exhaustive_bitmask_enumeration` and `shannon_bdd_memoized`) are evaluated.
3. Canonical outputs (`PRIMARY_CANONICAL.json`, `REPLAY_CANONICAL.json`) exclude wall-clock timestamps and must match **byte-for-byte**.
4. All output files are written atomically (`fsync` + rename) with digests recorded in `experiments/exp003/run01/ARTIFACT_HASHES.json`.
5. Post-run certification requires a clean exit (`0`) from the standalone read-only verifier `python3 -W error experiments/exp003_verify_run.py`, re-reading every file from disk and confirming all manifest hashes, artifact hashes, exact record counts (36 primary + 36 replay), byte-identical replay, exact dual-reference equality, and zero soundness violations in `B_COMPETENT` and `T_ADAPTIVE`.
6. Any discrepancy halts certification (`UNASSESSABLE / STOPPED`). No silent refitting, parameter tuning, or unversioned reruns after viewing `E1`–`E6` results.
