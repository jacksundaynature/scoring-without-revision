# Referee report: REQ-294

**Verdict: major revision.** The principal formulas are largely sound under precise assumptions. Independent calculations reproduce the sum, Copeland and Borda contest counts. However, the draft contains an invalid Borda feasibility screen, inconsistent interpretation of baseline ties, an incorrect universal robustness–accuracy claim, and confusion between failure thresholds and correction radii.

Line references below refer to `section_code.md` unless another file is specified. **Proved** findings are mathematical; **numerical** findings concern the explicitly tested instances. The review was not blind: draft proofs were visible before verification.

## 1. Verdict table

Throughout, require \(1\le K<n\), integer \(0\le t\le J\), and an initially recoverable reference set unless explicitly extending the definitions.

| Claim and lines | Verdict | Assumptions and findings |
|---|---|---|
| C.1, 26–28 | **GAP** | The indistinguishability construction and \(1/2\) error conclusion are correct. The radius bound requires recovery **uniformly over possible truths**, unlike the profile-specific definition at line 22. |
| C.2, 32 | **CORRECT** | Identical honest rows, known erasure locations, and at least two possible truths. “Neither is possible” means no universal guarantee when all rows are replaced or erased. |
| C.3(a), 38 | **CORRECT** | Unbounded replacements, finite original scores, initially correct selection. |
| C.3(b), 40–41, 47 | **CORRECT** | Exact for plain sums and semantics (R), retaining boundary ties. It is not the formula for the official secondary tie-break. |
| C.3(c), 43, 47 | **CORRECT** | Both original and replacement scores must lie in \([L,H]\). The \(2tR\) certificate is sufficient, not necessary. |
| C.3(d), 45–47 | **CORRECT** | Identical numeric honest rows, \(0<g\le R\), and semantics (R). Equality causes failure, giving the stated ceiling-minus-one. |
| C.4 interval and (a), 49–53, 61 | **CORRECT** | For \(t\le k\), attainable columnwise endpoints establish necessity and sufficiency under (R). Inclusive bounds containing the honest scores suffice. |
| C.4(b), 55, 61 | **CORRECT** | \(k+1\) replacements suffice to make a retained value arbitrarily large. The proof’s count “\(t-k\)” needs adjustment when \(t>J-k\); this does not affect the result. |
| C.4(c), 57 | **WRONG under the stated ranking-only setting** | Identical rankings alone do not suffice. Require identical numeric honest rows and a strict selection boundary. |
| C.4(d), 59 | **CORRECT with qualification** | Require \(k\ge1\). This bounds one column’s trimmed sum, not a difference between two columns. |
| C.5, 65–67 | **CORRECT** | Average-rank Borda, identical strict honest rankings, unrestricted replacement rankings, and (R). At the threshold, put the outsider first and the boundary member last; the other \(K-1\) original leaders remain above that member. |
| C.6, 69–71 | **CORRECT** | Copeland awards \(1/2\) for draws; Kemeny means every optimal order. Strict cross-boundary margins make subsequent tie-breaking irrelevant. |
| C.7, 73 | **CORRECT** | “Influence 2” concerns a pairwise vote margin. Reversing \(\lceil J/2\rceil\) ballots supplies the upper bound under (R), including even-panel ties. |
| C.8, 90–94 | **CORRECT with explicit scope** | Worst-case adaptive replacement in the stated two-hypothesis Gaussian experiment; odd \(J\) for the majority formula; \(0\le\varepsilon<1/2\) for the displayed threshold. Majority achieves vanishing error above the threshold, not the \(1/2\) limit below it. |

For even \(J\), the stated maximal trimmed **sum** is twice the usual averaged median. Rankings agree, but numerical influence bounds need the factor \(1/2\).

## 2. Gaps, repairs and counterexamples

**Uniform versus local robustness — proved.** C.1 does not bound every profile-specific radius: a constant selector has radius \(J\) at its preferred reference set while failing other truths. Define a separate uniform correction radius.

Line 266 also confuses the smallest failure budget with the largest safe budget. If the smallest (R) failure requires three replacements, the correction radius is **two**, not three. A first failure after five erasures guarantees safety through four. The (B) threshold is not the radius defined at line 22.

**Ranking agreement versus numeric agreement — proved.** For C.4(c), consider three rows
\[
(2,1),\quad(100,99),\quad(50,49).
\]
Every row ranks the first alternative higher. Replacing the last row by \((0,101)\) changes the coordinatewise medians from \((50,49)\) to \((2,99)\). Thus one replacement defeats the claimed median radius. Identical numeric honest rows repair the claim.

**Extreme ballots and influence — proved.** Line 36’s inference to putting “the rest” at the opposite extreme is false for rank rules. With three identical rankings \(A>B>C>D\), replacing one ballot by \(B>(A=C=D)\) produces a Borda boundary tie; replacing it by \(B>C>D>A\) makes \(B\) the unique winner.

Lines 80–81 also confuse single-column and pairwise influence. The pairwise bound is the **sum of the two column spreads**. With two remaining rows \((0,0),(10,10)\), changing the third row from \((0,10)\) to \((10,0)\) changes the median difference by 20, although each column’s spread is 10.

