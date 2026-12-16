# RR-LR-007 — Local block-quotienting repairs global low-order truncation

**Date:** 2026-12-16  
**Laboratory:** Lonely Runner  
**Claim status:** REPRODUCED finite and symbolic Bernstein checks; analytic theorems HYPOTHESIS (unreviewed proofs)

## Underlying system, question and output

Common-start periodic motion of $N = n + 1$ runners on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with speed set $V \subset \mathbb{Z}_{>0}$ containing strongly coupled local subgroups (e.g., doubling pairs $\{u, 2u\}$, dyadic chains $\{u, 2u, \dots, 2^{s-1}u\}$, or $s$-Wills blocks $\{u, 2u, \dots, s u\}$), evaluated at full threshold $\delta_0 = \frac{1}{n + 1}$.

- **Question:** Does the qualifying lonely set have positive measure ($g_V(\delta_0) > 0$) using only a fixed degree-5 inclusion–exclusion (Bonferroni) truncation?
- **Requested output:** Certified strictly positive lower bound on $g_V(\delta_0)$.
- **Next operation:** Compose the block-level degree-5 bound with multi-scale quadrature measures across arbitrary remainder fractions.

## Representation object and retained information

- **Prior insufficient representation:** Runner-level degree-5 Bonferroni polynomial $Q_5(V; \delta_0) = \int_{\mathbb{T}} \big(1 - \sum_{r=1}^5 (-1)^{r-1}\binom{M_{\delta_0}(t)}{r}\big)\,dt$, treating each runner $v \in V$ as a separate atomic event of marginal probability $2\delta_0$.
- **Enriched representation:** **Block-quotiented** degree-5 Bonferroni $\Phi_5^{\mathrm{blk}}(\mathcal{G}; \delta_0)$, partitioning $V = G_1 \sqcup \dots \sqcup G_q$ into tightly coupled local blocks first, retaining each block's **exact local union failure probability** $p_a := \mu(\mathcal{U}(G_a; \delta_0))$ (strictly smaller than $2|G_a|\delta_0$ due to internal overlap, e.g., $3\delta_0$ vs. $4\delta_0$ for $\{u, 2u\}$, and $(s+1)\delta_0$ vs. $2s\delta_0$ for a dyadic chain), and applying degree-5 inclusion–exclusion only *between* blocks.

## Information omitted

Omits internal overlap structure beyond the single scalar union probability $p_a$ per block (and its disjoint-interval count $N_a$ when smoothed), as well as 6-body and higher inter-block intersections.

## Recovery source and map

- **Recovery source:** Pinned speed set $V$ and block partition $\mathcal{G} = \{G_1, \dots, G_q\}$.
- **Recovery / translation map:** Exact local union measure $\mathcal{U}(G_a; \delta_0) = \{t \in \mathbb{T} : \exists v \in G_a,\, \|v t\| < \delta_0\}$ collapses correlated intra-block coincidences before global truncation. On the independent load simplex $\{p \in [0, \frac{1}{2}]^q : \sum p_a = \Lambda \in [0, 2]\}$, the degree-5 Bonferroni polynomial satisfies the tight piecewise-linear universal lower bound $\Psi_5(p) \ge L_{1/2}(\Lambda) := 2^{-\lfloor 2\Lambda\rfloor}(1 - (\Lambda - \frac{1}{2}\lfloor 2\Lambda\rfloor)) \ge \frac{1}{16}$.
- **Can omitted information be reconstructed exactly?:** No from $(p_1, \dots, p_q)$ alone; full runner-level timing requires reopening $V$.

## Evidence and counterchecks

- **Observed failure of runner-level truncation (`REPRODUCED`):** On tightly coupled block clusters (Lonely Runner PR #58 Check 3C), runner-level $Q_5$ collapses sharply to `-7.987` (useless negative bound) because local intra-block coincidences saturate the $\binom{M - 1}{5}$ truncation penalty.
- **Repaired block-level adequacy (`REPRODUCED`):** On the exact same instance, local block-quotienting flips `-7.987` to `+0.56454`, matching exact lonely measure $g_V(\delta_0)$ bit-for-bit.
- **Exact symbolic Bernstein certificate (`REPRODUCED`):** All 10 cells $(k, j)$ of the universal lower bound $\Psi_5(p) \ge L_{1/2}(\Lambda)$ over $\Lambda \in [0, 2]$ and $p \in [0, \frac{1}{2}]^q$ are certified in pure-`Fraction` 2D Bernstein basis at raw degree $(5, 4)$ with zero subdivision and zero degree elevation (Lonely Runner PR #62 Check 1).
- **Countercheck on boundary violation (`REPRODUCED`):** Violating the block-size cap $p_{\max} \le \frac{1}{2}$ breaks both $L_{1/2}$ and positivity: $\Psi_5(0.9999, 0.1^{10}) = -0.002485 < 0$ despite $\sum p_a = 1.9999 < 2$, and $\Psi_5(0.6, 0.6, 0.6) = 0.0640 < L_{1/2}(1.8) = 0.0875$ (PR #62 Check 6A).

## Consequential distinction and failure condition

**The order of operations between local correlation resolution and global low-order approximation is consequential: resolving strong local correlations into exact atomic block summaries before applying global degree-5 truncation prevents local overlap from poisoning the global error term.**

- **Known failure / falsification condition:** Fails if any single block exceeds $p_a > \frac{1}{2}$, if total block load exceeds $\sum p_a > 2$, or if strong 5-body correlations persist *between* blocks.

## Costs, supported futures and limits

- **Representation cost:** Requires identifying the block partition $\mathcal{G}$ and computing exact local union measure $p_a$ per block (and interval count $N_a$ for smoothed variants).
- **Costs not measured:** General automated partitioning cost on unlabeled arbitrary graphs or non-template blocks.
- **Future questions still supported:** Compositional fusion with multi-scale quadrature measures across all remainder fractions $\alpha \in [0, 1]$ (PR #62).
- **Future questions requiring reopening/enrichment:** Cases with giant blocks ($p_a > \frac{1}{2}$) or tangled inter-block 5-body resonances. External transfer to correlated fault-tree reliability bounds or decision-block memory compression remains **HYPOTHESIS / OPEN**.

## Source pointers

- Lonely Runner PR #58 (`research/dec15-block-bonferroni-factorization-lrc`), commit `1ff7a0df8996a8fa758ede519d2610e88320f691`.
- Lonely Runner PR #62 (`research/dec15-quadrature-block-bonferroni-fusion-lrc`), commit `1d9963537d437607ab11d3268beaebfccffe973f`.
- Extends [RR-LR-004 — Participant count and independent rank differ](RR-LR-004-independent-rank.md).
