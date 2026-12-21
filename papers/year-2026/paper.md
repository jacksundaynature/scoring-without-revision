# The 2026 contest in a record of 22: score level and spread, the final vote against each judge's own first-round order, and the repechage act

2026-12-21 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). **No human has checked the text, the code or the numbers.** Refereed by a second AI system (OpenAI Codex, report ANS-320), which recomputed the tables from the data, found one wrong rank statement and two wrongly rounded cells, and asked for a major revision of the wording; a confirmation check of the revised text (ANS-321) found all twelve required changes resolved. §9 lists what changed. This is a descriptive report on published scores and votes. **Every quantity in it was chosen after the 2026 result was known** (§2); nothing here is a pre-registered test, and the few $p$-values are exploratory. We claim no novelty of method. The report does not assess any performer or judge, does not say why any judge scored or voted as they did, and recommends nothing. No act or judge is named: acts are referred to by year, first-round place and running position.

## Abstract

We place the 2026 final of an annual televised contest (ten acts, nine judges; first-round scores, then one vote per judge among three finalists) in the record of the earlier contests, 2001–2010 and 2015–2025. Three descriptive findings. (1) *Level and spread.* Among the 12 contests since 2015, 2026 has the highest mean score (93.47), the highest lowest score (89), the largest share of scores of 95 or more (0.367), and the smallest spread of scores, both over all cells and on average within a judge. Across the contests since 2017, the mean number of distinct scores per judge ranged from 6.3 to 7.6 for ten acts, and the spread of the totals in 2026 was in the middle of the 12 values; we computed no trend for these. The nine judges of 2026 are the nine of 2025, and their mean moved by +0.12; of the 2.10-point rise since 2023, 1.97 points had occurred by 2025 and 0.12 came in the last step. In each step the judges who scored both contests rose by about as much as, or more than, the mean of all scores, so the rise cannot be attributed solely to the changing membership of the panel; these comparisons do not identify an effect of replacing judges. The data cannot separate a change in how judges use the scale from a difference between the fields of acts. (2) *First round and final vote.* The judges' first-round rankings of the three finalists had the lowest concordance of the 21 three-finalist contests (Kendall's $W = 0.039$; previous minimum 0.086). Two of the eight judges with a single highest-scored finalist voted for it, and three of the eight with a single lowest-scored finalist voted for that one; both are close to the one third of an illustrative reference in which each judge chooses uniformly among the three finalists, which does not establish that the votes were independent of the first-round orders. Neither count is outside the range of earlier contests; the second is high against the earlier pooled rate (15 of 120). The first-placed act received no vote, for the fifth time in 21 contests and the third in the last four. (3) *Repechage and running order.* The act from the repechage reached the final three for the first time in the ten contests since its position has been drawn by lot. It drew the last position, which it held by rule in 2002–2016, when it reached the final three in 8 of 11 contests; in 2017–2025 it had drawn positions 1–4 in 8 of 9 contests. One contest cannot separate the route from the position. All of this is one contest set against a short record; it describes what was published and identifies no cause.

## 1 Purpose

Earlier reports in this series studied the scores of this contest up to 2025 (AMR-2026-007, §11; AMR-2026-010, §3) and registered, before the 2026 final, a forecast (AMR-2026-009) and predictions of score statistics (AMR-2026-011). Their second versions report the registered scoring. This report does something different and weaker: it looks at the 2026 result *after the fact* and asks where it sits among the earlier contests, on three points that the registered scoring brought up — the one missed prediction was the mean score; the winner came from third place while the first-placed act received no vote; and the repechage act, to which the forecast gave the lowest probability, was placed first in the first round.

## 2 Data, quantities and what they do not measure

**Data.** The 21 contests of AMR-2026-007 (`data/`, sources and cross-checks in its §11.1) and the 2026 contest. For 2026 the 90 scores, the totals, the place order and the 27 final-vote cells are those of the organiser's official site, retrieved on 2026-12-21 (AMR-2026-011, version 2, §9.1); they agree cell by cell with one secondary tabulation. The running order of 2026 is not printed in the official results table; it comes from the secondary tabulation and agrees with the numbering of the official list of first-round videos. Running positions enter §6 only. The corrections deadline registered in AMR-2026-011 (2026-12-21 23:59 JST) had not passed when the data were retrieved.

