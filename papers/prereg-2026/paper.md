# Pre-registered predictions of name-free score statistics for the 2026 first round and final vote of a televised contest, from a calibrated model of sequential scoring

2026-12-19 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). Refereed once before publication by a second AI system (OpenAI Codex, report ANS-296), which reproduced the quantities, the empirical and uniform references and, with fresh simulations, the model forecasts; revised after the report (§8); not refereed again. **No human has checked any computation.** We do not claim novelty for any statement. Everything said about the model is a property of a mathematical model; the empirical reference describes published scores. Nothing in this report is a claim about how any real judge behaves, about any real performer, or about how any real contest is or should be run, and no rule, design or procedure is recommended. No judge or act is named. Labels: **[computed]** exact or deterministic computation; **[simulated]** Monte Carlo with fixed seeds. The model, the calibration and the data are documented in the companion paper AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order"; majority cycles and weight radii are defined as in AMR-2026-010 (§§4–5). The forecast of the winner and of the advancing acts in AMR-2026-009 is not used, changed or repeated here.

## Abstract

Earlier reports calibrated a model of sequential integer scoring to the published first-round scores of a televised contest (2017–2025) and compared it with the same scores. To obtain one independent check, we register, before the 2026 contest (ten acts, nine judges), predictive distributions for 18 name-free statistics of the first-round score table and four of the final vote, with the rules for scoring them. The statistics include score level and spread, the spread of and gaps between totals, running positions of the advancing acts, majority cycles, the Condorcet winner, Kendall's $W$, weight radii, and leave-one-judge-out stability. Two model calibrations are each simulated for 100,000 contests; an empirical reference uses the nine past contests, and a uniform-voting reference is added for the final vote. Scoring uses 90% coverage, a grid quantile score and the interval score for continuous statistics, the log score for discrete ones, and a rough guide for the overall number of hits (about 17 of 18 expected; fewer than 15 would be in the lower 5% tail under independence, which does not hold). The scoring script reproduces the earlier per-contest values exactly. One contest is a single draw, so neither a hit nor a miss would establish or refute the model's mechanisms.

## 1 Purpose

The earlier reports on this contest (AMR-2026-007, -009, -010) calibrate a model of sequential integer scoring to the published first-round scores of 2017–2025 and compare the model with the same scores, which is not an independent test. The first round of 2026 (2026-12-20; ten acts; nine judges, the number announced by the organiser) is the only new data in sight. Before it, this report fixes (i) statistics computable mechanically from the published scores and final votes, (ii) predictive distributions for them from the model and from an empirical reference, and (iii) the scoring rules, including exceptions. They are frozen in `frozen_prereg.json`, the definitions in `qty.py` and the scoring script `score_prereg.py`; `MANIFEST.sha256` lists the digest of every file (§7).

The statistics are functions of the score matrix whose columns are running positions; none identifies an act. AMR-2026-009 forecasts which acts advance and win; nothing of it is used here. Two statistics concern the realised running order (Q8, Q9), because the model's position assumptions bear on them.

## 2 Quantities

Write $s_{jk}$ for the integer score of judge $j = 1,\dots,J$ for the act in running position $k = 1,\dots,n$; here $J = 9$ and $n = 10$. Let $T_k = \sum_j s_{jk}$ be the totals and $T_{(1)} \ge T_{(2)} \ge \dots$ the totals sorted. Population standard deviations (divisor equal to the number of terms) are used throughout. Let $M_{xy} = \#\{j: s_{jx} > s_{jy}\} - \#\{j: s_{jy} > s_{jx}\}$ be the pairwise majority margin (equal scores abstain), and say $x$ *beats* $y$ if $M_{xy} > 0$.

