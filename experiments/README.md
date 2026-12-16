# Experiments

Experiments vary a declared representation variable while preserving enough of the underlying system to identify what caused the result.

## Completed

- [EXP-001 — results and interpretation](EXP-001-results-2026-10-03.md): completed under freeze `96141bf`. All 160 retained-only queries and 43 triggered source recoveries completed, and outputs reproduce exactly. The [original conceptual protocol](EXP-001-resolution-frontier-protocol.md) is preserved unchanged.
- [EXP-003 — correlated & non-coherent fault-tree transfer results](EXP-003-results-2026-12-16.md): completed and integrity-verified (`VERIFIED_PASS`) under freeze `ebd0195`. All 36 primary and 36 replay invocations reproduce byte-for-byte with dual exact rational reference agreement. Establishes bounded H1 external conformance and bounded H2 advantage over ungrouped conventional bounds (`3` `T`-only certifications, `0` regressions, `3` ties; `3 TP, 2 TN, 0 FN, 1 FP` prospective trigger); runtime advantage over exact global BDD remains `OPEN`, and a post-freeze `E5` cap-accounting defect is preserved without silent patching. See [protocol](EXP-003-fault-tree-transfer-protocol.md) and [RR-FT-001](../records/RR-FT-001-fault-tree-block-quotient-transfer.md).
- [EXP-004 — atomic decision-block compaction & prospective trigger results](EXP-004-results-2026-12-16.md): completed and integrity-verified (`VERIFIED_PASS`) under freeze `0b98092`. All 72 primary and 72 replay invocations reproduce byte-for-byte with dual exact reference agreement and `0` byte-budget violations. Cuts `SILENT_WRONG_DECISION` from `6/12` (`B_FLAT_SUMMARY`) and `3/12` (`B_TOPK_RAG`) to `1/12` (`0/11` on log-recoverable queries, matching `B_ALWAYS_RICH` at `5.0×` lower total byte cost), exposes unauthorized proposal crowding in RAG (`E3-Q1`), and documents the unmapped external alias boundary (`E6-Q1`, `2 TP, 9 TN, 1 FN, 0 FP`). See [protocol](EXP-004-decision-block-compaction-protocol.md) and [RR-DM-001](../records/RR-DM-001-atomic-decision-blocks-and-omission-ledger.md).

## Executed, stopped at artifact verification

- [EXP-002 — execution and integrity stop](EXP-002-results-2026-10-06.md): unchanged freeze `73d9808`, one authorized invocation. The preserved 24 primary grades tie at 12 ADEQUATE per arm, but `REPLAY.json` mismatches its recorded hash and contains only 13 of 24 required replay records. H1/full replay are not certified; H2 has no demonstrated advantage. Original [run artifacts](exp002-run01/README.md) and contradictory runner success assertions are preserved unchanged. No repair/rerun; all evaluation labels exposed.
- The [EXP-002 protocol](EXP-002-local-time-transfer-protocol.md) and [package](exp002/README.md) remain unmodified historical execution-freeze artifacts, including their pre-execution status wording.

## Pre-execution audits

- [EXP-001 audit — October 3](EXP-001-pre-execution-audit-2026-10-03.md): q=10 separates Q4/Q5; retain it. Payload/decoder/recovery and output contracts need an explicit operational freeze before the matrix run. Original protocol unchanged; no final adequacy matrix scored.
- Reproduction: [checker](exp001_audit.py), [source pins](EXP-001-audit-sources.json), and [exact results](EXP-001-audit-results.json). Independently structured AI-authored checks match the pinned laboratory geometry; large historical studies were not rerun.

## Pre-selection designs

Current decision: [C1 is selected for Laboratory Two](../labs/laboratory-two/SELECTION-2026-10-03.md). [EXP-002's executable freeze](EXP-002-local-time-transfer-protocol.md) was published; the authorized attempt is now stopped as described above. The documents below preserve their earlier stage.

- [Laboratory Two — bounded transfer design v0.1](../labs/laboratory-two/TRANSFER_DESIGN_v0.1.md): qualification gates, ground truth, a competent conventional comparator, payload/decoder/output/recovery contracts and consequential-outcome rules. No laboratory or task selected, no experiment number assigned, and no external trial run. The [qualification template](../labs/laboratory-two/CANDIDATE_QUALIFICATION_TEMPLATE.md) remains unfilled; this design is not an execution freeze.
- [Laboratory Two — candidate assessment](../labs/laboratory-two/assessment-2026-10-03/README.md): three populated packets, two qualified bounded tasks and one rejected scope. Limited conventional-baseline development checks are preserved separately from transfer experiments; no T arm or laboratory selection exists.

## Rule

[Operational addendum v1](EXP-001-operational-addendum-v1.md) and [executable package](exp001/README.md) were published and read back before execution: six original rows, two designed controls, native/internal decoding and separate source recovery. [Run01](exp001/run01/RESULTS.json) and its [reproduction record](exp001/run01/REPRODUCTION.json) preserve every result and input identity.

Do not convert an extracted historical example into a “new experiment.” Records summarize prior evidence. Experiments must declare what is varied, what is held fixed, and what would count as a null or failure before execution.
