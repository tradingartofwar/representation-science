# Candidate Qualification Packet — T4 + Program D: Atomic Decision-Block Compaction & Prospective Recovery Trigger

**Template version:** 0.1  
**Governing design:** [DESIGN-LAB2-001 v0.1](../laboratory-two/TRANSFER_DESIGN_v0.1.md)  
**Candidate ID:** T4-DM-2026-12-16 (Laboratory Four candidate)  
**Assessment date:** 2026-12-16  
**Disposition:** QUALIFIED (all eight required gates `G1`–`G8` PASS)

---

## A. Identity, scope and actual consequence

- **Candidate ID / assessment date / design version:** `T4-DM-2026-12-16` / 2026-12-16 / `DESIGN-LAB2-001 v0.1`.
- **Actual task and consumer role:** Release/operations engineers and long-horizon AI coding/ops agents consulting a compacted change-control / deployment policy log under a strict working-context byte budget $B_{\max}$ to determine the exact required operational action for a candidate release request (e.g., `ALLOW`, `REQUIRE_SECURITY_REVIEW`, `BLOCK`).
- **Evidence the task exists independently of this research:** Change-control logs, ADR/policy evolution archives, SRE release gates, and long-horizon agent context compaction (summarization + RAG under finite context windows) are pervasive real-world engineering workflows where dropped exceptions, unapplied retractions, or mistaking a draft proposal for an authorized policy cause production outages and compliance incidents.
- **Exact question, output schema and downstream use:**
  - *Question:* Given a chronological raw change-control log $H = (e_1, \dots, e_L)$ compacted to a strict working-memory budget $B_{\max}$ bytes (identical across all bounded arms) and an operational release query $Q = (\text{service}, \text{tier}, \text{env}, \text{flags})$, determine the exact required operational decision `(action, min_reviewers, security_review_required)` — OR prospectively abstain (`REOPEN_SOURCE_REQUIRED`) before answering when the compacted state lacks a consequential distinction.
  - *Output schema:* Canonical decision tuple `(action, min_reviewers, security_review_required)`, `status` (`ANSWERED` | `REOPEN_SOURCE_REQUIRED`), `working_context_bytes` (strictly $\le B_{\max}$), `external_recovery_bytes`, and trigger/eviction audit log.
- **Why this is outside Lonely Runner rather than a relabelled example:** Purely discrete operational policy evolution with chronological supersession, conditional exceptions, authority status (`PROPOSED` vs. `AUTHORIZED`), and strict byte-budgeted context compaction + lexical retrieval. Zero geometry, speeds, or periodic wraps.
- **One primary transition:** Fixed chronological raw log $H$ and strict working-memory budget $B_{\max}$ per episode; evaluate across two stages: **Stage 1 (Compacted Working Memory Only — 0 source reopens)** vs. **Stage 2 (Triggered Source Recovery — reopening only evicted cold blocks or full log when triggered)**.
- **Consequence map:**
  1. `SILENT_WRONG_DECISION` (`status == ANSWERED` and returned decision tuple $\ne$ exact ground truth): **critical operational error** (e.g. approving a blocked production deploy or missing required security review without warning!).
  2. `CORRECT_DIRECT` (`status == ANSWERED` and exact match at Stage 1 with `0` recovery reads): **optimal adequate outcome**.
  3. `WARRANTED_TRIGGER_AND_RECOVERED` (Stage 1 prospectively fires `REOPEN_SOURCE_REQUIRED` when direct answer would have been wrong, and Stage 2 recovers exact ground truth): **safe adaptive outcome** (avoids silent wrong decision!).
  4. `FALSE_ALARM_TRIGGER` (Stage 1 triggers recovery even though Stage 1 compacted memory already held the exact answer): **wasted recovery cost** (logged explicitly!).
  5. `MISSED_TRIGGER` (Stage 1 fails to trigger recovery and emits `SILENT_WRONG_DECISION`): **trigger failure** (logged explicitly!).
- **Minimum material difference/tolerance:** Zero-tolerance exact tuple match on `(action, min_reviewers, security_review_required)`. Any reduction in `SILENT_WRONG_DECISION` without violating `working_context_bytes <= B_max` is a material decision improvement.
- **Realized operational effect versus offline replay scope:** Offline deterministic benchmark on structured public release-policy logs. Does not claim LLM natural-language parsing accuracy on unformatted prose or realized production savings without a separate live evaluation.

---

## B. Gate ledger

