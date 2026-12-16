# Current State

**Updated:** 2026-12-16

Representation Science has completed EXP-001 in Laboratory One, executed EXP-002 in Laboratory Two (STOPPED / UNASSESSABLE after a replay-artifact integrity discrepancy, preserved unchanged), merged Laboratory One records `RR-LR-007`–`RR-LR-009` and transfer working note ([PR #21](https://github.com/tradingartofwar/representation-science/pull/21)), completed **EXP-003** in [Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability](labs/fault-tree-reliability/README.md) ([PR #22](https://github.com/tradingartofwar/representation-science/pull/22), `VERIFIED_PASS`), and completed **EXP-004** in [Laboratory Four — Long-Horizon Decision-Memory & Context Compaction](labs/decision-memory/README.md) (`VERIFIED_PASS`, `72/72` byte-identical replay). Together, EXP-003 and EXP-004 establish bounded **H1** conformance and bounded **H2** incremental benefit across two distinct external domains (fault-tree survival certification and byte-budgeted decision-memory compaction), while explicitly documenting their failure boundaries (large-$N$ BDD scaling `OPEN`, `E5` cap-accounting defect preserved in EXP-003, unmapped external alias boundary `E6-Q1` and unstructured LLM extraction `OPEN` in EXP-004). MEM-OBS-002's October 6 registration remains unchanged, with no completed prospective comparison. No recognized-field, universal information lower-bound, or general industrial-superiority claim is established.

## Founding question

> **What must a representation preserve for different questions to remain answerable as independent complexity increases?**

## Evidence records

| Record | Consequential distinction |
| --- | --- |
| [RR-LR-001](records/RR-LR-001-joint-compatibility.md) | Marginal feasibility is not joint compatibility. |
| [RR-LR-002](records/RR-LR-002-isolated-equality.md) | Isolated equality points can carry the entire existence answer. |
| [RR-LR-003](records/RR-LR-003-representation-failure-vs-reality.md) | Source-class failure is not physical nonexistence. |
| [RR-LR-004](records/RR-LR-004-independent-rank.md) | Participant count, coefficient-family rank and fixed-instance orbit dimension differ. Its menu test does not isolate rank causality. |
| [RR-LR-005](records/RR-LR-005-internal-reconstruction.md) | Missing geometric support may be internally reconstructible from retained information. |
| [RR-LR-007](records/RR-LR-007-relaxation-rate-zero-measure.md) | Retaining the left-hand relaxation derivative restores existence certification when static feasible volume is zero. |
| [RR-LR-008](records/RR-LR-008-block-quotient-before-truncation.md) | Collapsing strongly coupled local clusters into exact atomic block probabilities before degree-5 truncation prevents local overlap from poisoning global bounds. |
| [RR-LR-009](records/RR-LR-009-positivity-preserving-multiscale-composition.md) | Composing normalized nonnegative probability densities caps every cross-scale spectral coefficient at 1 independently of scale count. |
| [RR-FT-001](records/RR-FT-001-fault-tree-block-quotient-transfer.md) | External transfer (`EXP-003`): syntactic polarity gates Esary–Proschan soundness; local block-quotienting before global truncation prevents Bonferroni collapse and spanning-tree cycle loss on correlated & non-coherent fault trees. |
| [RR-DM-001](records/RR-DM-001-atomic-decision-blocks-and-omission-ledger.md) | External transfer (`EXP-004`): atomic decision-block compaction + in-budget omission ledger eliminates in-source silent errors (`11/11` at `5.0×` fewer bytes than full logs), prevents RAG proposal crowding, and separates compression loss from unmapped external alias omissions. |

## EXP-001 completed

Read [results and interpretation](experiments/EXP-001-results-2026-10-03.md), the [operational addendum](experiments/EXP-001-operational-addendum-v1.md), and [raw results](experiments/exp001/run01/RESULTS.json).

**Freeze:** `96141bfe0b0de99c99ddfdb11e6d41187dc1eef2`, published and fully read back before execution. The original [conceptual protocol](experiments/EXP-001-resolution-frontier-protocol.md) and [pre-execution audit](experiments/EXP-001-pre-execution-audit-2026-10-03.md) remain unchanged historical records.

**REPRODUCED:** 160 retained-only queries completed: 86 adequate, 30 inadequate for the declared decoder/support, 44 unknown. All 43 separately triggered source-recovery queries succeeded. There were no exceptions or resource stops. A full replay reproduced all three output files byte for byte.

These are heterogeneous deterministic queries, not independent statistical trials. Large historical laboratory studies were not rerun.

### What changed our understanding

- **REPRODUCED:** q=10 has eight maximizers at 1/7, but ten positive-length safe intervals and four isolated points at threshold 1/8. Q4 and Q5 differ substantially.
- **OBSERVED / REPRODUCED:** R3 (two segments plus generator information) and R4 (old labelled edges plus convex-parent semantics) answer all Q1–Q5 after internal reconstruction, without changing payload bytes or reopening a source. Native support limitations are not irreversible information loss.
- **OBSERVED:** R4's native scalar matches the true optimum, but its missing global certificate leaves Q3 UNKNOWN. Its native optimizer list misses 17/35 and 18/35.
- **OBSERVED:** the designed optimizer-cache control answers Q4 but fails Q5. The complete threshold-set control answers Q5 but has no declared phase/lap decoder for Q2. The requested output schema matters; the questions are not one simple hierarchy.
- **REPRODUCED:** parent-first Q6 restoration blocks both old optimizing times. Retained complete parent intervals recover the full child safe set by intersection; richer geometric and physical models also recover it.
- **OPEN:** information-theoretic minimum state, rank-scaling laws, efficiency superiority and utility outside this laboratory.

The conventional exact representations performed adequately. A 76-byte serialized raw-speed recovery model also regenerates the answers with extra computation. Object count or stored payload size alone is not an adequacy or efficiency ranking. Decoder/code size, construction, reconstruction, verification, output and source access remain separate costs.

## Emerging field observation — consequence-triggered resolution

A new [field observation](notes/FIELD_OBSERVATION_CONSEQUENCE_TRIGGERED_RESOLUTION_2026_10_03.md) records an everyday case where a coarse remembered house color was adequate for ordinary use but failed when a paint-matching decision required finer resolution. Direct comparison with the physical source corrected the reconstruction.

**HYPOTHESIS:** representation quality should not be judged only by fidelity in the abstract. A coarse representation may be adequate until a consequence requires a finer distinction. At that point the correct operation may be to increase resolution by returning to reality rather than assuming more retrieval from the same representation will suffice.

This suggests an additional research variable: **required resolution under present consequence**, and a possible decision boundary among direct use, internal reconstruction and external source recovery.

## Exploratory memory / reconstruction observations

An exploratory [memory-reconstruction observation area](notes/memory-reconstruction/README.md) now preserves guided recall sessions as hypothesis-generating field observations. [Session 001](notes/memory-reconstruction/SESSION_001_GROCERY_RECALL_2026_10_03.md) follows one recent grocery-store episode and separates spontaneous recall, cue-assisted expansion, inference, routine knowledge, plausible completion, confidence and later verification.

Preliminary observations include repeated entry/transition anchors for place recall, context expansion from concrete action cues, stronger recovery around novelty or practical consequence, weaker spatial/temporal binding than event content in some scenes, and explicit mixing of episode-specific content with stable person/habit models. These are introspective observations only; they do not establish a cognitive or neurological mechanism.

The session froze a pre-verification three-item purchase recall with approximately 90% confidence. The original receipt is unavailable; Shui independently confirmed the three-item count, providing corroboration but not documentary ground truth.

A broader [memory/reconstruction synthesis](notes/memory-reconstruction/SYNTHESIS_001_MEMORY_RECONSTRUCTION_2026_10_03.md) now groups the exploratory findings into retrieval framing, retrieval seeds, episode-versus-schema access, relational reconstruction, importance/salience gating, decision-boundary memory, source/status tagging, adaptive verification and model maturity. This line of work is **paused** with an explicit return condition: resume when a naturally occurring episode has independent external evidence suitable for pre-recall/post-verification comparison, or when one of the discriminating hypotheses is deliberately selected for testing.

## Question quality as an upstream control

A new [working note](notes/WORKING_NOTE_QUESTION_QUALITY_UPSTREAM_CONTROL_2026_10_04.md) makes explicit a recurring lesson: **question quality sits upstream of answer quality and representation quality**. Because the question determines which distinctions become consequential, the research process should also ask whether the stated question remains the best question for the actual purpose and consequence.

This is now a standing framing check, not a license to constantly broaden scope: when a materially better question becomes visible, surface it and preserve the transition.

## Question Capacity Frontier — working hypothesis

A new [working note](notes/WORKING_NOTE_QUESTION_CAPACITY_FRONTIER_2026_10_07.md) extends the question-quality and representation-cost work upstream again.

**HYPOTHESIS:** AI may enlarge the space of faithfully askable questions by maintaining question structures whose consequential relationships exceed what a human can keep actively represented at once, while exposing only a decision-relevant human-facing view.

The proposed distinction is not “hard question” versus “easy question.” It is between a question that is computationally or evidentially difficult and a question whose **own relational structure** is difficult to preserve without dropping distinctions that can change the answer.

This creates a candidate research object: **representation of the question itself**. The provisional Question Capacity Frontier is task-relative and must be compared against strong ordinary external aids such as notes, diagrams, symbolic notation and software. No cognitive limit, AI advantage or new program is established yet.

The note proposes a future discriminating experiment that increases independent consequential relationships rather than prompt length, and compares full-description human reasoning, ordinary compression and AI-maintained question structure. Promotion beyond a working hypothesis requires such evidence.

## Current interpretation

The tested object is **payload + decoder + requested output + trust/recovery contract**. The main new record distinguishes omitted support from information that can still be reconstructed.

The original question remains useful, but this experiment does not show that more detailed questions necessarily require more retained data. Some require more internal computation or different evidence. Unsupported decoder branches remain UNKNOWN.

For an actual irreversible-loss claim, declare an encoding over a domain and exhibit indistinguishable admissible states with no common acceptable output, or provide another impossibility argument. For a unique-answer task, two states with different required answers suffice. For a one-witness task, different valid-witness sets alone do not suffice if they share an acceptable answer. No such lower-bound claim is earned merely by this fixed-case matrix.

## Laboratory Two pre-selection design prepared

[DESIGN-LAB2-001 v0.1](labs/laboratory-two/TRANSFER_DESIGN_v0.1.md) and the [qualification template](labs/laboratory-two/CANDIDATE_QUALIFICATION_TEMPLATE.md) define the transfer requirements. The original pre-selection design remains unchanged. **C1 was selected through a separate decision. EXP-002 has now been attempted and stopped as described below.**

Eight required gates cover an actual outside task, material consequence, bounded domain, independent ground-truth check, competent conventional comparator, observable information access, feasible evaluation and public reproducibility. Candidate eligibility does not depend on an expected method win. Required unresolved gates block selection for execution.

The proposed comparison separates **H1: cross-domain conformance** from **H2: incremental usefulness over competent conventional work**. Both arms receive the same task, output/evidence requirements, source/recovery privileges and resource ceilings. A direct raw-source or short-generator baseline must be considered. Null, negative, mixed and unassessable outcomes are preserved.

The bounded pilot permits at most six evaluation episodes, two arms and three permission stages, with at most two requests/states per episode: at most 72 scored decoder invocations plus one deterministic replay. These are inspection limits, not statistical power. Those fields are now resolved for EXP-002 in the separate execution freeze below; the original design remains historical.

### Consequential design deductions

- Exact correctness relative to a source does not establish that the source adequately describes the external task.
- Available recovery does not establish that a system knows when to recover. EXP-001 recovery was requested by the evaluator; an adaptive recovery claim needs a prospective trigger and evaluation of missed triggers and false alarms.
- Information-loss witnesses must respect the allowed output: distinct feasible sets may still share a valid one-witness answer.
- Successful transfer does not establish added value over a strong baseline. Same-investigator artifact comparisons do not establish causal improvements in independent analysts' discovery or productivity.

These are design requirements and deductions, not new external observations. The proposed benefit remains **HYPOTHESIS**; external validity and incremental usefulness remain **OPEN**.

## Laboratory Two candidate assessment completed

Read the [three-packet assessment and evidence](labs/laboratory-two/assessment-2026-10-03/README.md). This exhausts the design's three-candidate assessment bound without selecting or ranking a laboratory.

| Candidate | Qualification disposition | Basis |
| --- | --- | --- |
| C1 — local scheduling input disambiguation | QUALIFIED | Pinned IANA zone/year, finite domain, ordinary ZoneInfo baseline and separately structured rule arithmetic. |
| C2 — declared dependency closure after enabling a package extra | QUALIFIED | Seven hashed public wheels, finite context-dependent closure and ordinary offline pip baseline. |
| C3 — accessible MBTA itinerary after an elevator-status change | NOT QUALIFIED / rejected as framed | Documented incomplete pathway coverage cannot ground the broad definitive physical route/no-route question; snapshot, integration and other gates also remain open. |

No candidate is unresolved-only: C3 has both a decisive failed gate and unresolved prerequisites. A narrower transit task remains OPEN, not silently substituted. Qualification is an administrative eligibility judgment; it is not H1/H2 evidence or a completed execution contract.

**OBSERVED:** three declared C1 development inputs returned one, zero and two UTC interpretations, matching source-rule arithmetic. One C2 development episode returned five distributions before SOCKS and six after, matching complete inspected wheel metadata. The conventional baseline checks fit the default query guardrail. At the assessment stage, no T arm, comparative score or second replay existed. Subsequent preparation reuses those inputs below. These inputs are permanently exposed development material; the packets count them against future development allowances.

The comparison makes two additional boundaries concrete. Complete time-zone information may still leave a user's intended occurrence unspecified: that calls for a decision, not repeated retrieval of the same source. And a transit feed's missing path is not proof of physical nonexistence; source adequacy may block a representation comparison upstream. Both are scoped deductions, not new general laws. The strongest conventional methods already handle the exposed C1/C2 mechanisms, so incremental benefit must be earned rather than assumed.

H1 cross-domain conformance and H2 incremental usefulness remain **OPEN**; EXP-002's integrity stop does not certify H1 for C1. C1/C2 have documented software consumers and correctness obligations, not recruited users or measured operational impact. No efficiency-superiority or generalization claim is made.

## Laboratory Two selected

[Laboratory Two — Local Time Interpretation](labs/local-time/README.md) is selected by the [October 3 decision](labs/laboratory-two/SELECTION-2026-10-03.md), following explicit authorization to supersede selection deferral. The task remains C1's bounded 2024 New York minute-grid interpretation under pinned tzdata 2025b.

C1 was chosen for consequential gap/fold/boundary semantics and separately structured checks, not anticipated T superiority. C2 remains qualified. Its eight extra configurations yield only four primary distribution-inventory classes; six unrun configurations do not constitute six new dependency structures. This is a deduction from the existing metadata, not a new transfer run. C3 remains rejected as framed.

EXP-002's primary aim is bounded H1 conformance. Both arms may specialize to the declared domain; a compact T cannot earn a method-advantage claim merely by avoiding general-purpose library overhead. H2, independent-rank growth, adaptive recovery and user-intent inference remain unestablished.

## EXP-002 executed; stopped at post-run integrity verification

Read the [execution and stop report](experiments/EXP-002-results-2026-10-06.md), [preflight](experiments/EXP-002-preflight-2026-10-06.json), [original artifacts](experiments/exp002-run01/README.md), and [integrity discrepancy](experiments/EXP-002-integrity-stop-2026-10-06.json).

**Verified freeze:** `73d98088273582a888701186261727fa4d3f4bcb`, merged in `c748176365d2c7e42ecb044eef4605952d90fab8`. All 16 manifest entries, their byte sizes, manifest identity, runtime, source/member hashes and compiler identity matched. Construction in a separate copy reproduced exact payload/reference bytes. No frozen artifact or arm was amended.

**OBSERVED:** the unchanged runner was invoked once and returned success, reporting 24 primary and 24 replay queries. The preserved primary outputs and grades contain 12 ADEQUATE for B and 12 ADEQUATE for T, with correctness, completeness and evidence all passing; the two recorded reference routes agree on all twelve labels. These are primary observations, not a certified final trial.

**OBSERVED — integrity stop:** the saved `REPLAY.json` does not match the runner's recorded SHA-256 and contains only 13 of 24 required records (B: 7; T: 6). The retained prefix matches its primary counterparts; eleven replay records are missing. The other recorded output hashes match. The original success summary and reproduction assertion remain preserved but are not endorsed. Cause and timing of the discrepancy remain **OPEN**. No repair, rerun, replacement replay or answer reconstruction was performed.

**H1: OPEN under its frozen success rule.** Primary execution worked, but the complete canonical-replay requirement is unmet. This is an unassessable stopped trial, not a disproof of cross-domain conformance. **H2: no demonstrated advantage; OPEN.** The preserved primary results tie, and no task-derived efficiency threshold exists. Do not promote the primary tie into a fully reproduced comparative null.

The conventional payload remains 655 bytes and T's 685 bytes. Primary process timing, output size and verification measurements are retained descriptively; they do not establish speed, total-cost or practical superiority. No user benefit, analyst productivity, independent-rank, adaptive-recovery or broad external-validity claim is earned. No new Representation Record is created from the uncertified transfer result.

What changed is the evidence status: all twelve evaluation labels are now exposed and EXP-002 is stopped. A successful return code and automatic summary are distinct from a reconstructible result package. Any renewed evaluation requires a separately authorized, versioned decision with exposure handling; do not silently rerun until success.

## Prospective memory observation — remaining-day registration

The [MEM-OBS-002 proposal](notes/memory-reconstruction/PROSPECTIVE_OBSERVATION_PROTOCOL_v0.1.md) and [blank ledgers](notes/memory-reconstruction/MEM-OBS-002-registration-and-ledgers.md) operationalize the selected **HYPOTHESIS**: naturally consequential/salient experience may yield more recoverable distinctions than comparable routine experience.

The original proposal remains unchanged. A separate [October 6 registration](notes/memory-reconstruction/registration-2026-10-06/REGISTRATION.md) implements the user-authorized prospective remainder of today only. Its publication and complete read-back must precede 11:00 a.m. Pacific; otherwise it does not activate. Nothing from the earlier day is enrolled. The observation closes by 7:00 p.m.; target recall is 7:30 p.m. when safe/convenient, with actual delay recorded and no automatic reminder or monitoring.

Consequential distinctions in the design: recoverable report is not neural storage; self-rated salience is not an independent consequence label; more documented evidence is not automatically better memory; corroboration is a later evidence status rather than a replacement for remembered/inferred origin. Evidence coverage, duration, delay, repetition and study-induced attention can confound the contrast. Unequal or uncertain coverage can leave the comparison unavailable. These are proposed design safeguards, not new cognitive findings.

The coarse activity map is now registered using de-identified public labels. Four candidate slots are fixed together: W1 is EXCLUDED_ALREADY_STARTED; W2–W4 are conditional on a genuinely new, timely, non-overlapping beginning. Already-started, ambiguous, cancelled or overlapping candidates are excluded without replacement. No same-category comparison pair is currently available; matching criteria are not relaxed to obtain one. Individual observations or feasibility limits may be all this day supports.

The actual previously disclosed task list is preserved privately as contamination/context. Named task identities and all earlier supplied facts are excluded from recall scoring. No event-specific future question or answer bank has been created or disclosed. No future-event evidence, recall or verification result exists at registration.

Future raw personal/business evidence stays with its owner in private systems and is not authorized for public release. The interviewer does not open it before the complete recall freeze. The user has authorized activation after the proposal and risks were reported; broad study awareness remains a residual attention/encoding risk. Normal activity is not to be changed for the study.

## October 7 exploratory recall — reported output and available content

A separate [October 8 working note](notes/memory-reconstruction/WORKING_NOTE_REPORTED_RECALL_AND_DECISION_STRUCTURE_2026_10_08.md) interprets P1's October 7 same-day account. The participant explicitly changed the target day; it is not prospective MEM-OBS-002 data and does not satisfy the October 6 registration.

**OBSERVED at transcript level:** P1 supplied a structured account, chose to stop while reporting more available, and reiterated that point the next morning. The report contains relations among purposes, observations, corrections, actions and self-directed caution. Those are features of the account, not independently established event facts.

What changes the measurement framing: report quantity is not a demonstrated retrieval ceiling; narrative order is not directly observed retrieval order; omission is not evidence of forgetting; and a reported reason for action requires its own source/status annotation. Local discrepancy and overall practical consequence are candidate separate variables, not a validated contrast.

**HYPOTHESIS:** some future questions may require preserved decision relations rather than additional descriptive attributes. **OPEN:** accuracy, completeness, confidence calibration, source attribution, consequence effects and practical benefit. No new Representation Record is earned.

The raw initial account and exact prompt are preserved privately. Source/confidence annotation is unanswered, complete recall freeze is incomplete, and event evidence remains unopened. Public interpretation excludes identifying narratives and third-party details. Subsequent recall would follow analytic feedback and must be logged separately; it cannot silently enlarge the initial account.

## EXP-003 completed — Laboratory Three external transfer (2026-12-16)

Read the [T1 qualification packet](labs/fault-tree-reliability/QUALIFICATION-T1-2026-12-16.md), [frozen protocol](experiments/EXP-003-fault-tree-transfer-protocol.md), [results and audit](experiments/EXP-003-results-2026-12-16.md), and [RR-FT-001](records/RR-FT-001-fault-tree-block-quotient-transfer.md).

**Verified freeze:** `ebd01959a8e4879b30061aee6918a7dbdd3473db`. Standalone read-only verification (`experiments/exp003_verify_run.py`) confirmed `VERIFIED_PASS`: `6/6` manifest files, `7/7` run artifacts, `36/36` primary == `36/36` replay **byte-for-byte** (`SHA-256: 889a04634e693c4663420b897cf492287ea2c758e4a15299f92dd82b60a9039b`), exact bit-for-bit agreement between exhaustive $2^N$ bitmask enumeration and memoized Shannon BDD across all 6 evaluation episodes (`E1`–`E6`) and 3 development controls (`D1`–`D3`), and `0` soundness violations in `B_COMPETENT` or `T_ADAPTIVE`.

- **H1 (Cross-domain conformance): SUPPORTED (`REPRODUCED`).** First completed, integrity-certified external transfer outside Lonely Runner.
- **H2 (Incremental usefulness vs. ungrouped conventional bounds): SUPPORTED within inspected cyclic-cluster topologies (`REPRODUCED`).** Stage 2 local block-quotienting achieved `3` `T`-only SLA certifications (`E1`, `E2`, `E6`), `0` regressions, and `3` ties (`E3`, `E4`, `E5`), reducing Stage 3 exact recovery calls from `4` to `1` and flipping ungrouped degree-5 Bonferroni's `-0.448632` collapse on `E6` to exact `0.538777`. Diagnostic unchecked Esary–Proschan committed `UNSOUND_OVERESTIMATE` on `E4` (`0.412642 > 0.381024`) and `FALSE_SAFE_CERTIFICATION` on `D2`; syntactic monotonicity gating blocked all unsound bounds.
- **Narrowed mechanism (`REPRODUCED`):** The universal simplex bound `T_BLK_LHALF` from [RR-LR-008](records/RR-LR-008-block-quotient-before-truncation.md) did **not** carry the transfer win (inapplicable under shared separators `m0` on `E1`/`E6`; missed SLA on `E2`). The order-of-operations principle (local block-quotienting before global truncation) carried the win.
- **Program D prospective trigger (`OBSERVED`):** `3` true positives (`E1`, `E2`, `E6`), `2` true negatives (`E3`, `E4`), `0` missed triggers, `1` false alarm (`E5`, plus `D3` in dev).
- **Preserved defects and limits (`OPEN`):** On `E5` (a verdict tie / false alarm), peeling bipolar variables before counting `local_var_count` allowed a single 12-variable block to slip under `BLOCK_VAR_CAP = 10`; preserved without silent retroactive patching for a future versioned v2. On small $N \le 15$ domains, Stage 3 exact global BDD ran in `0.42–2.79 ms`, leaving asymptotic runtime superiority over exact global BDD **OPEN**.

## EXP-004 completed — Laboratory Four decision-memory compaction (2026-12-16)

Read the [T4 qualification packet](labs/decision-memory/QUALIFICATION-T4-2026-12-16.md), [frozen protocol](experiments/EXP-004-decision-block-compaction-protocol.md), [results and audit](experiments/EXP-004-results-2026-12-16.md), and [RR-DM-001](records/RR-DM-001-atomic-decision-blocks-and-omission-ledger.md).

**Verified freeze:** `0b98092faef965d6d80f6798c8f2fca80484966e`. Standalone read-only verification (`experiments/exp004_verify_run.py`) confirmed `VERIFIED_PASS`: `6/6` manifest files, `7/7` run artifacts, `72/72` primary == `72/72` replay **byte-for-byte** (`SHA-256: 7787edf0281c4b8f67ec1a2e9912c95d4e8394d95f836858221f7f773c6dd064`), `12/12` dual exact reference agreement, and `0` byte-budget violations (`T_DECISION_BLOCK`'s omission ledger counted inside $B_{\max}$).

- **H1 & H2 (`REPRODUCED`):** Across 12 held-out queries (`E1`–`E6`), `SILENT_WRONG_DECISION` dropped from `6/12` (`B_FLAT_SUMMARY`, `7,758 B`) and `3/12` (`B_TOPK_RAG`, `9,776 B`) to `1/12` (`T_DECISION_BLOCK`, `5,641 B` total including `225 B` recovery)—achieving `11/11` (`100%`) on all log-recoverable queries and matching `B_ALWAYS_RICH` (`11/12`, `28,412 B`) at **`5.0×` lower total byte cost**.
- **Discovered RAG failure modes (`REPRODUCED`):** `B_TOPK_RAG` suffered **unauthorized proposal crowding** on `E3-Q1` (recent `PROPOSED` drafts crowded the older `AUTHORIZED` rule out of the `900 B` retrieval window, causing silent fallback to `ALLOW` even though RAG respected authority flags) and **phantom retracted directives** on `E2-Q2` (retrieving `X-10` while missing ID-only retraction `RET-01`).
- **Program D trigger & hard boundary (`REPRODUCED`):** `2 TP` (`E4-Q1/Q2`), `9 TN`, `0 FP`, and `1 FN` (`E6-Q1`). On `E6-Q1` (unmapped external alias `"checkout-edge"` ↔ `"payments-gateway"`), **every arm including `B_ALWAYS_RICH`** failed silently—separating in-source compression loss from upstream source-ontology omissions (canonical entity/alias registries). Unstructured LLM extraction and dense vector RAG remain **OPEN**.

## Immediate next step

EXP-002 remains stopped; preserve the original freeze and all surviving outputs. Do not conduct another evaluation without a versioned decision and explicit authorization. Do not refit EXP-001, EXP-003, or EXP-004 after viewing results. Candidate next directions: (1) design a practical, repo-portable **Decision-Block + Omission-Ledger + Canonical Alias Registry** handoff spec tested on real public open-source issue/PR histories (adding an unstructured LLM-extraction arm vs. exact structured blocks), or (2) run an EXP-003 v2 large-$N$ ($N \ge 30$) fault-tree scaling study against exact global BDD with the documented `E5` cap fix. For the memory line, retain the October 6 registration and missed appointment without substituting October 7 data or retroactively enrolling another day. The October 7 exploratory account is paused after its initial checkpoint; if resumed, preserve later annotation/cues separately, complete the recall freeze before verification, and log the overnight delay and interpretive feedback. No new observation is activated. Do not seek a longer narrative merely to increase volume; resolve source/status and checkability within an explicit scope.

Do not broaden the runner scan or refit EXP-001. Its frozen versions, failures, unknowns and null limits remain preserved.

## Laboratory Two return decision

The original deferred-return trigger is now **reached**: EXP-001 has been completed and interpreted, and its method candidate has a bounded pre-selection transfer design.

**Selection completed:** C1 is Laboratory Two; C2 remains an eligible alternative. Qualification and selection do not establish external usefulness.

**Return condition closed by selection:** the separate decision record preserves the rationale and alternatives. The complete execution freeze was published and the authorized attempt has now stopped at artifact verification. No transfer-success return condition has been met.

## Boundaries

Lonely Runner remains the canonical source of its mathematical evidence. Its repository was not modified by EXP-001.

Vance Sovereign State owns the broader Synergistic Intelligence architecture.

This repository owns the representation-adequacy program, experiment contracts and results. Exact AI-authored alternate algorithms and replay are not independent human/formal proof review. No recognized-field, novelty, generalization or external-value claim is made.