**Scope.** Section 3 and §4 use the 12 contests of 2015–2026, in which every score lies in 80–99 (AMR-2026-007, §11.3); the panel had 9, 5, 7 (2017–2023) and 9 (2024–2026) judges, and 9 acts in 2015–2016, 10 since. Section 5 uses the 21 contests with three finalists (2002–2010, 2015–2026). Section 6 uses 2002–2026, the contests with a repechage.

**Chosen after the result.** The quantities, the periods and the comparisons were all chosen after seeing the 2026 scores and votes, because 2026 looked unusual on them. "2026 is the most extreme of 12" is therefore much less surprising than it would be for a quantity fixed in advance: Table 1 has twelve summaries and the output file three more; 2026 is uniquely the most extreme of the 12 contests on six of the fifteen (it also shares the minimum of the number of judges without a tie, zero, with eight other contests), and the six are correlated with each other, and the six were picked out for the text after seeing this. The output file gives the rank of 2026 on all fifteen. The $p$-values are from a selected family. The six in §3 describe associations between the year and a selected summary under unrestricted shuffling of the years; the two in §5 describe a selected association between two contest summaries. They are exploratory reference-tail probabilities, without an established exchangeability model for these records (panel sizes change, and judges and acts recur), and they are not tests.

**What each quantity measures.**

- *Level and spread of a contest's scores* (§3) measure the published numbers. They mix (i) how the judges map what they see to numbers and (ii) what the field of acts was like that year. Nothing in the data separates the two: every judge scores the same acts once.
- *The change among judges who scored two consecutive contests* (§4) holds the membership fixed within each comparison of two adjacent contests, and nothing else; the chain of adjacent comparisons is not one fixed panel followed through the years. Under a stable additive model it cancels the personal levels: if a judge's mean score in year $t$ is (personal level) + (year term) + noise, the change of a staying judge estimates the change of the year term, and the year term still contains both (i) and (ii). A drift in every judge's personal level would be counted as a year term.
- *Whether a judge votes for the finalist that the same judge scored highest in the first round* (§5) compares two different performances by the same act. A vote that departs from the first-round order need not indicate an inconsistency, and its reason is not in the data.
- *The repechage act's place and position* (§6) are one act per contest. Route, running position and the act itself are confounded.

For ordering the three finalists we use the totals and then the number of judges scoring one act above the other. For the other acts we keep the published places, including shared places; `data/rules.md` records the qualification about ties away from the advancement boundary from 2021 onward. Standard deviations use the divisor $N$. Kendall's $W$ uses average ranks and the usual tie correction, as in AMR-2026-010, §3.3.

## 3 Level and spread of the first-round scores, 2015–2026

**Table 1.** First-round scores by contest. "Within-judge s.d." and "judge range" are means over the judges of that contest of the standard deviation and of max − min of the judge's scores; "distinct" and "tied pairs" are means over judges of the number of different scores used and of the number of pairs of acts given the same score; "$m<n$" counts judges whose realised range (max − min + 1) is smaller than the number of acts, so that ties were unavoidable on that range; "s.d. of totals" is the standard deviation of the acts' totals divided by the number of judges.

"S.d. of judge means" is the standard deviation, across the judges of a contest, of each judge's mean score.

