# RR-LR-006 — One-sided relaxation rate can certify zero-measure existence

**Date:** 2026-12-16  
**Laboratory:** Lonely Runner  
**Claim status:** REPRODUCED finite checks; analytic generalization HYPOTHESIS (unreviewed proof)

## Underlying system, question and output

Common-start periodic motion of $N = n + 1$ runners on the unit circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, evaluated at the closed Lonely Runner threshold $\delta_0 = \frac{1}{n + 1}$.

- **Question:** Does a qualifying lonely time $t \in \mathbb{T}$ exist with $\min_{v \in V} \|v t\| \ge \delta_0$?
- **Requested output:** Certified existence (`yes` / `unknown`), without requiring explicit witness enumeration.
- **Next operation:** Identify which threshold-crossing constraints open safe space fastest under infinitesimal relaxation.

## Representation object and retained information

- **Prior insufficient summary:** Positive-width measure lower bounds targeting $g_V(\delta_0) := \operatorname{meas}(\{t \in \mathbb{T} : M_{\delta_0}(t) = 0\}) > 0$ (as documented in [RR-LR-002](RR-LR-002-isolated-equality.md)).
- **Enriched representation:** The exact infinitesimal left-contraction functional $\mathcal{L}_{2d+2}^-(V; \delta_0) := 1 + P_{2d+2}(\delta_0) - \delta_0 P_{2d+2}'(\delta_0^-)$ at $\delta_0^-$, retaining both the static degree-$(2d+2)$ overlap integral $P_{2d+2}(\delta_0)$ and the **one-sided left-hand derivative** $P_{2d+2}'(\delta_0^-)$ computed from endpoint multiplicities and endpoint velocities $w_r = 1 / v_r$ of the stripped bad-interval family at $\delta_0$.

## Information omitted

Does not retain the explicit location of a qualifying witness $t_*$, the full feasible set $G_V(\delta_0)$, or the maximum achievable clearance $\mathrm{ML}(V)$.

## Recovery source and map

- **Recovery source:** Pinned speed set $V \subset \mathbb{Z}_{>0}$ and exact endpoint arrangement of the concentric stripped interval family on $\mathbb{T}$.
- **Recovery / translation map:** By convex overlap contraction as $\delta \uparrow \delta_0$, $g_V(\delta_0) + \delta_0(-g_V'(\delta_0^-)) \ge \mathcal{L}_{2d+2}^-(V; \delta_0)$. Whenever $\mathcal{L}_{2d+2}^-(V; \delta_0) > 0$, $g_V(\delta_0 - \varepsilon) > 0$ for all sufficiently small $\varepsilon > 0$; compactness of $G_V(\delta_0 - \varepsilon)$ (Cantor intersection) implies $G_V(\delta_0) \ne \emptyset$.
- **Exact reconstruction of omitted witness:** Not performed by the scalar $\mathcal{L}_{2d+2}^-$ itself; witness recovery requires inspecting the zero-interior-multiplicity kissing endpoints $x \in \mathrm{End}(\delta_0)$ that contribute to $P_{2d+2}'(\delta_0^-)$.

## Evidence and counterchecks

- **Observed failure of measure-only summaries:** On tight Wills sets $V_n = \{1, 2, \dots, n\}$ at $\delta_0 = \frac{1}{n + 1}$, $g_{V_n}(\delta_0) = 0$ identically, so every representation certifying only $g_V(\delta_0) > 0$ must fail or abstain.
- **Enriched adequacy (`REPRODUCED` on finite cases; all-$n$ proof `HYPOTHESIS`):** At $d = 0$, $\mathcal{L}_2^-(V_n; \frac{1}{n+1}) = \sum_{\gcd(a, n+1) = 1} \frac{1}{q_L(a) q_R(a)} > 0$, verified in exact `fractions.Fraction` arithmetic (`python3 -W error`, zero float trust) against direct Farey-endpoint calculation and explicit rational witnesses $t_* = \frac{a}{n+1}$.
- Independent human/formal proof review of the underlying contraction theorem and left-derivative soundness theorem has not yet been completed.

## Consequential distinction and failure condition

**Static feasible volume ($g(\delta_0)$) and one-sided relaxation sensitivity ($-g'(\delta_0^-)$) are distinct observables; when isolated boundary points carry existence, retaining the left-hand relaxation rate restores existence certification even though volume is identically zero.**

- **Known failure / falsification condition:** At fixed low degree $2d + 2$, if $\max M_{\delta_0}^{\mathrm{strip}} > 2d + 2$ with heavy high-multiplicity overlap, the excess term $\binom{M - 1}{2d+2}$ can drive $\mathcal{L}_{2d+2}^- \le 0$ even when a lonely time exists (a representation abstention, not physical nonexistence).

## Costs, supported futures and limits

- **Representation cost:** Adds endpoint-incidence counts and left-derivative slope computation at $\delta_0^-$ on top of static overlap integration.
- **Costs not measured:** Asymptotic runtime comparison against direct witness search or ILP/SAT solvers on general non-tight sets.
- **Future questions still supported:** Existence at $\delta_0$ for tight boundary sets and identification of bottleneck endpoints where $m_{\mathrm{int}}(x) = 0$.
- **Future questions requiring reopening/enrichment:** Explicit witness coordinates, optimal clearance $\mathrm{ML}(V)$, or non-tight high-multiplicity sets where $\mathcal{L}_2^- \le 0$. External transfer to general zero-slack optimization or control remains **HYPOTHESIS / OPEN**.

## Source pointers

- Lonely Runner PR #53 (`research/dec15-left-contraction-tight-sets-and-general-dgap-lrc`), commit `ffeb1dd2b838a608df802c2da486278a23e02ebd` (`LEFT_CONTRACTION_TIGHT_SETS_AND_GENERAL_DGAP_LRC.md` and `check_left_contraction_tight_sets_and_general_dgap_lrc.py`).
- Extends [RR-LR-002 — Positive-width summaries can erase existence](RR-LR-002-isolated-equality.md).
