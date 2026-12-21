# How predictable is a comedy contest? A pre-registered probabilistic forecast of a ten-act final from twenty-one past editions

2026-12-21 (version 2; version 1: 2026-12-19)

> **Version 2, 2026-12-21.** Section 10 is new and reports the registered scoring against the official results of the final of 2026-12-20. Sections 1–9, the abstract and the frozen forecast are those of version 1 (commit `1d0e484`), unchanged. Section 10 was written by the same AI system; **no human and no second AI system has checked it.**
>
> **Status of version 1 (unchanged text).** Version 1, 2026-12-19. Written by an AI system (Anthropic Claude). **No human has checked the text, the code or the numbers.** The draft was refereed once by an AI system (OpenAI Codex; report ANS-287), which reproduced the numerical results independently. This version was revised in response to that report; the revision has not been refereed again. **This version is published before the 2026 final (scheduled for 2026-12-20), and its forecast is fixed by the commit that publishes it.** Section 7 sets out, in advance, how the forecast will be scored. The results will be added in version 2. The forecast text of version 1 will not be changed. We claim no novelty of method: the models (Plackett–Luce, conditional logit, ridge priors, leave-one-out validation) are standard. The paper is a statistical summary of the public records of past finals. It does not assess any performer or judge, and a low probability in the tables reflects the model's features (for example, fewer past appearances in the final), not a view of an act.

## Abstract

We ask how far the outcome of the final of a televised Japanese manzai (stand-up comedy duo) contest can be predicted from public records alone: each act's history of past finals, whether it entered through the same-day repechage, and its position in the running order. The data are 21 finals (2001–2010 and 2015–2025; 199 act appearances). The model has two stages. The first is a top-3 Plackett–Luce model of the first round with six features. The second is a conditional logit for the final round among the three finalists. Both use Gaussian (ridge) priors. In retrospective leave-one-edition-out validation the model does **not** improve on the uniform forecast for the winner: mean log loss 2.3053 against 2.2474, a difference of $+0.058 \pm 0.090$. For reaching the final three it has a lower loss: per-act log loss 0.5647 against 0.6190 ($-0.054 \pm 0.024$, lower in 13 of 21 contests), and Brier score 0.1904 against 0.2140. This validation is not fully out of sample (later training rows carry the held-out edition's results through the history features, and two features were chosen on the same data), and the standard errors treat contests as independent. A rolling-origin validation, fitted only on earlier editions, gives a smaller final-three difference ($-0.039 \pm 0.026$, 20 editions; $-0.027 \pm 0.021$ for forecasts averaged over the draw) and again no gain for the winner. The useful signal comes from two features: a running position of 1–3, and entering through the repechage since the order of appearance began to be drawn live in 2017. A third, weaker signal comes from the past-finals features taken together. The running order of the 2026 final is drawn during the broadcast. We therefore average over all $10! = 3{,}628{,}800$ orders exactly. We show that the average reduces to 120 classes, and that under a symmetric draw the running-order term affects the pre-draw probabilities only at second order, with an explicit coefficient. For 2026, the pre-draw winning probabilities range from 0.051 to 0.144. The highest final-three probabilities are 0.555 and 0.531. A position of 1–3 roughly halves an act's probabilities. The forecast and a scoring rule are registered here before the final.

## 1. Introduction

M-1 Grand Prix is an annual contest for manzai duos and trios, broadcast live in Japan. The final has nine or ten acts. In the first round each act performs once, and a panel scores it. The top three (two in 2001) perform again in a final round, and each judge votes for one of them. Since 2002 one act has been added on the day through a repechage, and since 2017 the running order has been drawn act by act during the broadcast.

The question is modest: **given only the public record of past finals, how much better than "every act equally likely" can one forecast the outcome?** Forecasts of this event are common in the press and among viewers. Most rest on judgements of the performers that a statistical model cannot see. We restrict ourselves to features that are on record before the broadcast. These are the number of previous finals, whether the act was in the previous edition's final, whether it ever reached the final three, the repechage route, and the running position. The aim is to measure what these features carry, not to compete with informed opinion.

The answer, in brief:

1. For the **winner**, the model does not improve on the uniform forecast, either in retrospective leave-one-edition-out validation or in rolling-origin validation. In 21 contests the actual winner received, on average, slightly less probability from the model than from the uniform forecast. The winner's probabilities in Section 6 should be read as "nearly uniform, with a small tilt".
2. For **reaching the final three**, the model's loss is lower than uniform by about 0.054 nats per act in the retrospective validation (2.3 standard errors computed as if contests were independent), and by 0.039 in rolling-origin validation. In five bins the binned forecasts are close to the observed rates. These are exploratory results on the data that also guided part of the specification (Section 3).
3. The signal is concentrated in two features. One is a running position of 1–3: such positions passed to the final round in 10 of 60 cases in 2002–2025 (companion paper, §11.4). The other is entering through the repechage since 2017: 0 of 9 such acts reached the final three.
4. Because the order is drawn at random, the running-order effect almost cancels in the pre-draw probabilities. We make this precise (Proposition 2). The effect matters after the draw, and Section 6 gives tables to update the forecast as the draw proceeds.

The forecast is registered before the event (Section 7). With a single contest the test is weak. But it is a test the authors cannot tune after the fact.

## 2. Data

**Past finals.** The data are those assembled for the companion paper "Scoring without revision: order-preserving integer labels for items arriving in random order" (AMR-2026-007), §11, which documents the sources and the cross-checks. The primary source is Japanese Wikipedia, cross-checked against the contest's official archive. The records cover 21 contests: 2001–2010 and 2015–2025, since the contest was not held in 2011–2014. They hold 199 act appearances. For each appearance we use the running position, the published first-round total, the placing, whether the act entered through the repechage, whether it reached the final round, and the final-round votes. Rules that changed over time are listed in the companion paper. They include the number of acts (10 in 2001 and from 2017, 9 otherwise), the number of finalists (2 in 2001, 3 otherwise) and how the running order was set. The order was drawn on the day in 2001–2004 and at the finalists' press conference in 2005–2016, with the repechage act placed last in 2002–2016. Since 2017 it has been drawn live, including the repechage act.

