# Referee report: allocation, weights, and running orders

**Overall verdict: revision required.** The main weight counts reproduce, and the allocation simulations support the reported qualitative patterns. The principal errors concern robustness radii above 1, missing hypotheses in invariance statements, and the distinction between connected faces and connected outcome classes. The linear-penalty connectedness claim can be proved.

Line references below use **A** = `section_allocation.md`, **W** = `data_section_weights.md`, and **P** = `section_permutohedron.md`.

## 1. Verdict table

| Location | Verdict | Finding |
|---|---|---|
| A9 | **CORRECT** | Necessary BIBD parameter equation; supplied designs have the claimed concurrences. |
| A13 | **CORRECT / WRONG** | Borda and net-win rankings agree under equal replication and block size. The description of disconnected LS is incorrect. |
| A61–63, Proposition 12.14 | **CORRECT** formulas; **WRONG** SE assessment | Raw and connected-BIBD variances are correct. The numerical variance check uses an inappropriate standard error. |
| A65–67, Theorem 12.13 | **CORRECT with explicit scope** | Valid for the stated prior, exogenous allocation, positive common slope, and genuine tie-only breaking. It covers both specified criteria and arbitrary observed-data selection rules, not arbitrary losses. |
| A69–71, Proposition 12.15 | **CORRECT** | Hypergeometric probability is conditional on inclusion. LS amplification concerns expected score contrasts, not advancement probabilities. |
| A71, final assertion | **GAP, repairable** | Requires an uncorrected estimator unbiased for all act-effect vectors. Known penalties can be subtracted. |
| A73, Proposition 12.16 | **GAP / WRONG** | Equivariant selection is missing. “A contest penalty breaks invariance for every design” is false. |
| A75, Proposition 12.17 | **CORRECT with qualifications** | Require \(\theta\ge0\), distinct perceptions almost surely, no revision, and penalties entering targets only. |
| A77, threshold | **GAP, repairable** | Require \(\Delta>0\), an early stronger act, positive variances, and an identifiable comparison with fixed variance. |
| W7 | **GAP, terminology** | \(P_S\) is a relatively open convex polyhedral subset of the simplex, not generally an “open polytope” in standard terminology. |
| W12–14 | **CORRECT** | Margin LP and normalized dual certificates characterize strict and weak feasibility. |
| W27–49 | **CORRECT**, except terminology | Both examples work. Distinct vectors and strict witnesses do not establish the asserted “general position.” |
| W79 | **WRONG** globally | The displayed radius formula ignores nonnegativity when \(\delta>1\). Two reported radii change. |
| W85–118 | **NUMERICAL: reproduced**, with one dependent correction | Counts and discrete-weight totals reproduce. The seven-column mean radius changes. |
| P9–33 | **CORRECT** geometry | Use right weak order on \(w\), not the same coordinate convention on \(x=w^{-1}\). The hypersimplex historical attribution needs correction. |
| P37–47, Proposition 3.1(a–c) | **CORRECT** | Face sizes, connectivity, edge fraction, simple Johnson quotient, and edge multiplicities are correct. |
| P51–58, Corollary 3.2 | **CORRECT conditionally** | All counts follow if the companion forecast depends only on the early set; that companion model was not supplied. |
| P60–67, Proposition 3.3 | **WRONG as generally stated** | Separability alone is insufficient. The stated R0/R1 specialization is correct. |
| P69–77, Proposition 3.4 | **GAP, repairable** | Specify exclusively additive order dependence, consecutive constant-value blocks, the sign of the fan, and treatment of ties. |
| P79, P134 | **GAP, repaired below** | Proposition 3.1 does not prove connectivity of unions of faces. Monotone separable scoring supplies the missing proof. |

## 2. Gaps, repairs, and counterexamples

**The optimality theorem.** Let
\[
Z_i=q_i+\epsilon_i,\qquad
\epsilon_i\stackrel{\mathrm{iid}}{\sim}N(0,s^2),\qquad
s^2=\tau^2+\sigma^2/J_0.
\]
For an allocation independent of the qualities and score errors, Gaussian within-act residuals are independent of \((q,Z)\). Together with independently generated intercepts, they reconstruct the observed scores from \(Z\). Thus every observed-data procedure induces a randomized procedure based on \(Z\).

