# REQ-289 — Referee report

## 1. Verdict table

**Needs revision.** The principal simulations and data counts reproduce. The main defects concern Proposition 12.12, unresolved places, definitions, and conclusions stronger than the evidence.

References below use **R** = `section_runoff.md`, **F** = `data_section_final.md`, and **C** = `data_section_cycles.md`. The proof review was not blind; numerical implementations were independent.

| Location | Verdict | Finding |
|---|---|---|
| R21, Proposition 12.9 | **CORRECT**, with qualification | Permutation equivariance proves invariance. “Every contest” requires equivariant resolution of every residual tie; otherwise state “almost surely.” All act-level randomness must move with the act. |
| R23, Proposition 12.10 | **CORRECT** | Weak monotonicity plus perception tie-breaking gives identical choices. This covers R3, HEAP and MID under their stated constraints, including candidate sets larger than two. It does not cover coin tie-breaking. |
| R25–26, Proposition 12.11 formulas | **CORRECT** | Require a fixed pair, positive common slope, \(\sigma>0\), independent Gaussian errors, continuous scores, and the stated absence of learning/disclosure effects. |
| R27–28, strict comparison and proof | **CORRECT** | For finite \(\mu\), odd \(J\ge3\), equality occurs only at \(\mu=0\). |
| R29, penalty interpretation | **CORRECT** | The reversal interval requires \(\varepsilon_0>0\). For common act noise, condition on that noise and replace the quality gap accordingly. |
| R31–32, unequal-slope formulas | **CORRECT** | Slopes must be fixed and strictly positive; Bernoulli votes are independent under the fixed-pair assumptions. |
| R33, derivatives and “iff” | **WRONG as written** | The derivatives require zero penalty difference. Equality at the threshold also needs higher-order analysis. |
| R33, constants | **CORRECT** | \(c_7^2=4.78515625\), \(c_9^2=6.05621337890625\). |
| R33, “never fell below” | **WRONG** | Replaying the stated generator gives **four** exceptions for \(J=7\), **one** for \(J=9\). |
| R53–106, simulation comparisons | **Numerically supported** | Main accuracy, reversal and swap results agree within simulation error. V1’s accuracy superiority is supported over the tested grid; general order invariance is not. |
| F, data calculations | **Mostly CORRECT** | Two rounding errors and a first-appearance definition mismatch require repair. |
| C, data calculations | **CORRECT under specified conventions** | The unresolved-place description is wrong; the top-five convention needs clarification. Closeness and panel-size explanations overreach. |

## 2. Gaps, repairs and counterexamples

**Propositions 12.9–12.10 [proved].** A fixed realization of act-attached inputs is merely permuted by an exchange; an equivariant selection rule therefore selects the same identities. For 12.10, weak monotonicity implies
\[
s_a>s_b\Longrightarrow x_a>x_b.
\]
Equal scores are resolved using \(x\), so the entire preference ordering agrees with perception. R3 preserves weak order even when strict constraints are relaxed. The resulting pair vote removes the penalty under R3/HEAP; the penalty can still change the candidate set and the first two selected acts. Replace unqualified “vote (a)” by “vote (a-perc)” wherever this consequence is asserted.

**Proposition 12.11 [proved].** Standardizing score differences gives independent \(N(\mu,1)\) observations. The likelihood ratio between means \(+\mu\) and \(-\mu\) is increasing in their sum. The sum rule uniquely minimizes symmetric classification error; majority differs on a positive-probability set. Thus the strict inequality follows. For a better but more-penalized act:

- \(0<\Delta<\varepsilon_0\): totals reverse the true ordering more often than own-score majority.
- \(\Delta>\varepsilon_0\): totals reverse it less often.
- Perception majority removes this direct penalty.

**Proposition 12.12 [proved repair].** Put \(h=p_a-p_b\). Generally,
\[
P_T'(0)=
\frac{K}{\sigma\sqrt{2Q}}\,
\varphi\!\left(\frac{s_0Jh}{\sigma\sqrt{2Q}}\right),
\]
not the derivative printed in R33. Likewise,
\[
P_a'(0)=
\sum_j\frac{\varphi(s_0h/(\kappa_j\sigma\sqrt2))}
{\sigma\sqrt2}
P\!\left(\sum_{\ell\ne j}\mathrm{Bern}(\pi_\ell(0))
=\frac{J-1}{2}\right).
\]
The printed derivatives follow when \(h=0\).

Even then, the threshold characterizes **first-order advantage**, not the asserted strict “iff” for actual probabilities. At \(J_{\rm eff}=c_J^2\), writing \(u=\Delta/(\sigma\sqrt2)\),
\[
P_T-P_a=
\frac{\varphi(0)c_J}{6}
\left(1+\frac{2(J-1)}{\pi}-c_J^2\right)u^3+O(u^5).
\]
The coefficient is positive for \(J=7,9\). Positive slopes attaining equality exist, so totals remain locally more accurate at equality.