**Borda feasibility screen — proved false; numerically confirmed.** Line 214 claims that integer points of a dilated permutohedron are sums of permutation vectors. Already for one ballot, \((1,1,1)\) is an integer point of the permutohedron of \((0,1,2)\), but is not a permutation.

More seriously, `author_scripts/data_exact.py:187–189` can accept infeasible **weak-order** constraints. An explicit honest profile is
\[
\begin{pmatrix}
2&2&4&0&5&0\\
3&0&1&4&3&5\\
0&0&1&4&0&3
\end{pmatrix}.
\]
For `x=0, B=[1], C=[2,3,4,5], t=1, K=2`, its capacities are \((2.5,1,2,1)\). The screen returns `True`; exhaustive enumeration of all 75 weak orders on \(C\) returns `False`. Remove the positive screen and use the actual weak-order feasibility model. Independent recomputation nevertheless confirms all 21 reported Borda counts.

**Baseline ties — definitional gap.** Lines 17–20 assume the reference is initially the rule’s sure set, whereas line 211 assigns zero whenever it is not. This documented convention is not literal outsider-entry semantics (B).

For Kemeny in 2002, 2024 and 2025, the initial sure set is a proper subset of the published set, with no sure outsider. Either mark these baselines separately, or extend (B) literally to the published reference. Under that extension, the independently verified values are **B = 1, R = 0**, not B = R = 0.

**C.8 proof clarification — proved.** In the maximal coupling, split \(m\le2t\) disagreements into groups of sizes \(\lfloor m/2\rfloor,\lceil m/2\rceil\). Conditional sampling of the other coupled sample defines admissible replacement channels under each hypothesis. On the collision event, their two error probabilities sum to at least one, yielding the factor \(1/2\). The no-replacement Gaussian testing bound gives the second term. Below the asymptotic threshold, a fair coin supplies the matching upper bound \(1/2\).

**Universal accuracy cost — proved false.** Lines 137 and 282 overstate what Bayes optimality implies. For \(J\ge3\), use the ranking of a strictly repeated majority row when one exists, and otherwise use sums. This attains the repetition-code radius for identical noiseless rows, yet agrees almost surely with sums under the continuous Gaussian model: exact duplicate rows have probability zero. Thus increased noiseless robustness need not cause any unaltered-risk increase. The reported losses for the particular tested rules remain empirical findings.

## 3. Independent recomputation

Programs and outputs are retained as `audit_*.py`, `audit_*.txt` and associated CSV/JSON files. Commands, run sequentially with one numerical-library thread:

```text
python3 audit_theory.py
python3 audit_data_basic.py
python3 audit_milp.py copeland
python3 audit_milp.py borda
python3 audit_kemeny.py
python3 audit_sim.py 100000 29402
python3 audit_validation.py
python3 audit_final_checks.py
```

The exhaustive/MILP calculations are deterministic. Randomized checks use seeds **29401**, **29404**, and **29405** as recorded in their outputs.

**Small instances — numerical.** Six integer-grid instances, \(2\le n\le4\), \(3\le J\le7\), \(R\le3\), gave 36 instance–rule results matching the applicable formulas. Boundary ties were included. For example, \(J=7\), identical rows \((3,0)\), scale \(0..3\), gives \(\rho_{\mathrm{Tr}_1}=3>1\).

Endpoint conditions matched exhaustive replacements in **148 sum** and **90 trimmed-sum** cases, seed 29401. Additional validation passed **14 MILP/exhaustive comparisons** and **30 Kemeny comparisons against all 24 rankings**, seed 29405.

**Published-score calculations — numerical.** All 21 contests were included, with \(K=2\) and ten voting rows in the first contest.

| Quantity | Independent result |
|---|---|
| Official sum, 0–100, B and R | Minimum 1 in all 21 |
| Official sum, contest range, B and R | Minimum 1 in 20; minimum 2 in one |
| Sum erasures | Minimum 1: 9; 2: 7; 3: 3; 5: 2 |
| Copeland B | 0: 3; 1: 8; 2: 8; 3: 2 |
| Copeland R | 0: 3; 1: 14; 2: 3; 3: 1 |
| Borda B and R | 0: 2; 1: 17; 2: 2 |

Copeland and Borda match the author CSV **contest by contest**. Of Copeland’s 18 matching baselines, **10** require at least two replacements for B, and **4** for R. Ordinal-rule results apply to both requested scales because each admits every weak order.

The earlier manipulation and leave-one-out tables agree at the **contest-level existence** comparison: zero disagreements across the 42 range-specific manipulation comparisons and 21 erasure comparisons. Special seven-voter variants were excluded.

Kemeny R was reproduced for all 21 contests. These seven contests also have independently exact B values, established by matching certificates and explicit replacements:

| Contest | Borda B/R | Kemeny B/R |
|---|---:|---:|
| 2001 | 1/1 | 2/2 |
| 2004 | 2/2 | 3/3 |
| 2008 | 1/1 | 1/1 |
| 2010 | 1/1 | 1/1 |
| 2017 | 1/1 | 1/1 |
| 2018 | 1/1 | 2/2 |
| 2019 | 1/1 | 1/1 |