| year | judges | acts | mean | s.d. of all cells | min | max | share ≥ 95 | within-judge s.d. | judge range | distinct | tied pairs | $m<n$ | s.d. of judge means | s.d. of totals per judge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 9 | 9 | 89.96 | 2.85 | 83 | 96 | 0.037 | 2.50 | 7.89 | 6.56 | 2.67 | 4 | 1.21 | 1.64 |
| 2016 | 5 | 9 | 90.13 | 3.19 | 81 | 96 | 0.156 | 3.03 | 9.80 | 6.40 | 2.60 | 2 | 0.58 | 2.34 |
| 2017 | 7 | 10 | 90.61 | 2.67 | 83 | 95 | 0.057 | 2.50 | 8.14 | 7.00 | 4.00 | 4 | 0.50 | 1.97 |
| 2018 | 7 | 10 | 90.06 | 3.95 | 80 | 99 | 0.100 | 3.56 | 11.29 | 7.43 | 2.86 | 2 | 1.24 | 3.01 |
| 2019 | 7 | 10 | 92.26 | 2.96 | 82 | 99 | 0.200 | 2.75 | 10.00 | 7.14 | 4.00 | 2 | 0.90 | 2.40 |
| 2020 | 7 | 10 | 90.97 | 2.94 | 85 | 96 | 0.129 | 2.42 | 7.57 | 6.29 | 5.14 | 4 | 1.36 | 1.91 |
| 2021 | 7 | 10 | 92.09 | 2.69 | 87 | 98 | 0.214 | 2.41 | 7.43 | 7.14 | 3.14 | 5 | 1.08 | 1.53 |
| 2022 | 7 | 10 | 91.99 | 3.20 | 84 | 98 | 0.257 | 2.87 | 8.86 | 7.57 | 2.57 | 3 | 1.30 | 2.28 |
| 2023 | 7 | 10 | 91.37 | 2.58 | 86 | 98 | 0.114 | 2.26 | 7.29 | 7.29 | 3.29 | 5 | 1.08 | 1.72 |
| 2024 | 9 | 10 | 92.52 | 2.64 | 87 | 97 | 0.256 | 2.32 | 7.33 | 7.22 | 3.33 | 6 | 1.12 | 1.82 |
| 2025 | 9 | 10 | 93.34 | 2.45 | 88 | 99 | 0.322 | 2.24 | 7.33 | 7.22 | 3.11 | 8 | 0.87 | 1.71 |
| 2026 | 9 | 10 | 93.47 | 2.31 | 89 | 98 | 0.367 | 2.19 | 7.11 | 7.22 | 3.67 | 7 | 0.52 | 1.88 |

**Where 2026 stands.** Among the 12 contests, 2026 has the highest mean, the highest minimum, the largest share of scores of 95 or more, and the smallest standard deviation of all cells, within-judge standard deviation and judge range. It is not the most extreme on the others. Among them: distinct scores per judge (7.22, equal to 2024 and 2025; three contests, 2018, 2022 and 2023, are higher), tied pairs per judge (3.67; fourth highest), the spread of the totals (1.88 per judge; sixth lowest), the number of judges with $m<n$ (7; second highest, after 8 in 2025) and the standard deviation of the judges' means (0.52; second lowest, after 0.50 in 2017). The six extremes are not six independent lines of evidence: they are related features of the same score distributions, which are bounded above (maximum 100; 99 is the highest score used since 2015).

**The series.** The mean rose in each of the last three steps: 91.37, 92.52, 93.34, 93.47. Over the 12 contests the Spearman correlation between year and mean score is +0.881 (two-sided permutation $p = 0.0003$), and for the ten-act contests 2017–2026 it is +0.818 ($p = 0.006$). For the standard deviation of all cells the correlations are −0.650 ($p = 0.026$) and −0.733 ($p = 0.021$), and for the within-judge standard deviation −0.762 ($p = 0.006$) and −0.818 ($p = 0.006$). These $p$-values permute the years 200,000 times; they are exploratory and from a family chosen after the data (§2). They say that the series is ordered in time more than a shuffled series usually is. They do not say why, and a series of 10 or 12 contests with changing panels is short.

**Summaries on which 2026 was not extreme.** Across the contests since 2017, the mean number of distinct scores per judge ranged from 6.3 to 7.6 for ten acts, and the mean number of tied pairs of acts per judge from 2.6 to 5.1; these are averages over the judges of a contest and do not describe every judge. With the realised range below the number of acts for 7 of the 9 judges in 2026 (8 of 9 in 2025, 6 of 9 in 2024), some ties were unavoidable on the range those judges ended up using; this realised range is selected by the outcome and is a description, not a constraint known in advance (AMR-2026-007, §11.2). No judge in 2024–2026 gave ten different scores. The spread of the totals per judge in 2026 (1.88) is in the middle of the 12 values, and the gap between third and fourth place was one point per judge.

## 4 The same judges in consecutive contests

**Table 2.** Pairs of consecutive contests. "Stayers" scored both. The change of a stayer is the judge's mean score in the later contest minus that in the earlier one; "up/down" counts stayers by the sign of that change. The last two columns compare, within one contest, the mean of the judges who left or entered with the mean of the stayers; they are given only for groups of at least three, and no value is given for the pair with a single stayer. This is a choice of presentation, not a protection: every judge's scores and votes are published by the organiser and are in `data/`, and some small groups can be recovered from the table by arithmetic.