**R33 [numerical correction].** `python3 audit_threshold.py`, seed **2851503**, reproduces the author’s 200,000-draw sequence: below-threshold counts are **4/200000** and **1/200000**. Their probabilities both print as `0.0000` to four decimals. Replace “never” with these counts. Independent seed **2891502** gives means \(6.63171\) and \(8.50598\), with SEs \(0.00047\), \(0.00055\); all reported no-penalty grid comparisons retain their direction.

**C41,53 [proved counterexample].** “Closeness in total is necessary” is false generally. Three judges’ score triples
\[
(100,99,0),\quad(0,100,99),\quad(1,0,2)
\]
produce a strict \(A>B>C>A\) cycle, each comparison \(2:1\), but totals \((101,199,101)\). Describe concentration among close totals **in these data**, not a necessity theorem.

## 3. Independent re-simulation

**All results in this section are numerical.** The independent scorer from REQ-285 was reused with full-precision calibration inputs; selection, swaps and uncertainty calculations were implemented separately.

```text
nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 audit_sim.py 100000 2891501
python3 audit_report.py
python3 audit_theory.py
```

There were **100,000 contests per configuration**, 20 configurations, all 49 selection rules, and three full-score revision variants. The final main run took **83.86 seconds**. The priority-reduction request was denied; the launcher nevertheless ran the computation. Calculations ran sequentially.

Results and cell-specific SEs are retained in `audit_sim_results.json` and `audit_report.txt`. \(D_{\rm adv}\) SEs include covariance between endpoint estimators. A subsequent 1,000-contest-per-configuration comparison found **zero online-score or V1-score mismatches** against the author engine. The independent fixed-pair calculation used 200,000 draws, seed **2891502**; the largest formula–simulation discrepancy across 96 cells was **2.17 SE**.

Entries below are **exact-top-three rate / \(D_{\rm adv}\)**; \(a\) means perception tie-breaking. Accuracy SEs are \(0.0015\)–\(0.0016\). For unpenalized R1/R3 rows, \(D\) SE is approximately \(0.0048\). For step rows, the T/a/b/C SEs are approximately \(0.0039,\ 0.0041\)–\(0.0042,\ 0.0044,\ 0.0047\).

| \(J\), regime | Mechanism | T | \(V_\infty(a)\) | \(V_\infty(b)\) | \(C_\infty(b)\) |
|---|---|---|---|---|---|
| 7, N | R1 | .5304/+.0007 | .5042/+.0042 | .5042/+.0042 | .4935/+.0043 |
| 7, N | R3 base | .5285/+.0204 | .5020/+.0085 | .5020/+.0085 | .4920/+.0082 |
| 7, N | R1 step | .3926/+.5349 | .4110/+.4558 | .4473/+.3468 | .4726/+.1918 |
| 7, A | R1 | .5307/+.0044 | .5034/+.0028 | .5042/+.0013 | .4945/+.0045 |
| 7, A | R3 base | .5276/+.0229 | .5011/+.0083 | .5011/+.0083 | .4922/+.0100 |
| 7, A | R1 step | .3923/+.5361 | .4100/+.4546 | .4472/+.3450 | .4731/+.1908 |
| 9, N | R1 | .5707/−.0079 | .5430/−.0035 | .5430/−.0035 | .5277/−.0042 |
| 9, N | R3 base | .5693/+.0059 | .5406/+.0047 | .5406/+.0047 | .5268/+.0009 |
| 9, N | R1 step | .4091/+.5554 | .4330/+.4773 | .4733/+.3646 | .5093/+.1769 |
| 9, A | R1 | .5704/−.0040 | .5425/+.0019 | .5428/+.0009 | .5273/−.0028 |
| 9, A | R3 base | .5675/+.0112 | .5404/+.0055 | .5404/+.0055 | .5264/+.0017 |
| 9, A | R1 step | .4090/+.5576 | .4315/+.4768 | .4726/+.3630 | .5082/+.1748 |

The complete scan includes both C variants, coin ties and memory errors. R3/HEAP showed **zero a-perc/b selection mismatches**. Under R1/N every tested swap-change frequency was exactly zero.

For regime A, \(J=9\):

| Mechanism | \(d\) | P(vote) | P(overturn), a / b |
|---|---:|---:|---:|
| R1 | 0 | .0786 | .0398 / .0398 |
| R1 | 1 | .2206 | .1003 / .1003 |
| R1 | 3 | .4481 | .1737 / .1739 |
| R1 | 10 | .8525 | .2289 / .2288 |
| R1 | ∞ | 1 | .2306 / .2305 |
| R1 step | 0 | .0785 | .0404 / .0402 |
| R1 step | 1 | .2196 | .1011 / .1037 |
| R1 step | 3 | .4469 | .1762 / .1900 |
| R1 step | 10 | .8527 | .2383 / .2949 |
| R1 step | ∞ | 1 | .2406 / .3086 |