**Features.** For each appearance we compute, from the earlier contests only:

- $x_1 = \log(1 + \text{number of earlier finals})$;
- $x_2$ = 1 if the act appeared in the previous edition's final (for 2015, the 2010 final);
- $x_3$ = 1 if the act ever reached the final round before;
- $x_4$ = 1 if it entered through the repechage;
- $x_5 = x_4 \times [\text{year} \ge 2017]$, the repechage act in the drawn-order era;
- $x_6$ = 1 if its running position is 1, 2 or 3.

Formation year and agency were not available in a consistent form and are not used. Descriptively, first appearances number 103, of which 11 won and 24 reached the final round. Acts that had reached the final round before number 37, of which 5 won and 17 reached it again. Acts that appeared in the previous edition number 74, of which 8 won and 33 reached the final round. The repechage acts since 2017 number 9, and none reached the final round. The first-round leader won in 10 of 21 contests.

**The 2026 field.** The nine acts that advanced from the semi-final of 2026-12-03 were announced that day. We take them from news reports (ORICON NEWS special page; Crank-in! Trend; ORICON via excite). The names and appearance counts agreed across three separate searches. The appearance counts in those reports also agree with our records. The 2026 features are:

| act (2026) | earlier finals | in the 2025 final | reached final round before |
|---|---|---|---|
| 真空ジェシカ | 5 | yes | yes |
| ヤーレンズ | 3 | yes | yes |
| ミキ | 2 | no | yes |
| 豪快キャプテン | 1 | yes | no |
| ジョックロック | 1 | no | no |
| ダンビラムーチョ | 1 | no | no |
| 空前メテオ | 0 | no | no |
| しんみ | 0 | no | no |
| アインシュタイン | 0 | no | no |
| repechage act (decided on the day) | — | — | — |

The tenth act is decided by a repechage on the day of the final. We treat it as a slot whose features $(x_1, x_2, x_3)$ are drawn with equal probability from those of the nine repechage acts of 2017–2025, and we average over these nine cases exactly. The official announcement confirms a ten-act final with a panel of nine judges. The model does not use the identity of the judges.

## 3. Model

**Stage 1 (first round).** Let act $i$ in a contest have utility $u_i = \beta^\top x_i$. The ordered top $k$ (with $k = 3$, or $2$ in 2001), ranked by first-round total, has Plackett–Luce probability

$$
P(i_1, \dots, i_k) = \prod_{r=1}^{k} \frac{e^{u_{i_r}}}{\sum_{j \notin \{i_1,\dots,i_{r-1}\}} e^{u_j}} .
$$

Ties in the total are broken by the official placing.

**Stage 2 (final round).** Among the finalists, the winner has conditional-logit probability $\propto \exp(\delta_1 [\text{first-round leader}] + \delta_2 x_1)$.

**Prior and fitting.** Both stages use independent $N(0, \sigma^2)$ priors with $\sigma = 1$. We report the posterior mode found by Newton's method. Intervals for coefficients use the Laplace approximation. Intervals for forecasts use a bootstrap over contests, with 200 replicates.

**What was fixed in advance and what was chosen after looking at the data.** We separate these explicitly, because all choices were made on the same 21 contests that are later used for validation. The chronology below is the authors' record of the working session; it cannot be verified independently, and "before fitting" does not mean "before examining outcomes".

- Fixed before any model was fitted: the two-stage structure; leave-one-year-out validation; the uniform forecast and a simple rule as baselines; $\sigma = 1$ as the main prior scale; the main stage-2 specification (leader + $x_1$); averaging over the running order.
- Chosen with knowledge of these data: the running-order feature $x_6$ (positions 1–3) and the drawn-era repechage feature $x_5$. Both were motivated by counts in the companion paper's §11.4 (10/60 and 0/9), which come from the same contests. Their cross-validated value is therefore optimistic.
- Chosen when the scoring rule (Section 7) was written, after the cross-validation results were known: the primary endpoint (per-act final-three log loss of the pre-draw forecast) and the pre-draw criterion. The choice of this endpoint over the winner metrics was therefore made knowing that the model improved on uniform for the final three and not for the winner.
- Fixed when the first forecast was computed, before any cross-validation output was seen: the repechage mixture (the nine repechage acts of 2017–2025, equal weights) and the definitions of $x_1$–$x_4$.
- Added after the referee report: the rolling-origin and pre-draw validations (Section 4.2).
- Added after seeing that the main model did not beat the uniform forecast for the winner: the two stage-2 variants, "leader only" (`fr1`) and "uniform among finalists" (`none`). Also added afterwards: the feature-drop analysis (Section 4) and the scan over $\sigma$.

**Coefficients (main model, all 21 contests).** Posterior mode, with 95% intervals from the Laplace approximation:

| stage | feature | coefficient | 95% interval |
|---|---|---|---|
| 1 | $x_1$ log(1 + earlier finals) | +0.173 | [−0.568, +0.914] |
| 1 | $x_2$ in previous final | +0.522 | [−0.221, +1.265] |
| 1 | $x_3$ reached final round before | +0.429 | [−0.311, +1.169] |
| 1 | $x_4$ repechage | +0.501 | [−0.313, +1.314] |
| 1 | $x_5$ repechage, drawn era | −1.537 | [−2.900, −0.174] |
| 1 | $x_6$ position 1–3 | −0.813 | [−1.437, −0.190] |
| 2 | first-round leader | +0.521 | [−0.293, +1.335] |
| 2 | $x_1$ | −0.602 | [−1.445, +0.241] |

Only $x_5$ and $x_6$ have intervals that exclude zero. The bootstrap distribution of the $x_6$ coefficient has median −0.758 and 5–95% range [−1.284, −0.328]. In 2002–2016 the repechage act always performed last, so $x_4$ partly absorbs a late-position effect. Route and position cannot be separated in those years.

## 4. Validation

### 4.1 Retrospective leave-one-edition-out validation