*Places* (the registered rule, extending AMR-2026-010, §4, to ties of three or more acts). Acts are ordered by total. Inside a group of equal totals: if "beats" has no cycle inside the group, the admissible orders of the group are those in which every act comes after all acts that beat it directly or through a chain inside the group (pairs with $M_{xy} = 0$ and unrelated pairs stay free); if it has a cycle, every order of the group is admissible. Published information is authoritative: the published advancing set $F$, and a published complete place order if one is supplied. A quantity whose value differs between admissible orders that agree with the published information is VOID; this includes $F$ itself when it is not published and not fixed by the rule. If the published $F$ is not a top three of any admissible order, places are taken from the scores alone and the quantities depending on $F$ use the published $F$; the first-round places of the finalists are always their actual places, not their order among the finalists. Q18 uses the same rule on the remaining eight judges. (Model contests break remaining ties by majority count, then at random.)

**Table 1.** The pre-registered quantities. Q1–Q18 concern the first round; F1–F4 the final vote.

| | name in the files | definition |
|---|---|---|
| Q1 | mean_score | $\bar s = \frac{1}{Jn}\sum_{j,k} s_{jk}$ |
| Q2 | sd_score | $\big(\frac{1}{Jn}\sum_{j,k}(s_{jk}-\bar s)^2\big)^{1/2}$ over all 90 cells |
| Q3 | mean_judge_range | $\frac{1}{J}\sum_j (\max_k s_{jk} - \min_k s_{jk})$ |
| Q4 | sd_totals | $\big(\frac1n\sum_k (T_k - \bar T)^2\big)^{1/2}$ |
| Q5 | tied_total_pairs | $\#\{k < l : T_k = T_l\}$ |
| Q6 | gap12_per_judge | $(T_{(1)} - T_{(2)})/J$ |
| Q7 | gap34_per_judge | $(T_{(3)} - T_{(4)})/J$ |
| Q8 | early_finalists | $\#(F \cap \{1,2,3\})$ (running positions) |
| Q9 | mean_finalist_position | $\frac13 \sum_{k\in F} k$ |
| Q10 | strict_cycles | number of triples $\{a,b,c\}$ with $M_{ab}, M_{bc}, M_{ca}$ all $>0$ or all $<0$ |
| Q11 | draw_cycles | number of other triples in which the relation $M_{xy} \ge 0$ is not transitive (cycles with draws) |
| Q12 | condorcet | 0 if no act beats all others; 1 if such an act exists and is placed first; 2 if it exists and is not placed first (VOID if first place is unresolved and this matters) |
| Q13 | reversed_pairs | $\#\{(x, y): x$ placed above $y$, $M_{xy} < 0\}$ (VOID if it depends on an unresolved order) |
| Q14 | W_finalists | Kendall's $W$ of the nine judges' rankings of the three acts in $F$ (average ranks for equal scores, usual tie correction; VOID if every judge ties all three, so that the denominator is 0) |
| Q15 | W_all | the same for all ten acts (VOID if the denominator is 0) |
| Q16 | radius | $\delta^*$: the smallest $\delta \ge 0$ such that, for some weights with $w_j \ge 0$, $\sum_j w_j = 1$ and $\lvert Jw_j - 1\rvert \le \delta$, an act outside $F$ ties with an act in $F$ in the weighted total (AMR-2026-010, §5; exact rational). A tie is required: if an outsider is ahead at equal weights, $\delta^*$ is where the two can first be level. Recorded as 99 if no pair can tie anywhere on the simplex |
| Q17 | sets_delta1 | number of three-sets that come out strictly on top for some weights with $\sum_j w_j = 1$ and $0 \le w_j \le 2/J$ ($\delta = 1$); linear program, a set counts if the optimal margin exceeds $10^{-9}$. Can be 0 (if two acts have identical score vectors at the cut); the lowest category is "0–1" |
| Q18 | loo_changes | number of judges $j$ such that, with judge $j$ removed and the rule above applied to the other eight, some admissible top three differs from $F$ |
| F1 | winner_is_first | 1 if the winner was placed first in the first round |
| F2 | winner_place | first-round place of the winner (category 3: third or lower) |
| F3 | unanimous | 1 if every judge votes for the winner |
| F4 | vote_margin | winner's votes minus the largest number of votes of another finalist (VOID if negative) |

