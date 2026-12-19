# Referee report: REQ-291

The continuous-score asymptotic constant is correct. The draft needs substantive corrections concerning quantisation, population ties, and the scope of its transitivity and winner-agreement claims.

Line references below are to `section_cycles_theory.md`. **CORRECT** denotes a justified mathematical claim under the stated qualifications; computations are identified separately.

## 1. Verdict table

| Lines / claim | Verdict | Qualifications |
|---|---|---|
| 22–25: impartial-culture probabilities | **CORRECT / WRONG** | The probabilities and limit are correct. “Increases with \(J\)” needs restriction to odd \(J\): the strict-cycle probability at \(J=4\) is zero. Indicator covariance is \(-1/12\); signed-margin covariance is \(-1/3\). |
| 46–48: Theorem 3.1(a), perceptions | **CORRECT** | Conditional on fixed distinct common values, independent identically distributed judge errors, and fixed \(\sigma>0\). Majority ties count as failure to reproduce the strict order. |
| 48, 55: integer-score extension | **GAP / WRONG** | The bound holds **if every correctly oriented score margin has positive expectation**. The claimed sufficient condition “separates the two acts with positive probability” is false. |
| 49–51: Theorem 3.1(b) | **CORRECT** | For perceptions, with common values independent of the errors, bounded continuous \(g\), and finite \(f_D(0)>0\) continuous at zero. |
| 56: gap density and scaling | **CORRECT** | For labelled gaps, \(h(0,0)=\int g^3\); no additional factor \(6\). |
| 57: local central limit theorem | **CORRECT** | The bounded vote vectors satisfy a triangular-array CLT. Neither Gaussian errors nor finite error moments are required. |
| 58: domination | **CORRECT**, with clarification | Split the integral into a neighbourhood of zero and its complement; the latter contributes \(O(Je^{-cJ})\). |
| 59: double-integral lemma | **CORRECT** | The integral is exactly \(1/2\), counting both cycle orientations. |
| 60: Gaussian constant | **CORRECT** | \(C=\sigma^2/(4\sqrt3\,s^2)\). |
| 99–102, 110: strict-population dichotomy | **CORRECT** | Fixed population, i.i.d. judges, and all three population margins nonzero. |
| 104–108: winner convergence | **GAP** | Require finite absolute score expectations and unique population maximisers. CW comparisons require an existing population CW. |
| 108: population-tie sentence | **WRONG** | A zero population margin does not imply a limiting cycle probability strictly between zero and one. |
| 116: Proposition 4.2(a) | **CORRECT for Model C** | Arbitrary exchangeability alone need not give strict population preferences; retain the i.i.d. assumption or impose positive local difference mass. |
| 117–118: Proposition 4.2(b) | **CORRECT conclusion; GAP in proof** | The displayed identity omits an endpoint-atom term. Its stated positive-interior-mass assumption still proves the conclusion. |
| 119: “covers \(w_j\ge0\)” | **WRONG as an implication** | Nonnegative weights need not be centrally symmetric. One-dimensional same-sign weights give a separate sufficient condition. |
| 120: Proposition 4.2(c) | **CORRECT for the displayed utilities** | Transitivity does not guarantee a strict complete relation when individual indifference is allowed. |
| 124–127, 140: H1–H4 | **CORRECT numerically** | Population relationships verified below. Explicitly specify Gaussian errors. |
| 161, 165–168: general conclusions | **GAP** | Restrict to the relevant assumptions, distinguish fixed-gap exponential decay from unconditional \(1/J\) decay, and retain the population-tie case. |

## 2. Gaps, repairs, and counterexamples

### Quantisation

Line 55 claims strictness whenever the score map distinguishes the acts with positive probability.

**Counterexample [proved].** Let
\[
e=K+U,\qquad K\sim\operatorname{Unif}\{0,10,20\},\quad
U\sim\operatorname{Unif}[-0.1,0.1],
\]
independently across acts and judges. Take \(\sigma=1\), distinct common values \(0,0.01,0.02\), and \(h(x)=\operatorname{round}(x)\). Every score equals its own \(K\). Thus scores differ with probability \(2/3\), but every population score margin is zero.