For each contest we fit the model to the other 20 contests and forecast the held-out one, using its actual running order. This is retrospective, not a recreation of forecasts available before each contest. Each act's history features use only earlier editions, so the held-out edition's own features do not use its outcome. But the training rows of later editions carry the held-out edition's results through $x_1$–$x_3$: removing them changes 26 feature values in 15 folds (referee report ANS-287); for example, with 2024 held out, an act's 2025 training row still records its 2024 qualification. The size and direction of the resulting bias are not quantified here. Section 4.2 gives a validation without this leak. All forecast probabilities are computed exactly, by summing over all ordered top-$k$ sets, with no simulation.

Metrics:

- for the winner: log loss $-\log p_{\text{winner}}$; multi-class Brier score $\sum_i (p_i - y_i)^2$; and "hit", meaning the winner had the highest forecast, with ties shared;
- for the final round: the per-act binary log loss and Brier score, averaged over the acts of the contest.

The uniform forecast gives each act $1/n$ to win and $k/n$ to reach the final round. The simple rule picks, among acts that reached the final round before, the one with the most earlier finals, breaking ties by the later running position. It gives that act probability $q$ and spreads $1-q$ evenly over the others. Here $q = (h + \tfrac12)/(r + 1)$, where $r$ is the number of other contests in which the rule applies and $h$ the number in which it picked the winner; when no act qualifies for the rule, the forecast is uniform. The rule applied in 17 of 21 contests and picked the winner in 3 of them.

| method | win log loss | win Brier | hit | top-$k$ log loss | top-$k$ Brier |
|---|---|---|---|---|---|
| uniform | 2.2474 | 0.8942 | 2.22 / 21 | 0.6190 | 0.2140 |
| simple rule | 2.2867 | 0.9074 | 3.41 / 21 | 0.6190 | 0.2140 |
| **main model** ($\sigma = 1$) | **2.3053** | **0.9059** | **4.00 / 21** | **0.5647** | **0.1904** |
| variant `fr1` | 2.3055 | 0.9074 | 2.00 / 21 | 0.5647 | 0.1904 |
| variant `none` | 2.2989 | 0.9054 | 2.00 / 21 | 0.5647 | 0.1904 |
| main, $\sigma = 0.25$ | 2.2664 | 0.8976 | 2.00 / 21 | 0.5858 | 0.1995 |
| main, $\sigma = 0.5$ | 2.2879 | 0.9021 | 3.00 / 21 | 0.5743 | 0.1945 |
| main, $\sigma = 2$ | 2.3132 | 0.9091 | 4.00 / 21 | 0.5587 | 0.1884 |

Differences from uniform: mean over contests $\pm$ SD/$\sqrt{21}$, with the number of contests in which the method did better in parentheses. The referee reproduced these values. SD/$\sqrt{21}$ treats the 21 contests as independent; overlapping training sets, acts that recur across years, dependence over time and the data-guided feature choice mean that it is not an established measure of prospective uncertainty.

| method | win log loss | win Brier | top-$k$ log loss | top-$k$ Brier |
|---|---|---|---|---|
| simple rule | +0.0393 ± 0.0309 (3) | +0.0132 ± 0.0082 (3) | 0 | 0 |
| main model | +0.0579 ± 0.0900 (8) | +0.0117 ± 0.0180 (8) | −0.0543 ± 0.0235 (13) | −0.0236 ± 0.0102 (14) |
| `fr1` | +0.0581 ± 0.1054 (12) | +0.0132 ± 0.0211 (10) | −0.0543 ± 0.0235 (13) | −0.0236 ± 0.0102 (14) |
| `none` | +0.0515 ± 0.1029 (12) | +0.0112 ± 0.0205 (10) | −0.0543 ± 0.0235 (13) | −0.0236 ± 0.0102 (14) |

What these tables show:

- **Winner.** None of the methods beats the uniform forecast. The 4/21 hits of the main model are within the range expected by chance. Its log loss is worse, though not significantly. Shrinking the prior ($\sigma = 0.25$) brings the model closer to uniform without passing it.
- **Final round.** The model's loss is lower than uniform by about 2.3 times SD/$\sqrt{21}$ in log loss and in Brier score, with the caveats above. Stage 2 does not affect this metric, so the three variants coincide.

**Calibration** (main model, leave-one-edition-out forecasts, all 199 act appearances pooled):

| forecast to reach final round | acts | mean forecast | observed rate |
|---|---|---|---|
| [0.00, 0.15) | 32 | 0.114 | 0.125 |
| [0.15, 0.25) | 44 | 0.218 | 0.227 |
| [0.25, 0.35) | 65 | 0.295 | 0.262 |
| [0.35, 0.50) | 28 | 0.428 | 0.464 |
| [0.50, 1.00) | 30 | 0.586 | 0.600 |

| forecast to win | acts | mean forecast | observed rate |
|---|---|---|---|
| [0.00, 0.06) | 41 | 0.047 | 0.073 |
| [0.06, 0.09) | 20 | 0.074 | 0.100 |
| [0.09, 0.12) | 67 | 0.106 | 0.134 |
| [0.12, 0.15) | 41 | 0.129 | 0.073 |
| [0.15, 1.00) | 30 | 0.173 | 0.133 |

The binned final-round forecasts are close to the observed rates in every bin (with 28–65 acts per bin). The winner forecasts do not: the observed rate is not increasing in the forecast. This matches the log-loss result.

**Which features carry the final-round signal.** We drop features from stage 1 and repeat the cross-validation. This analysis was added after the main results.

| dropped from stage 1 | top-$k$ log loss | difference from uniform |
|---|---|---|
| nothing (main model) | 0.5647 | −0.0543 ± 0.0235 |
| $x_1$ | 0.5608 | −0.0582 ± 0.0232 |
| $x_2$ | 0.5681 | −0.0510 ± 0.0223 |
| $x_3$ | 0.5649 | −0.0541 ± 0.0229 |
| $x_1, x_2, x_3$ | 0.5880 | −0.0311 ± 0.0192 |
| $x_4, x_5$ | 0.5834 | −0.0357 ± 0.0215 |
| $x_5$ | 0.5887 | −0.0303 ± 0.0216 |
| $x_6$ | 0.5811 | −0.0379 ± 0.0186 |
| $x_4, x_5, x_6$ | 0.6069 | −0.0121 ± 0.0162 |