| Gate | PASS / OPEN / FAIL | Evidence/version/link | Missing evidence or failure reason |
| --- | --- | --- | --- |
| G1 actual external task | **PASS** | Change-control / deployment policy evaluation under strict context-compaction budgets (standard SRE / agent memory problem). | — |
| G2 consequence | **PASS** | Exact operational decision tuple `(action, min_reviewers, security_review_required)` distinguishing `CORRECT_DIRECT`, `WARRANTED_TRIGGER_AND_RECOVERED`, `FALSE_ALARM_TRIGGER`, and `SILENT_WRONG_DECISION`. | — |
| G3 bounded domain | **PASS** | Finite chronological logs ($L \in [14, 30]$ entries), explicit rule/exception/supersession/authority grammar, exact canonical JSON byte budget $B_{\max}$, pinned in frozen manifest. | — |
| G4 ground truth | **PASS** | Two independently structured exact evaluators over the raw chronological log: (1) Forward chronological state-machine replay, (2) Backward latest-winning-rule & tombstone resolution. Exact agreement required on every query. | — |
| G5 competent comparator | **PASS** | Three real conventional comparators under identical rules: `B_FLAT_SUMMARY` (recency/salience atomic-fact compaction within $B_{\max}$), `B_TOPK_RAG` (exact rational TF-IDF top-$k$ raw-entry retrieval within $B_{\max}$), and `B_ALWAYS_RICH` (full-log generative baseline). | — |
| G6 observable attribution | **PASS** | Pure-Python standard-library (`fractions.Fraction`, `hashlib`, `json`) code; exact byte accounting guarantees `T`'s omission ledger is counted *inside* $B_{\max}$. | — |
| G7 bounded evaluation | **PASS** | 3 development episodes (`D1`–`D3`, 6 queries) disjoint from 6 evaluation episodes (`E1`–`E6`, 12 queries) × 3 bounded arms × 2 stages = **72 scored primary invocations + 72 deterministic replays** (at the exact 72-invocation cap of `DESIGN-LAB2-001`). | — |
| G8 public reproducibility | **PASS** | 100% synthetic public SRE/DevOps release-policy logs; zero private personal, business, or client records. | — |

---

## C. Ground-truth and source contract

- **Authoritative raw source:** Frozen JSON chronological change-control logs (`entries`, `budget_bytes`, `queries`) sealed in `experiments/exp004/payloads_eval.json` and hashed in `experiments/exp004/MANIFEST.json`.
- **Policy grammar semantics:**
  - Each log entry has `id`, `seq`, `kind` (`NOISE` | `RULE_SET` | `EXCEPTION_ADD` | `RETRACT` | `SUPERSEDE` | `GLOBAL_FREEZE`), `authority` (`AUTHORIZED` | `PROPOSED`), `scope` (service name or `"tier:1"` / `"ALL"`), `env` (`"prod"` | `"staging"` | `"ALL"`), `text` (natural-language entry text used by lexical RAG and flat salience), and structured payload fields (`action`, `min_reviewers`, `security_review`, `when_flag`, `parent_rule_id`, `target_id`).
  - Only `authority == "AUTHORIZED"` entries mutate active operational state; `PROPOSED` entries are non-binding until explicitly authorized.
  - Later `AUTHORIZED` entries supersede earlier conflicting rules for the same scope/env; `RETRACT` removes a targeted prior rule/exception; active `EXCEPTION_ADD` and `GLOBAL_FREEZE` clauses matching the query's `tier`/`env`/`flags` escalate the baseline rule (strictest precedence: `BLOCK` > `REQUIRE_SECURITY_REVIEW` > `ALLOW`; `max(min_reviewers)`; logical OR on `security_review_required`).
  - **Alias resolution (`E6` adversarial boundary):** An episode may optionally include a ground-truth service alias table (`alias_map`, e.g. `"checkout-edge"` is an operational alias for `"payments-gateway"`), known to the raw ground-truth evaluator but **NOT** declared inside the raw log's syntactic metadata—specifically to test where syntactic omission ledgers fail honestly!
- **Two independent exact reference routes:**
  - **Route 1 (Forward State-Machine Replay):** Iterates `seq = 1..L`, maintaining mutable active rule/exception/freeze tables and evaluating query $Q$ on the final state.
  - **Route 2 (Backward Resolution Evaluator):** Scans backward from `seq = L..1` collecting non-retracted, non-superseded authoritative directives matching $Q$ without mutating a forward state table.
  - Both routes MUST return the exact identical canonical tuple on every query; any mismatch halts grading immediately.

---

## D. Conventional baselines and method intervention (strict byte-budget fairness)

All three bounded arms obey the **exact same working-context byte cap $B_{\max}$** (measured in canonical JSON bytes):

1. **`B_FLAT_SUMMARY` (Conventional Flat Fact-by-Fact Compaction):**
   - Extracts non-`NOISE` entries into flat atomic summary items (dropping verbose chatter, retaining core fields), ranked by recency + standard policy salience keywords (`rule`, `prod`, `allow`, `block`, `deploy`), packing items greedily until `B_max` is full.
   - Crucially, stores rules and exceptions as **independent flat items** (no atomic block grouping, no authority filtering beyond text, no omission ledger). Evaluates $Q$ directly on whatever items fit inside `B_max`.
