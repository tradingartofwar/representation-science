# EXP-004 — Atomic Decision-Block Compaction & Prospective Missing-Distinction Trigger Protocol

**Experiment ID:** EXP-004  
**Date:** 2026-12-16  
**Status:** FROZEN EXECUTION CONTRACT (manifest sealed prior to scored evaluation)  
**Laboratory:** [Laboratory Four — Long-Horizon Decision-Memory & Context Compaction](../labs/decision-memory/README.md)  
**Qualification packet:** [QUALIFICATION-T4-2026-12-16.md](../labs/decision-memory/QUALIFICATION-T4-2026-12-16.md)  
**Governing transfer design:** [DESIGN-LAB2-001 v0.1](../labs/laboratory-two/TRANSFER_DESIGN_v0.1.md)

---

## 1. Frozen research questions

1. **H1 (Cross-domain conformance):** Does the representation-adequacy testing contract execute cleanly and deterministically on a non-self-certifying operational decision-memory compaction task (where loose compression produces *silent wrong answers* rather than loud abstentions)?
2. **H2 (Incremental usefulness of Atomic Decision-Blocks + In-Budget Omission Ledger under identical byte cap $B_{\max}$):** Across a prospectively designed 6-episode (12-query) structural taxonomy (`E1`–`E6`), does compiling coupled `rule + exception + retraction + authority` chains into atomic decision-blocks (`T_DECISION_BLOCK`) reduce `SILENT_WRONG_DECISION` compared to competent conventional baselines (`B_FLAT_SUMMARY` and `B_TOPK_RAG`) under the **exact same working-context byte cap $B_{\max}$** while reading substantially fewer bytes than `B_ALWAYS_RICH`?
3. **Program D (Prospective missing-distinction trigger):** Evaluated honestly by true positives, true negatives, missed triggers (`FN`), and false alarms (`FP`) — including an explicit adversarial unmapped-alias stress episode (`E6`) where syntactic metadata omits the coupling!

---

## 2. Frozen development vs. held-out evaluation split

- **Exposed development episodes (`D1`–`D3`, 6 queries):** Run once via `python3 -W error -B experiments/exp004/run.py --mode dev` prior to freeze to validate dual exact references, strict `working_context_bytes <= B_max`, and the three development controls (`D1`: uncoupled tie; `D2`: coupled exception split; `D3`: cold-block eviction + prospective trigger). Excluded from evaluation scoring.
- **Held-out evaluation episodes (`E1`–`E6`, 12 queries):** Sealed in `experiments/exp004/payloads_eval.json` and hashed in `experiments/exp004/MANIFEST.json` before any evaluation execution:
  - `E1`: Coupled exception split under tight budget (`B_max = 900` bytes).
  - `E2`: Cross-cutting global freeze (`tier:1`) + indirect retraction by ID (`B_max = 950` bytes).
  - `E3`: Authority boundary (`PROPOSED` ≠ `AUTHORIZED`) with recent unauthorized relaxations (`B_max = 900` bytes).
  - `E4`: High-cardinality service log (11 services) forcing cold-block eviction (`B_max = 760` bytes) — Program D trigger `TP` test.
  - `E5`: Simple uncoupled recent local policies (`B_max = 1100` bytes) — negative trigger control (`TN` / expected tie).
  - `E6`: Adversarial unmapped operational alias (`"checkout-edge"` ↔ `"payments-gateway"` absent from raw log syntax; `B_max = 1100` bytes) — explicit failure-boundary stress test.

---

## 3. Fairness, invocation count, and integrity rules

- **Strict byte-budget parity:** Every bounded arm (`B_FLAT_SUMMARY`, `B_TOPK_RAG`, `T_DECISION_BLOCK`) MUST satisfy `working_context_bytes <= B_max` in compact canonical JSON bytes. For `T_DECISION_BLOCK`, both retained decision-blocks AND the Omission Ledger count inside `B_max`.
- **Zero floating-point trust:** All TF-IDF scores, byte checks, and exact tuple comparisons execute under `python3 -W error` using `fractions.Fraction` / exact integer arithmetic.
- **Invocation count:** 12 evaluation queries × 3 bounded arms × 2 stages = **72 primary invocations + 72 byte-identical deterministic replays** (at the exact 72-invocation cap of `DESIGN-LAB2-001`), plus `B_ALWAYS_RICH` full-log reference measurements.
- **Post-run certification:** Requires exit code `0` from standalone read-only verifier `python3 -W error -B experiments/exp004_verify_run.py` confirming `6/6` manifest hashes, `7/7` artifact hashes, `72/72` byte-identical replay, `12/12` dual-reference exact equality, and `0` byte-budget violations. No silent refitting after viewing `E1`–`E6` results.