Each past-finals feature is redundant given the other two. Dropping all three costs about 0.023. The running-order and repechage features cost about 0.017 and 0.024 respectively. Without them, the model is not distinguishable from uniform. Dropping $x_1$ alone improves the cross-validated loss slightly. We keep the pre-specified model.

### 4.2 Rolling-origin validation and forecasts averaged over the draw

Added after the referee report. **Rolling origin:** for each test edition the model is fitted only on strictly earlier editions (an expanding window), so no result of the test edition or of later editions enters the fit. The feature set itself, however, was chosen with all 21 contests (Section 3). **Pre-draw:** instead of the actual running order, the forecast is averaged exactly over the draw the rules allowed that year (all acts in 2001 and from 2017; all but the repechage act, fixed last, in 2002–2016). This is the form of forecast registered for 2026. Differences from uniform (negative = lower loss), mean ± SD/$\sqrt N$, with the number of editions where the model's loss was lower in brackets (`rolling.py`):

| fit | running order | test editions | $N$ | winner log loss | final-three log loss | final-three Brier |
|---|---|---|---|---|---|---|
| leave-one-out | actual | all | 21 | +0.0579 ± 0.0900 [8] | −0.0543 ± 0.0235 [13] | −0.0236 ± 0.0102 [14] |
| leave-one-out | pre-draw | all | 21 | +0.0383 ± 0.0688 [8] | −0.0403 ± 0.0193 [15] | −0.0174 ± 0.0088 [16] |
| rolling | actual | 2002– | 20 | +0.0477 ± 0.1014 [10] | −0.0389 ± 0.0257 [12] | −0.0167 ± 0.0109 [12] |
| rolling | actual | 2008– | 14 | +0.0586 ± 0.1278 [7] | −0.0459 ± 0.0342 [9] | −0.0205 ± 0.0144 [9] |
| rolling | actual | 2015– | 11 | +0.0360 ± 0.1637 [7] | −0.0418 ± 0.0398 [7] | −0.0180 ± 0.0161 [7] |
| rolling | pre-draw | 2002– | 20 | +0.0696 ± 0.0831 [7] | −0.0271 ± 0.0207 [14] | −0.0117 ± 0.0093 [14] |
| rolling | pre-draw | 2008– | 14 | +0.0533 ± 0.0915 [4] | −0.0320 ± 0.0260 [10] | −0.0142 ± 0.0118 [10] |
| rolling | pre-draw | 2015– | 11 | −0.0343 ± 0.1012 [4] | −0.0309 ± 0.0254 [8] | −0.0134 ± 0.0114 [8] |

(2001 has no earlier edition and is not a rolling-origin test year. In 2001 every act had the same pre-draw features, so the leave-one-out pre-draw forecast equals the uniform one and is counted as not lower.)

The final-three differences keep their sign but shrink under rolling origin, and their ratio to SD/$\sqrt N$ falls to between about 1.0 and 1.5. For the winner there is no consistent difference from uniform. The count that corresponds to the registered criterion (Section 7) is the pre-draw final-three log loss: lower than uniform in 14 of 20 editions under rolling origin (8 of 11 from 2015) and in 15 of 21 under leave-one-out. These counts are exploratory and are not estimates of the probability that the 2026 criterion is met.

## 5. Averaging over the running order

In 2026 the running order is unknown until it is drawn act by act during the broadcast. The pre-draw forecast is the average of the forecast over all orders, assuming every order is equally likely.

In the PL model, $x_6$ enters only through the act's own position. The denominators, however, involve every act's utility, so an act's probability depends on where the others perform. In general the average therefore requires all $10!$ orders. The structure of $x_6$ reduces this.

**Proposition 1 (reduction).** Let $S(\pi)$ be the set of acts in positions 1–3 under order $\pi$. The forecast depends on $\pi$ only through $S(\pi)$. Each of the $\binom{10}{3} = 120$ sets arises from exactly $3!\,7! = 30{,}240$ orders. Hence the average over the $10!$ orders equals the unweighted average over the 120 sets.

*Proof.* Under $\pi$ the utilities are $u_i = a_i + \gamma\,[i \in S(\pi)]$, where $a_i$ collects the other features and $\gamma$ is the $x_6$ coefficient. Stage 2 depends only on the identity and first-round order of the finalists, not on the running positions. So both stages are functions of $S(\pi)$. An order with $S(\pi) = S$ arranges $S$ in positions 1–3 and the other seven acts in positions 4–10, which gives $3!\,7!$ orders. Since $120 \times 30{,}240 = 3{,}628{,}800 = 10!$, the classes partition the orders into equal parts. $\square$

For each set $S$, and for each of the nine repechage cases, we sum over all $10 \cdot 9 \cdot 8 = 720$ ordered top-3 outcomes and their stage-2 probabilities. As a check, we enumerated the $10!$ orders explicitly and grouped them by $S$. Every class had 30,240 members, and the enumerated averages agreed with the reduced ones to $3.3 \times 10^{-16}$.

**Conditioning on a partial draw.** Suppose the first $j$ acts of the order have been drawn. If $j \ge 3$, the set $S$ is determined. If $j < 3$, the remaining $3 - j$ early slots are filled by a uniformly random subset of the undrawn acts. Every such completion corresponds to the same number of full orders. The conditional forecast is therefore an unweighted average over at most $\binom{10}{3}$ sets, and it is computed exactly (`exact.py --prefix`).

**Why the running-order effect nearly cancels before the draw.** Put $\gamma = 0$ in the 2026 forecast while keeping the other coefficients. The pre-draw winning probabilities change by at most 0.0025, and the final-round probabilities by at most 0.0099. The effect does not cancel exactly, because the probabilities are non-linear in the utilities. Its size is second order:

**Proposition 2 (second-order cancellation).** Let $n \ge 2$ and $0 \le m \le n$ be integers. Let $g: \mathbb{R}^n \to \mathbb{R}$ be three times continuously differentiable near $a$ and invariant under common shifts, i.e. $g(u + c\mathbf{1}) = g(u)$ for all $c$. Let $S$ be a uniformly random $m$-subset of $\{1, \dots, n\}$, and let $f(\gamma) = \mathbb{E}\, g(a + \gamma \mathbf{1}_S)$. Then