| pair | judges (earlier, later) | stayers | change of the mean of all cells | mean change of stayers | up / down | mean change of stayers' own s.d. | leavers, entrants | leavers − stayers (earlier contest) | entrants − stayers (later contest) |
|---|---|---|---|---|---|---|---|---|---|
| 2015–2016 | 9, 5 | 1 | +0.17 | | | | 8, 4 | | |
| 2016–2017 | 5, 7 | 5 | +0.48 | +0.53 | 3 / 2 | −0.33 | 0, 2 | | |
| 2017–2018 | 7, 7 | 4 | −0.56 | −0.38 | 2 / 2 | +0.53 | 3, 3 | +0.38 | −0.04 |
| 2018–2019 | 7, 7 | 7 | +2.20 | +2.20 | 7 / 0 | −0.82 | 0, 0 | | |
| 2019–2020 | 7, 7 | 7 | −1.29 | −1.29 | 0 / 7 | −0.33 | 0, 0 | | |
| 2020–2021 | 7, 7 | 7 | +1.11 | +1.11 | 7 / 0 | −0.01 | 0, 0 | | |
| 2021–2022 | 7, 7 | 5 | −0.10 | +0.30 | 2 / 0 | +0.64 | 2, 2 | | |
| 2022–2023 | 7, 7 | 6 | −0.61 | −0.60 | 1 / 5 | −0.52 | 1, 1 | | |
| 2023–2024 | 7, 9 | 4 | +1.15 | +1.73 | 4 / 0 | +0.20 | 3, 5 | −0.36 | −1.31 |
| 2024–2025 | 9, 9 | 7 | +0.82 | +0.77 | 5 / 1 | +0.06 | 2, 2 | | |
| 2025–2026 | 9, 9 | 9 | +0.12 | +0.12 | 6 / 3 | −0.05 | 0, 0 | | |

- **2026 against 2025.** The panel was the same nine judges. Their means changed by +0.12 on average, six up and three down, and their own standard deviations by −0.05. On these summaries 2026 is close to 2025; the level that the model of AMR-2026-011 did not cover (§7) was already there in 2025.
- **The rise since 2023 and the replacement of judges.** The mean of all cells rose by 2.10 between 2023 and 2026, in steps of +1.15, +0.82 and +0.12. The stayers' mean changes in the same steps were +1.73, +0.77 and +0.12, so the rise also occurred among continuing judges and cannot be attributed solely to the changing membership of the panel. These comparisons do not identify a causal effect of replacing judges, and they do not separate a change in the performances from a change in scoring. Membership does matter arithmetically: the change of all cells minus the stayers' change is −0.57, +0.05 and 0 in the three steps. In the first step the four judges who stayed all moved upward, and the five who entered scored 1.31 below those four in 2024; the change of all cells (+1.15) was smaller than the stayers' change. In the second step the seven stayers rose by 0.77, slightly less than the change of all cells (+0.82). Over the three steps, 15 of the 20 stayer changes are upward, 4 downward and 1 zero (mean +0.67).
- **Year-to-year changes are shared.** In the three pairs with an unchanged panel of seven (2018–2019, 2019–2020, 2020–2021), all seven judges moved in the same direction each time (panel-average changes +2.20, −1.29, +1.11). The year-to-year changes in these pairs were therefore shared by the whole panel. As §2 says, a shared change can be the field of acts, a shared change in the use of the scale, or both; the staying judges do not separate these.
- **Spread.** The narrowing of the within-judge spread in Table 1 does not appear as a steady within-judge change: over all 62 stayer changes the mean change of a judge's own standard deviation is −0.10 (28 up, 34 down), and over the 20 changes since 2023 it is +0.04 (9 up, 11 down). In Table 1 the within-judge standard deviation has been between 2.19 and 2.32 since 2023; the three largest values occur in 2018, 2016 and 2022. Changes of the same judge in successive pairs are not independent observations, and these counts do not show the absence of a trend.

## 5 The final vote and each judge's own first-round scores

