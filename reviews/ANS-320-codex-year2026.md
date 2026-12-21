**Verdict: MAJOR REVISION**

The numerical work is substantially reproducible. I found one incorrect rank statement and two incorrectly rounded table cells. The more consequential problems concern interpretation: Kendall’s \(W\) is described as score separation, an illustrative uniform-voting reference becomes a claim about unrelated votes, and the stayer comparison is given too strong a causal reading.

All six files in `outputs/year2026/` reproduced **byte for byte**. Reproducibility does not resolve the interpretive problems.

This review uses only the permitted local files. **Numerical findings** below are independently computed from the supplied records; **proved statements** are mathematical identities or logical implications; explanations of mechanisms remain **heuristic**.

## Recomputed numbers

### Table 1: first-round scores

All 168 numerical cells other than the year labels agree with the draft to its displayed precision.

Here, \(s_{\rm cells}\) is the population standard deviation over all score cells; \(s_{\rm within}\) is the mean of the judges’ population standard deviations; \(s_{\rm means}\) is the standard deviation of judge means; and \(s_{\rm totals}/J\) is the standard deviation of act totals divided by panel size.

| Year | Judges | Acts | Mean | \(s_{\rm cells}\) | Min | Max | Share ≥95 | \(s_{\rm within}\) | Mean judge range | Mean distinct | Mean tied pairs | \(m<n\) | \(s_{\rm means}\) | \(s_{\rm totals}/J\) | Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2015 | 9 | 9 | 89.96 | 2.85 | 83 | 96 | 0.037 | 2.50 | 7.89 | 6.56 | 2.67 | 4 | 1.21 | 1.64 | Agree |
| 2016 | 5 | 9 | 90.13 | 3.19 | 81 | 96 | 0.156 | 3.03 | 9.80 | 6.40 | 2.60 | 2 | 0.58 | 2.34 | Agree |
| 2017 | 7 | 10 | 90.61 | 2.67 | 83 | 95 | 0.057 | 2.50 | 8.14 | 7.00 | 4.00 | 4 | 0.50 | 1.97 | Agree |
| 2018 | 7 | 10 | 90.06 | 3.95 | 80 | 99 | 0.100 | 3.56 | 11.29 | 7.43 | 2.86 | 2 | 1.24 | 3.01 | Agree |
| 2019 | 7 | 10 | 92.26 | 2.96 | 82 | 99 | 0.200 | 2.75 | 10.00 | 7.14 | 4.00 | 2 | 0.90 | 2.40 | Agree |
| 2020 | 7 | 10 | 90.97 | 2.94 | 85 | 96 | 0.129 | 2.42 | 7.57 | 6.29 | 5.14 | 4 | 1.36 | 1.91 | Agree |
| 2021 | 7 | 10 | 92.09 | 2.69 | 87 | 98 | 0.214 | 2.41 | 7.43 | 7.14 | 3.14 | 5 | 1.08 | 1.53 | Agree |
| 2022 | 7 | 10 | 91.99 | 3.20 | 84 | 98 | 0.257 | 2.87 | 8.86 | 7.57 | 2.57 | 3 | 1.30 | 2.28 | Agree |
| 2023 | 7 | 10 | 91.37 | 2.58 | 86 | 98 | 0.114 | 2.26 | 7.29 | 7.29 | 3.29 | 5 | 1.08 | 1.72 | Agree |
| 2024 | 9 | 10 | 92.52 | 2.64 | 87 | 97 | 0.256 | 2.32 | 7.33 | 7.22 | 3.33 | 6 | 1.12 | 1.82 | Agree |
| 2025 | 9 | 10 | 93.34 | 2.45 | 88 | 99 | 0.322 | 2.24 | 7.33 | 7.22 | 3.11 | 8 | 0.87 | 1.71 | Agree |
| 2026 | 9 | 10 | 93.47 | 2.31 | 89 | 98 | 0.367 | 2.19 | 7.11 | 7.22 | 3.67 | 7 | 0.52 | 1.88 | Agree |

The \(m<n\) computation correctly uses
\[
m=\max(\text{scores})-\min(\text{scores})+1,
\]
rather than the number of distinct observed scores. Its interpretation is conditional on the realised range, as the draft appropriately explains.

### Ranks of 2026

