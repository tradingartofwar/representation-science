# Laboratory Four — Long-Horizon Decision-Memory & Context Compaction

**Date:** 2026-12-16  
**Status:** Qualified candidate (T4 + Program D) and bounded transfer experiment (`EXP-004`)  
**Governing design:** [TRANSFER_DESIGN_v0.1.md](../laboratory-two/TRANSFER_DESIGN_v0.1.md) (`DESIGN-LAB2-001 v0.1`)  
**Originating transfer hypotheses:** Candidate T4 and Program D prospective triggers in [WORKING_NOTE_LAB1_TRANSFER_AND_PROSPECTIVE_TRIGGERS_2026_12_16.md](../../notes/WORKING_NOTE_LAB1_TRANSFER_AND_PROSPECTIVE_TRIGGERS_2026_12_16.md), building on [RR-LR-008](../../records/RR-LR-008-block-quotient-before-truncation.md), [RR-FT-001](../../records/RR-FT-001-fault-tree-block-quotient-transfer.md), and [CURRENT_STATE.md](../../CURRENT_STATE.md) (decision-relation preservation & prospective recovery triggers).

## Purpose

Unlike fault-tree bounds (which fail *loudly* by abstaining when too loose), compressed summaries and retrieval windows in long-horizon engineering logs and human–AI handoffs fail **silently**—emitting plausible, confident wrong decisions whenever a coupled exception, retraction, global freeze, or `PROPOSED ≠ AUTHORIZED` boundary is dropped during compaction.

This laboratory tests whether **atomic decision-block compression** (collapsing coupled `rule + exception + supersession + authority` chains into immutable atomic blocks before budget compaction) paired with a **prospective missing-distinction trigger** (an in-budget omission ledger that warns *before answering* when evicted state may change the answer) reduces silent wrong decisions relative to strong conventional baselines (`B_FLAT_SUMMARY` and `B_TOPK_RAG`) under an **identical strict byte budget $B_{\max}$** on a 100% public, deterministic change-control policy benchmark.

## Files

- [QUALIFICATION-T4-2026-12-16.md](QUALIFICATION-T4-2026-12-16.md) — Complete eight-gate (`G1`–`G8`) qualification packet.
- [../../experiments/EXP-004-decision-block-compaction-protocol.md](../../experiments/EXP-004-decision-block-compaction-protocol.md) — Frozen execution protocol for `EXP-004`.
- [../../experiments/EXP-004-results-2026-12-16.md](../../experiments/EXP-004-results-2026-12-16.md) — Executed results, integrity verification, and interpretation (added after freeze and run).