The signed cyclic vote vector has diagonal covariance \(2/3\) and off-diagonal covariance \(-8/27\). Consequently its strict-cycle probability converges to
\[
\frac14-\frac{3}{2\pi}\arcsin(4/9)
=0.030101667\ldots,
\]
rather than zero. This also disproves automatic transfer of Theorem 3.1 to arbitrary integer scoring.

**Repair:** assume \(\rho_{ab}>0\) explicitly for each pair oriented by common value. Gaussian errors and the specified nonconstant R1 quantiser satisfy this condition; general monotone quantisers need not.

### The \(1/J\) constant

**Independent derivation [proved].** Put \(a=2f_D(0)/\sigma\) and \(m=a\sqrt J\,d\). The limiting cyclic margins are
\[
Z+(m_1,m_2,-m_1-m_2),\qquad
\operatorname{Var}(Z_i)=1,\quad
\operatorname{Cov}(Z_i,Z_k)=-1/3.
\]
For fixed \(Z\), the positive-cycle region in the \(m\)-plane has area \(S_+^2/2\), where \(S=Z_1+Z_2+Z_3\); the negative region has area \(S_-^2/2\). Hence
\[
\int_{\mathbb R^2}G(m)\,dm
=\frac12E[S^2]=\frac12.
\]

For completeness, writing \(R=\max_i\mu_i-\min_i\mu_i\), a cycle requires reversal of an edge whose common-value gap is at least \(R/2\). This yields a bound \(A\exp[-cJ\min(R^2,1)]\). Together with \(h(d)\le\|g\|_\infty^2\), it justifies the integral limit:
\[
JP(\mathrm{cycle})\longrightarrow
\frac{\sigma^2\int g^3}{8f_D(0)^2}.
\]

This holds along **both odd and even \(J\)**: limiting Gaussian boundary probabilities vanish. Finite-panel parity effects can nevertheless be large.

The error law need not be symmetric or Gaussian: i.i.d. continuous errors make their difference symmetric. Common act noise changes the distribution of \(\mu\), not the conditional argument. For independent standard Gaussian \(q,c\), \(s^2=1+\tau^2\). The finalists are dependent order statistics, so their constant is **not** automatically the B3 constant.

### Population ties and winner agreement

Replace line 108’s “limit lies strictly between 0 and 1” with a separate boundary case.

**Counterexamples [proved]:**

- Equal probabilities on \(abc\) and \(acb\): \(b,c\) are population-tied, but \(a\) wins unanimously. Cycle probability is zero for every \(J\).
- Probabilities \(1/2,1/4,1/4\) on \(abc,bca,cab\): cyclic population margins are \((1/2,1/2,0)\), and cycle probability tends to \(1/2\).
- Impartial culture: all margins vanish, giving the stated \(0.087739828\ldots\) limit.

For tied edges with positive variance, a joint CLT determines the remaining sign probabilities after nonzero-margin edges stabilise. Degenerate tied edges require separate treatment. Thus the third case is distribution-dependent.

Winner agreement needs unique population winners and integrable scores. In a cyclic population there is no population CW; disagreement **conditional on a sample CW** is conditioning on an increasingly rare event and is not covered by the theorem.

### Symmetry and one-dimensional weights

For symmetric \(Y\) and \(c\ne0\), the correct identity is
\[
E[\operatorname{sign}(c+Y)]
=\operatorname{sign}(c)\left[
P(|Y|<|c|)+\tfrac12P(|Y|=|c|)
\right].
\]
For example, masses \(1/4,1/2,1/4\) at \(-1,0,1\), with \(c=1\), give \(3/4\), not \(1/2\).

For one-dimensional same-sign weights, condition on \(w\): independent symmetric difference noise gives a margin with the sign of \(w(q_a-q_b)\), or zero. Averaging preserves that direction. Strictness needs positive mass of genuinely informative weights/noise comparisons.