Ranks below use \(1+\) the number of strictly larger or strictly smaller values. Tied values therefore share a rank.

| Summary | Recomputed 2026 value | Rank, highest first | Rank, lowest first | Other contests tied | Check |
|---|---:|---:|---:|---:|---|
| Mean | 93.466667 | 1 | 12 | 0 | Agree |
| Cell standard deviation | 2.310363 | 12 | 1 | 0 | Agree |
| Minimum | 89 | 1 | 12 | 0 | Agree |
| Maximum | 98 | 4 | 6 | 3 | Agree |
| Share ≥95 | 0.366667 | 1 | 12 | 0 | Agree |
| Mean within-judge standard deviation | 2.193414 | 12 | 1 | 0 | Agree |
| Mean judge range | 7.111111 | 12 | 1 | 0 | Agree |
| Mean distinct scores | 7.222222 | 4 | 7 | 2 | **§3 incorrectly says four contests are higher; three are higher** |
| Mean tied pairs | 3.666667 | 4 | 9 | 0 | Agree |
| Judges with \(m<n\) | 7 | 2 | 11 | 0 | Agree |
| Standard deviation of judge means | 0.522813 | 11 | 2 | 0 | Agree |
| Standard deviation of totals per judge | 1.884177 | 7 | 6 | 0 | Agree |
| Judges without a tie | 0 | 4 | 1 | 8 | Agree; tied minimum |
| Range of totals per judge | 6 | 6 | 7 | 0 | Agree |
| Third–fourth gap per judge | 1 | 4 | 9 | 0 | Agree |

The six highlighted extrema remain extrema when restricted to the ten-act contests. For that restriction, the distinct-score rank is fifth lowest, the tied-pair rank fourth highest, and the standard deviation of totals fifth lowest, agreeing with the output.

### Table 2: stayers

Every displayed numerical entry agrees. Dashes below retain the draft’s suppression or inapplicability.

| Pair | Panels | Stayers | All-cell mean change | Stayer mean change | Up/down | Stayer s.d. change | Leavers/entrants | Leavers − stayers | Entrants − stayers | Check |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---|
| 2015–2016 | 9, 5 | 1 | +0.17 | — | — | — | 8, 4 | — | — | Agree |
| 2016–2017 | 5, 7 | 5 | +0.48 | +0.53 | 3/2 | −0.33 | 0, 2 | — | — | Agree |
| 2017–2018 | 7, 7 | 4 | −0.56 | −0.38 | 2/2 | +0.53 | 3, 3 | +0.38 | −0.04 | Agree |
| 2018–2019 | 7, 7 | 7 | +2.20 | +2.20 | 7/0 | −0.82 | 0, 0 | — | — | Agree |
| 2019–2020 | 7, 7 | 7 | −1.29 | −1.29 | 0/7 | −0.33 | 0, 0 | — | — | Agree |
| 2020–2021 | 7, 7 | 7 | +1.11 | +1.11 | 7/0 | −0.01 | 0, 0 | — | — | Agree |
| 2021–2022 | 7, 7 | 5 | −0.10 | +0.30 | 2/0 | +0.64 | 2, 2 | — | — | Agree |
| 2022–2023 | 7, 7 | 6 | −0.61 | −0.60 | 1/5 | −0.52 | 1, 1 | — | — | Agree |
| 2023–2024 | 7, 9 | 4 | +1.15 | +1.73 | 4/0 | +0.20 | 3, 5 | −0.36 | −1.31 | Agree |
| 2024–2025 | 9, 9 | 7 | +0.82 | +0.77 | 5/1 | +0.06 | 2, 2 | — | — | Agree |
| 2025–2026 | 9, 9 | 9 | +0.12 | +0.12 | 6/3 | −0.05 | 0, 0 | — | — | Agree |

The missing sign counts are zeros: three stayers had unchanged means in 2021–2022, and one in 2024–2025.

Matching by short label reproduces the table after checking identity. The shared short label identified in the request belongs to two people, with appearances in 2002–2008 and 2010 respectively. Neither enters the 2015–2026 stayer table. The author’s script explicitly separates those identities. Conversely, cosmetic changes in full-name strings for other judges should not split a continuing person; the short-label matching correctly avoids that problem.

### Table 3: finalist rankings and votes