Under the stated iid standard-normal prior,
\[
q_i\mid Z\sim N\!\left(\frac{Z_i}{1+s^2},
                      \frac{s^2}{1+s^2}\right)
\]
independently. Expected selected quality is maximized by the three largest \(Z_i\). For exact recovery, if \(Z_j>Z_i\) and \(x>y\), the posterior density ratio for assigning \(x\) to \(j\), rather than \(i\), is
\[
\frac{f_j(x)f_i(y)}{f_i(x)f_j(y)}
=\exp\!\left(\frac{(Z_j-Z_i)(x-y)}{s^2}\right)\ge1.
\]
Condition on the other qualities and integrate over the region where exchanging selected \(i\) and unselected \(j\) changes success. The exchange cannot reduce success probability. Repeated exchanges yield the top three \(Z_i\). Zero noise is immediate. Complete-panel totals have precisely this ordering.

This proves the advertised two criteria for **every** observed-data aggregation rule. An exchangeable tie-free prior also suffices by the same likelihood-swap argument. Unrestricted fixed-quality dominance is false: always selecting a fixed triple succeeds surely when that triple is the truth.

Nor does the complete experiment dominate for every loss. For estimating the population mean, independent judge offsets contribute \(b^2/M\) to grand-mean noise in a regular design; increasing the number of judges can improve estimation. Restore the omitted common perception term in A66, and distinguish equality in distribution from pathwise equality in A67. Continuous scores must use lexicographic tie-breaking, not finite additive jitter.

**Variance, penalties, and ranks.** With incidence matrix \(N\) and \(P=I-\mathbf1\mathbf1^\top/n\), a BIBD has
\[
C=J_0I-NN^\top/r=J_0EP,\qquad
E=\frac{n(r-1)}{r(n-1)}.
\]
This proves the LS contrast variance and the proportionality of centered scores to LS estimates. “Raw beats LS” in A63 means smaller pairwise error variance under these assumptions.

The hypergeometric formula is
\[
h_r(k)=\sum_{t=0}^{2}
 \frac{\binom{k-1}{t}\binom{10-k}{r-1-t}}{\binom9{r-1}},
\]
with impossible binomial terms zero. Conditional on scoring position \(k\), the judge selects its other \(r-1\) positions uniformly from nine. Consequently \(h_r\equiv1\) for \(r\le3\), while \(h_r(1)-h_r(10)=1\) for \(r\ge4\).

For \(r\ge3\), centering each block changes its penalty contribution to
\(-\eta(\mathbf1_{\mathrm{penalized}}-3/r)\). Applying \(C^+\) gives
\[
\mathbb E[\Delta\widehat\alpha_k]
=-\frac{\eta}{E}\bigl(h_r(k)-3/r\bigr)
\]
under the sum-zero constraint. This establishes amplification of expected **score contrasts**, not a \(1/E\) multiplier for \(D_{\rm adv}\).

A73 needs independent uniform relabeling, permutation-equivariant aggregation, and exchangeable tie keys. A rule always selecting the first three positions otherwise refutes it. Its final sentence is also false: HEAP-b ignores target penalties and, at \(r=1\), gives identical scores regardless of a contest-position penalty.

For A75, each insertion lies weakly between its perception neighbors, including R3 fallback and exhausted HEAP gaps. Thus comparisons can change only through ties. A constant own-first penalty does not eliminate other sequential effects.

For A77, compare
\[
\Phi(\Delta/\sqrt V)
\quad\text{and}\quad
\Phi((\Delta-s_0\eta/\kappa)/\sqrt{V_c}).
\]
For an early stronger act, this gives the stated threshold. It cannot be applied to a random variance mixture using its average variance. Using printed base parameters and \(r=3\), the thresholds are **0.1183554895 raw** and **0.1420675893 LS** at \(\Delta=0.5\).

**Additional allocation corrections.**

- A13’s disconnected pseudoinverse yields
  \[
  \widehat\alpha_a=\bar y_a-\bar y_{\rm block}
       +\frac{J_0}{J_0+r}\bar y_{\rm block},
  \]
  whereas centering removes the entire block mean. Disconnected paired-comparison scales are likewise unidentified.