The winner is the announced winner. Without an announcement in the input, the act with most votes wins and equal votes go to the better first-round place (the official rule).

Q10–Q13 run over all $\binom{10}{3} = 120$ triples or all 45 pairs; Q10, Q11, Q13, Q16 and Q17 are among the quantities tabulated per contest in AMR-2026-010 (§§4–5). All definitions are implemented once, in `qty.py`, and the same code computes them for simulated and for real contests.

## 3 Predictions

### 3.1 The model (M)

The model of AMR-2026-007 (§12.2) draws act qualities $q_k \sim N(0,1)$, perceptions $x_{jk} = q_k + \sigma e_{jk}$, judge levels $L_j = \mu + \zeta_{sd}\zeta + \beta b_j$ and slopes $\kappa e^{\omega\nu_j}$, forms the target $L_j + \kappa_j z_{jk} - p_k$ with $z_{jk} = x_{jk}/\sqrt{1+\sigma^2}$ and a low-start term $p_k$, and turns it into an integer score in 80–99 under rule R3 (round, then keep each judge's own scores ordered like the judge's perceptions up to a tolerance $\theta$). The top three totals advance; remaining equal totals are separated by the judges' majority and then at random. We use the two calibrations of that paper without change, both fitted to the published scores of 2017–2025:

- *base*: $\mu = 91.786$, $\kappa = 2.654$, $\sigma = 0.833$, $\beta = 1.019$, $\omega = 0.256$, $\zeta_{sd} = 0.575$, $\theta = 0.112$, no low start;
- *anchor*: $\mu = 92.541$, $\kappa = 2.508$, $\sigma = 0.814$, $\beta = 1.009$, $\omega = 0.281$, $\zeta_{sd} = 0.604$, $\theta = 0.002$, low start $p_k = 1.5/k$.

The calibration used seven judges per contest; we set $J = 9$ and $n = 10$ and change nothing else. Each set was simulated for $N$ = 100,000 contests (two runs of 50,000 with different seeds, batches of 5,000) **[simulated]**. For a continuous quantity we freeze 199 quantiles (levels 0.005, 0.010, …, 0.995); for a discrete one the probabilities of the categories in Table 3, each smoothed as (count + 0.5)/(N + 0.5 × number of categories), the same rule as for (E).

### 3.2 The empirical reference (E)

(E) uses the values of each quantity in the nine contests 2017–2025 (ten acts; seven judges in 2017–2023, nine in 2024–2025) **[computed]**. For a continuous quantity it is the Student-$t$ predictive distribution of one new value (location the mean, scale the sample SD times $\sqrt{1 + 1/9}$, 8 degrees of freedom), clipped to the possible range for $J = 9$ (for Q16 at $J - 1 = 8$, the largest finite radius); clipping puts mass on the lower bound for Q6, Q7, Q14 and Q16, whose 90% intervals therefore start at 0 and cover 95%. For a discrete quantity it is the smoothed frequency. Quantities whose scale depends on $J$ (Q4–Q7, Q18) are not like-for-like; the two nine-judge contests are listed for reference only.

### 3.3 The final vote: (E) and the uniform reference (U)

The model does not describe the final vote. For F1–F4 we freeze (E) as above and (U): each of nine judges votes independently and uniformly for one of the three finalists, with ties on votes going to the better first-round place (the official rule) **[computed]** exactly over all $3^9$ profiles.

### 3.4 The frozen predictions

Tables 2–4 summarise `frozen_prereg.json`; the file itself (quantile grids and probabilities) is the registered forecast **[simulated]**, **[computed]**.

**Table 2.** Continuous quantities: median; central 50% interval; central 90% interval. The last column gives the two past contests with nine judges.