“Top” and “bottom” below are votes for the strict extreme divided by the number of judges possessing that strict extreme. A unique maximum does not require the other two scores to differ; the same applies to a unique minimum.

| Year | Voters | Recomputed \(W\) | \(g_{13}\) | Votes by place | Winner’s place | Top | Bottom | Check |
|---|---:|---:|---:|---|---:|---|---|---|
| 2002 | 7 | 0.500000 | 7.71 | 2,5,0 | 2 | 3/6 | 0/6 | Agree |
| 2003 | 7 | 0.682540 | 6.71 | 4,3,0 | 1 | 5/7 | 0/6 | Agree |
| 2004 | 7 | 0.798942 | 5.57 | 6,1,0 | 1 | 6/7 | 1/6 | Agree |
| 2005 | 7 | 0.532967 | 3.71 | 4,0,3 | 1 | 2/5 | 3/7 | Agree |
| 2006 | 7 | 0.830688 | 5.29 | 7,0,0 | 1 | 6/6 | 0/7 | Agree |
| 2007 | 7 | 0.085714 | 0.71 | 4,1,2 | 1 | 5/6 | 0/2 | Agree |
| 2008 | 7 | 0.184524 | 1.29 | 2,5,0 | 2 | 3/5 | 1/5 | Agree |
| 2009 | 7 | 0.738095 | 3.86 | 0,7,0 | 2 | 0/6 | 1/6 | Agree |
| 2010 | 7 | 0.640000 | 3.43 | 0,4,3 | 2 | 2/6 | 3/5 | Agree |
| 2015 | 9 | 0.197531 | 1.78 | 1,6,2 | 2 | 4/9 | 0/9 | Agree |
| 2016 | 5 | 0.277778 | 2.20 | 3,1,1 | 1 | 2/3 | 0/5 | Agree |
| 2017 | 7 | 0.115385 | 1.14 | 3,0,4 | 3 | 0/5 | 0/7 | Agree |
| 2018 | 7 | 0.236264 | 2.00 | 4,3,0 | 1 | 4/6 | 0/6 | Agree |
| 2019 | 7 | 0.798942 | 3.86 | 6,1,0 | 1 | 6/7 | 0/6 | Agree |
| 2020 | 7 | 0.115385 | 1.43 | 2,3,2 | 2 | 3/7 | 1/5 | Agree |
| 2021 | 7 | 0.368132 | 1.43 | 1,5,1 | 2 | 2/6 | 1/6 | Agree |
| 2022 | 7 | 0.244898 | 1.14 | 1,0,6 | 3 | 2/7 | 3/7 | Agree |
| 2023 | 7 | 0.190476 | 1.57 | 0,3,4 | 3 | 1/4 | 0/5 | **\(W\) should round to 0.190, not 0.191** |
| 2024 | 9 | 0.128472 | 1.33 | 3,5,1 | 2 | 4/8 | 0/6 | **\(W\) should round to 0.128, not 0.129** |
| 2025 | 9 | 0.326984 | 2.78 | 0,8,1 | 2 | 3/9 | 1/8 | Agree |
| 2026 | 9 | 0.039216 | 1.00 | 0,3,6 | 3 | 2/8 | 3/8 | Agree |

The two rounding errors arise from rounding the four-decimal intermediate values again. The exact values are \(4/21\) in 2023 and \(37/288\) in 2024.

The important tied-total orders are correct:

| Year | Tied acts, identified by running position | Total | Head-to-head counts | Order used | Check |
|---|---|---:|---|---|---|
| 2010 | 9 and 6 | 668 each | Position 9 higher: 4; position 6 higher: 2; equal: 1 | Position 9 first, position 6 second | Agree |
| 2021 | 8 and 9 | 655 each | Position 8 higher: 4; position 9 higher: 2; equal: 1 | Position 8 second, position 9 third | Agree |

Non-finalist published ties require separate treatment. In particular, the 2024 repechage act has published place **joint seventh**. Applying the head-to-head rule universally would incorrectly assign it eighth. Table 4 preserves the published seventh place correctly.

### Table 4: repechage

| Period | Contests | Running positions | First-round places | Advanced | Check |
|---|---:|---|---|---|---|
| 2002–2016 | 11 | 9 in every contest | 7,3,3,6,6,1,1,3,1,2,2 | 8/11 | Agree |
| 2017–2025 | 9 | 4,7,3,1,4,3,2,4,3 | 4,4,4,7,9,7,9,7,7 | 0/9 | Agree |
| 2026 | 1 | 10 | 1 | 1/1 | Agree |

