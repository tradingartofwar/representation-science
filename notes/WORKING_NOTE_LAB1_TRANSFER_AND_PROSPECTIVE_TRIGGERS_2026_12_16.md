# Working Note: Transfer Hypotheses and Prospective Structural Triggers from Laboratory One

**Date:** 2026-12-16  
**Status:** HYPOTHESIS / OPEN (working note; no external transfer trial completed)  
**Scope:** Extracts five candidate real-world transfer patterns and one Program D (Adaptive Enrichment) prospective-trigger framing from December 2026 Laboratory One (Lonely Runner) episodes (PRs #53, #57, #58, #60, #61, #62).

## Purpose and claim discipline

Laboratory One (Lonely Runner) recently produced three new Representation Records ([RR-LR-006](../records/RR-LR-006-relaxation-rate-zero-measure.md), [RR-LR-007](../records/RR-LR-007-block-quotient-before-truncation.md), [RR-LR-008](../records/RR-LR-008-positivity-preserving-multiscale-composition.md)) and an unlabeled spectral extractor prototype (Lonely Runner PR #60, commit `19bdab958fb5c41eb44d459448666893280b2b11`).

Most of the specialized number-theoretic apparatus in Laboratory One (Farey-moat stripping, 5-body integer syzygy heights, $D$-GAP carry bands) is problem-specific and is **not** proposed for external transfer. This note isolates the narrower set of **domain-general representational mechanisms** that appear potentially transferable to real-world tasks and human–AI decision workflows, together with the exact baselines and falsification criteria required before claiming external usefulness (H2).

Nothing in this note is an established cross-domain result. Every transfer claim below is **HYPOTHESIS**; external validity, baseline advantage, and practical utility remain **OPEN**.

---

## 1. Program D focus: Prospective structural triggers vs. self-certifying failure triggers

[CURRENT_STATE.md](../CURRENT_STATE.md) records a key design deduction from EXP-001:

> *"Available recovery does not establish that a system knows when to recover. EXP-001 recovery was requested by the evaluator; an adaptive recovery claim needs a prospective trigger and evaluation of missed triggers and false alarms."*

Laboratory One episodes expose **two distinct internal escalation mechanisms** that operate without an outside evaluator:

1. **Self-certifying failure trigger (intrinsic abstention):**
   A sound lower-bound representation such as degree-5 dispersion $Q_5(V; \delta_0)$ is asymmetric: $Q_5 > 0$ certifies existence, whereas $Q_5 \le 0$ signals *"this compressed lens lost too much structure; escalate,"* rather than claiming nonexistence. No external oracle is needed to detect when recovery is required.
2. **Prospective pre-flight structural trigger (PR #60 blind quadrature probe):**
   Before running $Q_5$ at all, evaluating the odd sine sum $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ on completely scrambled, unlabeled speed sets $V$ and checking for a sharp quadrature-alignment spike (`|{v : ±sin(2pi v t0) >= 0.95}|`, unrolled onto the fundamental loop) prospectively detects hidden coherent sub-clusters that would poison $Q_5$ and triggers a representation switch (peel/comb/product-quadrature + dispersion). On `6/6` constructed multi-scale hybrids (`19bdab958fb5c41eb44d459448666893280b2b11`), this pre-flight probe classified all runners with `0` misclassifications (**OBSERVED / finite REPRODUCED**).

### What must be tested before promoting this beyond HYPOTHESIS

A prospective trigger only earns value over reactive self-certification when either (a) the cheap representation is **not** self-certifying (it can return a plausible wrong answer silently), or (b) running the pre-flight probe is measurably cheaper than running-and-failing. A valid Program D experiment must freeze a held-out validation suite (separate from the `6` development hybrids) and report:
- **Missed triggers (false negatives):** inputs where the cheap representation fails (e.g., sum-rich $T_3 > 0$ or scale-tangled intermediate-energy sets where raw $S_V(t)$ may fail to spike) yet the trigger does not fire;
- **False alarms (false positives):** inputs where the trigger fires and forces expensive enrichment even though the cheap representation would have succeeded;
- **Baseline comparison:** total cost and error rate against (i) always-cheap, (ii) always-rich, (iii) intrinsic run-and-check abstention, and (iv) a simple conventional diagnostic (e.g., direct additive energy $E_4(V)$ or variance/clustering score).

---

## 2. Five candidate real-world transfer hypotheses (`HYPOTHESIS` / `OPEN`)

### Candidate T1 — Block-quotienting + $L_{1/2}(\Lambda)$ for correlated reliability and fault-tree survival bounds
- **Lab mechanism ([RR-LR-007](../records/RR-LR-007-block-quotient-before-truncation.md)):** Collapsing strongly coupled local subgroups into exact atomic block-union failure probabilities $p_a \le \frac{1}{2}$ *before* applying global degree-5 inclusion–exclusion turns catastrophic failure (`-7.987`) into sharp recovery (`+0.564`) and obeys the domain-independent simplex lower bound $\Psi_5(p) \ge L_{1/2}(\Lambda)$ for all $\Lambda = \sum p_a \le 2$ (certified in pure-`Fraction` 2D Bernstein basis, PR #62).
- **Candidate external domain:** System reliability, power-grid / data-center fault trees, and correlated risk portfolios where tightly coupled local clusters (shared power rails, co-located servers, correlated regimes) sit inside a larger weakly coupled system.
- **Required conventional comparators:** Standard ungrouped Bonferroni / Hunter–Worsley bounds, exact binary decision diagrams (BDD) where tractable, and importance-sampled Monte Carlo.
- **Falsification / failure criterion:** If local block discovery costs more than exact BDD/Monte Carlo, if real fault-tree blocks routinely violate $p_a \le \frac{1}{2}$ or inter-block weak correlation, or if Hunter–Worsley already matches or dominates the bound at lower cost.

### Candidate T2 — Positivity-preserving multi-scale density composition for periodic scheduling and multi-rate fusion
- **Lab mechanism ([RR-LR-008](../records/RR-LR-008-positivity-preserving-multiscale-composition.md)):** Replacing localized comb filters (exponential $\ell^1$ blowup $\prod \frac{8}{3 w_j}$ in scale count $s$) with products of normalized nonnegative probability densities $\prod_{j=1}^s P_j(t)$ forces $|\widehat{\prod P_j}(k)| \le 1$ for every frequency $k$ independently of $s$.
- **Candidate external domain:**
  1. **Multi-rate periodic real-time scheduling / RF / sensor deconfliction:** Finding a phase $t$ where $n$ periodic processes with rates $v_1, \dots, v_n$ all clear a safety buffer $\delta$ is physically identical to Lonely Runner on $\mathbb{T}$. Quadrature densities $S_V(t)^{2m}$ and PR #60 peak extraction provide a label-free heuristic for locating collision-free windows across $50\text{–}200+$ oscillators.
  2. **Multi-timeframe signal / multi-agent weight fusion:** Composing normalized nonnegative likelihood weights across separated timescales without cross-scale gain explosion.
- **Required conventional comparators:** Mixed-integer linear programming (MILP) / SMT / SAT schedulers, stratified random sampling, and standard Bayesian / Kalman multi-rate filters.
- **Falsification / failure criterion:** If conventional SAT/MILP or simple random phase search finds collision-free windows faster or more reliably on realistic non-lacunary rate sets, or if scale-tangled spectra break quadrature peak extraction.

### Candidate T3 — One-sided relaxation-rate certification for boundary-tight / zero-slack systems
- **Lab mechanism ([RR-LR-006](../records/RR-LR-006-relaxation-rate-zero-measure.md)):** When static feasible volume $g(\delta_0) = 0$ on tight instances (Wills $\{1, \dots, n\}$), retaining the one-sided left derivative $-g'(\delta_0^-)$ via $\mathcal{L}_2^-$ certifies existence without locating the isolated witness and identifies the bottleneck endpoints.
- **Candidate external domain:** Formal safety verification, zero-slack scheduling, and robust control / liquidity-boundary diagnostics where sampling-based volume estimators return `0` on tight boundary-feasible operating regimes.
- **Required conventional comparators:** Dual LP/NLP sensitivity analysis (Lagrange multipliers / KKT shadow prices) and exact SMT/polyhedral feasibility solvers.
- **Falsification / failure criterion:** If standard dual sensitivity or exact linear/convex programming already provides the exact same zero-slack certification and bottleneck identification with less overhead on the target domain.

### Candidate T4 — Atomic decision-block compression for memory and AI context management
- **Lab mechanism ([RR-LR-007](../records/RR-LR-007-block-quotient-before-truncation.md) + [CURRENT_STATE.md](../CURRENT_STATE.md) line 169):** Independent fact-by-fact compression destroys correlated decision chains, analogous to runner-level Bonferroni breaking on coupled subgroups. Grouping tightly coupled decision relations (purpose, observation, correction, action, failure boundary) into **atomic decision-blocks** before applying coarse inter-block summarization mirrors local block-quotienting before global truncation.
- **Candidate external domain:** Long-horizon AI context compaction, human–AI project handoffs, and structured decision-memory archives.
- **Required conventional comparators:** Ordinary structured summaries, full-transcript retrieval (RAG), and conventional graph/schema notes.
- **Falsification / failure criterion:** Must be tested on a bounded task with independent ground truth (following the `DESIGN-LAB2-001` eight-gate discipline): if atomic decision-block compression does not reduce consequential decision errors over a strong conventional summary or RAG baseline at comparable token/retrieval cost, the hypothesis fails.

### Candidate T5 — Two-tier "messy discovery vs. compact rational replay" workflow for auditable AI-assisted work
- **Lab mechanism (PRs #58, #61, #62 + EXP-002 integrity lesson):** Separating exploratory search (fast heuristic probes, geometric intuition — never trusted on its own) from a tiny, deterministic, zero-float-trust replay artifact (pure integer / `fractions.Fraction` Bernstein and interval certificates run under `python3 -W error`, paired with explicit failure boundaries and independent counterchecks).
- **Candidate external domain:** Auditable AI-assisted engineering, financial/risk model checking, and high-consequence human–AI decision workflows where fluent AI prose cannot serve as a verification certificate.
- **Required conventional comparators:** Standard unit-test / floating-point verification pipelines and conventional formal-verification workflows.
- **Falsification / failure criterion:** If the engineering overhead of producing exact rational/algebraic certificates outweighs defect-catching value on a bounded external software or modeling task, or if replay-artifact integrity checks fail as in EXP-002.

---

## 3. Suggested selection filter before launching any new laboratory

Consistent with [RESEARCH_PROGRAM.md](../RESEARCH_PROGRAM.md) and [TRANSFER_DESIGN_v0.1.md](../labs/laboratory-two/TRANSFER_DESIGN_v0.1.md), **do not pursue all five at once**. Before selecting any candidate above for an actual experiment:

1. Verify all eight transfer gates (actual outside task, material consequence, bounded domain, independent ground truth, strong conventional comparator, observable information access, feasible evaluation, public reproducibility).
2. Freeze the evaluation set, conventional baseline, missed-trigger / false-alarm metrics, and stopping rule *before* running the comparison.
3. Preserve null, tied, negative, and stopped outcomes without silently refitting.

## Source pointers

- Lonely Runner PR #53 (`ffeb1dd2b838a608df802c2da486278a23e02ebd`), PR #57 (`41e950671ae908a3a0b4b8d4004c67a27aa35661`), PR #58 (`1ff7a0df8996a8fa758ede519d2610e88320f691`), PR #60 (`19bdab958fb5c41eb44d459448666893280b2b11`), PR #61 (`8619825af4472289343b64c16666609420aa4b62`), PR #62 (`1d9963537d437607ab11d3268beaebfccffe973f`).
- Representation Science records: [RR-LR-006](../records/RR-LR-006-relaxation-rate-zero-measure.md), [RR-LR-007](../records/RR-LR-007-block-quotient-before-truncation.md), [RR-LR-008](../records/RR-LR-008-positivity-preserving-multiscale-composition.md).
- Related internal framing: [CURRENT_STATE.md](../CURRENT_STATE.md), [RESEARCH_PROGRAM.md](../RESEARCH_PROGRAM.md), [TRANSFER_DESIGN_v0.1.md](../labs/laboratory-two/TRANSFER_DESIGN_v0.1.md).
