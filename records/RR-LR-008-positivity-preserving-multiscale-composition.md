# RR-LR-008 — Positivity-preserving normalization avoids exponential multi-scale blowup

**Date:** 2026-12-16  
**Laboratory:** Lonely Runner  
**Claim status:** REPRODUCED finite pure-Fraction certificates up to 10 scales (N = 201); analytic theorems HYPOTHESIS (unreviewed proofs)

## Underlying system, question and output

Multi-scale speed sets $V = B_1 \sqcup \dots \sqcup B_s \sqcup R \subset \mathbb{Z}_{>0}$ combining $s$ separated dense clusters (arithmetic progressions, 2D generalized arithmetic progressions, or shifted primes) across wildly separated scales together with an unstructured or block-structured remainder $R$, evaluated at full threshold $\delta_0 = \frac{1}{n + 1}$.

- **Question:** Does $g_V(\delta_0) > 0$ remain certifiable as the number of independent frequency scales $s$ grows (e.g., $s = 3, 5, 10$) alongside arbitrary remainder fractions $|R|/n \in [0, 1)$?
- **Requested output:** Certified strictly positive lower bound on $g_V(\delta_0)$ without exponential degradation in $s$.
- **Next operation:** Fuse multi-scale cluster erasure with degree-5 Block-Bonferroni dispersion on $R$.

## Representation object and retained information