### Other numerical statements in §§3–6

| Quantity | Independent result | Check |
|---|---|---|
| Mean distinct scores, 2017–2026 | 6.285714–7.571429 | Agrees with 6.3–7.6; these are contest means |
| Mean tied pairs, 2017–2026 | 2.571429–5.142857 | Agrees with 2.6–5.1; these are contest means |
| Judges using ten distinct scores, 2024–2026 | 0 | Agree |
| Within-judge s.d. since 2023 | 2.193414–2.316278 | Agrees with 2.19–2.32 |
| Mean rise, 2023–2026 | 2.095238 | Agrees with +2.10 |
| Rise through 2025 | 1.973016 | Abstract incorrectly attributes the entire rise to these first two steps |
| Final step, 2025–2026 | 0.122222 | Agrees with +0.12 |
| All stayer transitions | 62; mean s.d. change −0.103291; 28 up, 34 down | Agree |
| Stayer transitions since 2023 | 20; mean score change +0.670000; 15 up, 4 down, 1 zero | Agree |
| Stayer s.d. transitions since 2023 | Mean +0.039849; 9 up, 11 down | Agree |
| Strict-top votes, 2002–2025 | 63/125 = 0.504000 | Agree |
| Strict-top votes, 2017–2025 | 25/59 = 0.423729 | Agree |
| Strict-top votes including 2026 | 65/133 = 0.488722 | Agree |
| Strict-bottom votes, 2002–2025 | 15/120 = 0.125000 | Agree |
| Strict-bottom votes including 2026 | 18/128 = 0.140625 | Agree |
| Three distinct finalist scores, 2026 | 7 judges; votes to top/middle/bottom: 2/2/3 | Agree |
| Earlier strict-top shares ≤2026 | 2009: 0/6; 2017: 0/5; 2023: 1/4 | Agree |
| Contests with three strict-bottom votes | 2005, 2010, 2022, 2026; none has more | Agree |
| Lowest finalist \(W\) values | 0.039216, 0.085714, 0.115385, 0.115385 | Agree |
| Smallest first–third gaps per judge | 0.714286, 1, 1.142857, 1.142857 | Agree |
| Earlier winner-place counts | 8 first, 9 second, 3 third | Agree |
| Third-place winners | 2017, 2022, 2023, 2026 | Agree |
| First-place acts receiving zero votes | 2009, 2010, 2023, 2025, 2026 | Agree: five overall, three in the last four |
| Drawn repechage positions 1–4, through 2025 | 8/9 | Agree |
| Drawn repechage positions 1–3, through 2025 | 5/9 | Agree |
| Drawn repechage positions later than seventh, through 2025 | 0/9 | Agree |
| Early-slot finalists, 2002–2026 | 11/63 = 0.174603 | Agree |
| All finalists/acts, 2002–2026 | 63/199 = 0.316583 | Agree |
| Early-slot finalists, 2017–2026 | 7/30 = 0.233333 | Agree |
| All finalists/acts, 2017–2026 | 30/100 = 0.300000 | Agree |
| Earlier early-slot count, through 2025 | 10/60 | Agree |

### Binomial reference probabilities

These are calculations under stipulated independent Bernoulli references, not established sampling models for these judges.

| Reference | Independent probability | Draft | Check |
|---|---:|---:|---|
| \(P(X\le2)\), \(X\sim\mathrm{Bin}(8,63/125)\) | 0.139344135 | 0.139 | Agree |
| \(P(X\le2)\), \(X\sim\mathrm{Bin}(8,1/3)\) | 0.468221308 | 0.468 | Agree |
| \(P(X\ge3)\), \(X\sim\mathrm{Bin}(8,15/120)\) | 0.067347229 | 0.067 | Agree |
| \(P(X\ge3)\), \(X\sim\mathrm{Bin}(8,1/3)\) | 0.531778692 | 0.532 | Agree |

### Spearman correlations and permutation references

I independently used 200,000 shuffles per comparison, different fixed seeds, average ranks for ties, a two-sided absolute-correlation tail, and the \((b+1)/(B+1)\) correction. The published probabilities below are taken at the greater precision available in the output.