- A63’s “largest … 1.1 SE” uses a single-pair variance SE for an average over pairs. For Gaussian isotropic contrasts, the correct asymptotic SE is \(V\sqrt{2/[N(n-1)]}\), three times smaller here.
- A49’s “only reductions” and A55’s universal centering superiority are contradicted by the supplied detailed tables.
- A85’s combined estimator may outperform both raw and LS accuracy; “between” is not an accuracy bound.

**Permutohedron repairs.** Proposition 3.3 needs \(g_i(k)=h_i(p_k)\), or explicitly identical treatment at equal-penalty positions. Counterexample: \(n=4\), constant \(p\), and
\[
g_1(k)=k,\quad g_2(k)=1.5,\quad g_3(k)=10,\quad g_4(k)=11.
\]
Swapping positions 1 and 2 changes the top set from \(\{2,3,4\}\) to \(\{1,3,4\}\).

For Proposition 3.4, write the strict linear-penalty region as
\[
A/(J\beta)-\operatorname{int}C_S,\qquad
C_S=\{z:z_s\ge z_t,\ s\in S,\ t\notin S\}.
\]
Fixed tie keys assign boundary pieces; the complete decision regions are not open cones. Repeated penalty values must occupy consecutive blocks for the claimed face collapse. A pattern such as \((0,1,0,1)\) does not meet that condition.

## 3. Recalculation of the weights section

**Numerical, with exact certification.** Independent LPs used SciPy/HiGHS at feasibility tolerance \(10^{-9}\), followed by rational reconstruction and exact primal/dual checks. All **15,708** LP classifications were certified. All published column sums matched `acts.csv`; no duplicate or missing score cells were found.

Commands, with **no random seed**:
```text
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 weights_independent.py
python3 weights_followup.py
python3 weights_certificates.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 weights_thresholds.py
python3 theory_checks.py
```

The classification uses precedence: forced outside act, then single dominance, then combined inequalities.

| Region | Strict failures (contests) | Strict classes: forced / dominance / combined | Ties-allowed failures | Ties classes | Strict sets |
|---|---:|---:|---:|---:|---:|
| Full | 74 (16) | 5 / 38 / 31 | 90 | 6 / 37 / 47 | 190 |
| 1 | 25 (9) | 19 / 6 / 0 | 26 | 20 / 6 / 0 | 86 |
| 0.5 | 3 (3) | 3 / 0 / 0 | 4 | 4 / 0 / 0 | 48 |
| 0.3 | 1 (1) | 1 / 0 / 0 | 1 | 1 / 0 / 0 | 32 |
| 0.2 | 1 (1) | 1 / 0 / 0 | 1 | 1 / 0 / 0 | 29 |
| 0.1 | 0 (0) | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 25 |
| 0.05 | 0 (0) | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 21 |

All **1,232** compared entries in the supplied yearly output matched, excluding radius fields. The judges-only variant also reproduced. Separately, all **112 supplied failure certificates and 336 pair witnesses** passed exact checks. For ties-allowed infeasibility, single dominance requires maximum difference **strictly below zero**; the supplied code correctly makes this distinction.

**Corrected radius.** For \(0\le\delta\le1\),
\[
\min_{w\in W_\delta}d\cdot w
=\frac{\sum_jd_j-\delta h(d)}J.
\]
Above 1, the lower bounds truncate at zero. If \(d_{(1)}\le\cdots\le d_{(J)}\), \(u=(1+\delta)/J\), and \(m=\lfloor1/u\rfloor\), the minimum, for \(1<\delta<J-1\), becomes
\[
u\sum_{i=1}^m d_{(i)}+(1-mu)d_{(m+1)}.
\]
Use its piecewise-linear roots. Beyond \(J-1\), the region is the full simplex.

All 21 radii were checked exactly with this support function:

| Contest | \(\delta^*\) | Contest | \(\delta^*\) | Contest | \(\delta^*\) |
|---|---:|---|---:|---|---:|
| 2001 | 13/29 | 2008 | 3/19 | 2019 | 2/17 |
| 2002 | 2/9 | 2009 | 7/18 | 2020 | 2/5 |
| 2003 | 8/21 | 2010 | 15/19 | 2021 | 2/5 |
| 2004 | **5/2** | 2015 | 1/13 | 2022 | 9/14 |
| 2005 | 7/22 | 2016 | 1 | 2023 | 3/8 |
| 2006 | 1/14 | 2017 | 5/18 | 2024 | 1/15 |
| 2007 | **29/13** | 2018 | 10/27 | 2025 | 1/15 |

