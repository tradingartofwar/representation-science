# Candidate Qualification Packet — T1: Correlated & Non-Coherent Fault-Tree Survival Certification

**Template version:** 0.1  
**Governing design:** [DESIGN-LAB2-001 v0.1](../laboratory-two/TRANSFER_DESIGN_v0.1.md)  
**Candidate ID:** T1 (Laboratory Three candidate)  
**Assessment date:** 2026-12-16  
**Disposition:** QUALIFIED (all eight required gates `G1`–`G8` PASS)

---

## A. Identity, scope and actual consequence

- **Candidate ID / assessment date / design version:** `T1-FT-2026-12-16` / 2026-12-16 / `DESIGN-LAB2-001 v0.1`.
- **Actual task and consumer role:** Reliability and safety engineers verifying whether a multi-subsystem hardware/infrastructure design (expressed as a boolean fault tree in prime-implicant / minimal-cut-set DNF form $F = \bigvee_{i=1}^m C_i$ over independent binary basic events with rational failure/mode probabilities $q_v$) satisfies a mandatory survival probability SLA $S = 1 - P(F) \ge \tau$, without incurring exponential global exact-enumeration blowup when sound polynomial bounds suffice.
- **Evidence the task exists independently of this research:** Correlated and non-coherent fault-tree analysis (FTA) with prime implicants, Hunter–Worsley bounds (1976), Esary–Proschan bounds (1963), and exact BDD reliability analysis (Rauzy 1993; Andrews & Beeson 2003) are standard textbook problems in aerospace, nuclear, power-grid, and data-center reliability engineering.
- **Exact question, output schema and downstream use:**
  - *Question:* Given frozen fault-tree prime implicants $F = \bigvee_{i=1}^m C_i$, exact rational basic-event probabilities $\{q_v\}$, and SLA threshold $\tau \in \mathbb{Q} \cap (0, 1)$, can the arm emit a **sound certified lower bound** $L \in \mathbb{Q}$ ($L \le S_{\text{exact}}$) establishing `CERTIFY_SAFE` ($L \ge \tau$) or `ABSTAIN_UNPROVEN` ($L < \tau$)?
  - *Output schema:* Exact rational string `lower_bound` (`"p/q"`), `decision` (`CERTIFY_SAFE` | `ABSTAIN_UNPROVEN` | `ESCALATE_TO_STAGE_2`), `soundness_basis` (named inequality + checked preconditions), `trigger_fired` (boolean), and operation/timing counters.
- **Why this is outside Lonely Runner rather than a relabelled example:** There are no runners, integer speeds, periodic torus wraps, or Farey intervals. The underlying probability space is a product Bernoulli cube $\{0, 1\}^N$ with arbitrary boolean prime implicants (including negated literals representing standby/failover/inhibit gates).
- **One primary transition:** Fixed underlying fault-tree payload per episode; vary the **representation/reconstruction stage** (Stage 1 direct ungrouped bounds → Stage 2 internal block-quotiented reconstruction on the same frozen payload → Stage 3 exact global BDD recovery), evaluated across a prospective 6-episode structural taxonomy.
- **What stays fixed, and what changes:** Within each episode, the exact fault-tree specification, basic-event probabilities, SLA threshold $\tau$, exact ground truth $S_{\text{exact}}$, and resource ceilings stay fixed. What changes between Arm B and Arm T is the **order of representation compression**: Arm B applies conventional ungrouped bounds directly to the prime-implicant list, while Arm T runs a cheap syntactic prospective trigger and (when triggered) collapses locally coupled clusters into exact atomic block events before applying global bounds.
- **Consequence map:**
  1. `UNSOUND_OVERESTIMATE` ($L > S_{\text{exact}}$) — especially `FALSE_SAFE_CERTIFICATION` ($L \ge \tau > S_{\text{exact}}$): **critical safety error** (certifying an unsafe design).
  2. `INADEQUATE_MISSED_CERTIFICATION` ($L < \tau \le S_{\text{exact}}$): **consequential engineering failure** (failing to certify a genuinely safe design at Stage 1/2, forcing expensive Stage 3 exact global recovery or unnecessary hardware over-design).
  3. `ADEQUATE_CERTIFIED` ($S_{\text{exact}} \ge L \ge \tau$) or `WARRANTED_ABSTENTION` ($L \le S_{\text{exact}} < \tau$): **adequate decision**.