| Association | Independent \(\rho\) | Independent \(p\) | Published \(p\) | Difference, independent − published |
|---|---:|---:|---:|---:|
| Year–mean, 2015–2026 | +0.881119 | 0.000330 | 0.0003 | +0.000030 |
| Year–mean, 2017–2026 | +0.818182 | 0.005970 | 0.0059 | +0.000070 |
| Year–cell s.d., 2015–2026 | −0.650350 | 0.025920 | 0.0263 | −0.000380 |
| Year–cell s.d., 2017–2026 | −0.733333 | 0.019950 | 0.0208 | −0.000850 |
| Year–within-judge s.d., 2015–2026 | −0.762238 | 0.005590 | 0.0057 | −0.000110 |
| Year–within-judge s.d., 2017–2026 | −0.818182 | 0.006010 | 0.0061 | −0.000090 |
| \(W\)–strict-top voting share, through 2026 | +0.354840 | 0.115804 | 0.1157 | +0.000104 |
| Same, through 2025 | +0.286416 | 0.218279 | 0.2194 | −0.001121 |

All correlations agree. The probability differences are consistent with Monte Carlo variation: the largest standardized difference is approximately 1.90 combined Monte Carlo standard errors. Thus they need not differ only in the final printed digit. Running the author’s fixed-seed procedure reproduced its outputs exactly.

## Claims versus evidence

### Abstract: sentence-by-sentence assessment

All sentences are on draft line 9; the opening fragments announcing the three findings make no additional empirical claim.

| Sentence, identified by opening words | Assessment |
|---|---|
| “We place the 2026 final…” | **CORRECT.** Contest structure and historical coverage agree with the supplied records. |
| “Among the 12 contests since 2015…” | **CORRECT** for the listed score summaries. “Within a judge” should explicitly identify the average within-judge s.d. |
| “The number of distinct scores a judge uses…” | **GAP.** The range is for contest averages over judges, not individual judges. The statement about the totals being in the middle is supported; no trend calculation for these quantities appears in the script. |
| “The nine judges of 2026 are the nine of 2025…” | **WRONG in part; GAP in part.** The panel and +0.12 are correct. The entire +2.10 did not occur in the earlier two steps. “Replacement … does not account for it” needs the narrower interpretation discussed below. |
| “The data cannot separate a change…” | **CORRECT.** No common performance is rescored under controlled conditions. |
| “The first-round scores … separated the three finalists less…” | **GAP.** \(W\) establishes lower rank concordance, not smaller score separation. The minimum-\(W\) rank is correct. |
| “Two of the eight judges … both are close to the one third…” | **GAP.** Counts are correct. One third follows from a uniform-choice reference, not merely from votes being unrelated to first-round order. |
| “Neither count is outside the range…” | **CORRECT** as a descriptive comparison of counts. The bottom rate is also numerically above the earlier pooled rate. This does not establish an exceptional underlying propensity. |
| “The first-placed act received no vote…” | **CORRECT.** |
| “The act from the repechage reached the final three…” | **CORRECT.** |
| “It drew the last position…” | **CORRECT.** All historical counts in the sentence agree. |
| “One contest cannot separate the route…” | **CORRECT.** |
| “All of this is one contest set against a short record…” | **CORRECT** as a statement of scope and absence of causal identification. It conflicts with stronger wording earlier in the Abstract. |

### Sections 3–7: bullets and substantive claim blocks

Section 3 uses bold paragraphs rather than literal bullets; these are included.