- **Prior comb representation (PR #57):** Periodic cubic $B$-spline comb $\mu_{\mathbf{M}}(t) = W_I(t)\prod_{j=1}^s \chi_{w_j, \theta_j}(M_j t)$ localized around aligned phases at each scale $M_j$. Retains tight phase windows of width $w_j$ per scale, but its Fourier $\ell^1$ norm grows multiplicatively as $\prod_{j=1}^s \frac{8}{3 w_j}$.
- **Replaced probability-density representation (PR #61–#62):** Product of normalized **nonnegative** quadrature densities
  $$d\mu_{\mathcal{P}, m}(t) := \left(\prod_{j=1}^s P_j(t)\right) dt, \qquad P_j(t) := \frac{S_{B_j}(t)^{2m}}{\int_{\mathbb{T}} S_{B_j}(u)^{2m}\,du} \ge 0,$$
  where $S_{B_j}(t) = \sum_{v \in B_j} \sin(2\pi v t)$. Retains each block's exact $2m$-th additive energy and even-harmonic correlation counts $(E_{2m}, R_{m+r, m-r})$, together with global nonnegativity and unit integral.

## Information omitted

Omits explicit geometric phase-window coordinates $[L_j, R_j]$ for each scale, relying instead on spectral non-overlap and the global probability-density invariant $\int_{\mathbb{T}} \prod_{j=1}^s P_j(t)\,dt = 1$.

## Recovery source and map

- **Recovery source:** Pinned speed set $V$ and block decomposition $B_1 \sqcup \dots \sqcup B_s \sqcup R$.
- **Recovery / translation map:** Because $\prod_{j=1}^s P_j(t) \ge 0$ and integrates to $1$ under scale-gap separation, **every** Fourier coefficient automatically satisfies $|\widehat{\prod_{j=1}^s P_j}(k)| \le 1$ for all $k \in \mathbb{Z}$, independent of $s$. Combining this $O(1)$ spectral bound with an elementary trapezoid majorant on $B$ (PR #61 Theorem 3) and a quartic-decay Cubic $B$-Spline Block Majorant on $R$ (PR #62 Theorem 2B) yields a lower bound on $\mu_{\mathcal{P}, m}(\{M_V = 0\})$ with zero exponential growth in $s$.
- **Can omitted information be reconstructed exactly?:** Explicit lonely times $t_*$ are not returned directly by the expectation bound; locating a witness requires a separate search or peak extraction.

## Evidence and counterchecks

- **Observed ceiling of comb representation (`REPRODUCED`):** In PR #57, the multiplicative comb $\ell^1$-norm $\prod \frac{8}{3 w_j}$ (already `38` for 1 comb and `58` for 2 combs) grows exponentially in $s$, restricting practical dispersion fusion to $s \le 2$ scales.
- **Scale-invariant certification via nonnegative density products (`REPRODUCED`):**
  - First-moment certification (PR #61 Check 3, zero combs, zero $Q_5$): certified $\mathbb{E}_{\mu_{\mathcal{P}, 2}}[M_V] < 1$ across $s = 2, 3, 5, 10$ scales up to $N = 201$ runners with $35.0\%$ arbitrary Wills-like remainder (`<= 0.974723 < 1`).
  - Full $\alpha$-sweep fusion (PR #62 Checks 3–4): certified $\mu_{\mathcal{P}, m}(\{M_V = 0\}) > 0$ across $\alpha \in \{0.05, 0.25, 0.50, 0.75, 0.95\}$ ($95\%$ down to $5\%$ remainder), on an $N = 201$ 10-scale AP + 60% 4-species Block-Bonferroni cocktail (`>= +0.109226`), and on 3- and 5-scale $m = 3$ 2D-GAP hybrids up to $N = 201$ (`>= +0.006277`, `>= +0.112807`), all in pure-`Fraction` arithmetic (`python3 -W error`).
- **Triviality guardrail and independent counterchecks (`REPRODUCED`):** Explicitly verified that single-octave sets ($\max V < 2\min V$) are trivially solved by $t = \frac{1}{3\min V}$, whereas the multi-scale sets break both $t = \frac{1}{3\min V}$ and $t = \frac{1}{2}, \dots, \frac{1}{6}$, and representative instances are independently certified by explicit rational witnesses $t_* \in \mathbb{Q}$ (PR #61 Check 5; PR #62 Check 5).

## Consequential distinction and failure condition

**Preserving nonnegativity and unit normalization under multi-scale composition is a consequential representational invariant: replacing signed/localized comb weights (exponential dual-norm growth in $s$) with normalized nonnegative probability densities caps every cross-scale spectral coefficient at $1$ independently of the number of scales $s$.**

- **Known failure / falsification condition:** Fails when scales are tangled (violating scale-gap separation or band-separated 5-body non-resonance), when blocks are sum-rich ($T_3(V) > 0$, e.g., Wills $\{1, \dots, n\}$ where $\mathbb{E}_{\mu_{S, 2}}[M_{\delta_0}] > 2.32$), or when a block has $\kappa_m \ge \frac{1}{2}$ for all-$\alpha$ fusion (e.g., 2D-GAPs fail all-$\alpha$ fusion at $m = 2$ with $\kappa_2 = \frac{5}{6}$ and require $m = 3$ where $\kappa_3 \approx 0.483$).

## Costs, supported futures and limits

- **Representation cost:** Requires lacunary scale-gap separation between $B_1, \dots, B_s$ and computing block moments $(E_{2m}, R_{m+r, m-r})$; avoids exponential comb-norm growth and eliminates $Q_5$ entirely when $|R|/n \le 36.8\%$ ($m = 2$).
- **Costs not measured:** End-to-end runtime vs. conventional SAT/MILP or heuristic schedulers on non-lacunary multi-rate scheduling instances.
- **Future questions still supported:** Compositional multi-scale certification across arbitrarily many scales $s \ge 1$ and arbitrary remainder fractions $\alpha \in [0, 1]$.
- **Future questions requiring reopening/enrichment:** Scale-tangled intermediate-energy sets ($n^2 \ll E_4(V) \ll n^3$) without clean scale gaps. External transfer to multi-rate periodic scheduling or multi-timeframe signal fusion remains **HYPOTHESIS / OPEN**.

## Source pointers

- Lonely Runner PR #57 (`research/dec15-phase-locked-comb-hybrid-bridge-lrc`), commit `41e950671ae908a3a0b4b8d4004c67a27aa35661`.
- Lonely Runner PR #61 (`research/dec15-quadrature-spectrum-first-moment-lrc`), commit `8619825af4472289343b64c16666609420aa4b62`.
- Lonely Runner PR #62 (`research/dec15-quadrature-block-bonferroni-fusion-lrc`), commit `1d9963537d437607ab11d3268beaebfccffe973f`.
