# RR-DM-001 — Atomic decision-blocks + in-budget omission ledger eliminate in-source silent errors

**Date:** 2026-12-16  
**Laboratory:** Laboratory Four — Long-Horizon Decision-Memory & Context Compaction  
**Claim status:** REPRODUCED finite deterministic benchmark (`EXP-004`, `72/72` byte-identical replay verified); unstructured LLM extraction and dense vector retrieval remain OPEN

## Underlying system, question and output

Chronological operational change-control logs $H = (e_1, \dots, e_L)$ combining baseline deployment rules, coupled conditional exceptions, supersessions, ID-only retractions, cross-cutting tier freezes, routine noise, and unauthorized `PROPOSED` drafts, queried under a strict working-context byte cap $B_{\max}$.

- **Question:** For release request $Q = (\text{service}, \text{tier}, \text{env}, \text{flags})$, what is the exact required operational decision `(action, min_reviewers, security_review_required)`—or must the system prospectively reopen cold storage before answering?
- **Requested output:** Exact canonical decision tuple or `REOPEN_SOURCE_REQUIRED` abstention, strictly satisfying `working_context_bytes <= B_max`.
- **Next operation:** Avoid silent wrong operational approvals (`SILENT_WRONG_DECISION`) without reading the full raw log on every query.

## Representation object and retained information

- **Prior insufficient representations (under identical cap $B_{\max}$):**
  - **Flat fact-by-fact compaction (`B_FLAT_SUMMARY`):** Stores rules and exceptions as independent flat items ranked by recency/salience and drops authority metadata—splitting coupled exceptions (`E1-Q1`), accepting unauthorized `PROPOSED` drafts (`E3-Q1/Q2`), and dropping older critical rules silently (`E4-Q1/Q2`).
  - **Lexical top-$k$ raw-entry retrieval (`B_TOPK_RAG`):** Even when enforcing `authority == AUTHORIZED` after retrieval, misses ID-only retractions lacking query keywords (`E2-Q2`, executing a retracted `BLOCK`) and suffers **unauthorized proposal crowding** (`E3-Q1`, where keyword-rich `PROPOSED` drafts crowd the true older `AUTHORIZED` rule out of the `B_max` window, silently defaulting to `ALLOW`).
- **Enriched representation (`T_DECISION_BLOCK`, transferring [RR-LR-008](RR-LR-008-block-quotient-before-truncation.md) + Program D):**
  - Compiles chronological entries into immutable **atomic decision-blocks** keyed by `(scope, env)` *before* budget compaction (binding each active `AUTHORIZED` rule with its coupled exceptions, folding retractions/supersessions, and discarding noise and unauthorized drafts).
  - Reserves space *inside* $B_{\max}$ for an **Omission Ledger** (`evicted_scopes`, `evicted_globals`, `pending_proposals`) that drives a pre-flight **prospective missing-distinction trigger** before answering.

## Information omitted

Omits routine noise, superseded historical rule versions, raw prose phrasing, and cold-evicted block payloads (retaining only their evicted scope/tag keys inside the Omission Ledger). Also omits external operational entity aliases not declared inside the log (`E6-Q1`).

## Recovery source and map

- **Recovery source:** Targeted cold decision-blocks (reopened *only* when the in-budget Omission Ledger trigger fires).
- **Recovery / translation map:** On `E4-Q1` and `E4-Q2`, fetching only the targeted cold block cost `140 B` and `85 B` (vs. `3,415 B` for full-log replay), restoring exact ground truth.
- **Can omitted information be reconstructed exactly?:** Evicted in-source policy state is exactly recoverable on trigger; external undeclared aliases (`E6-Q1`) are **not** recoverable from the raw log at all.

## Evidence and counterchecks