| Location | Assessment |
|---|---|
| §3 “Where 2026 stands” (line 53) | **WRONG** on “four contests are higher”; otherwise the reported ranks agree. The ceiling explanation should express dependence among summaries without suggesting that a higher mean necessarily forces lower dispersion. |
| §3 “The series” (line 55) | **CORRECT numerically.** The observed rank associations support a description of the selected series. The qualifications about selection and short records are appropriate. The shuffle reference is not an established model for a time series with changing panels. |
| §3 “Summaries on which 2026 was not extreme” (line 57) | **GAP in wording.** Distinct-score and tied-pair ranges are averages over judges. The realised-range qualification, absence of ten-distinct-score judges in 2024–2026, totals spread and third–fourth gap are correct. |
| §4 “2026 against 2025” (line 77) | **CORRECT numerically.** “Repeats 2025” is imprecise; the two contests are close on these summaries, not equal. The 2025 mean already exceeded both quoted model upper endpoints. |
| §4 “The rise since 2023…” (line 78) | **GAP.** All numbers agree. They show that changing membership alone cannot explain the rise; they do not identify a counterfactual effect of replacement. |
| §4 “Year-to-year changes are shared” (line 79) | **CORRECT.** Every continuing judge’s mean moved in the stated direction in each listed unchanged-panel pair. This identifies neither a common cause nor an identical magnitude for each judge. |
| §4 “Spread” (line 80) | **CORRECT** as a description of non-monotone transitions. It does not demonstrate absence of an underlying trend. Repeated transitions from the same judges are dependent observations. |
| §5 “The first round separated … least” (line 112) | **GAP.** Minimum concordance and the second-smallest aggregate gap are correct but distinct findings. |
| §5 “Own first-round order and vote in 2026” (line 114) | **CORRECT.** |
| §5 “Strict top” bullet (line 118) | **CORRECT.** |
| §5 “Strict bottom” bullet (line 119) | **CORRECT numerically.** The probabilities require the stipulated independent-reference assumptions. |
| §5 “A rough reference, not a test” (line 120) | **GAP.** The arithmetic is correct and dependence is acknowledged, but “unrelated” is substituted for “uniform”; “well inside” must not become evidence of independence. |
| §5 “Panel agreement and following” (line 121) | **GAP in wording.** Correlations and permutation results agree. Replace score “separation” with concordance and “more judges” with a higher eligible-judge share. Failure to distinguish the association from the shuffle reference is not proof of no association. |
| §5 “Winner’s place…” (line 123) | **CORRECT.** The caution about zero votes is especially appropriate. |
| §5 “Reading” (line 125) | **WRONG/GAP.** The independence-like interpretation is unsupported. The statement that both findings are within the earlier record is false for \(W\): 2026 is below the previous minimum. |
| §6 first bullet (line 139) | **CORRECT.** |
| §6 second bullet (line 140) | **CORRECT.** |
| §6 third bullet (line 141) | **CORRECT** as a limitation and description of the fitted features. It does not establish that the repechage route or position caused the result. |
| §6 “Early running positions” (line 143) | **CORRECT.** The comparison is descriptive and the overall rate includes the early slots themselves. |
| §7 first bullet, missed prediction (line 147) | **CORRECT as a qualified heuristic.** The cited intervals, observed mean, calibration-period endpoints and empirical-reference coverage agree with AMR-2026-011. “Consistent with” is appropriately weaker than an explanation; the alternatives of misspecification and sampling variation must remain. |
| §7 second bullet (line 148) | **CORRECT.** AMR-2026-009 reports 0.1578, which rounds to 0.158, and advancement. Its registered scoring is not altered by this descriptive report. |

The post-hoc selection is disclosed prominently and repeatedly. I found no undisclosed confirmatory analysis. The problem is that several local conclusions exceed those disclosures.

## Statistical soundness

**Stayers.** Comparing the same judges across adjacent contests holds the membership of that comparison fixed. Under a stable additive personal-effect model, differencing cancels that personal effect. It does not hold performances, fields, panel context or personal scoring behaviour fixed. Nor is the chain of adjacent stayer groups one fixed panel followed throughout 2023–2026.

A useful **proved accounting identity** is
\[
\Delta M
=\Delta S
+\frac{E}{J_{\rm later}}(M_E-M_{S,\rm later})
-\frac{L}{J_{\rm earlier}}(M_L-M_{S,\rm earlier}),
\]
where \(S\) denotes stayers and \(E,L\) entrants and leavers. The difference \(\Delta M-\Delta S\) is −0.574206 in 2023–2024, +0.050794 in 2024–2025, and zero in 2025–2026. Thus composition matters arithmetically, although the observed increase is not solely a membership-composition phenomenon. These terms are not causal effects of replacement.

**Permutation probabilities.** The calculations correctly describe unrestricted shuffle tails. Calling them exploratory is appropriate. Exchangeability across years or contests is not established: panel sizes change, some judges and acts recur, and temporal dependence is possible. The probabilities cannot establish causal trends, prospective persistence or absence of association.