Thus W111’s seven-column mean becomes **0.6027164927**, not 0.495. Both period medians remain unchanged. A supplementary threshold sweep found no unforced strict failure anywhere below radius 0.5.

**Artificial examples, checked by hand.** In the first, weights \((1/2,1/2),(0,1),(1,0)\) realize the three claimed sets; act 4 always beats act 3.

In the second, the stated witnesses have strict cutoff margins \(4,\ 158/129,\ 6/11\). Their sets have empty intersection, and every inside–outside comparison has a positive coordinate, excluding the first two mechanisms. The certificate numerator is
\[
21(1,-7,5)+12(7,-8,0)+116(-1,2,-1)=(-11,-11,-11).
\]
The feasible weight \((51,46,52)/149\) attains margin \(-11/149\), proving the claimed optimum.

## 4. Independent simulation and enumeration

The calibration JSON files are missing. Simulations therefore used the published three-decimal parameters, independently implemented scoring, and supplied incidence lists.

Allocation command:
```text
nice -n 15 python3 allocation_independent.py --n 40000 --seed 2901608 --chunk 500
```
The priority adjustment was denied; the computation itself completed. Each cell below is **exact-top-3 probability / \(D_{\rm adv}\)**, with \(J_0=9\). Marginal SEs were at most 0.0025 and 0.0077 respectively.

| Rule and aggregation | Complete \(r=10\) | BIBD \(r=5\) | BIBD \(r=3\) | Single \(r=1\) |
|---|---|---|---|---|
| R1, no penalty, raw | .5699 / +.0045 | .5405 / +.0018 | .5293 / +.0076 | .5198 / +.0040 |
| R1, own 1.5, raw | .4101 / +.5604 | .3996 / +.6123 | .5287 / +.0063 | .5171 / +.0119 |
| R1, contest 1.5, raw | .4101 / +.5604 | .3963 / +.5531 | .3913 / +.5364 | .3863 / +.5280 |
| R3, own 2, raw | .4781 / +.4317 | .4618 / +.4575 | .5291 / +.0083 | .5197 / +.0027 |
| R3, own 2, Borda | .5416 / +.2378 | .5101 / +.2243 | .4701 / −.0005 | Undefined |
| R3, contest 2, raw | .4781 / +.4317 | .4006 / +.5390 | .3637 / +.5812 | .3292 / +.6169 |
| R3, contest 2, Borda | .5416 / +.2378 | .5026 / +.2456 | .4513 / +.2178 | Undefined |
| HEAP-b, raw | .4989 / +.2488 | .3424 / +.5144 | .2447 / +.6427 | .0079 / −.0012 |
| HEAP-b, Borda | .5486 / −.0460 | .5072 / −.0328 | .4418 / +.0006 | Undefined |

R3 penalty rows use \(\theta=.5\). For R1 own penalties at \(r=5\), LS gave \(D_{\rm adv}=+.6589\). The main patterns reproduce; these are not byte-for-byte reproductions of unavailable calibration inputs.

All 45 pairs in each supplied \(J_0=9\) design have constant concurrence: **1, 2, 4, 5, 8** for \(r=2,3,5,6,9\). The \(J_0=7\) concurrence ranges also match.

Enumeration command:
```text
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 perm_review_enum.py 1000 300
```
This exhaustively enumerates all orders and edges for each seed **1000–1299**, \(n=5,6,7\), \(J=7\). R3-step uses anchor parameters, \(\theta=.002,\eta=1.5\).

| \(n\) | Rule | Boundary fractions, labels \(1,\ldots,n-1\) | Mean classes / components | Draws with disconnected class |
|---:|---|---|---:|---:|
| 5 | HEAP-b | .1216, .1308, .0712, .0473 | 2.050 / 2.723 | 99/300 |
| 5 | R3-step | .0143, .0256, .1673, .0291 | 1.730 / 1.937 | 46/300 |
| 6 | HEAP-b | .1585, .1545, .0881, .0575, .0375 | 2.790 / 4.957 | 180/300 |
| 6 | R3-step | .0199, .0299, .2005, .0325, .0267 | 2.277 / 2.977 | 112/300 |
| 7 | HEAP-b | .1911, .1779, .0988, .0639, .0446, .0320 | 3.670 / 9.530 | 236/300 |
| 7 | R3-step | .0226, .0300, .2236, .0382, .0310, .0251 | 2.743 / 4.407 | 161/300 |