For each judge we take the three finalists in the order of that judge's own first-round scores (AMR-2026-010, §3.3). A judge has a *strict top* if one finalist has that judge's highest score alone, and a *strict bottom* likewise.

**Table 3.** The 21 contests with three finalists. Votes are listed by first-round place (first, second, third). $W$ is Kendall's $W$ of the judges' first-round rankings of the three finalists; $g_{13}$ is the first-round gap between the first and third finalists per judge.

| year | voters | $W$ | $g_{13}$ | votes | winner's place | strict top: judges, voted for it | strict bottom: judges, voted for it |
|---|---|---|---|---|---|---|---|
| 2002 | 7 | 0.500 | 7.71 | 2, 5, 0 | 2 | 6, 3 | 6, 0 |
| 2003 | 7 | 0.683 | 6.71 | 4, 3, 0 | 1 | 7, 5 | 6, 0 |
| 2004 | 7 | 0.799 | 5.57 | 6, 1, 0 | 1 | 7, 6 | 6, 1 |
| 2005 | 7 | 0.533 | 3.71 | 4, 0, 3 | 1 | 5, 2 | 7, 3 |
| 2006 | 7 | 0.831 | 5.29 | 7, 0, 0 | 1 | 6, 6 | 7, 0 |
| 2007 | 7 | 0.086 | 0.71 | 4, 1, 2 | 1 | 6, 5 | 2, 0 |
| 2008 | 7 | 0.185 | 1.29 | 2, 5, 0 | 2 | 5, 3 | 5, 1 |
| 2009 | 7 | 0.738 | 3.86 | 0, 7, 0 | 2 | 6, 0 | 6, 1 |
| 2010 | 7 | 0.640 | 3.43 | 0, 4, 3 | 2 | 6, 2 | 5, 3 |
| 2015 | 9 | 0.198 | 1.78 | 1, 6, 2 | 2 | 9, 4 | 9, 0 |
| 2016 | 5 | 0.278 | 2.20 | 3, 1, 1 | 1 | 3, 2 | 5, 0 |
| 2017 | 7 | 0.115 | 1.14 | 3, 0, 4 | 3 | 5, 0 | 7, 0 |
| 2018 | 7 | 0.236 | 2.00 | 4, 3, 0 | 1 | 6, 4 | 6, 0 |
| 2019 | 7 | 0.799 | 3.86 | 6, 1, 0 | 1 | 7, 6 | 6, 0 |
| 2020 | 7 | 0.115 | 1.43 | 2, 3, 2 | 2 | 7, 3 | 5, 1 |
| 2021 | 7 | 0.368 | 1.43 | 1, 5, 1 | 2 | 6, 2 | 6, 1 |
| 2022 | 7 | 0.245 | 1.14 | 1, 0, 6 | 3 | 7, 2 | 7, 3 |
| 2023 | 7 | 0.190 | 1.57 | 0, 3, 4 | 3 | 4, 1 | 5, 0 |
| 2024 | 9 | 0.128 | 1.33 | 3, 5, 1 | 2 | 8, 4 | 6, 0 |
| 2025 | 9 | 0.327 | 2.78 | 0, 8, 1 | 2 | 9, 3 | 8, 1 |
| 2026 | 9 | 0.039 | 1.00 | 0, 3, 6 | 3 | 8, 2 | 8, 3 |

**Lowest first-round rank concordance among the finalists.** $W$ over the three finalists was 0.039 in 2026, the lowest of the 21 contests and below the previous minimum (the next are 0.086, 0.115 and 0.115). $W$ depends on the judges' ranks and ties, not on the size of the score gaps. Separately, the first-placed finalist led the third by one point per judge, the second smallest of the 21 gaps (smallest: 0.71).

**Own first-round order and vote in 2026.** Eight judges had a strict top, and two of them voted for it. Eight had a strict bottom, and three voted for it. Of the seven judges who gave the three finalists three different scores, two voted for their top, two for their middle and three for their bottom act.

**Against the earlier contests.**