**Unequal panels and fields.** Comparisons remain valid descriptions of these finite records, but are not fully standardized comparisons of scoring behaviour:

- Counts such as \(m<n\) have different denominators across panels.
- Distinct counts, tied-pair counts and realised ranges depend on whether nine or ten acts are scored.
- Dividing totals by the number of judges does not remove panel-size effects on their variance.
- \(W\)’s finite-panel reference distribution depends on panel size.

The 2017–2026 sensitivity analysis addresses the number of acts, but retains changes between seven and nine judges. Section 8 acknowledges these differences; the Abstract and prominent interpretations should remain equally restrained.

## REQUIRED changes

1. **Correct the distinct-score rank statement.**

   **Location:** §3, line 53: “distinct scores per judge (7.22, the same value as 2024 and 2025; four contests are higher)”.

   **Proposed wording:** “distinct scores per judge (7.22, equal to 2024 and 2025; three contests—2018, 2022 and 2023—are higher)”.

2. **Correct two Table 3 cells and avoid double rounding.**

   **Locations:** 2023 \(W=0.191\); 2024 \(W=0.129\).

   **Replacement cells:** **0.190** and **0.128** respectively.

   Round directly from the unrounded statistic. The four-decimal CSV values, 0.1905 and 0.1285, are themselves correctly rounded.

3. **Correct the timing of the mean increase in the Abstract.**

   **Location:** line 9: “the rise of 2.10 points since 2023 took place in the two earlier steps”.

   **Proposed wording:** “Of the 2.10-point rise since 2023, 1.97 points occurred by 2025 and 0.12 in the final step.”

   The rounded components need not sum exactly to the rounded total.

4. **Describe \(W\) as concordance, not score separation.**

   **Locations:** Abstract; §5 heading and paragraph at line 112; “separated the finalists more” at line 121.

   **Proposed Abstract wording:** “The judges’ first-round rankings of the three finalists had the lowest concordance in the 21 three-finalist contests (Kendall’s \(W=0.039\)).”

   **Proposed heading:** “Lowest first-round rank concordance among the finalists.”

   **Proposed correlation wording:** “Contests with higher first-round rank concordance tended to have a higher share of eligible judges voting for their strict first-round top.”

   \(W\) depends on ranks and ties, not on the numerical size of score gaps. Preserve the separate \(g_{13}\) result.

5. **Replace “unrelated votes” with the actual uniform reference and remove the inference of unrelatedness.**

   **Locations:** Abstract’s “one third that votes unrelated…”; §5 line 120; §5 line 125.

   **Proposed reference wording:** “Under an illustrative reference in which each judge independently chooses uniformly among the three finalists, the probability of choosing that judge’s strict top or strict bottom is one third.”

   **Proposed conclusion:** “The observed counts are not unusual under that reference. This does not establish that final votes were independent of first-round score orders.”

   Independence of score order and vote does not itself imply uniform choice among finalists.

6. **Correct the claim that the 2026 concordance lies within the earlier record.**

   **Location:** §5, line 125: “Both facts are within what the earlier record contains, the first at its edge.”

   **Proposed wording:** “The concordance is below the previous observed minimum: \(W=0.039\), against 0.086 previously. The strict-top and strict-bottom voting counts lie within their earlier observed ranges.”

7. **Narrow the claim about replacement of judges.**

   **Locations:** Abstract and §4 line 78: “the replacement of judges does not account for [the rise]”; related “removes” wording in §§2 and 8.

   **Proposed wording:** “The rise also occurred among continuing judges, so it cannot be attributed solely to changing panel membership. These comparisons do not identify the causal effect of replacement or separate changes in performances from changes in scoring behaviour.”

   **Proposed §2 wording:** “The stayer comparison holds membership fixed within each adjacent-year comparison; under a stable additive personal-effect model, it cancels those personal effects.”

8. **Identify the distinct-score and tied-pair ranges as averages.**

   **Locations:** Abstract’s “The number of distinct scores a judge uses stayed between…”; §3 line 57: “A judge used about seven different scores … and 2.6 to 5.1 pairs…”.

   **Proposed wording:** “Across contests since 2017, the mean number of distinct scores per judge ranged from 6.3 to 7.6, and the mean number of tied act pairs per judge ranged from 2.6 to 5.1.”

   These ranges do not describe every individual judge.