- **Minimum material difference/tolerance and task-derived justification:** Exact rational comparison (`fractions.Fraction`, tolerance `0`). Any change in verdict class (`FALSE_SAFE_CERTIFICATION` vs. `WARRANTED_ABSTENTION`, or `INADEQUATE_MISSED_CERTIFICATION` vs. `ADEQUATE_CERTIFIED`) is a material decision change. When both arms tie on decision class, numerical bound gap $L_T - L_B$ is reported descriptively only and is NOT treated as a material win unless it crosses $\tau$.
- **What would be merely cosmetic or nonconsequential:** Formatting differences, prose length, or tighter lower bounds that do not cross $\tau$ and do not eliminate a Stage 3 recovery call.
- **Realized operational effect versus offline replay scope:** Offline deterministic benchmark only. Demonstrates whether the representation changes certification outcomes and recovery calls on bounded fault-tree topologies under exact rules; does not claim realized industrial deployment savings.

---

## B. Gate ledger

| Gate | PASS / OPEN / FAIL | Evidence/version/link | Missing evidence or failure reason |
| --- | --- | --- | --- |
| G1 actual external task | **PASS** | Non-coherent & correlated fault-tree reliability certification (standard FTA domain; Esary–Proschan 1963, Hunter 1976, Rauzy 1993). | — |
| G2 consequence | **PASS** | Concrete decision boundary $L \ge \tau$ separating `ADEQUATE_CERTIFIED`, `WARRANTED_ABSTENTION`, `INADEQUATE_MISSED_CERTIFICATION`, and `FALSE_SAFE_CERTIFICATION`. | — |
| G3 bounded domain | **PASS** | Finite binary state spaces $N \in [12, 18]$ ($2^N \le 262{,}144$ states), exact rational probabilities $q_v \in \mathbb{Q}$, explicit finite prime-implicant lists, pinned in frozen manifest. | — |
| G4 ground truth | **PASS** | Two independently structured exact rational (`fractions.Fraction`) reference routes: (1) exhaustive $2^N$ bitmask state enumeration, (2) recursive memoized Shannon-expansion / exact BDD cofactoring. Exact agreement required on every episode. | — |
| G5 competent comparator | **PASS** | Strong multi-method conventional Arm B: Hunter–Worsley spanning-tree bound, ungrouped degree-5 Bonferroni, monotonicity-guarded Esary–Proschan (plus diagnostic unchecked EP to expose non-coherent unsoundness), and Stage 3 exact global BDD generative baseline. | — |
| G6 observable attribution | **PASS** | Pure-Python standard-library (`fractions.Fraction`, `hashlib`, `json`) code; every payload, trigger decision, local block partition, sub-bound, and Stage 3 invocation is logged with exact SHA-256 hashes. | — |
| G7 bounded evaluation | **PASS** | 3 development episodes (`D1`–`D3`) strictly disjoint from 6 held-out evaluation episodes (`E1`–`E6`); 36 scored primary invocations + 36 deterministic replays (inside the 72-invocation cap), 60 s per-invocation ceiling. | — |
| G8 public reproducibility | **PASS** | Zero private, personal, or operational data; all instances, code, manifests, and exact verification scripts live publicly in this repository. | — |

---

## C. Ground-truth and source contract

- **Authoritative raw source:** Frozen JSON specification of each fault tree (`variables` with exact rational `"p/q"` probabilities, `cut_sets` as lists of signed literals `"+v"` / `"-v"`, `sla_threshold` `"a/b"`, and `topology_class`), committed and SHA-256 hashed in `experiments/exp003/MANIFEST.json` prior to scored execution.
- **Permission, provenance and public reconstruction plan:** Public mathematical/engineering benchmark instances constructed specifically for reproducible public verification; zero restricted data.
- **What the source actually measures or represents:** Exact system survival probability $S_{\text{exact}} = 1 - P(\bigvee_{i=1}^m C_i)$ under independent binary basic events $X_v \sim \text{Bernoulli}(q_v)$.
- **What claims about external reality it cannot support:** Does not model dynamic/temporal repairable Markov trees, continuous degradation, parameter estimation uncertainty in $q_v$, or unknown unmodeled common-cause failures absent from the fault tree.
- **Query semantics:** Each literal `"+v"` holds iff $X_v = 1$; `"-v"` holds iff $X_v = 0$. A cut set $C_i$ fails iff all its literals hold. The system fails iff at least one cut set fails. Survival is the complement event.
- **Primary reference procedure:** Exhaustive bitmask enumeration over all $2^N$ states in exact `fractions.Fraction` arithmetic.
- **Countercheck procedure:** Independently structured exact recursive Shannon-expansion / memoized BDD solver (`P(F) = q_v P(F|_{X_v=1}) + (1 - q_v) P(F|_{X_v=0})`) with canonical DNF reduction (subsumption + unit/empty-clause short-circuiting).
- **Independence inventory:** Shared: raw JSON fault-tree definition, Python 3.12 `fractions.Fraction`, same investigator. Different: algorithm and data representation (flat $2^N$ truth-table enumeration vs. symbolic recursive Shannon cofactoring with memoized canonical DNF caching). Same-investigator authorship is explicitly noted; independent third-party human review is not claimed.
- **Positive control and error/boundary control (Development episodes):**
  - `D1` (positive control): coherent disjoint 2-cluster tree where exact enumeration == exact BDD and Esary–Proschan is exact.
  - `D2` (non-coherent soundness control): mutually-exclusive mode switch where unchecked Esary–Proschan produces a verifiable `UNSOUND_OVERESTIMATE` while monotonicity-guarded bounds remain exact.
  - `D3` (cyclic local cluster control): single 2-of-4 voter cluster + independent hazard verifying Hunter–Worsley's cycle gap and local block-quotient repair.