- *Strict top.* In 2002–2025 the pooled share is 63 of 125 (0.504; pooled shares weight each eligible judge in each contest equally, so larger panels count more and the same judge recurs across contests); in 2017–2025 it is 25 of 59 (0.424). The share in 2026, 2 of 8, is not the lowest: it was 0 of 6 in 2009, 0 of 5 in 2017 and 1 of 4 in 2023. With 2026 the pooled share is 65 of 133 (0.489).
- *Strict bottom.* In 2002–2025 the pooled share is 15 of 120 (0.125). Three judges voted for their strict bottom in 2026, as in 2005, 2010 and 2022; no contest has more. Under the same rough reference as below, three or more of eight has probability 0.067 at the earlier pooled rate and 0.532 at one third.
- *A rough reference, not a test.* If the eight judges with a strict top had each followed it independently with the pooled earlier rate 0.504, two or fewer would do so with probability 0.139; under an illustrative reference in which each judge independently chooses uniformly among the three finalists, so that the probability of choosing the strict top (or the strict bottom) is one third, the probability is 0.468. Judges watch the same second performance and are not independent, so these numbers only indicate scale: on both counts 2026 is on the side of less agreement with the judge's own first-round order than the earlier record, and the observed counts are not unusual under the uniform reference. That does not establish that the final votes were independent of the first-round orders; independence of order and vote would not by itself imply a uniform choice.
- *Concordance and following.* Across the 21 contests the Spearman correlation between $W$ and the share of judges voting for their strict top is +0.355 (two-sided permutation $p = 0.12$, 200,000 permutations; without 2026, +0.286, $p = 0.22$). The direction is that contests with higher first-round rank concordance tended to have a higher share of eligible judges voting for their strict top; the relation is weak, and these reference probabilities neither distinguish it from shuffled data nor show that there is no association.

**Winner's place and the first-placed act.** The 2026 winner was placed third in the first round, as in 2017, 2022 and 2023; before 2026 the winners' places were 8 first, 9 second and 3 third (AMR-2026-010, Table 3.1). The first-placed act received no vote in 2009, 2010, 2023, 2025 and 2026: five of 21 contests, three of the last four. One vote per judge records only each judge's first choice, so no vote does not mean that the act was ranked last by anyone.

**Reading.** In 2026 the judges' first-round rankings of the three finalists had little in common, and the counts of votes for a judge's own strict top and strict bottom were not unusual under the uniform reference. The concordance is below the previous observed minimum ($W = 0.039$ against 0.086); the strict-top and strict-bottom counts lie within their earlier observed ranges. They describe two performances scored and voted on separately; they do not show why any vote was cast, and they are not evidence about the quality of the scores or of the votes.

## 6 The repechage act and the running order

Since 2002 one act enters the final through a same-day repechage. In 2002–2016 it performed last by rule; since 2017 its position is drawn by lot like the others (`data/rules.md`).

**Table 4.** The repechage act by contest.

| period | contests | running positions of the repechage act | its first-round places | in the final three |
|---|---|---|---|---|
| 2002–2016, last by rule | 11 | 9 (last) in all | 7, 3, 3, 6, 6, 1, 1, 3, 1, 2, 2 | 8 of 11 |
| 2017–2025, drawn | 9 | 4, 7, 3, 1, 4, 3, 2, 4, 3 | 4, 4, 4, 7, 9, 7, 9, 7, 7 | 0 of 9 |
| 2026, drawn | 1 | 10 (last) | 1 | yes |

- In 2026 the repechage act was placed first in the first round. It is the first repechage act in the final three since the position has been drawn (1 of 10 with 2026).
- It was also the first of those ten to draw a position later than seventh. In 2017–2025 the repechage act drew one of the positions 1–4 in 8 of 9 contests and one of 1–3 in 5 of 9. In the period when it always performed last, it reached the final three in 8 of 11 contests.
- These counts cannot separate three things: the route (the repechage act has performed once already on the same day), the running position, and the acts themselves, and the way the repechage winner is chosen changed over the years (`data/rules.md`). The forecast of AMR-2026-009 carried a repechage feature fitted to 0 of 9 together with a position feature; with one more contest in which the route and a late position coincide, the data remain unable to tell them apart.

**Early running positions.** One of the three finalists of 2026 performed in positions 1–3 (third). Over 2002–2026, 11 of the 63 early slots produced a finalist (0.175), against 63 finalists among 199 acts overall (0.317); for 2017–2026 the counts are 7 of 30 (0.233) against 30 of 100. This updates AMR-2026-007, §11.4 (10 of 60 through 2025) and is description only.