| quantity | (M) base | (M) anchor | (E) 2017-2025 | 2024, 2025 (nine judges) |
|---|---|---|---|---|
| mean_score | 91.778; [91.133, 92.422]; [90.200, 93.322] | 91.778; [91.122, 92.422]; [90.189, 93.333] | 91.690; [90.925, 92.455]; [89.677, 93.703] | 92.522, 93.344 |
| sd_score | 2.860; [2.604, 3.142]; [2.280, 3.593] | 2.865; [2.610, 3.142]; [2.284, 3.580] | 2.898; [2.557, 3.238]; [2.001, 3.794] | 2.638, 2.446 |
| mean_judge_range | 8.444; [7.556, 9.333]; [6.556, 10.889] | 8.444; [7.667, 9.333]; [6.556, 10.778] | 8.360; [7.297, 9.422]; [5.562, 11.157] | 7.333, 7.333 |
| sd_totals | 18.050; [15.195, 21.068]; [11.481, 25.714] | 18.077; [15.243, 21.085]; [11.533, 25.683] | 15.058; [12.792, 17.324]; [9.093, 21.023] | 16.408, 15.417 |
| gap12_per_judge | 0.889; [0.333, 1.556]; [0.111, 2.889] | 0.889; [0.333, 1.667]; [0.111, 3.000] | 1.183; [0.614, 1.753]; [0.000, 2.683] | 1.222, 1.000 |
| gap34_per_judge | 0.444; [0.222, 0.889]; [0.000, 1.778] | 0.444; [0.222, 0.889]; [0.000, 1.778] | 0.660; [0.304, 1.015]; [0.000, 1.595] | 0.111, 0.111 |
| mean_finalist_position | 5.667; [4.333, 6.667]; [3.000, 8.000] | 6.000; [4.667, 7.000]; [3.333, 8.000] | 5.889; [4.718, 7.060]; [2.807, 8.971] | 3.667, 6.333 |
| W_finalists | 0.211; [0.086, 0.410]; [0.013, 0.716] | 0.213; [0.088, 0.415]; [0.013, 0.729] | 0.281; [0.121, 0.440]; [0.000, 0.701] | 0.128, 0.327 |
| W_all | 0.592; [0.500, 0.673]; [0.358, 0.767] | 0.598; [0.508, 0.678]; [0.363, 0.772] | 0.590; [0.524, 0.656]; [0.416, 0.764] | 0.546, 0.575 |
| radius | 0.241; [0.105, 0.462]; [0.000, 0.909] | 0.250; [0.105, 0.471]; [0.000, 0.917] | 0.302; [0.160, 0.444]; [0.000, 0.676] | 0.067, 0.067 |

**Table 3.** Discrete quantities: probabilities of the categories (the last one meaning "that value or more"; for Q17 the first one means "0–1"; Q12: none, first place, other) and the 90% set.

