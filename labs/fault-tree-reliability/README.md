# Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability

**Date:** 2026-12-16  
**Status:** Qualified candidate (T1) and bounded transfer experiment (`EXP-003`)  
**Governing design:** [TRANSFER_DESIGN_v0.1.md](../laboratory-two/TRANSFER_DESIGN_v0.1.md) (`DESIGN-LAB2-001 v0.1`)  
**Originating transfer hypothesis:** Candidate T1 in [WORKING_NOTE_LAB1_TRANSFER_AND_PROSPECTIVE_TRIGGERS_2026_12_16.md](../../notes/WORKING_NOTE_LAB1_TRANSFER_AND_PROSPECTIVE_TRIGGERS_2026_12_16.md) (drawn from [RR-LR-008](../../records/RR-LR-008-block-quotient-before-truncation.md))

## Purpose

This laboratory tests whether **local block-quotienting before global low-order truncation** ([RR-LR-008](../../records/RR-LR-008-block-quotient-before-truncation.md)) and a **prospective structural escalation trigger** (Program D) transfer outside Lonely Runner to a standard external engineering problem: **certifying lower bounds on system survival probability for correlated and non-coherent boolean fault trees**.

## Critical framing check (applied before qualification)

Standard reliability theory already provides **Esary–Proschan** ($\prod_i (1 - P(C_i))$), which is a valid and tight lower bound for **monotone coherent** fault trees with independent basic events (via Harris–FKG positive association), and **Hunter–Worsley** (max-spanning-tree second-order Bonferroni), which is distribution-free and always sound.

Accordingly, this laboratory deliberately rejects any strawman comparison:
- It evaluates **both** coherent (monotone) and **non-coherent** (NOT/inhibit/failover-mode) fault trees, because Esary–Proschan is valid on the former and silently **unsound** on the latter.
- Its competent conventional baseline (`B`) includes **Hunter–Worsley**, **ungrouped degree-5 Bonferroni**, **monotonicity-guarded Esary–Proschan**, and an **exact global BDD** generative baseline.
- It explicitly includes stress and negative-control episodes where block-quotienting is expected to tie, abstain, or offer no advantage over conventional bounds.

## Files

- [QUALIFICATION-T1-2026-12-16.md](QUALIFICATION-T1-2026-12-16.md) — Complete eight-gate (`G1`–`G8`) qualification packet.
- [../../experiments/EXP-003-fault-tree-transfer-protocol.md](../../experiments/EXP-003-fault-tree-transfer-protocol.md) — Frozen execution protocol for `EXP-003`.
- [../../experiments/EXP-003-results-2026-12-16.md](../../experiments/EXP-003-results-2026-12-16.md) — Executed results, integrity verification, and interpretation (added after freeze and run).