Without noise, linear utilities give margin
\[
(\#\{w>0\}-\#\{w<0\})\operatorname{sign}(q_a-q_b),
\]
which proves transitivity directly. Odd panel size does not exclude ties when zero weights occur.

## 3. Independent recomputation

Programs import no author code. Commands:

```text
python3 audit291.py exact
python3 audit291.py population
python3 audit291.py common --seed 291202612
python3 audit291.py finalists --seed 291202612
python3 audit291.py efficiency --seed 291202612
python3 check_details.py
```

Outputs are retained in `audit_*.txt`. Simulations use batches of at most 10,000 profiles. Parentheses below are **one Monte Carlo standard error**, \(\sqrt{\hat p(1-\hat p)/N}\).

### Impartial culture

**Exact computation:** integer convolution of the six ranking contributions, checking total count \(6^J\).

| \(J\) | Exact probability | Decimal |
|---:|---:|---:|
| 3 | \(1/18\) | 0.055555555556 |
| 5 | \(5/72\) | 0.069444444444 |
| 7 | \(875/11664\) | 0.075017146776 |
| 9 | \(65485/839808\) | 0.077976156455 |
| 51 | \(107363695357917723767792952351357649/1247347650408586513338178395766259712\) | 0.086073594096 |

The limit is \(0.087739828046\). Independent Gaussian ranking integration also reproduces every displayed B2 entry to its printed precision; those are numerical evaluations, not certified exact real numbers.

### Common-value model

For \(\sigma=0.83,\tau=0\), \(N=800{,}000\) per cell:

| \(J\) | \(P(\mathrm{cycle})\) | \(JP(\mathrm{cycle})\) |
|---:|---:|---:|
| 5 | .0118375 (.0001209) | .0591875 (.0006046) |
| 7 | .0100938 (.0001118) | .0706563 (.0007823) |
| 9 | .0086050 (.0001033) | .0774450 (.0009294) |
| 15 | .0055675 (.0000832) | .0835125 (.0012479) |
| 51 | .0018425 (.0000479) | .0939675 (.0024453) |
| 151 | .0006725 (.0000290) | .1015475 (.0043766) |

The theoretical constant is \(0.099434150111\).

Even-panel values of \(JP\) were .0463750 (.0017017) at \(J=50\) and .0620625 (.0034106) at \(J=150\), illustrating substantial finite-\(J\) tie effects.

Additional simulations used \(N=400{,}000\) at \(J=5,51,151\). At \(J=151\):

| \((\sigma,\tau)\) | \(JP\) | Theoretical \(C\) |
|---|---:|---:|
| (.83,.5) | .079275 (.005469) | .079547320089 |
| (1.5,0) | .311060 (.010825) | .324759526419 |

Cell seeds were \(291202612+J+1000\sigma+10000\tau\).

### Finalists and integer scores

**Numerical reproduction limitation:** `calib_base.json`, required by the supplied script, is absent. I used the published rounded base parameters, including \(\sigma=.833\), with R1, \(\tau=0\), and independent uniform tie-breaking. \(N=600{,}000\); seeds \(291202612+J\).

| Quantity | \(J=5\) | \(J=51\) |
|---|---:|---:|
| Perception cycle | .031382 (.000225) | .008497 (.000118) |
| Integer-score cycle | .004975 (.000091) | .003220 (.000073) |
| No strict score CW | .172843 (.000488) | .027395 (.000211) |
| Total winner ≠ plurality winner | .209705 (.000526) | .087043 (.000364) |

These support the reported magnitudes, without establishing bit-for-bit reproduction of the missing calibration.

### H1–H4

**Numerical population calculations:** Gaussian-mixture CDF formulas, with \(\sigma=.83\); H3 includes the weight-induced covariance.

| Example | \(P(a>b)\) | \(P(b>c)\) | \(P(c>a)\) | Relation |
|---|---:|---:|---:|---|
| H1 | .601338 | .601338 | .601338 | Cycle |
| H2 | .541583 | .540479 | .547344 | Cycle |
| H3 | .551816 | .413271 | .524962 | \(c>a>b\) |
| H4 | .602238 | .574114 | .327733 | \(a>b>c\) |

For H2, the positive crossing is \(1.129475960321\); specify \(0<\delta<\delta_*\) in the negative-margin assertion.

H3 plurality shares are \((.363161,.285102,.351737)\), confirming the different plurality and CW winners. H4 means are \((.75,1,.2)\): these are **unrounded perception means**, not R1 score means.

The author’s simulations actually use \(\sigma\approx.833\) and slightly different H2 gaps. Both versions preserve the conclusions. The older H1/H4 configurations in `out_cycles_sim.txt` must not be confused with the updated `out_cycles_hetero.txt`.

## 4. Citations and wording

Bibliographic searches and checks were performed on **2026-12-19**, completed by **15:24:37 JST**. These checks establish records and the specifically discussed results, not independent verification of every cited proof.

- The 1952 attribution is supported by the subsequent [large-electorate literature](https://www.sciencedirect.com/science/article/pii/S0165489622000087). The [original archive](https://www.persee.fr/doc/ecoap_0013-0494_1952_num_5_4_3831) lists volume 5(4), 501–584; the [2012 reprint](https://shs.cairn.info/revue-economique-2012-4-page-659?lang=fr) confirms 63(4), 659–720. Its note gives conflicting original pagination, 501–551; do not silently resolve that discrepancy.
- Both 1968 references have the stated titles and pagination: [306–316](https://onlinelibrary.wiley.com/doi/abs/10.1002/bs.3830130405) and [317–323](https://pubmed.ncbi.nlm.nih.gov/5663898/). The [1976 computable-solution paper](https://www.sciencedirect.com/science/article/abs/pii/0022053176900636) and [1978 scoring-rule paper](https://doi.org/10.1016/0049-089X(78)90014-5) also match.
- The [1948 reference](https://www.journals.uchicago.edu/doi/10.1086/256633) and [1996 single-crossing reference](https://www.sciencedirect.com/science/article/pii/0047272795015035) are correct. Complete the [1972 reference](https://econpapers.repec.org/article/ecmemetrp/v_3a40_3ay_3a1972_3ai_3a1_3ap_3a147-57.htm) to **147–157**. The [2002 survey](https://ideas.repec.org/a/kap/theord/v52y2002i2p171-199.html), [2011 book](https://link.springer.com/book/10.1007/978-3-642-03107-6), and [1976 multidimensional reference](https://www.sciencedirect.com/science/article/abs/pii/0022053176900405) match their records.
- Line 26 should specify **the infinite-electorate limit among cultures with transitive weak population majority**, not an unrestricted finite-panel maximum. This is the scope of the [2003 theorem](https://doi.org/10.1007/s00355-003-0269-z).

The literature limits for three-candidate IC Condorcet efficiency are **.7572 for plurality and .9012 for Borda**, as tabulated in the [2010 chapter, Table 1, p. 19](https://www.researchgate.net/profile/Madeleine-Hosli/publication/225833011_Voting_Weights_Thresholds_and_Population_Size_Member_State_Representation_in_the_Council_of_the_European_Union/links/575f2a0908aed884621bad6d/Voting-Weights-Thresholds-and-Population-Size-Member-State-Representation-in-the-Council-of-the-European-Union.pdf#page=34).

My million-profile simulations give:

| \(J\) | Plurality efficiency | Borda efficiency |
|---:|---:|---:|
| 1001 | .762583 (.000446) | .901230 (.000312) |
| 100001 | .757853 (.000448) | .901089 (.000313) |

Thus .761 and .902 are finite-sample estimates, not literature limits. Exhaustive enumeration at \(J=5\) gives \(166/201=.825870647\) and \(377/402=.937810945\).

Required wording changes:

- Line 75: exclude the all-equal gap vector from “each fixed gap.”
- Lines 62, 165: replace “cycles need near-equal acts” with “the leading unconditional asymptotic contribution comes from gaps of order \(J^{-1/2}\).”
- Lines 112, 166: describe limits, not monotonicity in panel size.
- Line 161: “at every \(J\)” should mean **every simulated \(J\)**.
- Line 91: changing score width leaves perception-cycle probability **exactly unchanged** in this model; observed differences are simulation noise.

The supplied data section does not establish population transitivity and appropriately avoids claiming it. Preserve its distinction between first-round scores and subsequent performances.

## 5. Optional sharper statement

**Proved:** for the majority-order failure event in Theorem 3.1(a), with \(0<p_{ab}<1\),
\[
-\lim_{J\to\infty}\frac1J\log P(\text{order failure})
=\min_{ab}\left[-\frac12\log\!\bigl(4p_{ab}(1-p_{ab})\bigr)\right].
\]
This follows from binomial-tail rates and finite-union bounds. It is the exact rate for **order failure**, not necessarily for the smaller cycle event.