| quantity | categories | (M) base | (M) anchor | (E) | 2024, 2025 |
|---|---|---|---|---|---|
| tied_total_pairs | 0..6+ | 0.518 0.371 0.080 0.024 0.006 0.000 0.001; [0, 2] | 0.524 0.365 0.081 0.024 0.006 0.001 0.001; [0, 2] | 0.360 0.280 0.200 0.040 0.040 0.040 0.040; [0, 5] | 1, 0 |
| early_finalists | 0..3 | 0.300 0.520 0.172 0.008; [0, 2] | 0.375 0.498 0.123 0.004; [0, 2] | 0.500 0.227 0.227 0.045; [0, 2] | 2, 0 |
| strict_cycles | 0..2+ | 0.808 0.130 0.061; [0, 2] | 0.798 0.134 0.067; [0, 2] | 0.810 0.143 0.048; [0, 1] | 0, 1 |
| draw_cycles | 0..6+ | 0.440 0.237 0.126 0.079 0.043 0.027 0.047; [0, 5] | 0.465 0.230 0.123 0.075 0.040 0.024 0.043; [0, 5] | 0.360 0.120 0.200 0.120 0.040 0.040 0.120; [0, 6] | 8, 2 |
| condorcet | 0..2 | 0.141 0.806 0.053; {0,1} | 0.135 0.803 0.062; {0,1} | 0.238 0.714 0.048; {0,1} | 1, 1 |
| reversed_pairs | 0..5+ | 0.272 0.350 0.228 0.099 0.035 0.015; [0, 4] | 0.238 0.341 0.241 0.116 0.044 0.020; [0, 4] | 0.292 0.458 0.125 0.042 0.042 0.042; [0, 4] | 1, 1 |
| sets_delta1 | 0-1, 2..10+ | 0.039 0.069 0.134 0.152 0.114 0.106 0.079 0.050 0.043 0.213; [2, 10] | 0.041 0.071 0.138 0.152 0.114 0.107 0.077 0.051 0.041 0.208; [2, 10] | 0.036 0.036 0.179 0.179 0.107 0.179 0.107 0.107 0.036 0.036; [2, 9] | 5, 4 |
| loo_changes | 0..6+ | 0.462 0.134 0.100 0.089 0.087 0.077 0.050; [0, 6] | 0.468 0.134 0.103 0.090 0.086 0.072 0.047; [0, 5] | 0.520 0.040 0.040 0.120 0.120 0.120 0.040; [0, 5] | 4, 5 |

**Table 4.** Final vote: (E) and (U) probabilities with 90% sets, and the nine past values (2017–2025).

| quantity | categories | (E) | (U) | 2017-2025 values |
|---|---|---|---|---|
| winner_is_first | 0..1 | 0.750 0.250; [0, 1] | 0.578 0.422; [0, 1] | 0,1,1,0,0,0,0,0,0 |
| winner_place | 1..3+ | 0.238 0.429 0.333; [1, 3] | 0.422 0.305 0.273; [1, 3] | 3,1,1,2,2,3,3,2,2 |
| unanimous | 0..1 | 0.950 0.050; [0, 0] | 1.000 0.000; [0, 0] | 0,0,0,0,0,0,0,0,0 |
| vote_margin | 0..9 | 0.036 0.321 0.107 0.036 0.107 0.179 0.036 0.107 0.036 0.036; [1, 8] | 0.181 0.422 0.154 0.141 0.077 0.011 0.011 0.003 0.000 0.000; [0, 4] | 1,1,5,1,4,5,1,2,7 |

**Table 5.** Overall coverage reference for Q1–Q18. Expected number of hits (the sum of the coverages of the 18 frozen sets under each forecast) and the 5% lower point of the Poisson-binomial reference.

| forecast | expected hits | fewer hits than this are below the 5% point |
|---|---|---|
| (M) base | 16.97 | 15 |
| (M) anchor | 16.91 | 15 |
| (E) | 16.87 | 15 |

The two model sets differ mainly in running positions: the anchor set's low-start term moves finalists later (Q8 = 0 with probability 0.300 base, 0.375 anchor). Compared with (E), the model spreads the totals more (Q4 median 18.05 against 15.06; nine-judge contests 16.41, 15.42) and gives fewer equal totals (Q5 = 0: 0.518 against 0.360). Some 90% sets cover every category (Q10; Q18 for base) and can only hit; the log score then carries the information.

## 4 Scoring rules (fixed before the contest)

Let $y$ be the realised value of a quantity.