9. **Qualify the blanket description of the place rule.**

   **Location:** §2, line 30: “The official place rule is: total first, then the number of judges scoring one act above the other”.

   **Proposed wording:** “For ordering the three finalists, we use totals followed by the judges’ head-to-head score majority. For non-finalists we retain the published places, including shared places; `data/rules.md` records the qualification concerning ties outside the advancement boundary from 2021 onward.”

   The joint seventh place in 2024 demonstrates why this distinction matters.

10. **Distinguish the two kinds of permutation comparison.**

    **Location:** §2, line 21: “we give them as descriptions of how ordered the series is”.

    **Proposed wording:** “The six probabilities in §3 describe selected year–summary associations under unrestricted shuffling; the two in §5 describe a selected association between contest summaries. They are exploratory reference-tail probabilities, without an established exchangeability model for these records.”

11. **Correct the scope of the cross-script assertions.**

    **Location:** §9, line 162: “for every contest”.

    **Proposed wording:** “for every three-finalist contest; the 2001 contest is skipped by these assertions.”

    The `len(fin) != 3` branch precedes the assertions in `year2026.py`.

12. **Specify that the six extrema are unique extrema.**

    **Location:** §2, line 21: “2026 is the most extreme … on six of them”.

    **Proposed wording:** “2026 is uniquely most extreme on six of the fifteen summaries. It also shares the minimum number of judges without a tie—zero—with eight other contests.”

    Otherwise the count silently excludes a tied extremum despite reporting tied ranks elsewhere.

## Optional suggestions

- Replace “On these summaries 2026 repeats 2025” with “On these summaries 2026 is close to 2025.”
- Label \(+2.20,-1.29,+1.11\) in §4 explicitly as panel-average changes.
- Replace “the larger values belong to 2016, 2018 and 2022” with “the three largest values occur in 2018, 2016 and 2022.”
- Explain briefly that pooled voting rates weight eligible judge-years, rather than giving each contest equal weight, and include repeated judges.
- Replace the ceiling explanation in §3 with: “These summaries are related features of the same bounded score distributions and are not independent lines of evidence.”
- Correct the same three-decimal \(W\) values in the cited earlier paper’s Table 3.3 when that paper is next revised.
- Retain the qualified missed-prediction sentence in §7. No re-estimation or alteration of the registered scoring is warranted by this report.

## People, disclosure and reproducibility

The draft and **all six files** in `outputs/year2026/` contain no act or judge names. I read their contents and searched them against the act identifiers and short and full judge identifiers in the supplied inputs; there were no matches. I found no evaluation of a person, attribution of intention, or recommendation concerning performers, judges or contest policy.

The aggregates are **not an anonymity mechanism**. For example, unanimous vote totals determine every panel member’s vote in those contests. Suppressed stayer information can also be partly recovered by arithmetic; the caption correctly disclaims protection. However, no additional nonpublic score or vote is disclosed beyond the supplied public records: the aggregates are deterministic functions of files already containing those individual scores and votes. Name omission should not be described as preventing identification through public records.

I followed §9 in a scratch copy, substituting scratch-local paths for the temporary directories. The successful run used **Python 3.9.6**, the stated 20,000 permutations for `finalround.py`, and the fixed-seed `year2026.py` procedure.

| Published file | Byte-for-byte reproduction |
|---|---|
| `final_year.csv` | Yes |
| `y2026_level.csv` | Yes |
| `y2026_stayers.csv` | Yes |
| `y2026_vote.csv` | Yes |
| `y2026_repechage_positions.csv` | Yes |
| `y2026_summary.md` | Yes |

The named per-judge intermediate produced by `finalround.py` was confined to the scratch `work/` directory; it is not among these published outputs.

## Anything not checked

- No network was used. I therefore did not independently verify the official website, secondary tabulation, video numbering, retrieval chronology or later corrections. I checked agreement with the supplied local records and cited local papers.
- I did not read `research/RESUME.md` or anything under `research/claude/`.
- I did not independently rerun the earlier forecast fits or calibration simulations; the requested citations and reported outcomes were checked against their local papers.
- The operating system denied the requested niceness adjustment. The execution tool nevertheless ran the calculations successfully; no permission workaround was attempted.
- No source repository files were changed, and no answer file was written.