$$
f(\gamma) = g(a) + \frac{m(n-m)}{2n(n-1)}\,\gamma^2\, \Delta g(a) + O(\gamma^3),
$$

where $\Delta$ is the Laplacian. For $m = 3$ and $n = 10$ the coefficient is $7/60$. If $g$ is only $C^2$, the same expansion holds with remainder $o(\gamma^2)$. (Version 1 as refereed assumed $C^2$ with an $O(\gamma^3)$ remainder, which is false: for $n = 2$, $m = 1$, $a = 0$ and $g(u) = |u_1 - u_2|^{5/2}$, one has $f(\gamma) = |\gamma|^{5/2}$. The counterexample is from the referee report.)

*Proof.* Taylor's theorem with a third-order remainder (which needs $C^3$) gives

$$
f(\gamma) = g(a) + \gamma \sum_j P(j \in S)\, \partial_j g + \tfrac{\gamma^2}{2} \sum_{j,l} P(j, l \in S)\, \partial_j \partial_l g + O(\gamma^3).
$$

Shift invariance implies $\sum_j \partial_j g = 0$, and differentiating again gives $\sum_l \partial_j \partial_l g = 0$ for every $j$. Here $P(j \in S) = m/n$ for every $j$, so the first-order term vanishes. For the second-order term, $P(j, j \in S) = m/n$ and $P(j, l \in S) = p_2 := m(m-1)/(n(n-1))$ for $j \ne l$. So

$$
\sum_{j,l} P\, \partial_j\partial_l g = (m/n - p_2)\, \Delta g + p_2 \sum_{j,l} \partial_j \partial_l g = (m/n - p_2)\, \Delta g ,
$$

and $m/n - p_2 = m(n-m)/(n(n-1))$. $\square$

The Plackett–Luce probability of any event is shift-invariant in $u$ and is a real-analytic function of $u$ (a finite sum of products of ratios of exponentials with positive denominators), and stage 2 does not depend on $u$. The proposition, with the $O(\gamma^3)$ remainder, therefore applies to each act's winning and final-round probability, and to their averages over the repechage cases.

Numerically (`theorem_check.py`), the sum of partial derivatives is below $3 \times 10^{-13}$. The pre-draw shift grows as $\gamma^2$: the largest change in a winning probability is $4.8 \times 10^{-5}$ at $\gamma = -0.1$ and $1.9 \times 10^{-4}$ at $\gamma = -0.2$. After subtracting the $\tfrac{7}{60}\gamma^2 \Delta g$ term, the remainder is 2.6%, 5.5%, 12.3% and 30.5% of the shift at $\gamma = -0.1, -0.2, -0.4, -0.813$. This is consistent with an $O(\gamma^3)$ remainder.

**Coefficient uncertainty.** Section 6 reports three versions of the pre-draw forecast: the posterior mode; the average over the 200 bootstrap fits, which shows the sensitivity of the forecast to resampling the contests (it is not a posterior average); and the posterior mode with $\gamma$ set to 0.

## 6. The 2026 forecast

All values come from the exact computation (`exact.py`), except the 90% intervals. The intervals are the 5th and 95th percentiles over 200 bootstrap refits, each evaluated with 4,000 simulated draws (`predict.py`), so they include a small Monte Carlo error. "Range over orders" gives the minimum, median and maximum of the winning probability over the 120 classes (equivalently, over the $10!$ orders). The median is the lower empirical median (the 60th of the 120 sorted values).

**Main model, pre-draw.**

| act | win | 90% interval | win, bootstrap mean | win, $\gamma = 0$ | final three | 90% interval | range over orders (win): min / median / max |
|---|---|---|---|---|---|---|---|
| ヤーレンズ | 0.1441 | [0.095, 0.198] | 0.1481 | 0.1466 | 0.5307 | [0.435, 0.631] | 0.0885 / 0.1653 / 0.1729 |
| 豪快キャプテン | 0.1301 | [0.087, 0.172] | 0.1288 | 0.1304 | 0.3533 | [0.246, 0.454] | 0.0728 / 0.1520 / 0.1578 |
| 真空ジェシカ | 0.1222 | [0.069, 0.218] | 0.1315 | 0.1244 | 0.5550 | [0.443, 0.696] | 0.0756 / 0.1392 / 0.1457 |
| ミキ | 0.1071 | [0.072, 0.151] | 0.1087 | 0.1074 | 0.3468 | [0.245, 0.477] | 0.0595 / 0.1253 / 0.1313 |
| 空前メテオ | 0.0941 | [0.052, 0.132] | 0.0903 | 0.0930 | 0.2020 | [0.143, 0.251] | 0.0486 / 0.1107 / 0.1185 |
| しんみ | 0.0941 | [0.053, 0.126] | 0.0903 | 0.0930 | 0.2020 | [0.141, 0.250] | 0.0486 / 0.1107 / 0.1185 |
| アインシュタイン | 0.0941 | [0.050, 0.129] | 0.0903 | 0.0930 | 0.2020 | [0.140, 0.251] | 0.0486 / 0.1107 / 0.1185 |
| ジョックロック | 0.0817 | [0.059, 0.099] | 0.0796 | 0.0810 | 0.2252 | [0.170, 0.275] | 0.0427 / 0.0963 / 0.1019 |
| ダンビラムーチョ | 0.0817 | [0.061, 0.100] | 0.0796 | 0.0810 | 0.2252 | [0.172, 0.280] | 0.0427 / 0.0963 / 0.1019 |
| repechage act | 0.0508 | [0.033, 0.076] | 0.0529 | 0.0502 | 0.1578 | [0.103, 0.241] | 0.0264 / 0.0601 / 0.0633 |

Acts with identical features (the three first-time finalists, and the two acts with one earlier final and no previous final-round place) receive identical exact values. Their bootstrap intervals differ only by Monte Carlo error.

The final-three probabilities are highest for the two acts with the longest records of recent finals: 0.555 and 0.531. Each probability depends jointly on all features and on both stages; for the final three, the acts with no earlier final or no previous final-round place have lower fitted values, but for the winner the ordering is not monotone in the number of earlier finals (stage 2). The repechage slot receives the lowest values, because of $x_5$. The main model's winning probabilities lie between 0.051 and 0.144. The order among the top four depends on the stage-2 specification, as the variants show.