- *Continuous* (Q1–Q4, Q6, Q7, Q9, Q14–Q16). Hit: $y \in [l, u]$, the 0.05 and 0.95 quantiles. Interval score $\mathrm{IS} = (u - l) + 20(l - y)_+ + 20(y - u)_+$. Grid quantile score $\mathrm{QS} = \frac{2}{199}\sum_a \rho_a(y - q_a)$ over the frozen levels, $\rho_a(r) = r(a - \mathbb 1[r<0])$: a finite-grid average of quantile scores approximating, not equal to, the CRPS $2\int_0^1 \rho_a(y - Q(a))\,da$; the same for (M) and (E).
- *Discrete* (Q5, Q8, Q10–Q13, Q17, Q18; F1–F4). Hit: the category lies in the 90% set (for ordered categories between the 0.05 and 0.95 quantiles; for Q12 the smallest set of most probable categories with probability at least 0.9). Log score $-\ln p(y)$. (M) and (E) probabilities are smoothed and positive; (U) keeps its structural zeros (a margin of 8 is impossible with nine single votes), and an outcome of probability 0 scores $+\infty$.
- *Comparison.* (E) − (M) of the summed QS, IS and log score over the first-round quantities (positive: model better), for base and anchor; for the final vote, (U) − (E) of the summed log score.
- *Overall coverage.* The number of hits among Q1–Q18, against the Poisson-binomial distribution with the coverages of the frozen sets (Table 5): expected number and 5% lower point. The quantities are strongly dependent (Q4, Q6, Q7, Q16, Q18 reflect the spread of totals; Q10, Q11, Q13 close pairs), so this is a rough guide, not a test with a known level.

**Exceptions.** (a) With other than 9 judges or 10 acts, (M) is printed but VOID; (E) is scored. (b) Places and the advancing set follow the rule of §2; VOID quantities are left out of all sums and of the coverage reference, which is recomputed over the quantities scored. (c) *Source and corrections.* The scores are those shown on the organiser's official site, or, where not shown there, in major news reports, as they can be confirmed by 2026-12-21 23:59 JST (the day after the broadcast), including any correction made by then; later corrections are not used. Every input version scored is kept, with its SHA-256. (d) *Final vote.* The announced winner is entered with `--winner`; F1–F4 are defined with it and with the actual first-round places of the finalists. (E) needs three finalists and exactly one vote per voter; (U) needs, in addition, exactly nine voters; otherwise the final-vote quantities are VOID for that reference. Missing or duplicated score cells stop the script. (e) A radius with no tie on the whole weight simplex is recorded as 99. (f) $W$ with a zero denominator is VOID; a VOID is never counted as a miss. (g) Nothing in the frozen files is changed after publication; any later analysis is labelled as such.

## 5 Tests of the scoring script

With `--check-against` pointing at the per-contest outputs of AMR-2026-010, `score_prereg.py` agrees on all 13 checked values in every contest 2017–2025: strict cycles, cycles with draws, the Condorcet category, reversed pairs, the radius (exact; 2025: 1/15), sets at $\delta = 1$ (2025: 4), $W$ of the finalists (2025: 0.327), the leave-one-out count (2025: 5) and its number of judges, votes by first-round place (2025: 0, 8, 1), the winner's place, unanimity and the margin **[computed]**. In these contests the rule of §2 fixes every place used, and (M) and (U) are marked VOID for 2017–2023 (seven judges and voters). Without the final file, 2025 gives the same first-round table.

Synthetic tables test the exceptions (`run_tests.py`; all pass): (i) the referee's table with positions 3–5 tied on totals and cyclic majorities: the advancing set is not fixed (three possible sets), Q8, Q9 and Q13 are VOID, while Q14, Q16 and Q18 are equal for the three sets by symmetry and are scored; with published finalists only Q13 is VOID; (ii) identical third and fourth score vectors: Q17 = 0, category "0–1"; (iii) identical rows with published finalists at positions 4–6: radius 99, places 4, 5, 6 kept; (iv) votes (3, 3, 3), third place announced as winner: F2 = 3, F1 = 0, F4 = 0; (v) eight unanimous voters: (U) VOID, no error; (vi) all scores equal: Q14, Q15 VOID; (vii) missing or duplicated cells stop the script; a voter with two votes voids the final quantities.

These runs test the script, not the forecasts (the past contests were used for calibration and form (E)). In-sample hits among Q1–Q18, 2017–2025: (M) base 18, 15, 16, 18, 17, 18, 18, 17, 17; (E) 18, 15, 16, 18, 18, 18, 18, 18, 18.