Each frequency’s SE is \(\sqrt{\hat p(1-\hat p)/100000}\): at most \(0.0016\). At \(J=7\), R1’s corresponding vote frequencies are \((.0992,.2727,.5352,.9188,1)\), and own-score overturn frequencies are \((.0496,.1228,.2006,.2457,.2463)\).

Close-margin swap probabilities, \(J=9\), A, with SE in parentheses:

| Mechanism | T | \(V_1(b)\) | \(V_3(b)\) | \(V_\infty(b)\) |
|---|---:|---:|---:|---:|
| R1 | .2964(.0031) | .1817(.0026) | .0953(.0020) | .0879(.0019) |
| R3 base | .3346(.0032) | .2174(.0028) | .1241(.0023) | .1136(.0022) |
| R1 step | .3395(.0032) | .1003(.0020) | .0562(.0016) | .0972(.0020) |
| R3 weak + step | .3401(.0033) | .0972(.0021) | .0649(.0017) | .1112(.0022) |
| HEAP-b | .4765(.0042) | .2850(.0038) | .2252(.0035) | .2005(.0034) |

Unconditional and random-pair sensitivities also agree. Across **8,800** compared voting-rule metrics, the largest standardized discrepancy was **3.25 combined SE**; revision accuracy/\(D\) comparisons were within **2.19 combined SE**. These are dependent comparisons, not a joint goodness-of-fit test.

**V1 superiority is supported over the tested grid.** Across all twelve penalty/HEAP configurations, V1 exceeds the best observed voting rule by **0.0399–0.0624**, with paired SE at most **0.0014**. For \(J=9\), A, V1 accuracies are **.5755, .5755, .5699** for R1-step, R3-weak-step and HEAP-b.

However, R106 should not claim general order invariance: HEAP-b/A/V1 still changes its selected set after the boundary swap with probability **.0759 (.00084)**. Report near-zero estimated \(D_{\rm adv}\), not elimination of every order dependence.

## 4. Data recomputation

Command: `python3 audit_data.py > audit_data_output.txt`; seed **289031**, **20,000 permutations**. Coverage was 199 acts, 1,463 score cells, 446 vote cells and 151 judge-years through 2025. Totals, vote totals, unique keys, one vote per judge and winner flags were checked.

**Final-round results [numerical].**

- First-round places 1/2/3 won **8/9/3** times; mean vote shares were **.380794/.408413/.210794**.
- There were **two unanimous** and **seven one-vote-margin** contests.
- Winners performed first/second/third in **4/7/9** contests.
- In the fifteen choice-rule contests, the leader performed last fourteen times and second once.
- The equal-chance binomial tail is **.338529**.
- Lead bands reproduce **11/5/4** contests, **4/1/3** leader wins and mean shares **.298413/.323810/.678571**.
- Raw first–second gaps are **0–34**, median **9**; first–third gaps are **5–54**.

| Relationship | Spearman correlation | Permutation \(p\) | Monte Carlo SE |
|---|---:|---:|---:|
| First–second gap/column versus leader vote share | .303589 | .195140 | .00280 |
| First–third gap/column versus leader vote share | .249344 | .287086 | .00320 |

These agree with the author’s permutation results within combined computational error.

Unique favourites reproduce **67/130**, split **43/90, 20/32, 4/8** by favourite’s place. Of **21** tied-favourite cases, **19** votes selected a tied favourite, **two** went elsewhere, and **eight** selected the better-placed tied favourite. Including ties, **86/151** votes selected an own highest-scoring act.

All annual \(W\), votes and favourite counts reproduce. The four correlations in F84–87 are **.483180, .254570, .084287, .144722**.

Corrections:

- **F63,67:** population SDs **2.104587** and **2.314689** round to **2.10**, **2.31**; the draft double-rounds them.
- **F5,95:** **10/20 versus 12/40** means first appearance in the whole first-round field. First appearance in the last-two/three round gives **15/20 versus 28/40**.
- **F45:** the pooled uniform-choice benchmark is **.339744**, because five unique-favourite cases had only two finalists.
- Remaining winner comparisons reproduce: total differences **−9.5 to 36.5**, negative **9/20**; mean running positions **6.15 versus 5.925**; latest position **5/20**; repechage **2/20 versus 6/40**.

**Cycles [numerical].** All 21 annual rows reproduce: **2,124 triples**, **three strict cycles**, **23 draw cycles**; **846 pairs**, **22 reversals** in fourteen contests and **36 draws**.