- **Exact acceptance/equivalence rule:** Zero-tolerance exact `Fraction` comparison (`L <= S_exact` for soundness; `L >= tau` for certification). Byte-identical canonical JSON replay across primary and replay runs, verified by a standalone read-only verifier script (`exp003_verify_run.py`).
- **Reference-conflict procedure:** Any disagreement between enumeration and Shannon BDD halts grading immediately and marks the experiment `UNASSESSABLE / STOPPED`.
- **Development exposure and grader isolation:** Development episodes (`D1`–`D3`) are permanently marked exposed. Evaluation episodes (`E1`–`E6`) are frozen prior to scored execution; decoders never receive `S_exact` or reference outputs.

---

## D. Conventional baseline and method intervention

- **B — Competent conventional approach (`B_COMPETENT`):** Computes three standard domain bounds directly on the prime-implicant list:
  1. Ungrouped degree-1 Bonferroni ($B_1$),
  2. **Hunter–Worsley (1976)** maximum-spanning-tree bound ($B_{\text{HW}}$),
  3. Ungrouped degree-5 Bonferroni ($B_5$),
  4. **Monotonicity-guarded Esary–Proschan** ($B_{\text{EP}}$ applied *only* when the fault tree is syntactically coherent; disabled on non-coherent trees so `B_COMPETENT` is never a strawman!).
  `B_COMPETENT` outputs the exact maximum of all applicable sound ungrouped bounds. (Unchecked `B_EP_UNCHECKED` is logged separately as a diagnostic control to quantify the silent safety hazard of omitting the monotonicity check.)
- **Direct raw-source / generative baseline considered:** Exact global Shannon BDD (`EXACT_BDD`, Stage 3). For $N \le 18$, exact BDD is fast and exact — and we record its exact recursive call count, memo-table size, and wall time alongside Stage 1/2 bounds so we never disguise a small-domain exact solver as infeasible.
- **T — Representation-adequacy intervention (`T_ADAPTIVE`):**
  1. **Prospective Structural Trigger (Program D):** Inspects the cut-set variable-sharing graph (peeling any high-degree global mode-switch literal that appears in both polarities `+v` and `-v`) and checks whether any remaining connected component forms a **cyclic / multi-overlap cluster** ($|G_a| \ge 3$ and internal variable-sharing edges $\ge |G_a|$, or max cut-set count in a cluster $\ge 4$). Fires `ENRICH` iff such a cluster exists; stays in Stage 1 ungrouped mode otherwise.
  2. **Local Block-Quotienting (`RR-LR-008`):** Collapses each local cluster $G_a$ (capped at $\le 10$ local variables per block; oversized blocks remain uncollapsed and honest!) into its exact atomic local union event $U_a = \bigvee_{i \in G_a} C_i$ via local Shannon BDD, then computes sound global inter-block bounds (`T_BLK_HW`, `T_BLK_BONF5`, `T_BLK_EP` if coherent, plus diagnostic `T_BLK_LHALF` when blocks are variable-disjoint with $\max p_a \le 1/2$ and $\sum p_a \le 2$).
- **Falsifiable expectation:** Block-quotienting is hypothesized (`HYPOTHESIS`) to certify safe non-coherent cyclic-cluster trees where `B_COMPETENT` abstains (`E1`, `E6`), while tying on sparse non-cyclic trees (`E3`) and unsafe trees (`E4`), and facing genuine limits on inter-cluster tangled trees (`E5`). Null, tied, and negative outcomes on any or all episodes are explicitly preserved as valid results.
- **Shared-author exposure:** Because the same investigator authored both `B` and `T` and the prospective evaluation taxonomy, results compare frozen algorithms and representational mechanisms; they do not establish blinded third-party analyst productivity gains.