The three baseline-tie corrections above were also verified. I did not resolve the remaining Kemeny B intervals.

**Simulation — numerical.** Independently implemented R3, using the supplied full-precision calibration, \(J=7\), \(N=100{,}000\), seed **29402**; random replacement seed **29403**. Values are \(P(\text{exact top three})\), with Monte Carlo SE.

| Rule | No replacement | Push, \(t=1\) | Random, \(t=1\) | Swap, \(t=1\) |
|---|---:|---:|---:|---:|
| Sum | .524060 (.001579) | .010460 (.000322) | .183360 (.001224) | .002760 (.000166) |
| Borda | .514850 (.001580) | — | — | — |
| Copeland | .492980 (.001581) | .356200 (.001514) | .451450 (.001574) | .295550 (.001443) |
| Kemeny, implemented tie rule | .487110 (.001581) | — | — | — |
| Median | .413220 (.001557) | — | — | — |

These estimates are consistent with the author’s Monte Carlo results.

However, line 175 misdescribes Kemeny tie-breaking: `author_scripts/sim.py:72` selects the first maximizing index, before the shared random key can choose among optimal top sets. A specified shared-key tie convention instead gave **.488080 (.001581)** and changed **10,400/100,000** selected sets. State the implemented convention explicitly.

The independent scoring engine matched the author on all cells of 1,000 validation contests; Kemeny selections also matched under the implemented convention, seed 29404.

Pair probabilities and thresholds were recomputed. The fixed-field one-replacement lower bounds are **0.431127** and **0.377058** for \(J=7,9\), respectively.

## 4. Scope, citations and wording

The phrase **“no real protection” is unsupported**. The bounds concern absolute worst-case error, not the increase caused by replacement. Moreover, the fixed quantile-field testing experiment differs from the random-field R3 simulation whose unaltered sum error is about 0.47. Comparing those numbers does not quantify damage attributable to one replacement.

A defensible replacement is:

> For the specified pair of fixed fields, adaptive replacement of one row forces substantial average error. This does not eliminate useful robustness differences between aggregation rules.

The simulation itself demonstrates such differences. Its three strategies are not rule-specific worst cases. Consequently:

- Line 165 should say “at each tested budget.”
- Line 201 is qualitatively consistent with C.4(b), but that unbounded existence result does not predict the bounded-scale simulated probabilities.
- Line 203’s probability of changing the baseline selection is not the error probability bounded by C.8.
- Retain the hypothetical framing at lines 3 and 207. The dated tables are calculations on published inputs, not claims about conduct or what would actually have happened. No individual attribution or rule recommendation is justified.

**References checked on 2026-12-19 JST**, using exact-title searches and searches for bribery, margin of victory, robust rank aggregation and Byzantine-robust aggregation. Bibliographic records and relevant abstracts/excerpts were checked; not every original proof was retrieved.

- The robust-statistics references are appropriate: [Huber 1964](https://cir.nii.ac.jp/crid/1361699995665709184), [Hampel 1971](https://www.jstor.org/stable/2240114), and [Donoho–Huber 1983](https://onlinelibrary.wiley.com/doi/10.1002/9780470057339.var055). Distinguish adaptive replacement from mixture contamination; their median-bias thresholds differ. The Gaussian median efficiency is correct: its asymptotic variance is \(1/(4J\phi(0)^2)=\pi/(2J)\), giving \(2/\pi\).
- Line 272 needs unrestricted preferences, deterministic single-winner selection with at least three attainable outcomes, and **existence of a manipulable profile**, not manipulation at every profile. The original references support that qualified statement: [Gibbard 1973](https://www.jstor.org/stable/1914083), [Satterthwaite 1975](https://www.sciencedirect.com/science/article/pii/0022053175900502).
- The rank-modulation descriptions match [Jiang et al. 2009](https://people.engr.tamu.edu/ajiang/BRAMjournal.pdf) and [Barg–Mazumdar 2010](https://arxiv.org/abs/0908.4094). The repetition-code facts and [MacWilliams–Sloane 1977](https://neilsloane.com/doc/ms77.html) citation are appropriate.
- Qualify line 276 by the synchronous oral-message agreement model. Its threshold and the centralized-estimation distinction are consistent with [Lamport–Shostak–Pease 1982](https://lamport.azurewebsites.net/pubs/byz.pdf).
- Add directly relevant computational-social-choice precedents: [Faliszewski–Hemaspaandra–Hemaspaandra, *How Hard Is Bribery in Elections?*](https://arxiv.org/abs/cs/0608081) and [Xia 2012, *Computing the Margin of Victory for Various Voting Rules*](https://econcs.seas.harvard.edu/sites/g/files/omnuum6346/files/econcs/files/xia_ec12.pdf). Also discuss [Kolde et al. 2012](https://academic.oup.com/bioinformatics/article/28/4/573/213339) and [Yin et al. 2018](https://proceedings.mlr.press/v80/yin18a), while distinguishing their statistical and distributed-learning guarantees from exact top-\(K\) replacement tolerance.