The draw-cycle definition matches the counts when written explicitly:
\[
R(x,y)\iff M_{xy}\ge0,\qquad
\exists x,y,z:\ R(x,y),R(y,z),\neg R(x,z),
\]
excluding strict cycles. An all-draw triple is not counted.

| Spread/voter | Triples | Strict | Draw |
|---|---:|---:|---:|
| ≤1 | 67 | 1 | 13 |
| (1,2] | 175 | 1 | 6 |
| (2,4] | 659 | 1 | 3 |
| (4,8] | 779 | 0 | 1 |
| >8 | 444 | 0 | 0 |

| Judges \(k\) | Contests | Subsets | Strict share | Draw share |
|---|---:|---:|---:|---:|
| 3 | 21 | 857 | .002847 | .019958 |
| 5 | 21 | 736 | .001766 | .013618 |
| 7 | 20 | 125 | .001468 | .010696 |
| 9 | 3 | 3 | .002778 | .027778 |

Full-panel judge-only strict/draw counts reproduce: **0/0 of 84**, **2/15 of 1,716**, **1/10 of 324**. The first contest’s judges-only variant gives **0/3**.

**C5 is wrong:** unresolved pairs occupy **4th–5th in 2017** and **5th–6th in 2020**. C9’s two top-five draw cycles require exactly five acts. Either boundary choice preserves that count; including everyone tied for fifth adds a third draw cycle.

Among three finalists there are **no cycles**, and **17 strict pairwise winners**, always the total leader. The other three contests have the first two tied pairwise. All eight final wins by the leader also agree with the first-round pairwise winner.

The first-round tie convention is supported by the [official archive](https://www.m-1gp.com/archive/2024/). F5 should say the final tie rule was never needed **to determine the winner**: an [official earlier result](https://www.m-1gp.com/archive/2006/final.html) applies it to lower places. A comprehensive official statement covering hypothetical tied winning votes was not located.

## 5. Wording and prior work

Retain “exploratory” and “reference distributions, not confidence intervals.” The subset averages are dependent descriptive summaries.

Required wording changes:

- **F17:** equal chances are a reference assumption, not a consequence of judges ignoring first-round place.
- **F49:** disagreement with first-round scores does not identify new information, its cause or its quality.
- **C68:** the declining subset rates are observed here; they are not a general panel-size law.
- **R11,114:** distinguish independent input errors from dependent ballots. Conditioning on shared act noise can restore independence when \(\tau>0\); selecting the pair by totals can induce dependence even when \(\tau=0\).
- **R118:** only Propositions 12.11–12.12 assume R0 and a fixed pair.

A suitable cross-round conclusion is:

> No first-round majority cycle was observed among the finalists. The final ballot followed a new performance and does not reveal complete rankings, so these data cannot diagnose final-round cycles or their causal role.

No recommendation for an actual rule change, performer/judge evaluation, or specific-year counterfactual was found.

Sources checked on **2026-12-19**:

- The jury-theorem citation is accurate; retain appropriate competence and independence assumptions. [*Thirteen theorems in search of the truth*](https://link.springer.com/article/10.1007/BF00125672).
- The weighted-majority reference is **23(2), 289–297**, DOI **10.2307/2526438**. Metadata and attribution were verified; original full text was not accessible. [Journal contents](https://www.jstor.org/stable/i343308).
- The dependence and strategic-voting attributions are supported. [*Optimizing group judgmental accuracy in the presence of interdependencies*](https://link.springer.com/article/10.1007/BF00118940); [*Information Aggregation, Rationality, and the Condorcet Jury Theorem*](https://authors.library.caltech.edu/records/j7tn8-0pj80).
- [*Majority Judgment*](https://academic.oup.com/mit-press-scholarship-online/book/29425) is appropriate background, not evidence for the particular Gaussian theorem.
- Relevant additional literature includes [*Scoring run-off paradoxes for variable electorates*](https://link.springer.com/article/10.1007/PL00004103) and [*An Analysis of Random Elections with Large Numbers of Voters*](https://arxiv.org/abs/2009.02979). Their electoral models do not directly validate this contest model.

## 6. Optional sharper statement

**[Proved; no novelty claim.]** In the fixed-pair, equal-slope continuous model, let
\[
v=\kappa\sigma\sqrt2/s_0
\]
be the SD of one judge’s score difference. Conditional on a positive unjittered total difference \(g\), the exact probability that own-score majority overturns totals is
\[
P\!\left(
\#\{j:Z_j-\bar Z<-g/(Jv)\}>J/2
\right),\qquad Z_j\stackrel{\mathrm{iid}}{\sim}N(0,1).
\]
Indeed, Gaussian score differences conditional on their sum equal
\(g/J+v(Z_j-\bar Z)\). Thus the conditional overturn probability depends only on \(J\) and \(g/v\), not separately on quality or penalty difference, and is nonincreasing in \(g\). This statement concerns continuous own-score voting; rounding requires separate treatment.