- **Freeze & integrity (`REPRODUCED`):** Freeze commit `0b98092faef965d6d80f6798c8f2fca80484966e`; standalone read-only verifier (`experiments/exp004_verify_run.py`) confirmed `6/6` manifest hashes, `7/7` run artifacts, `72/72` primary == `72/72` replay byte-for-byte (`SHA-256: 7787edf0281c4b8f67ec1a2e9912c95d4e8394d95f836858221f7f773c6dd064`), `12/12` dual exact reference agreement (forward state-machine replay == backward tombstone resolution), and `0` byte-budget violations.
- **Comparative silent-error reduction (`REPRODUCED`):** Across 12 held-out queries (`E1`–`E6`), `SILENT_WRONG_DECISION` dropped from `6/12` (`B_FLAT_SUMMARY`, `7,758 B`) and `3/12` (`B_TOPK_RAG`, `9,776 B`) to `1/12` (`T_DECISION_BLOCK`, `5,641 B` total including `225 B` recovery)—matching `B_ALWAYS_RICH` (`11/12`, `28,412 B`, **`5.0×` more bytes**) on `11/11` log-recoverable queries!
- **Program D prospective trigger (`REPRODUCED`):** `2 TP` (`E4-Q1`, `E4-Q2`), `9 TN`, `0 FP`, and `1 FN` (`E6-Q1`).
- **Explicit failure boundary (`REPRODUCED`):** On `E6-Q1` (undeclared alias `"checkout-edge"` ↔ `"payments-gateway"`), `T_DECISION_BLOCK`, `B_FLAT_SUMMARY`, `B_TOPK_RAG`, and even `B_ALWAYS_RICH` (reading `100%` of the raw log) all failed silently, establishing that unmapped external identity links are a source-ontology gap rather than a compaction defect.

## Consequential distinction and failure condition

**In non-self-certifying memory systems, three upstream representation choices prevent silent wrong decisions under tight context budgets: (1) compile coupled rule/exception/retraction chains atomically before truncating; (2) filter unauthorized proposals before retrieval/compaction so draft chatter cannot crowd out binding policy; (3) retain an explicit in-budget omission ledger so evicted state triggers targeted recovery instead of silent default fallback.**

- **Known failure / falsification condition:** Syntactic omission ledgers cannot detect undeclared external aliases/synonyms absent from the source log (`E6-Q1`), and if the number of distinct evicted scopes grows so large that the Omission Ledger itself approaches $B_{\max}$, hierarchical scope summaries or bloom filters are required.

## Costs, supported futures and limits

- **Representation cost:** Requires one-time chronological compilation of raw logs into atomic blocks + small in-budget omission ledger (`5,416 B` total working memory across 12 queries, *smaller* than both `B_FLAT_SUMMARY` at `7,758 B` and `B_TOPK_RAG` at `9,776 B`).
- **Costs not measured:** LLM extraction error when converting unstructured natural-language chat transcripts into structured decision-blocks; dense vector embedding indexing/query costs.
- **Future questions still supported:** Direct architectural specification for human–AI session handoffs and operational decision-memory compaction (requiring canonical entity/alias registries alongside atomic decision-blocks and omission ledgers).
- **Future questions requiring reopening/enrichment:** Testing noisy natural-language extraction (LLM compiler error rates) and dense semantic RAG comparators.

## Source pointers

- Protocol: [EXP-004-decision-block-compaction-protocol.md](../experiments/EXP-004-decision-block-compaction-protocol.md)
- Results & audit: [EXP-004-results-2026-12-16.md](../experiments/EXP-004-results-2026-12-16.md)
- Qualification packet: [QUALIFICATION-T4-2026-12-16.md](../labs/decision-memory/QUALIFICATION-T4-2026-12-16.md)
- Freeze commit: `0b98092faef965d6d80f6798c8f2fca80484966e`
- Related records: [RR-LR-008](RR-LR-008-block-quotient-before-truncation.md), [RR-FT-001](RR-FT-001-fault-tree-block-quotient-transfer.md)