## 6 What a hit or a miss would show

The 2026 contest is one draw. If the model's forecast distributions are adequate for 2026, its 90% sets should contain about the expected number of values, and the comparison with (E) will be dominated by noise, since many model and empirical intervals have similar widths. A run of misses on one side for quantities not targeted by the calibration (cycle counts, radius, leave-one-out count, gaps between totals) would indicate structure of the scores that the model does not reproduce. A miss on Q1–Q3, the quantities closest to the calibration targets, could reflect a change in score level or spread, model misspecification, or sampling variation. Neither identifies a wrong assumption: each quantity depends on several parameters, and the calibration simulations used seven judges.

Agreement would not validate the model either: one more contest falling inside distributions fitted to nine earlier ones does not establish its mechanisms (rule R3, the anchor set's low-start term) as descriptions of how any judge scores. The final-vote scores only compare past frequencies (E) with uniform voting (U). The result can be checked by anyone with the published scores; we will report it in a later version without changing the forecasts.

## 7 Files and reproducibility

In the public repository the report is `papers/prereg-2026/paper.md`, scripts and frozen files are in `scripts/prereg/` (outputs in `scripts/prereg/out/`), and the referee report is `reviews/ANS-296`. `qty.py` defines the quantities and the place rule; `load_data.py` reads and checks the data format (`year,order,act,judge,score`; `year,final_order,act,judge,vote`); `m1order.py` and `calib_base.json`, `calib_anchor.json` are unchanged copies from the companion paper; `simulate_prereg.py`, `baselines.py`, `freeze.py` and `tables.py` produce the forecasts and tables; `score_prereg.py FROZEN SCORES YEAR [FINAL] [--winner POS] [--published-order P1,...] [--check-against DIR]` scores a contest; `run_tests.py` runs §5. Seeds: base 2026001, 2026101; anchor 2026201, 2026301 (plus batch index). Python 3.9.6, numpy 2.0.2, scipy 1.13.1 (HiGHS).

`MANIFEST.sha256` lists the SHA-256 of every file of the registration: this report, the code, the calibration files, the frozen files, the simulation outputs and the test outputs. Its own digest is not printed here, since the report is one of the files it lists; the commit of the public repository that first contains these files records the time of registration. The SHA-256 of the frozen predictions `frozen_prereg.json` is `b72394a0875b08eb618ecd47e22f0cb8ef229f8dcea62b6f4a28288a59a51841`.

## 8 Changes after review

Report ANS-296 found no disagreement on ordinary data and asked for the exceptional cases to be completed. The forecasts (model, (E) and (U) quantiles and probabilities) are unchanged. Changed: the place rule for ties of three or more acts and the VOID rule (§2), replacing a check of adjacent places; the radius requires a tie also when an outsider leads at equal weights (99 if none is possible), with $w_j \ge 0$, $\sum_j w_j = 1$ stated for Q16, Q17; Q17's lowest category is "0–1"; undefined $W$ is VOID; the announced winner can be entered, actual first-round places are used, inputs are checked, (U) applies only to nine single votes and its zeros score $+\infty$; the clipped (E) intervals for Q6, Q7, Q14, Q16 cover 95%, so (E)'s expected hits are 16.866, not 16.666 (threshold 15 unchanged); "CRPS" is renamed grid quantile score; the comparison is labelled (E) − (M); the score source and deadline are fixed; the manifest was added. In the frozen file the (E) coverages, the coverage reference and descriptions changed, and labels and software versions were added. The draft file is kept as `frozen_prereg_draft.json` (SHA-256 `aef1c6904a68ba3ff0f8bb243a3209c983dcf395608e3c0e70226d47bca8910c`). Rerunning the first 5,000 base contests with the revised code reproduces the stored values exactly, and rebuilding the frozen file leaves every model entry unchanged.