Linear penalties produced no disconnected class in all **900** draws; mean class/component counts were **2.230, 3.437, 4.983**.

## 5. Wording and prior work

No recommendation about real contestants or contest organization was found in these drafts. Retain their model-only qualifications.

Necessary wording changes:

- A81: replace “lowers accuracy” with “cannot improve the specified criteria under the theorem’s assumptions.”
- A47/A81: a constant penalty does not imply absence of other sequential effects.
- A81: remove the unsupported assertion that fatigue, learning, and familiarity would favor smaller blocks.
- P105: “every boundary share rises by 10–30%” is contradicted by the supplied linear-penalty output.
- P91: the stated SE bound must be restricted to boundary fractions; it does not cover every displayed statistic.
- W33: replace “general position” with the specific verified nondegeneracy properties.

**Literature check, 2026-12-19 JST.** Publisher/index records and accessible papers were searched by the cited titles and by peer-assessment, block-design efficiency, weighted \(k\)-sets, and permutohedron terminology. This was not an exhaustive novelty search.

Block efficiency and intrablock analysis are classical; the [1936 reference](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1469-1809.1936.tb02134.x), [1939 construction reference](https://portal.mardi4nfdi.de/wiki/ON_THE_CONSTRUCTION_OF_BALANCED_INCOMPLETE_BLOCK_DESIGNS), and [1958 optimality reference](https://portal.mardi4nfdi.de/wiki/On_the_Nonrandomized_Optimality_and_Randomized_Nonoptimality_of_Symmetrical_Designs) are appropriate. Their standard results should remain explicitly attributed. Some historical full texts were inaccessible.

The paired-comparison citation should give pages **324–345**; the MM citation’s **384–406** is correct. [1952 publisher record](https://academic.oup.com/biomet/article-abstract/39/3-4/324/326091), [2004 paper](https://projecteuclid.org/journals/annals-of-statistics/volume-32/issue-1/MM-algorithms-for-generalized-Bradley-Terry-models/10.1214/aos/1079120141.pdf).

Partial assignment with grader biases and reliabilities has established precedents, including [Tuned Models of Peer Assessment in MOOCs](https://arxiv.org/abs/1307.2579). Restricted-direction \(k\)-sets and positional-voting geometry are appropriate connections, with the distinction between judge weights and positional weights retained. [Geometric \(k\)-set reference](https://jeffe.web.engr.illinois.edu/open/ksets.html), [1995 voting geometry book](https://link.springer.com/book/10.1007/978-3-642-57748-2).

Ordered-partition faces and hypersimplex normal fans are standard. [Permutohedra, Associahedra, and Beyond](https://academic.oup.com/imrn/article-abstract/2009/6/1026/815013). P33 must not imply hypersimplices originated in 1987: they are explicitly defined in a [1977 seminar account, §1](https://www.numdam.org/article/SB_1976-1977__19__105_0.pdf).

## 6. Optional statement: connectedness is proved

**Proposition.** Suppose each act has a position-dependent score \(g_i(k)\), all weakly monotone in the same direction, with fixed act-attached tie keys. Every nonempty top-\(k\) outcome class induces a connected subgraph of the adjacent-swap graph.

**Proof.** Orient positions so every score weakly decreases. Fix a winning set \(S\). Bubble winners left past adjacent losers. Each winner improves and each displaced loser worsens, so every swap preserves \(S\). Eventually winners occupy the prefix.

Among prefix permutations, choose a fixed order \(W\) maximizing the worst winner’s lexicographic score. Among suffix permutations, choose a fixed order \(L\) minimizing the best loser’s score. These extrema exist.

With current losers fixed, \(W\) is feasible because its worst winner is no worse than the current worst winner. Install \(W\) from right to left: slide the required winner right into its target position. Its final score beats every loser, hence so do its intermediate scores; displaced winners improve.

Now install \(L\) from left to right. A loser sliding left never exceeds its feasible final score, while displaced losers worsen. Thus every order in the class connects to the same order \(WL\). ∎

This covers linear penalties of either sign and monotone R0/R1 step penalties, and supplies the missing justification for P134.