**Variants** (pre-draw winning probability; the final-three probabilities are as in the main model):

| act | main | `fr1` (leader only) | `none` (uniform among finalists) |
|---|---|---|---|
| 真空ジェシカ | 0.1222 | 0.1893 | 0.1850 |
| ヤーレンズ | 0.1441 | 0.1802 | 0.1769 |
| 豪快キャプテン | 0.1301 | 0.1172 | 0.1178 |
| ミキ | 0.1071 | 0.1150 | 0.1156 |
| ジョックロック, ダンビラムーチョ (each) | 0.0817 | 0.0739 | 0.0751 |
| 空前メテオ, しんみ, アインシュタイン (each) | 0.0941 | 0.0662 | 0.0673 |
| repechage act | 0.0508 | 0.0517 | 0.0526 |

In the main model, the negative stage-2 coefficient on $x_1$ lowers the winning probability of the acts with the most earlier finals relative to their final-three probability. That coefficient's interval includes zero, and dropping it reorders the top two.

**After the draw: position 1–3 versus 4–10** (main model; the other acts' positions averaged exactly). Because $x_6$ has two levels, positions 1, 2 and 3 give one value, and positions 4 to 10 give another.

| act | win, pos. 1–3 | win, pos. 4–10 | final three, pos. 1–3 | final three, pos. 4–10 |
|---|---|---|---|---|
| ヤーレンズ | 0.0913 | 0.1668 | 0.3453 | 0.6101 |
| 豪快キャプテン | 0.0754 | 0.1535 | 0.2073 | 0.4159 |
| 真空ジェシカ | 0.0782 | 0.1410 | 0.3667 | 0.6357 |
| ミキ | 0.0618 | 0.1265 | 0.2028 | 0.4086 |
| 空前メテオ, しんみ, アインシュタイン (each) | 0.0509 | 0.1126 | 0.1098 | 0.2415 |
| ジョックロック, ダンビラムーチョ (each) | 0.0446 | 0.0976 | 0.1238 | 0.2687 |
| repechage act | 0.0271 | 0.0610 | 0.0850 | 0.1890 |

For a position in 4–10 the fitted conditional winning probability is 1.80–2.25 times that for a position in 1–3. This is a fitted association in past contests, not an estimate of a causal effect of position. Averaged over the bootstrap fits, the ratios are similar, for example 0.0974 against 0.1699 for the first row.

**Which orders favour an act.** An act's own position dominates. With the act in positions 4–10, having any single other act in positions 1–3 changes its winning probability by at most 0.003. The most favourable class for an act places it in 4–10 and puts acts with high stage-1 utility in 1–3. The least favourable places it in 1–3 together with acts of low stage-1 utility, which leaves the acts with high stage-1 utility in 4–10. For example, the first row of the table above ranges from 0.0885 to 0.1729 over the 120 classes.

**Two examples of partial draws** (main model, exact):

- If the repechage act is drawn first (362,880 completions), the winning probabilities include 0.1475, 0.1335 and 0.1249 for the top three of the pre-draw table, and 0.0271 for the repechage act.
- If the first three positions go to ヤーレンズ, しんみ and 真空ジェシカ in that order (5,040 completions), then 豪快キャプテン has 0.1566 and ミキ 0.1277. ヤーレンズ has 0.0913, 真空ジェシカ 0.0791 and しんみ 0.0530.

## 7. Scoring rule (registered before the final)

The following is fixed now. It was revised after the referee report (exception handling, input checks, precision and the frozen file were added); the primary metric and criterion are unchanged. Scoring uses `score_2026.py`, which is part of this commit.

**Frozen forecast.** F1 is the main model ($\sigma = 1$, stage 2 = leader + $x_1$, posterior-mode coefficients), averaged uniformly over the 120 early-slot sets, with the equally weighted nine-case repechage mixture. Its full-precision probabilities, and the conditional probability vectors for all 120 early-slot sets, are stored in `out/frozen_f1.json` (written by `score_2026.py --freeze`) and committed with this version. Rounded tables and bootstrap means are not scoring inputs.

**Forecasts scored.**

- (F1) The frozen pre-draw forecast. **Primary.**
- (F2) The frozen forecast for the realised early-slot set, i.e. conditional on the realised running order only (not on any scores or performances).
- (V) The variants `fr1` and `none`, pre-draw and conditional on the order.
- (U) The uniform forecast: 0.1 to win and 0.3 to reach the final round for every slot.

**Outcomes.** We use the organiser's first complete official results after the broadcast, and record the source. Qualification means actual advancement to the final round after the official tie-breaking. The input must list ten distinct registered slots in running order, exactly three distinct qualifiers and one official winner among them. The repechage winner is entered as the registered repechage slot; its features are not replaced.

**Metrics** (natural logarithms; $y_i = 1$ if slot $i$ qualified, $z_i = 1$ if it won; $p_i$, $w_i$ the forecast probabilities):

- (M1) $-\frac{1}{10} \sum_i \left[y_i \log p_i + (1-y_i)\log(1-p_i)\right]$, over all ten slots.
- (M2) $\frac{1}{10} \sum_i (p_i - y_i)^2$.
- (M3) $-\log w_{\text{winner}}$.
- (M4) $\sum_i (w_i - z_i)^2$.

**Primary criterion.** Success if and only if the unrounded M1 of F1 is **strictly** smaller than $-(0.3 \ln 0.3 + 0.7 \ln 0.7) = 0.610864302\ldots$, the M1 of U. Equality is failure. Everything else is secondary.

**Exceptions.** Cancellation of the final; withdrawal or substitution of an act other than through the designated repechage slot; a change of the registered field, of the number of acts or finalists, or of the draw rules; or an official tie for the final round that is left unresolved: in any of these cases the registered test is **not evaluable**. Forecasts are not renormalised or substituted, and any adapted analysis is reported separately as exploratory.

**Secondary (reported, not used for the verdict).** M2–M4 for F1; all four metrics for F2 and for the variants; whether the winner is among the slots with the two highest F1 winning probabilities (all slots tied at the second-highest value included).

**What the validation says about the criterion.** In the historical validations of Section 4.2, the pre-draw final-three log loss was lower than uniform in 14 of 20 editions (rolling origin) and 15 of 21 (leave-one-out). These exploratory counts do not estimate the probability that the 2026 criterion is met, and a failure in one contest would not contradict them. For the winner metrics we expect no advantage over U.

**Reporting.** The results will be added as version 2, in an added section. The forecast sections of version 1 will not be edited. If an error is found in the code or the data, version 2 will report it and its effect, and the scored forecast will remain the frozen one.

Note that the binary log loss and Brier score are proper for each act's qualification probability (the marginals), not for the joint distribution over qualifying sets, and that the success/failure indicator is not itself a proper scoring rule.

## 8. Limitations

- **What is not in the model.** The quality of this year's material, performance on the day, and the panel's preferences are not modelled. Neither is any information from this year's preliminary rounds. These are plausibly the main determinants of the outcome. The model measures only what the public record of past finals carries.
- **Small sample and dependence.** There are 21 contests, 199 appearances and 62 final-round places. The standard errors in Section 4 are large compared with the effects and assume independent contests, which does not hold exactly (recurring acts, overlapping training sets). The bootstrap intervals for the 2026 forecasts are wide.
- **Feature selection used the data.** The two features that carry most of the signal were chosen from counts in the same contests (Section 3). The validated gain for the final round is therefore optimistic, also under rolling origin. The registered test in Section 7 is the first check on data not used in any choice.
- **Heterogeneous contests.** The panel size, scoring range, number of acts and the rule for setting the order changed over the years. The model ignores these differences, apart from $x_5$ and the position feature. Route and position are confounded in 2002–2016.
- **The repechage slot** is treated as an average of the repechage acts of 2017–2025, whoever wins the repechage. Once the act is known, its own record could be used instead. We do not do this, to keep the forecast fixed.
- **Running order** enters only as "positions 1–3 or not". The companion paper's counts suggest finer structure, but there are too few data to estimate it.
- **The 2026 field** was confirmed from two news reports whose text was retrieved (Crank-in! Trend, published 2026-12-04; an ORICON article republished by excite, 2026-12-12) and from the Japanese Wikipedia page of the 2026 edition; they agree with one another and, for the appearance counts, with our records. We have not archived dated copies of them. The ten-act format and the panel size were read from the official announcement page as shown to us (dated 2026-12-12).

## 9. Related work

**Ranking models.** The Plackett–Luce model for rankings (Plackett 1975; Luce 1959) and the conditional logit for a single choice from a set (McFadden 1974) are the standard tools for this kind of data. We use them in their simplest form.

**Scoring forecasts.** Probability forecasts are compared with proper scoring rules. Our metrics, the log loss and the Brier score (Brier 1950), are strictly proper for the probabilities they score; see Gneiting and Raftery (2007). Applied act by act, they score the marginal qualification probabilities, not the joint distribution of the qualifying set.

**Order effects in judged contests.** In judged contests, a later position has been associated with higher scores. Bruine de Bruin (2005) reports this for the Eurovision Song Contest and for figure skating. Antipov and Pokryshevskaya (2017) examine order effects in the results of two song contests, Eurovision and New Wave. Our position feature is a coarse version of the same pattern, estimated on this contest alone.

**Companion paper.** AMR-2026-007 studies the first-round scores of the same contest from the point of view of sequential scoring, and documents the data used here (§11). The count of 10 passes in 60 for positions 1–3 is taken from its §11.4.

We did not search the literature systematically for forecasts of entertainment contests, and we make no claim about the position of this work in it.

**References**

- Antipov, E. A. and Pokryshevskaya, E. B. (2017). Order effects in the results of song contests: evidence from the Eurovision and the New Wave. *Judgment and Decision Making* 12(4), 415–419.
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review* 78(1), 1–3.
- Bruine de Bruin, W. (2005). Save the last dance for me: unwanted serial position effects in jury evaluations. *Acta Psychologica* 118, 245–260.
- Gneiting, T. and Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association* 102(477), 359–378.
- Luce, R. D. (1959). *Individual Choice Behavior: A Theoretical Analysis*. Wiley.
- McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (ed.), *Frontiers in Econometrics*, pp. 105–142. Academic Press.
- Plackett, R. L. (1975). The analysis of permutations. *Journal of the Royal Statistical Society, Series C (Applied Statistics)* 24(2), 193–202.
- AMR-2026-007. Scoring without revision: order-preserving integer labels for items arriving in random order. Version 2, 2026-12-19.

## 10. Results (added in version 2, 2026-12-21)

This section applies the rule of Section 7 to the final of 2026-12-20. Nothing in Sections 1–9 or in `out/frozen_f1.json` was changed.

**Source.** The first-round scores, the three finalists and the votes of the final round were read from the organiser's official site (https://www.m-1gp.com/, the results data file `2026/final/json/final_control.json`, retrieved 2026-12-21 about 09:30 JST; SHA-256 of the retrieved file `c5549630…a7238d`, full digest in `scripts/forecast/results_2026/README.md`). The official results table lists the acts by place and does not print the running order. The running order used below is that of a secondary tabulation (https://delaymania.com/202612/entame/m1-2026/); it agrees with the numbering of the official video list of the ten first-round performances on the same site, and its 90 scores and 27 final votes agree cell by cell with the official file. The running order enters only the secondary forecasts that condition on the order (F2 and the conditional variants); the primary verdict does not depend on it.

**Evaluability.** None of the registered exceptions applies: the final was held with the nine registered acts and one repechage act, three acts advanced, and one winner was announced. The winner of the repechage is scored as the registered repechage slot.

**Outcome.** Running order and the frozen pre-draw forecast F1:

| position | slot | F1 final three | reached the final three | contribution to M1 ($-\log$ of the probability given to what happened) | F1 win |
|---|---|---|---|---|---|
| 1 | 空前メテオ | 0.2020 | no | 0.2256 | 0.0941 |
| 2 | しんみ | 0.2020 | no | 0.2256 | 0.0941 |
| 3 | 真空ジェシカ | 0.5550 | yes | 0.5888 | 0.1222 |
| 4 | アインシュタイン | 0.2020 | no | 0.2256 | 0.0941 |
| 5 | ジョックロック | 0.2252 | no | 0.2552 | 0.0817 |
| 6 | ミキ | 0.3468 | no | 0.4259 | 0.1071 |
| 7 | 豪快キャプテン | 0.3533 | yes | 1.0404 | 0.1301 |
| 8 | ダンビラムーチョ | 0.2252 | no | 0.2552 | 0.0817 |
| 9 | ヤーレンズ | 0.5307 | no | 0.7565 | 0.1441 |
| 10 | repechage act | 0.1578 | yes | 1.8464 | 0.0508 |

The winner was 豪快キャプテン (third in the first round; 6 of the 9 votes in the final round).

**Scores** (output of `score_2026.py`, stored in `scripts/forecast/results_2026/score_2026.txt`; lower is better in every column):

| forecast | M1 final-three log loss | M2 final-three Brier | M3 winner log loss | M4 winner Brier |
|---|---|---|---|---|
| U, uniform | 0.6108643021 | 0.210000 | 2.302585 | 0.900000 |
| **F1, main, pre-draw (frozen; primary)** | **0.5845143082** | 0.195125 | 2.039372 | 0.846369 |
| F2, main, given the drawn order (frozen) | 0.6197316140 | 0.218657 | 1.863974 | 0.805117 |
| `fr1`, pre-draw | 0.5845143082 | 0.195125 | 2.143492 | 0.887567 |
| `fr1`, given the drawn order | 0.6197316140 | 0.218657 | 1.966168 | 0.846065 |
| `none`, pre-draw | 0.5845143082 | 0.195125 | 2.139003 | 0.884845 |
| `none`, given the drawn order | 0.6197316140 | 0.218657 | 1.966807 | 0.844529 |

**Primary verdict.** The unrounded M1 of F1 is 0.584514308163, strictly below the threshold 0.610864302055. By the registered criterion the result is a **success**. The margin is 0.0264 nats per slot. The script's check recomputes the forecast from the data and finds a maximal difference of 0 from the frozen file.

**Secondary results.**

- *Winner, pre-draw.* The winner had the second-highest F1 winning probability, 0.1301 (uniform: 0.1). M3 and M4 of F1 are below those of U. The registered diagnostic (winner among the slots with the two highest F1 winning probabilities) is true. Under the variants `fr1` and `none` the winner had the third-highest pre-draw probability (0.1172 and 0.1178).
- *Given the drawn order.* F2 scores worse than U on the final-three metrics (M1 0.6197 against 0.6109; M2 0.2187 against 0.2100) and better than U and than F1 on the winner metrics (winner's probability 0.1551). Conditioning on the order lowered the final-three probability of the three acts drawn into positions 1–3, and one of them advanced (0.3581 after conditioning, against 0.5550 before); it raised the probabilities of the seven others, of which five did not advance.
- *Where the loss of F1 comes from.* The three largest contributions to M1 are the repechage slot (advanced; probability 0.1578), the winner's slot (advanced; 0.3533) and the slot with the second-highest final-three probability (did not advance; 0.5307). The two slots with the highest final-three probabilities account for one advancing act between them.
- *The two features of Section 1, item 3.* One of the three acts in positions 1–3 advanced. The repechage act advanced; in 2017–2025 none of nine had.

**Reading.** The verdict concerns one contest and ten dependent binary outcomes. Section 7 stated in advance that the historical counts do not give the probability of meeting the criterion, and we add no such estimate now; a success in one contest does not show that the model's features carry information in general, just as a failure would not have shown the opposite. Version 1 expected no advantage over U for the winner metrics; in this contest F1 scored better than U on both, which is one observation and does not change the validation results of Section 4. The comparison of F1 with F2 goes in opposite directions for the final-three and the winner metrics, so this contest gives no clear indication about the value of conditioning on the draw. We found no error in the code or the data of version 1.

**Files.** `scripts/forecast/results_2026/README.md` gives the command, the inputs and the digests; `score_2026.txt` is the unedited output.

## Reproducibility

Python 3 with numpy 2.0.2. In the public repository the scripts and their outputs are in `scripts/forecast/` (outputs in `scripts/forecast/out/`), the data in `data/` (`m1_acts.csv`, from the companion data set), and the referee report in `reviews/ANS-287-codex-forecast.md`. The scripts look for the data at `../../data/m1_acts.csv` relative to themselves, or at the path in the environment variable `M1_DATA`. Commands, run from `scripts/forecast/`:

| command | output | content |
|---|---|---|
| `python3 cv_exact.py` | `out/cv_exact.txt` | Section 4.1 tables, calibration |
| `python3 ablation.py` | `out/ablation.txt` | feature-drop table |
| `python3 rolling.py` | `out/rolling.txt` | Section 4.2 (rolling origin, pre-draw) |
| `python3 exact.py --boot 200 --verify` (and `--s2 fr1`, `--s2 none`) | `out/exact_full.txt`, `out/exact_fr1.txt`, `out/exact_none.txt` | Section 6 exact tables; brute-force check over $10!$ orders |
| `python3 theorem_check.py` | `out/theorem_check.txt` | numerical check of Proposition 2 |
| `python3 predict.py --s2 full --boot 200 --sims 20000` (and `fr1`, `none`) | `out/predict_*.txt` | coefficient table; bootstrap 90% intervals (simulation-based) |
| `python3 exact.py --prefix "act1,act2,..."` | — | forecast conditional on a partial draw |
| `python3 score_2026.py --freeze` | `out/frozen_f1.json` | frozen F1 forecast (Section 7) |
| `python3 score_2026.py --order ... --final3 ... --winner ... --source ...` | — | registered scoring (Section 7) |

The seed is 20261219. All numbers in this paper were copied from these outputs. The cross-validation figures in `predict.py` use simulation and differ from the exact figures of `cv_exact.py` in the third decimal place. The paper uses the exact ones. The referee's independent recomputation agreed with the cross-validation, ablation, calibration and pre-draw forecast tables at the printed precision (report ANS-287); the bootstrap means and the simulation-based intervals were not independently regenerated.