---

## E. Arm contracts (summary — full frozen hashes in EXP-003 protocol)

Both arms receive the **identical** frozen JSON fault-tree payload, exact `Fraction` arithmetic runtime (`python3 -W error`), identical 60 s per-invocation guardrail, and identical Stage 3 exact global BDD recovery privilege. No arm reads external files or reference answers during Stage 1 or Stage 2. Full frozen field-by-field contracts and SHA-256 hashes are sealed in [EXP-003-fault-tree-transfer-protocol.md](../../experiments/EXP-003-fault-tree-transfer-protocol.md).

---

## F. Bounded evaluation and success/failure rules

- **Development episodes (3):** `D1` (coherent disjoint positive control), `D2` (non-coherent mutually-exclusive soundness control), `D3` (single 2-of-4 cyclic voter control).
- **Evaluation episodes (6 — prospective structural taxonomy):**
  - `E1`: Non-coherent dual-mode failover with local 2-of-5 cyclic voter clusters.
  - `E2`: Coherent monotone multi-subsystem redundancy tree (3 shared-rail 2-of-4 clusters) — tests whether block-quotienting adds value even when guarded Esary–Proschan is valid.
  - `E3`: Sparse tree-structured non-coherent fault tree (no cyclic local clusters) — negative trigger control (tests false-alarm avoidance & expected tie).
  - `E4`: Genuinely unsafe non-coherent fault tree ($S_{\text{exact}} < \tau$) — false-certification / warranted-abstention control.
  - `E5`: Inter-cluster tangled cross-coupled non-coherent tree — deliberate stress test of `RR-LR-008`'s declared failure boundary.
  - `E6`: High-multiplicity asymmetric non-coherent system (3-of-5 + 2-of-4 + shared-bus clusters + mode inhibit, $m \ge 16$ cut sets) — tests both bound tightness and degree-5 combinatorial scaling.
- **Invocation count:** 6 evaluation episodes × 2 arms × 3 stages = **36 primary invocations + 36 deterministic replays** (within the 72-invocation cap).
- **Outcome classification:**
  - **H1 (Conformance):** Supported iff all 36 primary + 36 replay invocations execute cleanly, both independent reference routes agree bit-for-bit on all 6 episodes, all SHA-256 hashes and record counts pass standalone read-only post-run verification (`exp003_verify_run.py`), and zero `UNSOUND_OVERESTIMATE` occurs in `B_COMPETENT` or `T_ADAPTIVE`.
  - **H2 (Incremental usefulness):** Supported (within inspected topologies) iff `T_ADAPTIVE` achieves at least one material verdict improvement (`ADEQUATE_CERTIFIED` at Stage 2 where `B_COMPETENT` gives `INADEQUATE_MISSED_CERTIFICATION`) with **zero** soundness regressions and **zero** missed-certification regressions relative to `B_COMPETENT`. Otherwise reported honestly as **comparative null**, **mixed**, or **negative transfer**.
  - **Program D (Prospective trigger):** Explicitly reports true positives, true negatives, missed triggers (false negatives where Stage 1 failed but trigger did not fire while Stage 2 would have succeeded), and false alarms (false positives where trigger fired even though Stage 1 already certified).

---

## G. Decision record

- **Gate disposition:** **QUALIFIED** (`G1`–`G8` all `PASS`).
- **Evidence supporting disposition:** Independent textbook engineering domain, exact dual-route rational ground truth, strong non-strawman conventional baselines (including guarded Esary–Proschan, Hunter–Worsley, degree-5 Bonferroni, and exact BDD), balanced 6-episode structural taxonomy with explicit negative and failure-mode controls, and 100% public reproducibility.
- **Claims this task can support:** Bounded H1 conformance outside Lonely Runner; bounded H2 comparison of block-quotienting vs. ungrouped conventional bounds across the six inspected fault-tree topologies; bounded Program D missed-trigger/false-alarm evaluation.
- **Claims this task cannot support:** General asymptotic speed advantage over optimized C/C++ industrial BDD engines (e.g., CUDD/SCRAM); blinded human analyst discovery benefit; dynamic/repairable fault-tree generalization.
- **Selection & Execution Freeze:** Proceed to separate frozen execution protocol [EXP-003-fault-tree-transfer-protocol.md](../../experiments/EXP-003-fault-tree-transfer-protocol.md) before running any scored evaluation.