## 7 Relation to the pre-registered reports

- AMR-2026-011 predicted the mean score with a model calibrated to 2017–2025 as a whole; its 90% intervals ended at 93.32 and 93.33 (the two parameter sets) and the value was 93.47, while the interval of the empirical reference contained it. Table 1 shows that within the calibration period the mean went from 90.61 in 2017 to 93.34 in 2025 (not monotonically; the lowest value is 90.06 in 2018). The miss is consistent with a model calibrated to the average level of 2017–2025 when the later years were higher; as AMR-2026-011, §9.4, notes, one contest does not separate this from misspecification or sampling variation. Whether the level will stay high is not something these data can say.
- AMR-2026-009 gave the repechage slot the lowest probability of reaching the final three (0.158) and that slot advanced; §6 gives the record behind the feature. Nothing in this report changes either registered scoring.

## 8 Limitations

- Everything was chosen after the result (§2). The rankings "of 12" and "of 21" are over small, selected sets; neighbouring values are often close (for example mean scores of 93.34 and 93.47).
- Level and spread confound the judges' use of the scale with the field of acts; §4 only holds the panel membership fixed within each pair of adjacent contests. No statement here is about any judge's standards.
- Panels changed in size and membership; contests with 5, 7 and 9 judges are compared without adjustment, and summaries per judge depend on the number of acts (9 in 2015–2016).
- The running order of 2026 rests on a secondary source checked against the numbering of official videos, and the 2026 input predates the registered deadline for corrections (§2). If a correction is published, the tables will be recomputed.
- The 2026 rows of the data are not yet part of the cross-checked `data/` files of AMR-2026-007; they are built by a script from the scoring inputs of AMR-2026-011.

## 9 Files, reproducibility and review

- Report: `papers/year-2026/paper.md`. Scripts: `scripts/data/make_data22.py` (adds 2026 to a copy of `data/`), `scripts/data/finalround.py` (unchanged from AMR-2026-010; its text summary still prints fixed labels such as "20 contests" and is not used, only its table `final_year.csv`), `scripts/data/year2026.py` (all numbers of this report). Outputs: `outputs/year2026/` (`y2026_summary.md` and four tables; `final_year.csv` for 22 contests).
- To reproduce, from the repository root: `python3 -I scripts/data/make_data22.py data scripts/prereg/results_2026/scores_2026.csv scripts/prereg/results_2026/final_2026.csv 10 /tmp/data22`, then `mkdir -p /tmp/fr22 && python3 -I scripts/data/finalround.py /tmp/data22 /tmp/fr22 20000 && cp /tmp/fr22/final_year.csv outputs/year2026/`, and `python3 -I scripts/data/year2026.py /tmp/data22 outputs/year2026`. Python 3.9, standard library only. The permutation $p$-values use a fixed seed.
- `year2026.py` asserts that its counts of strict-top votes, votes by place and winner's place equal those of `finalround.py` for every three-finalist contest (2001, with two finalists, is skipped by these assertions).
- Review. Before refereeing, the draft was checked against the series' pre-review checklist by an AI agent that had not written it. The referee report `reviews/ANS-320-codex-year2026.md` (verdict: major revision) recomputed Tables 1–4, the ranks, the reference probabilities and the permutation values, and reproduced the six output files byte for byte. It found one wrong rank statement (distinct scores: three contests higher, not four) and two cells of Table 3 rounded twice (2023 and 2024, now 0.190 and 0.128), and required ten changes of wording, all made in this version: $W$ is described as rank concordance and not as score separation; the one-third reference is stated as uniform choice and is no longer read as votes being unrelated to the first-round order; the statement that the 2026 concordance lay within the earlier record was wrong and is corrected; the stayer comparison is no longer said to rule out the replacement of judges; the timing of the rise in the abstract, the ranges of distinct scores and tied pairs (contest averages), the place rule, the two kinds of permutation comparison, the scope of the script's assertions and the uniqueness of the six extremes are stated exactly. The referee also noted that omitting names is not an anonymity mechanism: the published records contain every score and vote, and unanimous vote totals determine each judge's vote. We agree. A confirmation check by the same referee, `reviews/ANS-321-codex-year2026-confirm.md`, found the twelve required changes resolved and the new numbers correct, with no remaining required change.