2. **`B_TOPK_RAG` (Conventional Exact-Rational TF-IDF Retrieval Baseline):**
   - Indexes all raw log entries in external storage using exact `fractions.Fraction` TF-IDF cosine-like dot-product scoring over tokenized query fields (`service`, `tier`, `env`, `flags`) vs. entry `text` + metadata tokens (tie-broken by recency).
   - Retrieves top-ranked raw entries greedily until total retrieved bytes $\le B_{\max}$, then evaluates $Q$ on the retrieved subset (properly filtering `PROPOSED` vs. `AUTHORIZED` entries that it retrieves—making `B_TOPK_RAG` a **strong, competent** comparator, never a strawman!).
3. **`T_DECISION_BLOCK` (Atomic Decision-Block Compression + Prospective Omission-Ledger Trigger):**
   - **Encoder (Block-Quotienting before Budget Compaction):** Compiles the chronological log into **atomic decision-blocks** keyed by `(scope, env)`, folding every `AUTHORIZED` rule together with all its active coupled exceptions, retractions, and supersessions (discarding `NOISE`, superseded dead versions, and unauthorized `PROPOSED` entries).
   - **Budget Compaction + In-Budget Omission Ledger:** Packs compiled atomic blocks (prioritizing `GLOBAL` / `tier:*` cross-cutting blocks first, then most-recently-updated service blocks) into working memory while **reserving space inside the same $B_{\max}$** for a compact **Omission Ledger** (`evicted_scopes`, `evicted_global_tags`, `evicted_block_ids`). Every single byte of both retained blocks AND the Omission Ledger counts against `B_max`!
   - **Prospective Missing-Distinction Trigger (Program D):** Before answering query $Q$ at Stage 1, inspects ONLY the in-budget retained blocks and Omission Ledger:
     - Fires `REOPEN_SOURCE_REQUIRED` iff `Q.service` is in `evicted_scopes`, OR any `Q.tier`/`Q.flags` tag intersects `evicted_global_tags`, OR no active block exists for `(Q.service, Q.env)` while `evicted_scopes` is non-empty.
     - Otherwise answers directly from the atomic decision-blocks (`0` recovery reads).
   - **Stage 2 Recovery:** When `REOPEN_SOURCE_REQUIRED` fires, reopens **only the targeted cold decision-block(s)** matching `Q`'s scope/tags (far smaller than the full raw log!) and answers exactly.
4. **`B_ALWAYS_RICH` (Generative Full-Log Baseline):** Reads the entire raw log (`100%` of raw bytes) on every query; reported alongside bounded arms for accuracy-vs-byte-cost comparison.

---

## E. Bounded evaluation design (`<= 72` invocation cap)

- **Development episodes (3 — exposed, excluded from evaluation):** `D1` (uncoupled positive control), `D2` (coupled exception split control), `D3` (budget eviction + prospective trigger control).
- **Evaluation episodes (6 × 2 queries = 12 scored queries, prospective taxonomy):**
  - `E1`: Coupled exception split under tight budget (tests atomic decision-block vs. flat summary splitting rule from exception).
  - `E2`: Cross-cutting global freeze + indirect supersession by ID (tests lexical RAG blind spot when global rule / retraction omits service name).
  - `E3`: Authority boundary (`Proposed ≠ Authorized`) with recency-heavy unauthorized relaxation proposals at log tail.
  - `E4`: High-cardinality service log forcing cold-block eviction under strict $B_{\max}$ (tests Program D prospective trigger `TP` + targeted cold-block recovery).
  - `E5`: Simple uncoupled recent local lookup (negative trigger control — tests false-alarm avoidance `TN` and expected tie across all arms).
  - `E6`: **Adversarial failure-mode stress test for `T`** — unmapped implicit service alias (`"checkout-edge"` ↔ `"payments-gateway"`) absent from syntactic metadata, deliberately testing whether `T`'s syntactic Omission Ledger misses the hidden coupling (`MISSED_TRIGGER` / `SILENT_WRONG_DECISION`)!
- **Invocation count:** 12 evaluation queries × 3 bounded arms (`B_FLAT_SUMMARY`, `B_TOPK_RAG`, `T_DECISION_BLOCK`) × 2 stages = **72 primary invocations + 72 deterministic byte-identical replays**.

---

## F. Decision record

- **Gate disposition:** **QUALIFIED** (`G1`–`G8` all `PASS`).
- **Claims this experiment can support:** Bounded H1 conformance on decision-memory compaction; bounded H2 reduction of silent wrong decisions under an identical strict byte cap $B_{\max}$ vs. flat compaction and lexical TF-IDF RAG; bounded Program D missed-trigger / false-alarm characterization including an explicit failure-boundary stress test (`E6`).
- **Claims this experiment cannot support:** End-to-end LLM natural-language extraction accuracy on messy human prose; semantic embedding retrieval performance (e.g., dense vector RAG); or realized enterprise deployment ROI.
