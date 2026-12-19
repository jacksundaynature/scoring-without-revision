# Who advances, and how robustly? Selection rules, panel designs and running orders in a model of sequential scoring, with data from a televised contest

2026-12-19 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). Each section was refereed once by a second AI system (OpenAI Codex): §§3, 4 and 6 in report ANS-289, §§5, 7 and 8 in ANS-290, §9 in ANS-291, §10 in ANS-292. The referee reproduced the numbers independently (own implementations; for §7 from the published three-decimal parameters and a different seed; for §10 with its own decomposition and estimation code). Every section was revised after its report and has not been refereed again. **No human has checked any proof or computation.** We do not claim novelty for any statement: where we say that we found no earlier treatment, this refers only to the literature we checked (§12). Everything in Part II is a property of mathematical models. Part I describes published scores. Nothing in this paper is a claim about how any real judge behaves, about any real performer, or about how any real contest is or should be run, and no rule, design or procedure is recommended. No judge or act is named. Labels: **[known]** with a source; **[proved]** a proof is given here; **[computed]** exact or deterministic computation; **[simulated]** Monte Carlo with a fixed seed and standard errors (SE). The model, the calibration and the data are documented in the companion paper AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order"; the forecasting paper on the same data is AMR-2026-009.

## Abstract

Judges score acts in sequence with irrevocable integer scores; the three highest totals advance to a final round decided by one vote per judge. We study who advances, and how robustly, in the scores of 21 contests and in a calibrated model. In the data, the act placed first in the first round won the final vote in 8 of 20 three-act contests (place 2: 9, place 3: 3); 2,124 triples contain 3 strict majority cycles and 23 cycles with draws, none among the top three; and over all weightings of the judges, 74 three-sets in 16 contests have every pair able to reach the final round together while the three cannot. In the model, replacing the 3rd–4th total by a judges' majority vote lowers accuracy without a position penalty; with a penalty on early positions, a vote on end-of-contest perceptions raises the exact-top-3 rate from 0.407 to 0.472 at J = 9, but rescoring every act after the last performance is more accurate than every vote rule there. With the number of scorings fixed, a panel that scores every act is the most accurate for two stated criteria under continuous scores, equal slopes and no position penalty; giving each judge at most three acts turns a penalty on each judge's own first three acts into a constant (exact top 3 0.522–0.537 against 0.413). On the permutohedron of running orders, block-constant penalties confine outcome changes to swaps across block boundaries; with a common value plus noise, majority cycles among three acts vanish at rate C/J. Over the symmetric group, a penalty on the first three positions is almost entirely first order (0.919 and 0.947 of the variance at n = 7 and 10), whereas under mechanisms that depend on neighbouring acts' types an act's own position misses 0.72–1.00 of the variance; a centred reversal of a predecessor effect has no own-position component.

## 1 Introduction

The first round studied here works as follows. Each act performs once, each judge gives it an integer score right after the performance and cannot revise it, and the three acts with the highest totals advance to a final round in which each judge casts one vote. The companion paper AMR-2026-007 describes the data (§11) and a model of sequential scoring with position effects, disclosure of other judges' scores and revision (§12). This paper collects later work on the same data and model. It asks eight questions; each answer below is a summary of the section named, under that section's assumptions and qualifications.

1. *How does the final vote relate to the first round?* (§3) The act placed first won 8 of 20 three-act finals, the act placed second 9 and the act placed third 3. Under a reference in which each place wins with equal chance, 8 or more wins has probability 0.34. A larger first-round lead goes with a larger final vote share, but the exploratory $p$-values (0.19 and 0.28) do not distinguish this from chance. When a judge's highest first-round score went to a single finalist, the judge voted for that act in 67 of 130 cases.
2. *How often do pairwise majorities form cycles in the published scores?* (§4) Rarely: 3 strict cycles and 23 cycles with draws among 2,124 triples, none among the top three places. Cycles are concentrated among triples whose totals lie within about one point per voter.
3. *Which sets of three acts could reach the final round if the judges' scores were weighted differently?* (§5) Over the whole weight simplex there are 74 three-sets in 16 contests whose three pairs can each pass together while the set cannot. Within weights at most twice the equal share, every such failure is explained by an act that always passes or by a pairwise dominance. The smallest relative change of the weights at which another set can come out on top (the radius $\delta^*$) is below 0.1 in four contests and above 1 in two.
4. *In the model, does a vote on the last finalist place, held when the 3rd–4th margin is small, reduce the effect of the running order?* (§6) Without a position penalty the vote lowers accuracy once votes are frequent; for one pair with equal slopes the sum is strictly more accurate than the majority (Proposition 6.3). With a penalty on early positions, a vote on perceptions removes the penalty from the pair decision and raises accuracy, while a vote on own scores removes it only under order-consistent scoring rules (Proposition 6.2). The full rescoring after the last act is more accurate than every vote rule in the penalised configurations.
5. *With a fixed number of scorings, should few judges see every act or many judges see some?* (§7) Under rule R0, equal slopes and no penalty, no allocation and no rule based on the observed scores improves on the panel that scores every act for the two criteria of Theorem 7.2. A penalty on each judge's own first three acts becomes a constant when each judge sees at most three acts; with four to nine acts per judge it is redistributed and can grow. With raw means, a penalty attached to the contest's running positions is not removed by any allocation.
6. *Which swaps of neighbouring acts can change the advancing set?* (§8) If the penalty is constant on consecutive blocks of positions, the outcome is constant on faces of the permutohedron and only swaps across block boundaries matter (a fraction $1/9$ for a step on the first three of ten positions); under monotone position effects every outcome class is connected. Under the rank-only rule HEAP-b and under disclosure (A), where scores depend on earlier acts, the simulated boundary shares are largest for early swaps and the classes break into many pieces.
7. *When do majority cycles among three acts vanish as the panel grows?* (§9) If every judge perceives a common value plus independent noise, cycles vanish exponentially for fixed distinct values and at rate $C/J$ unconditionally (Theorem 9.1). For heterogeneous judges the population relation decides: more judges remove cycles if it is transitive and strict, make them certain if it is cyclic, and population ties are a separate case (Theorem 9.2).
8. *How much of the order effect does an act's own running position explain?* (§10) In a Fourier decomposition over the symmetric group, the step penalty is almost entirely first order (0.919 of the variance at $n=7$, 0.947 at $n=10$), and own position alone misses 0.222 and 0.191. Under the type mechanisms of AMR-2026-007, §12.12, own position alone misses 0.72–1.00 and the additive first-order model 0.53–0.91. A centred reversal of a predecessor effect is invisible to tables by own position and by predecessor type (Proposition 10.7); this is a property of the centring, not of sign reversal as such.

Part I (§§3–5) describes the published scores. Part II (§§6–10) states properties of the model. Limitations are collected in §11 and related work in §12.

## 2 Model and data

*Data* (AMR-2026-007, §11). The data are the first-round scores of the finals of an annual televised contest, 2001–2010 and 2015–2025: 21 contests, 9 or 10 acts per contest, 5, 7 or 9 judges (in the first contest also three audience venues), and integer scores of at most 100. The running order was drawn by lot. The three highest totals advance (two in the first contest); on equal totals the act scored higher by more judges ranks higher. In the final round each judge casts one vote for one finalist; first-round scores are not carried over. The judge-by-judge votes are part of the data. Sources and cross-checks are documented in AMR-2026-007, §11.1.

*Model* (AMR-2026-007, §12.2). $J$ judges score $n$ acts in a uniformly random running order. The act at position $k$ has quality $q_k\sim N(0,1)$, i.i.d. Judge $j$ perceives $x_{jk}=q_k+\tau c_k+\delta d+\sigma e_{jk}$, where $c_k$ is act-level common noise shared by all judges (weight $\tau$), $d$ a field level shared by everything (weight $\delta$), and $e_{jk}$ independent noise (weight $\sigma$); all draws are standard normal. Judge $j$ has a level $L_j$ (judge-level SD $\beta$) and a slope $\kappa_j=\kappa e^{\omega\nu_j}$; its target is $t_{jk}=L_j+o_{jk}+g_{jk}\kappa_jz_{jk}-p_k$ with $z_{jk}=x_{jk}/s_0$ and $s_0^2=1+\tau^2+\sigma^2+\delta^2$ (without learning). The *position penalty* $p_k$ ("low start") is subtracted from the target; the step penalty is $p_k=\eta\,\mathbf 1[k\le3]$ points. Scores are integers in $80..99$.

- **R0**: the score is the target itself (continuous, no rounding or clipping). **R1**: the target rounded and clipped.
- **R3**: the target rounded and clipped to the interval that keeps the judge's scores consistent with the order of its earlier perceptions; perceptions within $\theta$ of each other need only be weakly ordered.
- **HEAP-b**: a rank-only rule that places each act between the judge's earlier scores for the neighbouring perceptions; it does not use the target.

*Disclosure.* In regime (N) judges never see each other's scores ($o=0$, $g=1$). In regime (A) all scores of an act are shown after it has been scored, and each judge corrects its later level (and, with "spread", its scale) toward the panel with strength $\lambda$. *Revision* (AMR-2026-007, §12.6): after the last act each judge may rescore every act (V1) or move each score by at most 1 or 2 points (VK1, VK2).

*Measures.* $T_k=\sum_js_{jk}+0.5u_k$, with $u_k$ uniform, breaks ties at random; the three largest advance. $\Pi(k)$ is the probability that the act at position $k$ advances. With $P_r(k)$ the probability that the act of true rank $r$ advances when it is at position $k$, $D_r=P_r(10)-P_r(1)$ and $D_{\rm adv}=\frac12(D_3+D_4)$: a positive $D_{\rm adv}$ means that acts near the cut advance more often from the last position than from the first. "Exact top 3" is the probability that the selected set is the true top three.

*Calibration* (AMR-2026-007, §12.3). The *base* set is fitted to the scores of 2017–2025 under R3 ($\kappa=2.654$, $\sigma=0.833$, $\beta=1.019$, $\omega=0.256$, $\theta=0.112$, $\tau=\delta=0$); the *anchor* set refits the model with a low start of $\eta=1.5$. The step penalties used below ($\eta=1.5$ under R1, $\eta=2$ under R3 with $\theta=0.5$) are those of AMR-2026-007, §12.11. Penalty sizes are assumptions, not estimates. In §8, $\Pi_n$ and $\Pi(p)$ denote polytopes, not advancement probabilities.

# Part I. Data

## 3 The final round and the first round

After the first round, the top three acts (two in the first contest) perform a second piece. Each judge then casts one vote, and the act with the most votes wins. First-round scores are not carried over; on equal votes the better first-round place wins (`data/rules.md`). This section compares the winner with the other finalists of the same contest. Every number is copied from `outputs/data/final_summary.md` (script `scripts/data/finalround.py`). It is descriptive. There are only 21 contests, so the power to detect any relation is low. The few $p$-values are exploratory and were not fixed in advance. Permutation ranges are reference distributions, not confidence intervals. Acts are referred to by their first-round place, and no act or judge is named.

**Data and conventions.** Votes are recorded judge by judge in every contest: 151 judge-years, 446 vote cells, one vote per judge. In the first contest only the seven judges voted; the audience venues did not. First-round places follow the official rule: the total first, then the number of judges who scored one act above the other. Among the finalists, no two places remain tied after both steps. In the final round, no contest had two acts level on the most votes, so the tie rule was never needed to determine the winner. It was applied to lower places: in 5 contests the two acts other than the winner received equal votes, and in all 5 the recorded final placings put the act with the better first-round place second. We use two definitions of a first appearance, both limited to the contests in these data. An act *appears for the first time in the first round* if no earlier contest had it among the first-round acts. An act *reaches the final round for the first time* if no earlier contest had it among the finalists.

### 3.1 First-round place and winning

**Table 3.1.** Winners by first-round place, 2002–2025 (20 contests with three finalists).

| first-round place | contests | wins | mean vote share | range of vote share |
|---|---|---|---|---|
| 1 | 20 | 8 | 0.381 | 0.000–1.000 |
| 2 | 20 | 9 | 0.408 | 0.000–1.000 |
| 3 | 20 | 3 | 0.211 | 0.000–0.857 |

As a reference we assume that each of the three places wins with equal chance in every contest, independently. This is an assumption of the reference, not a consequence of judges ignoring first-round place. Under it, each place would win about $20/3\approx6.7$ times. The act placed first won 8 times, and 8 or more wins has probability 0.34 under the reference (exact binomial, exploratory). The act placed second won 9 times and the act placed third 3 times. In the first contest, with two finalists, the act placed first won by 6 votes to 1. Two contests had unanimous votes, and in 7 the winner led the runner-up by a single vote.

**Final-round running order.** The order of the final round was set in three ways (`data/rules.md`):

- redrawn by lot in the first four contests;
- fixed in two contests, with the act placed third first and the act placed first last;
- otherwise chosen by the finalists in order of first-round place, the act placed first choosing first.

In the 15 contests where the act placed first chose, it performed last 14 times and second once. Over the 20 three-act contests, the winner performed first 4 times, second 7 times and third 9 times. Under the choosing rule, last position goes with first place by design, so these counts cannot separate the effect of performing last from that of first-round strength.

### 3.2 First-round margin and the final vote

Let $g_{12}$ be the first-round gap in totals between the first and second places, and $g_{13}$ between the first and third, both divided by the number of score columns. Over the 20 contests, the Spearman correlation between $g_{12}$ and the first-placed act's final vote share is 0.304. A reference that permutes vote shares across contests (20,000 permutations) gives two-sided $p=0.19$. For $g_{13}$ the correlation is 0.249, $p=0.28$. Both are exploratory.

**Table 3.2.** The first-placed act's final result by its first-round lead over second place.

| $g_{12}$ per column | contests | first-placed act won | mean vote share of the first-placed act |
|---|---|---|---|
| $\le 1$ | 11 | 4 | 0.298 |
| $(1, 2]$ | 5 | 1 | 0.324 |
| $> 2$ | 4 | 3 | 0.679 |

The raw gaps $g_{12}$ range from 0 to 34 points (median 9), and $g_{13}$ from 5 to 54. In the four contests where the first-placed act led by more than two points per judge, it won three times. In the eleven contests with a lead of at most one point per judge, it won four times. The direction is that a larger first-round lead goes with a larger final vote share. The numbers are small, and the exploratory $p$-values do not distinguish this from chance.

### 3.3 Do judges vote for their own first-round favourite?

For each judge we take the finalists in the order of that judge's own first-round scores and compare it with the judge's final vote.

- In 130 of 151 judge-years a single finalist received the judge's highest first-round score. In 67 of these 130 (0.515), the judge voted for that act in the final. If each of these judges chose uniformly among the finalists of the contest, the expected share would be 0.339744: one third in the three-act contests and one half in the 5 of the 130 cases from the first contest, which had two finalists.
- By the first-round place of that favourite: when it was the act placed first, the judge voted for it in 43 of 90 cases; when second, 20 of 32; when third, 4 of 8.
- In the other 21 judge-years, two or more finalists shared the judge's highest first-round score. In 19 of these the vote went to one of the tied acts, and in 2 it went elsewhere. In 8 of the 21 it went to the tied act with the better first-round place.

The final round is a new performance, so a judge's final vote need not follow that judge's first-round scores. About half the votes do. The data show only that the other votes differ from the judge's first-round order. They do not identify whether the difference reflects new information, what caused it, or its quality.

**Agreement within the panel.** For each contest we measure the panel's first-round agreement on the finalists in two ways:

- the share of judges whose own highest score went to the act placed first;
- Kendall's $W$ over the finalists, with averaged ranks for ties and the usual tie correction.

**Table 3.3.** First-round agreement and the final vote, by contest. Votes are listed in the order of first, second and third first-round place.

| year | judges whose top was the first-placed act | Kendall's $W$ | mean between-judge s.d. | votes | unanimous | winner's lead in votes |
|---|---|---|---|---|---|---|
| 2001 | 3/7 | 0.029 | 9.60 | 6, 1 | no | 5 |
| 2002 | 3/7 | 0.500 | 7.35 | 2, 5, 0 | no | 3 |
| 2003 | 4/7 | 0.683 | 3.27 | 4, 3, 0 | no | 1 |
| 2004 | 7/7 | 0.799 | 2.10 | 6, 1, 0 | no | 5 |
| 2005 | 3/7 | 0.533 | 2.97 | 4, 0, 3 | no | 1 |
| 2006 | 6/7 | 0.831 | 2.58 | 7, 0, 0 | yes | 7 |
| 2007 | 3/7 | 0.086 | 3.69 | 4, 1, 2 | no | 2 |
| 2008 | 4/7 | 0.185 | 2.31 | 2, 5, 0 | no | 3 |
| 2009 | 6/7 | 0.738 | 3.30 | 0, 7, 0 | yes | 7 |
| 2010 | 4/7 | 0.640 | 2.32 | 0, 4, 3 | no | 1 |
| 2015 | 6/9 | 0.198 | 2.22 | 1, 6, 2 | no | 4 |
| 2016 | 3/5 | 0.278 | 1.84 | 3, 1, 1 | no | 2 |
| 2017 | 2/7 | 0.115 | 1.40 | 3, 0, 4 | no | 1 |
| 2018 | 3/7 | 0.236 | 2.46 | 4, 3, 0 | no | 1 |
| 2019 | 7/7 | 0.799 | 1.09 | 6, 1, 0 | no | 5 |
| 2020 | 3/7 | 0.115 | 1.72 | 2, 3, 2 | no | 1 |
| 2021 | 5/7 | 0.368 | 1.66 | 1, 5, 1 | no | 4 |
| 2022 | 5/7 | 0.245 | 1.69 | 1, 0, 6 | no | 5 |
| 2023 | 2/7 | 0.191 | 2.00 | 0, 3, 4 | no | 1 |
| 2024 | 5/9 | 0.129 | 1.77 | 3, 5, 1 | no | 2 |
| 2025 | 6/9 | 0.327 | 1.54 | 0, 8, 1 | no | 7 |

Over the 20 three-act contests the Spearman correlations are:

- 0.483 between $W$ and the winner's lead in votes as a share of the votes;
- 0.255 between $W$ and the first-placed act's vote share;
- 0.084 between the between-judge standard deviation and that share;
- 0.145 between the share of judges who scored the first-placed act highest and that act's vote share.

These correlations are descriptive. In the first, contests whose panel agreed more in the first round tended to have a wider final-vote lead. The others are weak. Even where every judge scored the first-placed act highest, the final vote was not unanimous.

### 3.4 The winner and the other finalists

- **First-round total.** The winner's first-round total minus the mean of the other two finalists ranges from −9.5 to +36.5 points. It is negative in 9 of 20 contests: in those, the winner had scored below the average of the other finalists in the first round.
- **First-round running position.** The winners' mean position is 6.15, and the other finalists' is 5.925. The winner had the latest first-round position of the three finalists in 5 of 20 contests, against one third, or about 6.7, for a random assignment.
- **First appearances.** Half the winners (10 of 20) appeared for the first time in the first round, against 12 of the 40 other finalists. Reaching the final round for the first time, the counts are 15 of 20 winners against 28 of the 40 other finalists. The first contest is excluded, since all its acts are first appearances under both definitions.
- **Repechage.** 2 of the 20 winners came through the repechage, against 6 of the 40 other finalists.

## 4 Pairwise majorities and cycles among three acts

AMR-2026-007, §11.5, reported that a Condorcet winner exists in 18 of the 21 contests and is always the act with the highest total. This section looks below the winner. It counts how often three acts form a cycle under pairwise majority (A beats B, B beats C, C beats A), how this depends on how close the three acts are and on the number of judges, and how the pairwise relation among the three finalists compares with the first-round total and the final vote. The Condorcet-winner counts repeat AMR-2026-007, §11.5 (`outputs/data/condorcet.csv`). The new tallies are the triple counts, the pairs where the total and the majority disagree, the analysis by closeness and by number of judges, and the comparison for the finalists. Every number is copied from `outputs/data/cycles_summary.md` (script `scripts/data/cycles.py`). The section is descriptive and exploratory. There are 21 contests, and no hypothesis test is added.

**Definitions.** For two acts $x$ and $y$ in one contest, we count the voters who scored $x$ higher and those who scored $y$ higher. A voter who gave both the same score abstains. If the two counts are equal, the pair is a draw. As in AMR-2026-007, §11.5, the voters are the columns of the first-round table. In the first contest these are seven judges and three audience venues; the seven judges alone are reported as a variant. A triple of acts is a **strict cycle** if each of the three pairwise majorities is strict and they go round. Write $M_{xy}$ for the number of voters who scored $x$ higher minus the number who scored $y$ higher, and let $R(x,y)$ hold when $M_{xy}\ge 0$ ("$x$ is not beaten by $y$"). A triple is a **cycle with draws** if it is not a strict cycle and some ordering $x,y,z$ of its acts has $R(x,y)$, $R(y,z)$ and not $R(x,z)$. An example is $x$ beating $y$ while both $y$–$z$ and $z$–$x$ are draws. A triple whose three pairs are all draws is not a cycle under this definition; there are none in the data. Places follow the official rule: total, then the judges' pairwise majority. Two adjacent pairs of places remain level after both steps: 4th–5th in 2017 and 5th–6th in 2020. The counts over the whole field do not use places. The top five places are the first five acts in the official order. In 2020 the 5th and 6th acts are level, and either choice of the fifth act gives the same counts. Among the finalists every place is resolved.

### 4.1 Cycles in the whole field

Over the 21 contests there are 2,124 triples of acts. Of these, 3 are strict cycles and 23 are cycles with draws. Strict cycles occur in 2 contests, and some cycle occurs in 10. No triple drawn from the top three places is a cycle of either kind. Within the top five places there is no strict cycle, and two contests have one cycle with draws each. If every act level with the fifth place is included, 2020 contributes six acts and one further cycle with draws, which contains both acts level at fifth; the total within the top places becomes three.

**Table 4.1.** Triples, cycles and pairwise disagreements with the total, by contest.

| year | acts | voters | triples | strict cycles | cycles with draws | Condorcet winner (place by total) | pairs where the majority reverses the total | pairs drawn on majority |
|---|---|---|---|---|---|---|---|---|
| 2001 | 10 | 10 | 120 | 0 | 1 | 1 | 2 | 1 |
| 2002 | 9 | 7 | 84 | 2 | 3 | — | 4 | 4 |
| 2003 | 9 | 7 | 84 | 0 | 1 | 1 | 0 | 1 |
| 2004 | 9 | 7 | 84 | 0 | 0 | 1 | 1 | 1 |
| 2005 | 9 | 7 | 84 | 0 | 1 | 1 | 0 | 2 |
| 2006 | 9 | 7 | 84 | 0 | 0 | 1 | 1 | 0 |
| 2007 | 9 | 7 | 84 | 0 | 0 | 1 | 0 | 2 |
| 2008 | 9 | 7 | 84 | 0 | 0 | 1 | 0 | 0 |
| 2009 | 9 | 7 | 84 | 0 | 0 | 1 | 1 | 0 |
| 2010 | 9 | 7 | 84 | 0 | 1 | 1 | 1 | 1 |
| 2015 | 9 | 9 | 84 | 0 | 0 | 1 | 3 | 1 |
| 2016 | 9 | 5 | 84 | 0 | 0 | 1 | 2 | 0 |
| 2017 | 10 | 7 | 120 | 0 | 0 | — | 1 | 3 |
| 2018 | 10 | 7 | 120 | 0 | 0 | 1 | 0 | 0 |
| 2019 | 10 | 7 | 120 | 0 | 0 | 1 | 0 | 1 |
| 2020 | 10 | 7 | 120 | 0 | 1 | — | 1 | 3 |
| 2021 | 10 | 7 | 120 | 0 | 2 | 1 | 2 | 3 |
| 2022 | 10 | 7 | 120 | 0 | 3 | 1 | 1 | 3 |
| 2023 | 10 | 7 | 120 | 0 | 0 | 1 | 0 | 1 |
| 2024 | 10 | 9 | 120 | 0 | 8 | 1 | 1 | 6 |
| 2025 | 10 | 9 | 120 | 1 | 2 | 1 | 1 | 3 |

In the three contests without a Condorcet winner, the first and second places by total are both weak Condorcet winners: each is beaten by no act, and the two draw with each other. Of the 846 pairs of acts, the pairwise majority goes against the order by total in 22 pairs, spread over 14 contests. The majority is a draw in 36 pairs. The total and the pairwise majority therefore agree on about 93% of pairs and contradict each other on about 3%. With only the seven judges in the first contest, that contest has no strict cycle and 3 cycles with draws among its 120 triples, instead of 0 and 1.

### 4.2 Cycles and closeness

We group the triples by the range of their totals (highest minus lowest, divided by the number of voters).

**Table 4.2.** Strict cycles and cycles with draws by the range of totals within the triple.

| range of totals per voter | triples | strict cycles | cycles with draws | share with either |
|---|---|---|---|---|
| ≤ 1 | 67 | 1 | 13 | 0.209 |
| (1, 2] | 175 | 1 | 6 | 0.040 |
| (2, 4] | 659 | 1 | 3 | 0.006 |
| (4, 8] | 779 | 0 | 1 | 0.001 |
| > 8 | 444 | 0 | 0 | 0.000 |

Cycles are concentrated among triples whose totals lie within about one point per voter. There, about one triple in five is a cycle of some kind, mostly with draws. Above two points per voter, cycles are rare: 5 of 1,882 triples. In these data, cycles are concentrated among triples with close totals. This is not a general necessity: three voters can produce a strict cycle among acts whose totals are far apart. Closeness is also far from sufficient here: 53 of the 67 closest triples are not cycles.

### 4.3 Cycles and the number of judges

For each contest we take every subset of $k$ judges, recount the pairwise majorities among all acts using only those judges, and average the share of cyclic triples over subsets and then over contests. The audience venues of the first contest are left out here.

**Table 4.3.** Share of triples that are cycles, by the number of judges $k$ in the subset.

| $k$ | contests | subsets | strict cycles | cycles with draws |
|---|---|---|---|---|
| 3 | 21 | 857 | 0.0028 | 0.0200 |
| 5 | 21 | 736 | 0.0018 | 0.0136 |
| 7 | 20 | 125 | 0.0015 | 0.0107 |
| 9 | 3 | 3 | 0.0028 | 0.0278 |

From three to seven judges, both shares fall in these data. This is an observation, not a general law of panel size, and the averages over subsets are dependent summaries of the same scores. The row for nine judges consists of only three contests with their full panels. Those contests are from 2015 on, when scores are closer together (AMR-2026-007, §11.2), so the row is not comparable with the others. By the size of the full panel, the strict and draw cycles are 0 and 0 of 84 triples with five judges (one contest), 2 and 15 of 1,716 with seven (17 contests), and 1 and 10 of 324 with nine (3 contests). The number of judges changed together with the period and the score distribution, so the data cannot separate their roles.

### 4.4 The three finalists

For the 20 contests with three finalists, we build the pairwise majorities among the finalists from the first-round scores and compare three things: the pairwise (Condorcet) winner among the three, the act placed first by total, and the winner of the final vote. The final vote gives one vote per judge for one act. It shows each judge's first choice but not the judge's ranking of the other two, so pairwise comparisons cannot be reconstructed from it. "The act supported in direct comparisons" here always means support in first-round scores.

- **No cycles.** Among the three finalists there is no cycle of either kind in any contest.
- **Pairwise winner and total.** A pairwise winner among the three exists in 17 contests, and in all 17 it is the act placed first by total. In the other 3 contests the first two places draw on the pairwise majority.
- **Final vote.** The winner of the final vote is the first-placed act in 8 contests. In those 8, all three criteria agree. In the other 12 the final vote went to the act placed second (9) or third (3), which the first-round pairwise majority did not rank above the first-placed act.

No first-round majority cycle was observed among the finalists, and the pairwise winner and the total agree whenever a pairwise winner exists. The final vote comes after a new performance and does not reveal complete rankings, so these data cannot diagnose final-round cycles or their causal role (§3).

## 5 Judge weights and the sets of acts that can reach the final round

The published total adds every score column with weight one. This section keeps every score fixed and changes only the weights of the columns. It asks which sets of three acts can come out on top under some weighting. In particular, it asks whether a contest contains three acts any two of which can reach the final round together, while no weighting puts all three there. Every number is copied from `outputs/data/weights_summary.md` (script `scripts/data/weights.py`). The section is a mathematical description of the published scores. A set is described as "passing under the weights $w$". No statement here concerns which acts ought to have passed. Acts are labelled #1 to #10 by their official first-round place. Columns are labelled J1, J2, … in the order of the data table, and V1–V3 for the audience venues of the first contest. No act or judge is named.

### 5.1 Definitions

Let act $a$ have score vector $s_a$, with one entry per score column, and let $J$ be the number of columns. A weight vector $w$ satisfies $w_j \ge 0$ and $\sum_j w_j = 1$, and the same $w$ is used for every act. A set $S$ of three acts **passes strictly** under $w$ if $w\cdot(s_a - s_b) > 0$ for every $a \in S$ and $b \notin S$. It **passes with ties allowed** if each of these values is $\ge 0$. The set $P_S$ of weights under which $S$ passes strictly is a relatively open convex polyhedral subset of the simplex. We use two kinds of weight region:

- the whole simplex ("full"), which includes weightings that give all the weight to a single column;
- the boxes $W_\delta = \{w : \sum_j w_j = 1,\ |w_j - 1/J| \le \delta/J\}$ for $\delta = 0.05, 0.1, 0.2, 0.3, 0.5, 1$. In $W_\delta$ each weight stays within a factor $1\pm\delta$ of equal weighting. For $\delta>1$, used only for the radius below, the lower bound $(1-\delta)/J$ is replaced by 0.

For each contest, region and three-set $S$, the program solves the linear programme $t^*(S) = \max t$ subject to $w\cdot(s_a - s_b) \ge t$ for all $a\in S$, $b\notin S$, with $w$ in the region. $S$ is realisable strictly if $t^*>0$, and with ties allowed if $t^*\ge 0$.

The simplex method runs in exact rational arithmetic. When $t^*>0$, the optimal $w$ is a witness and is checked exactly. When $t^*\le 0$, the dual solution gives non-negative multipliers $\lambda$ on the inequalities, summing to one. For these multipliers, the maximum of $\sum\lambda_{ab}\,w\cdot(s_a-s_b)$ over the region equals $t^*$. This is a Farkas-type certificate that no weighting does better. It is checked separately by an exact greedy maximisation over the region.

From the realisable sets we read off four things:

- the acts that **can pass** (in some realisable set);
- the acts that **always pass** (in every realisable set);
- the pairs that **can pass together** (both in some realisable set);
- the **Helly-type failures**: three-sets $T$ that are not realisable although each of the three pairs in $T$ can pass together.

Each failure is assigned to one class, in this order of precedence. It is *forced* if some act outside $T$ always passes. Otherwise it is *dominance* if some act $b$ outside $T$ and some act $a \in T$ satisfy $\max_w w\cdot(s_a-s_b)\le 0$ over the region ($<0$ when ties are allowed). Otherwise it is *combined*.

The first contest has seven judges and three audience venues, so it has ten columns, as in the published total. The program checks that the published totals equal the column sums. The seven judges alone are reported as a variant.

### 5.2 Why such failures are possible

Helly's theorem (Helly 1923) concerns intersections of convex sets. A pair $\{a,b\}$ can pass together on the union $\bigcup_{S\ni a,b} P_S$. This union is in general not convex, so the theorem gives no reason why three pairwise-compatible pairs should be jointly realisable. A small example with two columns and four acts shows this:

$s_1=(0,10)$, $s_2=(10,0)$, $s_3=(4,4)$, $s_4=(6,6)$.

Act 4 is in every realisable set, and each of $\{1,2,4\}$, $\{1,3,4\}$ and $\{2,3,4\}$ is realisable. So every pair inside $\{1,2,3\}$ can pass together, but $\{1,2,3\}$ cannot pass. Here the failure comes from an act that always passes.

A second mechanism is **pairwise dominance**. An act $b$ outside $T$ is not beaten by some act $a\in T$ anywhere in the region, that is, $\max_w w\cdot(s_a-s_b)\le 0$. Any failure explained by neither mechanism needs a certificate that combines several inequalities. A seeded search found one with three columns and six acts. Two non-degeneracy properties were checked: no two acts share a score vector, and no three-set has $t^*=0$ over the simplex. So every three-set is either realisable with a positive margin or excluded with a negative one. The scores are

$(5,8,1),\ (7,6,7),\ (8,7,3),\ (2,8,8),\ (9,0,8),\ (7,9,2)$.

The witnesses are:

- $\{2,5\}$ passes with $\{2,4,5\}$ under $w=(0,0,1)$;
- $\{2,6\}$ passes with $\{2,3,6\}$ under $w=(56/129,49/129,8/43)$;
- $\{5,6\}$ passes with $\{3,5,6\}$ under $w=(9/11,2/11,0)$.

$\{2,5,6\}$ is not realisable: $t^* = -11/149$. The certificate is

$\tfrac{21}{149}(s_5-s_3)+\tfrac{12}{149}(s_5-s_4)+\tfrac{116}{149}(s_6-s_3) = (-\tfrac{11}{149},-\tfrac{11}{149},-\tfrac{11}{149})$.

Every component is negative, so under any weighting at least one of these three comparisons goes against $T$. All three mechanisms can therefore occur, and the data are examined for each.

The sets that pass under some $w$ in the full simplex are the three-element subsets of $\{s_a\}$ that can be cut off by a hyperplane whose normal lies in the non-negative orthant. These are "$k$-sets" in the sense of Erdős, Lovász, Simmons and Straus (1973), with the normal direction restricted. The variation of outcomes as a weight vector moves over a simplex is the theme of Saari's geometric treatment of positional voting (Saari 1995). There the weights are on ranking positions, whereas here they are on judges. We did not find, in the literature we checked, a treatment of the Helly-type question posed here.

### 5.3 Results by contest

**Table 5.1.** Weightings and the sets of three acts, by contest. In the sets columns, "full" is the simplex and the numbers are $\delta$. In the Helly-type columns, the number in parentheses counts failures explained neither by an act that always passes nor by pairwise dominance.

| year | acts | columns | radius $\delta^*$ | realisable sets: full / 1 / 0.5 / 0.2 | can pass: full / 1 | always pass: full / 1 | Helly-type: full / 1 / 0.5 |
|---|---|---|---|---|---|---|---|
| 2001 | 10 | 10 | 0.448 | 15 / 8 / 4 / 1 | 7 / 6 | 0 / 0 | 8 (1) / 3 (0) / 1 |
| 2002 | 9 | 7 | 0.222 | 7 / 5 / 2 / 1 | 7 / 7 | 1 / 2 | 2 (0) / 0 (0) / 0 |
| 2003 | 9 | 7 | 0.381 | 3 / 3 / 2 / 1 | 5 / 5 | 2 / 2 | 0 (0) / 0 (0) / 0 |
| 2004 | 9 | 7 | 2.500 | 4 / 1 / 1 / 1 | 5 / 3 | 1 / 3 | 1 (0) / 0 (0) / 0 |
| 2005 | 9 | 7 | 0.318 | 5 / 3 / 2 / 1 | 6 / 5 | 1 / 2 | 1 (0) / 0 (0) / 0 |
| 2006 | 9 | 7 | 0.071 | 3 / 2 / 2 / 2 | 5 / 4 | 2 / 2 | 0 (0) / 0 (0) / 0 |
| 2007 | 9 | 7 | 2.231 | 7 / 1 / 1 / 1 | 5 / 3 | 0 / 3 | 3 (0) / 0 (0) / 0 |
| 2008 | 9 | 7 | 0.158 | 8 / 3 / 2 / 2 | 7 / 4 | 0 / 1 | 4 (4) / 1 (0) / 0 |
| 2009 | 9 | 7 | 0.389 | 4 / 2 / 2 / 1 | 6 / 4 | 1 / 2 | 0 (0) / 0 (0) / 0 |
| 2010 | 9 | 7 | 0.789 | 5 / 3 / 1 / 1 | 7 / 5 | 2 / 2 | 0 (0) / 0 (0) / 0 |
| 2015 | 9 | 9 | 0.077 | 21 / 8 / 3 / 2 | 9 / 6 | 0 / 0 | 11 (5) / 3 (0) / 0 |
| 2016 | 9 | 5 | 1.000 | 5 / 1 / 1 / 1 | 7 / 3 | 2 / 3 | 0 (0) / 0 (0) / 0 |
| 2017 | 10 | 7 | 0.278 | 13 / 7 / 3 / 1 | 6 / 6 | 0 / 1 | 7 (7) / 4 (0) / 0 |
| 2018 | 10 | 7 | 0.370 | 5 / 3 / 2 / 1 | 6 / 5 | 0 / 2 | 1 (0) / 0 (0) / 0 |
| 2019 | 10 | 7 | 0.118 | 5 / 3 / 3 / 2 | 6 / 5 | 1 / 2 | 1 (0) / 0 (0) / 0 |
| 2020 | 10 | 7 | 0.400 | 14 / 8 / 4 / 1 | 8 / 6 | 0 / 1 | 1 (0) / 5 (0) / 1 |
| 2021 | 10 | 7 | 0.400 | 16 / 6 / 2 / 1 | 9 / 5 | 0 / 1 | 12 (0) / 4 (0) / 0 |
| 2022 | 10 | 7 | 0.643 | 15 / 6 / 1 / 1 | 8 / 6 | 0 / 1 | 8 (5) / 2 (0) / 0 |
| 2023 | 10 | 7 | 0.375 | 11 / 4 / 3 / 1 | 8 / 5 | 0 / 1 | 4 (0) / 1 (0) / 0 |
| 2024 | 10 | 9 | 0.067 | 12 / 5 / 3 / 3 | 7 / 5 | 0 / 1 | 2 (1) / 2 (0) / 1 |
| 2025 | 10 | 9 | 0.067 | 12 / 4 / 4 / 3 | 6 / 6 | 0 / 2 | 8 (8) / 0 (0) / 0 |

**The radius $\delta^*$.** $\delta^*$ is the smallest $\delta$ at which a set other than the published top three becomes realisable in $W_\delta$, at first only with a tie. For $a$ in the top three and $b$ outside, let $d=s_a-s_b$ and $f_d(\delta)=\min_{w\in W_\delta} d\cdot w$. Then $\delta^*$ is the smallest $\delta$ with $f_d(\delta)\le 0$ for some such pair. For $\delta\le 1$, $f_d(\delta) = (\sum_j d_j - \delta\,h(d))/J$, where $h(d)$ is the sum of the $\lfloor J/2\rfloor$ largest entries of $d$ minus the sum of the $\lfloor J/2\rfloor$ smallest. So a radius of at most 1 equals $\min_{a,b} \sum_j d_j / h(d)$. Above 1 the lower bounds are 0 and this closed form no longer applies. Write $d_{(1)}\le\dots\le d_{(J)}$, $u=(1+\delta)/J$ and $m=\lfloor 1/u\rfloor$. Then $f_d(\delta) = u\sum_{i\le m} d_{(i)} + (1-mu)\,d_{(m+1)}$, which is linear between consecutive breakpoints $\delta = J/m-1$. The program finds the first root exactly. The two radii above 1 are $5/2$ and $29/13$. They were also checked by solving the LPs at $\delta^*\mp 1/100$. For every contest and every $\delta$ on the grid, the LP results agree with $\delta^*$: one realisable set below it, more than one above. At $\delta^*$ itself the only change is a tie, as in the contest with $\delta^*=1$. The radius is below 0.1 in four contests and above 1 in two.

**Helly-type failures.**

**Table 5.2.** Helly-type failures over the 21 contests, by weight region (strict passing).

| region | failures | contests | always-pass act outside $T$ | pairwise dominance | neither | realisable sets | contests with one set |
|---|---|---|---|---|---|---|---|
| full | 74 | 16 | 5 | 38 | 31 | 190 | 0 |
| $\delta=1$ | 25 | 9 | 19 | 6 | 0 | 86 | 3 |
| $\delta=0.5$ | 3 | 3 | 3 | 0 | 0 | 48 | 5 |
| $\delta=0.3$ | 1 | 1 | 1 | 0 | 0 | 32 | 13 |
| $\delta=0.2$ | 1 | 1 | 1 | 0 | 0 | 29 | 15 |
| $\delta=0.1$ | 0 | 0 | 0 | 0 | 0 | 25 | 17 |
| $\delta=0.05$ | 0 | 0 | 0 | 0 | 0 | 21 | 21 |

The answer to the question is yes. Over the whole simplex, 74 three-sets in 16 contests are Helly-type failures. 31 of them, in 7 contests, are explained neither by an act that always passes nor by pairwise dominance; their certificates combine several comparisons. Each of the 112 failures in `outputs/data/weights_helly.csv`, including those of the judges-only variant, comes with a witness weighting for each pair and a certificate for the triple, all checked exactly.

The combined kind occurs only in the full simplex. Within $W_1$, where no column exceeds twice its equal share, all 25 failures are explained by an act that always passes (19) or by pairwise dominance (6). Within $W_{0.5}$ and narrower boxes, every failure has an act outside $T$ that always passes. At $\delta=0.1$ and $0.05$ there are none. With ties allowed, the counts are 90 failures in the full simplex (forced / dominance / combined: 6 / 37 / 47) and 26 for $\delta=1$ (20 / 6 / 0). There are also 4 for $\delta=0.5$ and 1 each for $\delta=0.3$ and $0.2$, all forced.

The grid can miss values of $\delta$ in between, so a continuous sweep over $0<\delta\le1$ was added. For each three-set $S$, an exact LP gives the smallest $\delta_S$ at which $S$ passes with ties allowed. For fixed $S$ the margin $t^*$ is concave in $\delta$ on $[0,1]$. A set with $t^*>0$ at $\delta=1$ therefore passes strictly for every $\delta>\delta_S$, and the family of realisable sets is constant between consecutive thresholds. The sweep agrees with the LPs at every grid value. It finds strict failures that are not forced only for $\delta > 1501/1795 \approx 0.836$ in the first contest and $\delta > 17/18$ in 2015. In every other contest, no such failure occurs anywhere in $0<\delta\le 1$. Below $\delta\approx0.836$, every strict Helly-type failure in the data is forced. In the judges-only variant of the first contest there are 2 failures in the full simplex, both of the combined kind.

### 5.4 Comparisons across contests

**By period.** Over the full simplex, the ten contests of 2001–2010 have 61 realisable sets, an act that always passes in 7 contests, and 19 failures (5 combined). The eleven contests of 2015–2025 have 129 sets, such an act in 2 contests, and 55 failures (26 combined).

The median radius is 0.385 in the first period and 0.370 in the second. By the number of columns, the three nine-judge contests have a mean radius of 0.070 and 15.0 realisable sets on average over the simplex. The sixteen seven-judge contests have 0.603 and 7.81. Later contests have narrower score ranges per column (AMR-2026-007, §11.2), and the gap between third and fourth place per column is below 0.25 in all three nine-judge contests. The number of judges, the period and the score spread changed together, so these comparisons cannot separate their roles.

**Discrete weights.** Dropping one column (weight 0, the others $1/(J-1)$) lies on the boundary of $W_1$. Doubling one column lies in $W_\delta$ with $\delta=(J-1)/(J+1)$. Over the 154 single-column changes of each kind:

- Dropping changes the top three in 16 cases in 7 contests and leaves a tie at the cut in 7 cases.
- Doubling changes it in 10 cases in 8 contests and leaves a tie in 11 cases.

The earlier leave-one-out table (`outputs/data/leave_one_out.csv`) applies the official tie rule to the remaining judges. It gives the same number of changes in 15 of the 20 contests from 2002. In the other five, its count equals ours plus the ties at the cut.

# Part II. Model

## 6 A vote on the last finalist place when the 3rd–4th margin is small

*Question.* If places 1–2 come from the totals but, when the 3rd and 4th totals are within $d$ points, the judges vote on the third place after the last act, how do the order effect and the accuracy change, and how does this relate to the revisions of AMR-2026-007, §12.6?

### 6.1 Rules, vote models and measures

*Rules.* **T**: the three largest totals advance (ties broken by the act-level $0.5u$ of AMR-2026-007, §12.2). **V$_d$**: places 1–2 by totals; if $T_{(3)}-T_{(4)}\le d$, each of the $J$ judges votes for one of the two acts ranked 3rd and 4th by totals and a simple majority decides ($J$ odd); otherwise as T. We scan $d\in\{0,1,2,3,5,7,10,\infty\}$; $d=0$ votes only on tied totals, $d=\infty$ always votes. **C$_d$**: as V$_d$, but every act ranked 3rd or lower whose total is within $d$ of the 3rd total is a candidate; each judge votes for one candidate, plurality decides, ties between candidates are broken by totals.

*Vote models.* (a) Each judge votes for the candidate with the higher *own score*; equal own scores are resolved by the judge's perception (a-perc) or by a fair coin attached to the act (a-rand). (b) Each judge votes for the candidate with the higher perception $x_{jk}$ after all acts: no position penalty, no rounding, no consistency constraint. (b-mem) As (b) plus an independent memory error $0.5\,m_{jk}$, $m\sim N(0,1)$ (quality has SD 1, $\sigma=0.83$). For C$_d$, (a) takes the highest own score (perception breaks ties) and (b) the highest perception. Votes are sincere and there is no discussion. The judges' perception errors are independent, but their votes on a pair need not be: the act-level common noise ($\tau>0$) is shared by all judges (conditioning on it restores independence), and selecting the pair by the totals makes the votes dependent even when $\tau=0$.

*Mechanisms and regimes.* As in AMR-2026-007, §12.11: R1 and R3 (base set), R1 with a step penalty $\eta=1.5$ on positions 1–3 and R3 with $\theta=0.5$ and step $\eta=2$ (anchor set), and HEAP-b (base set); disclosure (N) and (A) with $\lambda=0.25$; $J=7$ and $J=9$. $N=100{,}000$ contests per configuration, seed 2851501, all rules evaluated on the same draws (`scripts/order/runoff.py`). SE about 0.0016 for exact top 3 and 0.005 for $D_{\rm adv}$ (unpaired; rule differences are paired and smaller).

*Measures.* (i) *Order sensitivity*: the act-level draws ($q,c,u,e$, vote draws) of the acts ranked 3rd and 4th by totals are exchanged between their positions, the contest is rescored and the same rule applied; we record P(the selected set changes), overall and given a margin $\le1$, and likewise for two random positions. For T we also give P(the former 4th advances | margin $\le 1$), the quantity of AMR-2026-007, Table 12.11g. Under a vote the former 4th can advance without any exchange, so for V$_d$ we use only "set changes". (ii) $D_{\rm adv}$ and $\Pi(k)$ as in AMR-2026-007, §12.5. (iii) Exact top 3; P(the act of true rank 3 advances); expected loss $=\sum_{\text{true top 3}}q-\sum_{\text{selected}}q$. (iv) P(vote), P(vote reverses the order of the totals), and the share of votes won by one vote (4–3 or 5–4).

### 6.2 Propositions

Notation for one pair: acts $a,b$ with $q_a-q_b=\Delta$, at positions with penalties $p_a,p_b$ (subtracted from the target, AMR-2026-007, §12.2); $\Phi$ standard normal; $B_J(\pi)=P(\mathrm{Bin}(J,\pi)>J/2)$.

**Proposition 6.1 (order-free scoring gives order-free selection) [proved].** Under R0 or R1 with (N), no learning and no position penalty, each act's scores and perceptions depend only on its own act-level draws and on judge-level draws. Every rule above is a function of the set of (scores, perceptions, act-level draws) of the acts, so exchanging the act-level draws of two positions leaves the selected set unchanged in every contest, provided every remaining tie is resolved by act-attached draws that move with the act ($u$, the coin $w$ and the memory error do; ties that are not so resolved would make the statement hold almost surely only). This is a deterministic form of AMR-2026-007, Theorem 12.1. *Check:* the change probability is exactly 0 for all 49 rules, both $J$, both exchange designs.

**Proposition 6.2 (when the own-score vote is a perception vote) [proved].** If every judge's scores are weakly increasing in that judge's perceptions, then vote (a-perc) and vote (b) choose the same act in every contest (perception ties have probability 0); this extends to C$_d$ with more than two candidates. It does not cover (a-rand), whose coin can override the perception order on tied scores. *Proof.* If $s_{ja}>s_{jb}$ then $x_{ja}>x_{jb}$, otherwise weak monotonicity gives $s_{ja}\le s_{jb}$; if $s_{ja}=s_{jb}$, (a-perc) uses $x$ by definition. ∎ The condition holds for R3 with any $\theta$ (the weak constraints are always kept), for HEAP and MID, and for R1/R0 under (N) with no penalty and no learning. It fails for R1 with a penalty or with disclosure (A), whose levels shift by position. *Consequence:* under R3 and HEAP the vote (a-perc) carries no position penalty into the pair decision; the penalty still acts through places 1–2 and through which two acts are 3rd and 4th. *Check:* the largest difference between (a-perc) and (b) over all metrics and $d$ is 0.0000 for R3, R3 $\theta=0.5$ + step and HEAP-b, and 0.03 (R1, A) to 0.19 (R1 + step) otherwise.

**Proposition 6.3 (sum versus majority for one pair, equal slopes) [proved].** Assume a fixed pair, R0 (continuous scores), (N), no learning, $\tau=\delta=0$, independent Gaussian noise with $\sigma>0$, and equal slopes $\kappa_j=\kappa>0$. (Under R0 own scores do not tie, so (a-perc) and (a-rand) coincide and are written (a).) Let $\varepsilon_0=s_0(p_a-p_b)/\kappa$ and $\mu=(\Delta-\varepsilon_0)/(\sigma\sqrt2)$. Then
$$P_{\rm T}(a\text{ ahead})=\Phi(\sqrt J\,\mu),\qquad P_{\rm (a)}(a)=B_J(\Phi(\mu)),\qquad P_{\rm (b)}(a)=B_J\big(\Phi(\Delta/(\sigma\sqrt2))\big),$$
and for odd $J\ge3$, $|P_{\rm T}(a)-\tfrac12|\ge|P_{\rm (a)}(a)-\tfrac12|$ with equality only at $\mu=0$.
*Proof.* Judge $j$'s score difference is $\kappa(x_{ja}-x_{jb})/s_0-(p_a-p_b)$ (levels cancel under (N)), so with $Y_j=(x_{ja}-x_{jb}-\varepsilon_0)/(\sigma\sqrt2)$, i.i.d. $N(\mu,1)$, T chooses $a$ iff $\sum_jY_j>0$ and (a) iff more than half of the $Y_j$ are positive. Both rules $\phi$ satisfy $\phi(-y)=1-\phi(y)$. For such rules and $\mu>0$, $P_\mu(\phi\text{ picks }b)=\tfrac12[P_\mu(\phi\text{ picks }b)+P_{-\mu}(\phi\text{ picks }a)]$, the Bayes error for equal prior weights on $\pm\mu$, which the likelihood-ratio rule $1[\sum Y_j>0]$ minimises (Neyman–Pearson), uniquely up to null sets; the majority rule differs from it on a set of positive probability when $J\ge3$. $\mu<0$ is symmetric. (b) is the same computation without the penalty. ∎
*Reading.* Without a penalty the sum is more accurate for every $\Delta>0$. With a penalty on the better act ($\varepsilon_0>0$), vote (a) inherits it exactly (the shift $\varepsilon$ of AMR-2026-007, Theorem 12.7 equals $\varepsilon_0$ for equal slopes): for $0<\Delta<\varepsilon_0$ the sum reverses the pair *more* often than the majority, which is closer to a coin flip; for $\Delta>\varepsilon_0$ less often. Vote (b) removes the penalty. With the base set and $\eta=1.5$, $\varepsilon_0=0.74$; for $J=7$ and equal slopes the probability of the correct order is 0.138 (T), 0.184 (a), 0.679 (b) at $\Delta=0.25$, and 0.724, 0.688, 0.968 at $\Delta=1$ (`scripts/order/out_runoff_theory.txt`). For $\tau>0$ the statement holds conditionally on the common noise of the two acts, with $\Delta$ replaced by $\Delta+\tau(c_a-c_b)$.

**Proposition 6.4 (unequal slopes) [formulas proved; comparison partly numerical].** Under the assumptions of Proposition 6.3 but with fixed slopes $\kappa_j>0$, $K=\sum\kappa_j$, $Q=\sum\kappa_j^2$, $J_{\rm eff}=K^2/Q$ (AMR-2026-007, Theorem 12.4):
$$P_{\rm T}(a)=\Phi\!\Big(\frac{K\Delta-s_0J(p_a-p_b)}{\sigma\sqrt{2Q}}\Big),\qquad P_{\rm (a)}(a)=P\Big(\textstyle\sum_j\mathrm{Bern}(\pi_j)>J/2\Big),\ \ \pi_j=\Phi\Big(\frac{\Delta-s_0(p_a-p_b)/\kappa_j}{\sigma\sqrt2}\Big).$$
The sum weights judges by slope; the majority weights them equally (without a penalty it does not depend on the slopes), and a penalty shifts a flat judge's vote most. With $h=p_a-p_b$, the derivatives at $\Delta=0$ are
$$P_{\rm T}'(0)=\frac{K}{\sigma\sqrt{2Q}}\,\varphi\!\Big(\frac{s_0Jh}{\sigma\sqrt{2Q}}\Big),\qquad P_{\rm (a)}'(0)=\sum_j\frac{\varphi\big(s_0h/(\kappa_j\sigma\sqrt2)\big)}{\sigma\sqrt2}\,P\Big(\textstyle\sum_{\ell\ne j}\mathrm{Bern}(\pi_\ell(0))=\frac{J-1}{2}\Big)$$
(general form supplied by the referee; checked here by differentiating the two formulas above). For $h=0$ they reduce to $\varphi(0)\sqrt{J_{\rm eff}}/(\sigma\sqrt2)$ and $\varphi(0)\,c_J/(\sigma\sqrt2)$ with $c_J=J\binom{J-1}{(J-1)/2}2^{-(J-1)}$. So, without a penalty, the sum has the *first-order* advantage near $\Delta=0$ iff $J_{\rm eff}>c_J^2$, with $c_7^2=4.78515625$ and $c_9^2=6.05621337890625$. This is a statement about slopes at 0, not an equivalence for the probabilities themselves. At $J_{\rm eff}=c_J^2$, with $u=\Delta/(\sigma\sqrt2)$, the referee's expansion
$$P_{\rm T}-P_{\rm (a)}=\frac{\varphi(0)c_J}{6}\Big(1+\frac{2(J-1)}{\pi}-c_J^2\Big)u^3+O(u^5)$$
has a positive coefficient (0.00503 for $J=7$, 0.00601 for $J=9$), so the sum is still locally more accurate there; we checked the expansion against the exact difference at $u=0.02,0.05$ (agreement within 1%; `scripts/order/out_runoff_check289.txt`). With the calibrated $\omega=0.256$, $E[J_{\rm eff}]=6.63$ ($J=7$) and 8.51 ($J=9$). In the same 200,000 slope draws, $J_{\rm eff}$ fell below $c_J^2$ in 4 draws ($J=7$; minimum 4.61) and 1 draw ($J=9$; minimum 5.97) [simulated; corrected after the referee's report]. On the grid $\Delta\in\{0.1,0.25,0.5,1,1.5,2\}$ the sum, averaged over the slope draws, is at least as accurate as the majority without a penalty (equal to four decimals only at $\Delta=2$, $J=9$) [numerical].

**Proposition 6.5 (overturn given the margin; proposed by the referee, proof checked here) [proved].** Under the assumptions of Proposition 6.3 (equal slopes, R0, fixed pair; $\tau\ge0$ allowed, since common noise only shifts the mean), let $v=\kappa\sigma\sqrt2/s_0$ be the SD of one judge's score difference $D_j=s_{ja}-s_{jb}$ and $g=\sum_jD_j>0$ the total difference. Then
$$P\big(\text{own-score majority prefers }b\,\big|\,g\big)=P\Big(\#\{j:Z_j-\bar Z<-g/(Jv)\}>J/2\Big),\qquad Z_j\ \text{i.i.d.}\ N(0,1).$$
*Proof.* The $D_j$ are i.i.d. $N(m,v^2)$ for some $m$ (quality, common noise and penalty enter only $m$). Given their sum, $(D_j)=g/J+v(Z_j-\bar Z)$ in distribution, whatever $m$. The majority prefers $b$ iff more than $J/2$ of the $D_j$ are negative. ∎ The conditional overturn probability depends only on $J$ and $g/v$, not on the quality gap or the penalty, and it is non-increasing in $g$. Rounding is not covered. *Check:* Monte Carlo with means 0, 0.5, 1 pooled and binned by $g/v$ agrees with the formula within 2.5 SE ($J=7$: 0.474 / 0.472 at $g/v\in(0,0.25]$, 0.117 / 0.118 at $(2,2.25]$; `scripts/order/out_runoff_check289.txt`).

*Check against the engine* (rule R0, pair placed at positions 3 and 4 as in AMR-2026-007, §12.11, $N=100{,}000$, seed 2851502, `scripts/order/runoff_theory.py`): over 96 cells ($J$, $\omega\in\{0,0.256\}$, $\eta\in\{0,1.5\}$, four $\Delta$, three rules) the largest |formula − simulation| is 2.6 SE (slope expectations by Monte Carlo).

**Table 6.1.** P(b ahead of a), formula / engine, R0, base set, $\omega=0.256$, $a$ at position 3 (penalised under the step), $b$ at position 4.

| $J$ | $\eta$ | $\Delta$ | T | vote (a) | vote (b) |
|---|---|---|---|---|---|
| 7 | 0 | 0.25 | 0.2924 / 0.2891 | 0.3213 / 0.3186 | 0.3213 / 0.3186 |
| 7 | 0 | 1.0 | 0.0145 / 0.0141 | 0.0322 / 0.0322 | 0.0322 / 0.0322 |
| 7 | 1.5 | 0.25 | 0.8442 / 0.8428 | 0.8244 / 0.8224 | 0.3213 / 0.3186 |
| 7 | 1.5 | 1.0 | 0.2716 / 0.2688 | 0.3297 / 0.3271 | 0.0322 / 0.0322 |
| 9 | 0 | 0.25 | 0.2680 / 0.2682 | 0.3008 / 0.3008 | 0.3008 / 0.3008 |
| 9 | 1.5 | 0.25 | 0.8733 / 0.8746 | 0.8528 / 0.8530 | 0.3008 / 0.3008 |
| 9 | 1.5 | 1.0 | 0.2444 / 0.2454 | 0.3101 / 0.3105 | 0.0188 / 0.0187 |

In the contests below the pair is *selected* by the totals and scores are rounded; those effects are simulated only.

### 6.3 Results in the contest model

**Table 6.2.** Scan over $d$, regime (A), $J=9$; vote (a-perc) / vote (b).

| mechanism | $d$ | P(vote) | P(vote reverses totals) | 1-vote share | exact top 3 | loss | $D_{\rm adv}$ | set change, margin ≤ 1 |
|---|---|---|---|---|---|---|---|---|
| R1 | T | – | – | – | 0.570 | 0.126 | +0.005 | 0.295 |
| R1 | 0 | 0.079 | 0.039 / 0.039 | 0.725 / 0.724 | 0.572 / 0.572 | 0.125 / 0.125 | +0.005 / +0.005 | 0.289 / 0.283 |
| R1 | 1 | 0.222 | 0.099 / 0.100 | 0.717 / 0.715 | 0.571 / 0.571 | 0.125 / 0.125 | +0.000 / +0.000 | 0.208 / 0.184 |
| R1 | 3 | 0.449 | 0.171 / 0.172 | 0.695 / 0.692 | 0.562 / 0.563 | 0.131 / 0.130 | −0.001 / −0.001 | 0.128 / 0.096 |
| R1 | 10 | 0.856 | 0.227 / 0.228 | 0.582 / 0.579 | 0.543 / 0.544 | 0.143 / 0.142 | −0.003 / −0.002 | 0.122 / 0.090 |
| R1 | ∞ | 1 | 0.229 / 0.230 | 0.513 / 0.511 | 0.542 / 0.542 | 0.143 / 0.143 | −0.003 / −0.003 | 0.122 / 0.090 |
| R1 + step 1.5 | T | – | – | – | 0.407 | 0.280 | +0.555 | 0.341 |
| R1 + step 1.5 | 0 | 0.079 | 0.039 / 0.039 | 0.669 / 0.485 | 0.412 / 0.415 | 0.273 / 0.269 | +0.549 / +0.544 | 0.299 / 0.270 |
| R1 + step 1.5 | 1 | 0.219 | 0.101 / 0.103 | 0.670 / 0.486 | 0.419 / 0.429 | 0.264 / 0.253 | +0.534 / +0.519 | 0.181 / 0.097 |
| R1 + step 1.5 | 3 | 0.445 | 0.177 / 0.190 | 0.650 / 0.474 | 0.426 / 0.447 | 0.256 / 0.233 | +0.508 / +0.474 | 0.142 / 0.059 |
| R1 + step 1.5 | 10 | 0.854 | 0.240 / 0.296 | 0.552 / 0.419 | 0.429 / 0.472 | 0.254 / 0.212 | +0.474 / +0.381 | 0.153 / 0.083 |
| R1 + step 1.5 | ∞ | 1 | 0.242 / 0.310 | 0.487 / 0.385 | 0.429 / 0.472 | 0.254 / 0.212 | +0.472 / +0.359 | 0.154 / 0.099 |

**Table 6.3.** Exact top 3 / $D_{\rm adv}$, regime (A), $J=9$. Left: last place by vote; right: AMR-2026-007, §12.6 revisions (every judge revises every score, then T), same draws (`scripts/order/runoff_rev.py`).

| mechanism | T | V$_1$ (a) | V$_1$ (b) | V$_\infty$ (a) | V$_\infty$ (a, coin) | V$_\infty$ (b) | V$_\infty$ (b, memory) | C$_\infty$ (b) | V1 rev. | VK1 | VK2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | .570/+.005 | .571/+.000 | .571/+.000 | .542/−.003 | .534/−.003 | .542/−.003 | .518/+.005 | .530/−.004 | .571/+.004 | .571/+.004 | .571/+.004 |
| R3 base | .568/+.023 | .568/+.013 | .568/+.013 | .540/+.004 | .535/+.016 | .540/+.004 | .516/+.012 | .529/+.004 | .571/+.005 | .571/+.008 | .571/+.005 |
| R1 + step 1.5 | .407/+.555 | .419/+.534 | .429/+.519 | .429/+.472 | .381/+.546 | .472/+.359 | .455/+.371 | .508/+.174 | .575/+.003 | .544/+.235 | .575/+.003 |
| R3 θ=.5 + step 2 | .476/+.422 | .497/+.377 | .497/+.377 | .521/+.208 | .493/+.308 | .521/+.208 | .497/+.233 | .519/+.124 | .575/+.001 | .531/+.299 | .574/+.038 |
| HEAP-b | .501/+.247 | .512/+.216 | .512/+.216 | .520/+.104 | .514/+.094 | .520/+.104 | .501/+.132 | .510/+.065 | .570/+.004 | .515/+.190 | .524/+.125 |

**Table 6.4.** Order sensitivity, regime (A), $J=9$: P(set changes) when the 3rd and 4th exchange positions, all contests / margin ≤ 1; then two random positions. The T column also gives P(former 4th advances | margin ≤ 1).

| mechanism | T | T: former 4th | V$_1$ (b) | V$_3$ (b) | V$_\infty$ (a) | V$_\infty$ (b) | C$_\infty$ (b) |
|---|---|---|---|---|---|---|---|
| R1 | .081/.295/.047 | .281 | .067/.184/.040 | .054/.096/.036 | .065/.122/.041 | .043/.090/.031 | .036/.098/.024 |
| R3 base | .095/.333/.067 | .308 | .079/.216/.058 | .066/.125/.051 | .054/.114/.043 | .054/.114/.043 | .044/.115/.034 |
| R1 + step 1.5 | .233/.341/.199 | .335 | .186/.097/.186 | .141/.059/.175 | .157/.154/.191 | .069/.099/.161 | .099/.142/.096 |
| R3 θ=.5 + step 2 | .244/.344/.169 | .337 | .199/.099/.152 | .152/.066/.138 | .076/.115/.121 | .076/.115/.121 | .096/.136/.080 |
| HEAP-b | .221/.469/.164 | .417 | .189/.287/.150 | .165/.226/.137 | .113/.199/.107 | .113/.199/.107 | .099/.189/.079 |

$J=7$, regime (N), other $d$, C$_d$ (a), $\Pi(k)$ and P(true 3rd advances) are in `scripts/order/out_runoff_tables.txt`.

*How often a vote happens and how it splits.* With vote (a-perc), regime (A), R1, a vote occurs in 0.100 / 0.275 / 0.535 / 0.919 of contests for $d=0,1,3,10$ at $J=7$, and in 0.079 / 0.222 / 0.449 / 0.856 at $J=9$ (nine judges' totals spread more). At $d=1$ about 45% of the votes reverse the order of the totals (0.122 of all contests at $J=7$, 0.099 at $J=9$); at $d=\infty$ about 24% do. Votes are close: the share won by one vote is 0.783 ($J=7$) and 0.717 ($J=9$) at $d=1$ and 0.596, 0.513 at $d=\infty$, against 0.547 and 0.492 for fair coins.

*Accuracy without a position penalty.* Consistent with Propositions 6.3–6.4, replacing the total by a majority lowers accuracy once votes are frequent: R1, $J=9$, (A): exact top 3 from 0.570 (T) to 0.562 ($d=3$) and 0.542 ($d=\infty$); loss from 0.126 to 0.143. The exception is $d=0$, where the vote replaces the coin on tied totals: 0.5272 → 0.5289 at $J=7$, (N) (paired SE at most 0.0007, since the two rules differ in at most the 0.050 of contests where the vote reverses).

*Accuracy with a position penalty.* The vote repairs part of the penalty, depending on vote model and scoring rule (Prop. 6.2). R1 + step, $J=9$: T 0.407 / $D_{\rm adv}$ +0.555; vote (a-perc) at $d=\infty$ 0.429 / +0.472; vote (b) 0.472 / +0.359; C$_\infty$ (b) 0.508 / +0.174. Under R3 $\theta=0.5$ + step and HEAP-b, (a-perc) and (b) coincide (V$_\infty$: 0.521 / +0.208 and 0.520 / +0.104). Gains grow with $d$; at $d=10$ they equal those at $d=\infty$ to within 0.01. A coin for tied own scores is worse than the totals under R1 + step at $d=\infty$ (0.381 vs 0.407); the memory error costs about 0.02 everywhere.

*Order sensitivity.* For close contests the votes reduce the effect of exchanging the 3rd and 4th: R1 + step, $J=9$, margin ≤ 1, from 0.341 (T) to 0.181 (V$_1$ a) and 0.097 (V$_1$ b); R3 $\theta=0.5$ + step from 0.344 to 0.099. Under HEAP-b the reduction is smaller (0.469 to 0.287 at $d=1$, 0.199 at $d=\infty$). For random pairs the change is small (R1 + step: 0.199 → 0.186 at $d=1$, (b)): places 1–2 and the identity of the 3rd and 4th still come from order-dependent totals.

*Wider candidate set.* C$_d$ differs from V$_d$ only when a 5th or lower act is within $d$. With (b) it removes more of the penalty (R1 + step, $J=9$: 0.508; $\Pi(1)$ 0.250 against 0.142 under T and 0.197 under V$_\infty$ (b); P(true 3rd advances) 0.642 against 0.612); without a penalty it is less accurate than V$_\infty$ (0.530 vs 0.542). Its accuracy peaks at intermediate $d$ (R3 $\theta=0.5$ + step: 0.532 at $d=7$, 0.519 at $d=\infty$) while $D_{\rm adv}$ keeps falling.

### 6.4 Relation to the revisions of AMR-2026-007, §12.6

No vote rule is the same as VK1, VK2 or V1. The nearest analogue of V1 is vote (b) at $d=\infty$: both use end-of-contest perceptions without penalty or consistency constraint. They differ in scope (every act versus the last place), aggregation (slope-weighted sum of rounded scores versus unweighted majority, Props. 6.3–6.4), rounding, and, under (A), V1's level corrections from online scores. VK1/VK2 cap each change at 1 or 2 points and also sum. Under R3 and HEAP vote (a-perc) is already a perception vote (Prop. 6.2): a pairwise revision of the last place.

On the same draws, under every mechanism with a penalty or HEAP, V1 has an estimated $D_{\rm adv}$ near zero (+0.001 to +0.005) and is more accurate than every vote rule (the referee's independent run: by 0.040 to 0.062 over the best vote rule in all twelve such configurations, paired SE at most 0.0014; without a penalty, V1 and the best vote differ by at most 0.003): R1 + step, $J=9$: V1 0.575 / +0.003 against 0.472 / +0.359 for V$_\infty$ (b) and 0.508 / +0.174 for C$_\infty$ (b). Near-zero $D_{\rm adv}$ does not mean that V1 removes every order dependence. Under (A) its final level corrections come from online scores, and after the boundary exchange the selected set still changes with probability 0.019 (R1) to 0.077 (HEAP-b), or 0.085 to 0.279 given a margin $\le1$ ($J=9$; `scripts/order/out_runoff_v1swap.txt`; the referee reports 0.0759 for HEAP-b). VK2 nearly matches V1 under R1 + step but not under HEAP-b (0.524 / +0.125); VK1 leaves $D_{\rm adv}$ of +0.19 to +0.30.

### 6.5 Trade-offs inside the model

(1) Without a penalty a majority replaces the sum (a sufficient statistic for equal slopes) by a coarser aggregate and loses accuracy, more so for large $d$; with a penalty a perception vote removes it from the pair decision. Which dominates depends on the penalty, which AMR-2026-007, §§11–12 do not identify from data. (2) Small $d$ removes much of the order sensitivity in close contests at little accuracy cost, leaving the rest of the selection order-dependent; large $d$ means a vote in most contests. (3) Own-score votes inherit the penalty and rounding under R1; under R3 or HEAP, (a-perc) does not; coin tie-breaks and imperfect memory reduce the gain. (4) With a penalty the full revision V1 is more accurate than every vote rule here, but it changes every score rather than at most one place.

## 7 Allocating a fixed number of scorings: few judges who see every act, or many who see some

*Question.* With $n=10$ acts and a fixed budget of $B=nJ_0$ scorings ($J_0=7$ or 9, so $B=70$ or 90), each act scored exactly $J_0$ times, is there an allocation of acts to judges that reduces the disadvantage of early positions while selecting the true top 3 at least as often as a panel of $J_0$ judges who score every act?

### 7.1 Allocations, scoring and aggregation

*Allocations.* $M$ judges each score $r$ acts, $Mr=B$; for $J_0=9$: $r\in\{10,9,6,5,3,2,1\}$, $M=9,10,15,18,30,45,90$; for $J_0=7$: $r\in\{10,7,5,2,1\}$. Types: **complete** ($r=10$); **balanced**: a balanced incomplete block design (BIBD: every pair of acts shares the same number $\lambda$ of judges) when one exists, otherwise the most balanced design our local search found; **random**: a pool of 50 random equireplicate designs; **blocks**: judges see consecutive positions $\{1..r\},\{r+1..2r\},\dots$ ($r\mid10$); **windows**: cyclic windows of $r$ consecutive positions ($r\mid J_0$); **single** ($r=1$). Balanced and random designs are mapped to running positions by a uniform random permutation in every contest; blocks and windows are fixed. A BIBD requires $\lambda=J_0(r-1)/9$ to be an integer [known; Yates 1936; constructions: Bose 1939]. For $J_0=9$ this holds for every $r$, and the search returned designs with constant $\lambda=1,2,4,5,8$ for $r=2,3,5,6,9$ (verified pairwise; listed in `out_alloc.json`). For $J_0=7$ no BIBD exists for $2\le r\le9$; the near-balanced designs have $\lambda\in\{0,1\}$, $\{3,4\}$, $\{4,5\}$ for $r=2,5,7$.

*Scoring.* Each judge scores only its own acts, in running order, sequentially, irrevocably, in integers, with the engine of AMR-2026-007, §12.2 (disclosure (N), base or anchor set as in AMR-2026-007, §12.11). "First act", "earlier acts", the R3 consistency constraint and the HEAP heap all refer to the judge's own sequence. Judges keep the individual levels and slopes of AMR-2026-007, §12.2; the act-level common noise $\tau$ (0 in the calibrated sets) does not average out. The step penalty is read in two ways: **own** — each judge is cautious on *its own* first three acts — and **contest** — the act at running positions 1–3 is marked down by every judge who scores it.

*Aggregation.* (a) raw mean; (b) mean of scores centred within judge ($r\ge2$); (c) least squares for act + judge effects (LS; estimable for connected designs); (d) within-judge Borda score (ties ½); (e) Bradley–Terry on within-judge comparisons (MM algorithm, Hunter 2004; 0.1 pseudo-wins). With equal replication and equal $r$, (d) ranks acts exactly as the net pairwise win rate. For $r=1$, (b)–(e) are undefined and judge-level differences enter the raw mean undiminished. For the disconnected block designs the data do not identify differences between blocks, and every aggregation other than (a) fixes them by a convention: centring (b) removes each block's mean entirely; the minimum-norm least-squares solution (c) used here gives $\hat\alpha_a=\bar y_a-\bar y_{\rm block}+\frac{J_0}{J_0+r}\bar y_{\rm block}$, i.e. keeps the fraction $J_0/(J_0+r)$ of the block mean (checked numerically against the code); (d) and (e) are likewise unidentified across blocks. The top 3 by the aggregate advance; ties are broken by the act-level $u$ (code: aggregate $+10^{-7}u$, lexicographic unless two aggregates differ by less than $10^{-7}$).

*Runs.* $N=40{,}000$ contests per cell, seed 2851601, all designs and aggregations on the same quality draws (`scripts/order/alloc.py`; 423 s, 2.1 GB). SE about 0.0025 for exact top 3 and 0.01 for $D_{\rm adv}$. The engine was not modified.

### 7.2 Results

**Table 7.1.** Exact top 3, regime (N), $J_0=9$: raw mean / best aggregation (letter). $J_0=7$ and all aggregations are in `out_alloc_tables.txt`.

| design | $M$ | R1 | R1 + own step 1.5 | R1 + contest step 1.5 | R3 θ=.5 + own step 2 | R3 θ=.5 + contest step 2 | HEAP-b |
|---|---|---|---|---|---|---|---|
| complete r=10 | 9 | .571 / .571 (a) | .413 / .413 (a) | .413 / .413 (a) | .482 / .547 (d) | .482 / .547 (d) | .506 / .552 (d) |
| balanced r=9 | 10 | .567 / .573 (b) | .409 / .409 (a) | .407 / .409 (b) | .474 / .541 (d) | .462 / .539 (d) | .481 / .547 (d) |
| balanced r=6 | 15 | .549 / .557 (b) | .395 / .395 (a) | .401 / .406 (b) | .464 / .521 (d) | .417 / .516 (d) | .385 / .526 (d) |
| balanced r=5 | 18 | .542 / .551 (b) | .404 / .404 (a) | .396 / .403 (b) | .463 / .511 (d) | .400 / .502 (d) | .347 / .508 (d) |
| random r=5 | 18 | .540 / .547 (c) | .401 / .401 (a) | .396 / .400 (c) | .462 / .509 (e) | .398 / .500 (e) | .330 / .508 (e) |
| blocks r=5 | 18 | .545 / .545 (a) | .356 / .356 (a) | .401 / .412 (c) | .435 / .435 (a) | .350 / .404 (c) | .244 / .399 (d) |
| balanced r=3 | 30 | .532 / .532 (a) | .534 / .534 (a) | .393 / .393 (a) | .532 / .532 (a) | .367 / .453 (d) | .248 / .441 (d) |
| windows r=3 | 30 | .535 / .535 (a) | .537 / .537 (a) | .392 / .392 (a) | .538 / .538 (a) | .348 / .403 (e) | .195 / .385 (e) |
| balanced r=2 | 45 | .528 / .528 (a) | .528 / .528 (a) | .391 / .391 (a) | .528 / .528 (a) | .349 / .378 (d) | .186 / .350 (d) |
| single r=1 | 90 | .523 / .523 (a) | .522 / .522 (a) | .388 / .388 (a) | .525 / .525 (a) | .330 / .330 (a) | .008 / .008 (a) |

**Table 7.2.** Position effect, $J_0=9$, raw mean: $D_{\rm adv}$ / $\Pi(1)$ / $\Pi(10)$ (LS: $D_{\rm adv}$ in brackets).

| design | R1 + own step 1.5 | R1 + contest step 1.5 | R3 θ=.5 + own step 2 | HEAP-b |
|---|---|---|---|---|
| complete r=10 | +.558 / .145 / .364 | +.558 / .145 / .364 | +.415 / .193 / .345 | +.247 / .215 / .310 |
| balanced r=9 | +.566 / .149 / .374 [+.575] | +.550 / .144 / .363 [+.555] | +.429 / .193 / .353 | +.307 / .189 / .315 |
| balanced r=5 | +.602 / .201 / .455 [+.657] | +.542 / .144 / .363 [+.552] | +.456 / .228 / .402 | +.510 / .094 / .358 |
| blocks r=5 | +.594 / .200 / .451 [+.599] | +.529 / .147 / .362 [+.437] | +.445 / .232 / .403 | +.367 / .120 / .353 |
| balanced r=3 | −.001 / .303 / .299 [+.002] | +.528 / .146 / .363 [+.526] | +.004 / .301 / .299 | +.644 / .048 / .408 |
| single r=1 | +.005 / .303 / .298 | +.526 / .146 / .363 | +.011 / .303 / .299 | −.002 / .297 / .301 |

*No position penalty.* In these runs, fewer acts per judge goes with lower accuracy. R1, $J_0=9$: 0.571 (complete), 0.573 (BIBD $r=9$, centred; within one SE), 0.557 ($r=6$), 0.551 ($r=5$), 0.532 ($r=3$), 0.528 ($r=2$), 0.523 ($r=1$); $J_0=7$: 0.530 down to 0.474. R3 base gives the same picture. Theorem 7.2 explains the direction under R0.

*Penalty on each judge's own first three acts.* Here the size of $r$ decides. With $r\le3$ every scoring is among the judge's first three and the penalty becomes a constant, so the position effect *of this penalty* disappears (not other sequential effects; here these are small): $D_{\rm adv}$ within ±0.02, $\Pi(1)\approx0.30$, exact top 3 0.522–0.537 against 0.413 for the complete panel. With $4\le r\le9$ the penalty is *not* spread evenly (Proposition 7.3): $D_{\rm adv}$ is +0.59 to +0.61 for $r=5,6$, larger than the complete panel's +0.558, because middle positions are now partly penalised while the last positions never are ($\Pi(10)$ rises from 0.364 to 0.455); LS makes it larger still (+0.657 at $r=5$). The same holds for R3 $\theta=0.5$ with an own step of 2.

*Penalty on the contest's first three positions.* With raw means no allocation removes it: exact top 3 0.388–0.413 and $D_{\rm adv}$ +0.53 to +0.56 for every design, the complete panel being the most accurate. Adjusting for judges reduces $D_{\rm adv}$ in several designs (`out_alloc_tables.txt`: blocks $r=5$ centred +0.194, LS +0.437; blocks $r=2$ centred −0.006; random $r=2$ LS +0.480), always with exact top 3 at or below the complete panel's 0.413 (highest: blocks $r=5$ LS, 0.412). In the disconnected designs the reduction comes from removing block means, which also removes quality differences between blocks.

*Ordinal aggregation.* Under R3 and HEAP each judge's scores weakly order its perceptions, so within-judge ranks carry the penalty only through ties (Proposition 7.5). With the complete panel, Borda raises exact top 3 from 0.482 to 0.547 and lowers $D_{\rm adv}$ from +0.415 to +0.233 under R3 $\theta=0.5$ + step 2, and from 0.506 / +0.247 to 0.552 / −0.041 under HEAP-b. Under R1 ranks lose information (0.563 vs 0.571).

*Rank-only judges with few acts.* HEAP scores carry only within-judge order: with $r=1$ every score is equal and the selection is a lottery (exact top 3 0.008; $1/\binom{10}{3}=0.0083$). For $2\le r\le5$ raw HEAP means have large position effects (+0.37 to +0.67); Borda removes them ($|D_{\rm adv}|\le0.02$ for $r\le3$) at low accuracy (0.16–0.51).

*Raw mean or adjustment for judge levels.* With the calibrated judge-level SD (1.02 points, 0.50 in quality units), removing judge effects pays only for larger $r$: under R1 and R3 base, LS beats the raw mean in every connected design with $r\ge5$ at both $J_0$; centring does too except for the random designs with $r=5$ (R1: 0.538 vs 0.540 at $J_0=9$, 0.494 vs 0.500 at $J_0=7$); the raw mean is better for $r\le3$ (BIBD $r=3$: 0.532 vs 0.517). For the BIBDs this matches the variances of Proposition 7.1. Ties at the cut (raw, R1, $J_0=9$): 0.075–0.081 for all designs.

### 7.3 Propositions

Throughout this subsection: rule R0, disclosure (N), no learning, Gaussian noise, $q_k$ i.i.d. $N(0,1)$, judge levels $L_j$ independent of everything else, an allocation chosen independently of qualities and score errors, each act scored by $J_0$ distinct judges; quality units = score × $s_0/\kappa$; $b=s_0\beta/\kappa$.

**Proposition 7.1 (variance of a pairwise comparison) [raw: proved; BIBD: known].** With equal slopes and no penalty, let $\lambda_{ab}$ be the number of judges who score both $a$ and $b$. The raw-mean error difference has variance
$$V_{\rm raw}(a,b)=2\tau^2+\frac{2\sigma^2}{J_0}+\frac{2b^2(J_0-\lambda_{ab})}{J_0^2}.$$
*Proof.* The raw mean of act $a$ in quality units is $q_a+\tau c_a+\sigma\bar e_a+(s_0/\kappa)\bar L_{S_a}$+const., with $\bar e_a,\bar e_b$ independent, and $\mathrm{Var}(\bar L_{S_a}-\bar L_{S_b})=\beta^2(2J_0-2\lambda_{ab})/J_0^2$. ∎ The complete design has $\lambda_{ab}=J_0$, so judge levels cancel. For a BIBD with block size $k=r$ and LS, $V_{\rm LS}=2\tau^2+2\sigma^2/(J_0E)$ with efficiency factor $E=v(k-1)/(k(v-1))$ [known: Yates 1936]; here $E=0.556,0.741,0.889,0.926,0.988$ for $r=2,3,5,6,9$. Within-judge centring gives $Q_a/J_0$, proportional to the LS estimate $kQ_a/(\lambda v)$, hence the same ranking [known] (columns (b), (c) agree). So raw beats LS on a BIBD iff $b^2(J_0-\lambda)/J_0<\sigma^2(1/E-1)$; at the base values this holds for $r\le3$ and fails for $r\ge5$. "Raw beats LS" means a smaller pairwise error variance under these assumptions. *Check* (`scripts/order/alloc_theory.py`, R0, $\omega=0$, $N=40{,}000$, seed 2851602), with the SE of a mean over pairs of isotropic contrasts, $V\sqrt{2/[N(n-1)]}$: 27 designs, |formula − engine| ≤ 2.0 SE except BIBD $r=6$, $J_0=9$ (raw 0.1788 / 0.1775, −3.1 SE; LS 0.1665 / 0.1655, −2.6 SE, same draws); four further seeds for that design gave |z| ≤ 0.9 (`scripts/order/alloc_check290.py`).

**Theorem 7.2 (the complete panel is the most accurate without position effects) [proved].** Assume also a common positive slope, no position penalty and lexicographic tie-breaking. For any allocation (independent of qualities and errors) in which every act is scored $J_0$ times, and any possibly randomised selection rule based on the observed scores, the design and the parameters, the two criteria P(the selected set equals the true top 3) and E[sum of selected qualities], averaged over the prior, are at most their values for the complete panel with raw totals. It concerns these two criteria only, not every loss (for the mean quality of the field, judge levels contribute $b^2/M$ to the grand-mean error, so more judges help), and not fixed qualities (always selecting a fixed triple is right whenever that triple is the true top 3). Any exchangeable prior without ties may replace the normal one (same exchange argument).
*Proof.* (i) Let $Z_k=q_k+\tau c_k+\sigma\bar e_k$, with the common perception term $\tau c_k$ shared by all judges of act $k$ and $\bar e_k$ the mean of the $J_0$ noise terms of act $k$. Under every allocation, $Z=q+\epsilon$ with $\epsilon\sim N(0,s^2I)$, $s^2=\tau^2+\sigma^2/J_0$, independent of $q$. Every score is $y_{jk}=L_j+(\kappa/s_0)\big(Z_k+\delta d+\sigma(e_{jk}-\bar e_k)\big)$ up to a constant, where the field term $\delta d$ is common to all scores; $d$, the deviations $e_{jk}-\bar e_k$ and the $L_j$ are independent of $(q,Z)$, and so is the allocation. Hence every rule is a randomised rule based on $Z$ (a garbling in the sense of Blackwell 1953). (ii) Given $Z$, the $q_k$ are independent $N(Z_k/(1+s^2),\,s^2/(1+s^2))$. Selecting the three largest posterior means maximises both criteria: for $i$ inside and $j$ outside a candidate set $A$ with $m_i<m_j$, exchanging them changes P($A$ is the top 3) by $\int_{R}[f_j(x)f_i(y)-f_i(x)f_j(y)]$ over the region $R=\{x>y\}$ cut out by the other coordinates, and this is $\ge0$ because equal-variance normals have monotone likelihood ratio in the mean; for the expected sum the claim is immediate. (iii) The complete panel's totals are $\sum_jL_j+J_0(\kappa/s_0)(Z_k+\delta d)$, so its top 3 are the three largest $Z_k$. ∎
Equality holds, for instance, when $\beta=0$ and raw means are used: then under every allocation the raw means are the same increasing function of $Z$, whose law does not depend on the allocation, so the selection has the same distribution (equality in distribution, not pathwise equality of scores) (phase diagram: 0.584–0.586 at $\beta=0,\eta=0$). Rounding, unequal slopes, R3, HEAP, penalties and allocations that depend on the acts are not covered. *Check:* exact top 3 under R0, $\omega=0$: complete 0.5867 against at most 0.5848 for the other 15 designs × aggregations at $J_0=9$; 0.5409 against at most 0.5365 at $J_0=7$.

**Proposition 7.3 (where an own-first penalty falls) [proved].** If the design is relabeled uniformly at random, then, conditional on a judge scoring the act at position $k$, the judge's other $r-1$ positions are a uniform $(r-1)$-subset of the remaining nine, and the probability that this act is among the judge's first three is
$$h_r(k)=P\big(\mathrm{Hyp}(9,\,k-1,\,r-1)\le2\big)$$
(the number of the judge's other $r-1$ acts among the $k-1$ earlier positions). For $r\le3$, $h_r\equiv1$: the penalty is the same for every scoring. For $4\le r\le10$, $h_r(1)=1$ and $h_r(10)=0$: the first and last positions differ by the full penalty, as in the complete panel, and only the middle positions change ($r=5$: 1, 1, 1, 0.952, 0.833, 0.643, 0.405, 0.167, 0, 0; engine count 0.953, 0.835, 0.641, 0.404, 0.167 at $k=4..8$). Under R0 the expected raw-mean bias at position $k$ is $-\eta h_r(k)$. For a BIBD with LS, each judge ($r\ge3$) penalises exactly 3 of its $r$ acts, and the expected LS estimate at position $k$ is shifted by $-\eta\,(h_r(k)-3/r)/E$ (sum-zero constraint): the expected *score contrasts* between positions are amplified by $1/E$. This is not a $1/E$ multiplier for $D_{\rm adv}$, which depends on the selection (observed at $r=5$: +0.657 with LS vs +0.602 raw). *Proof.* $Q_a$ collects $-\eta\mathbf 1[a\text{ in }j\text{'s first three}]+3\eta/r$ from each of its $J_0$ judges, and $\hat\alpha=kQ/(\lambda v)$, $k/(\lambda v)=1/(J_0E)$. ∎ A **contest** penalty $-\eta\mathbf 1[k\le3]$ is an act-level term; in the additive act + judge model it is indistinguishable from quality, so every aggregation that does not use the penalty and is unbiased for act contrasts for all act-effect vectors carries it in full, whatever the design [proved]. An aggregation that knows $\eta$ and the positions can subtract it.

**Proposition 7.4 (order-free allocations) [proved].** Suppose the design is relabeled uniformly at random, independently of everything else; each score depends only on the judge's perception of the act and on judge-level draws (not on the judge's own earlier acts or own position); the aggregation and selection are permutation-equivariant (relabeling acts relabels the outcome); and tie keys are exchangeable. Then the joint law of qualities and selection is invariant under permutations of positions, so $\Pi(k)\equiv0.3$ and AMR-2026-007, Theorem 12.1 holds. This covers R0/R1 without penalty, and R0/R1 with an own-first penalty when $r\le3$. For $r=1$ it covers every rule of AMR-2026-007, §12.2: R3 reduces to R1 (no earlier acts; R3 and R1 rows coincide, 0.523), and HEAP gives every act the same score. A contest penalty breaks invariance when it enters the scores used by the aggregation, as under R1 for every design (Table 7.2); it does not under HEAP-b, whose scores ignore target penalties (at $r=1$ all scores are equal whatever the penalty).

**Proposition 7.5 (ranks under order-consistent rules) [proved].** Assume perceptions are almost surely distinct, scores are not revised, and penalties enter only through the targets. Under R3 with $\theta\ge0$ and HEAP (each insertion lies weakly between its perception neighbours, including the R3 fallback and exhausted HEAP gaps), each judge's scores are weakly increasing in its perceptions (§6, Proposition 6.2). Its within-judge ranks therefore equal its perception ranks except among acts it scored equal, and Borda or Bradley–Terry aggregates depend on any penalty only through those ties. ∎

*Phase diagram* (R0, $\omega=0$, $J_0=9$, own-first penalty $\eta$, $N=20{,}000$; part (4) of `out_alloc_theory.txt`). With the calibrated judge-level SD, the complete panel is the most accurate for $\eta\le0.5$ (0.5605 vs 0.5447 for the BIBD $r=3$ raw at $\eta=0.5$); for $\eta\ge1$ the BIBD $r=3$ raw is (0.5447 vs 0.4940 at $\eta=1$). With twice the judge-level SD, the $r=3$ design with LS (0.5362, unaffected by judge levels) takes over at $\eta\ge1$. For one pair, an early (penalised) act $a$ and a late act $b$ with $q_a-q_b=\Delta>0$, AMR-2026-007, Theorem 12.7 with equal slopes and Proposition 7.1 give the boundary in closed form: comparing $\Phi(\Delta/\sqrt V)$ with $\Phi\big((\Delta-s_0\eta/\kappa)/\sqrt{V_c}\big)$, the $r\le3$ design orders the pair at least as well iff $\eta\ge\eta^*=(\kappa\Delta/s_0)\big(1-\sqrt{V_c/V}\big)$, with $V_c=2\tau^2+2\sigma^2/J_0>0$ and $V>0$ the (fixed) variance of the pair's contrast in the $r\le3$ design. At the base values with the BIBD $r=3$, $\eta^*=0.1184$ (raw) and 0.1421 (LS) for $\Delta=0.5$ [proved; values computed and reproduced by the referee]. The threshold is pairwise; it cannot be applied to designs with unequal pair variances via their average variance. For the top 3 the boundary is higher (between 0.5 and 1 in the simulation), because the penalty touches only three positions.

### 7.4 Trade-offs inside the model

(1) Without position effects, splitting the budget among more judges cannot improve the criteria of Theorem 7.2 under its assumptions; under R1 ($J_0=9$) exact top 3 falls from 0.571 to 0.523. (2) Whether splitting reduces a position effect depends on what the effect is attached to. A penalty on each judge's own first few acts becomes a constant only when each judge sees no more acts than the penalty's length ($r\le3$ here), which removes that penalty's position effect but not other sequential effects; between that and $r=n$ it is redistributed and can grow. With raw means, a penalty attached to the contest's running positions is unaffected by allocation. (3) With few acts per judge, judge levels enter raw means, or LS noise grows by $1/E$; which is worse depends on the judge-level SD. (4) For rank-only or order-consistent scoring, within-judge ranks remove most of the penalty even with the complete panel, at a cost under R1. (5) The model has no fatigue, learning or familiarity effects of judges who see many acts; their direction and size are not modelled.

## 8 Running orders as vertices of the permutohedron: where the advancing set changes

**Question.** With the acts and every random input fixed, each running order determines the three acts that advance. Which swaps of neighbouring positions can change this set, how often do they, and what do the sets of orders with the same outcome look like?

### 8.1 Conventions

- **Orders.** There are $n$ acts $\{1,\dots,n\}$. A running order is a bijection $w$ from positions to acts: $w(k)$ is the act at position $k$. Its *position vector* is $x=w^{-1}\in\mathbb R^n$, where $x_i$ is the position of act $i$.
- **The permutohedron.** $\Pi_n=\mathrm{conv}\{w^{-1}:w\in S_n\}$ has dimension $n-1$ and exactly these $n!$ vertices.
- **Edges.** Two vertices are joined by an edge iff the orders differ by exchanging the acts at positions $k$ and $k+1$. In terms of $w$, this is $w\mapsto ws_k$, where $s_k$ is the adjacent transposition $(k\ k{+}1)$ acting on positions (on $x=w^{-1}$ it is $x\mapsto s_kx$, a left multiplication). Order-theoretic statements below refer to the *right* weak order on $w$, not to the same convention applied to $x$. We call $k\in\{1,\dots,n-1\}$ the *label* of the edge. Every vertex has exactly one edge of each label, so there are $n!/2$ edges of each label and $n!(n-1)/2$ edges in all.
- **Outcome map.** A scoring rule and a fixed draw define $F:S_n\to\binom{[n]}{3}$, $F(w)$ = the advancing set.
  - Random inputs are attached to *acts* ($q_i$, $c_i$, $e_{ij}$, tie key $u_i$); judge and contest effects are order-free.
  - A class is a fibre $F^{-1}(S)$. An edge is a *boundary edge* if $F$ differs at its two ends.
  - A vertex is *stable* if none of its $n-1$ edges is a boundary edge.

### 8.2 Known background

**Fact 8.A (faces of the permutohedron) [known].**

Nonempty faces of $\Pi_n$ correspond to ordered set partitions $(B_1|\dots|B_r)$ of the acts: the orders in which $B_1$ occupies the first $|B_1|$ positions, $B_2$ the next ones, and so on. The face has dimension $n-r$ and is $\cong\Pi_{|B_1|}\times\dots\times\Pi_{|B_r|}$; the $2^n-2$ facets are those with $r=2$.

References: Ziegler (1995), Example 0.10; Postnikov (2009).

**Fact 8.B (normal fan; weak order) [known].**

- The normal fan of $\Pi_n$ is the braid arrangement fan $\{y_i=y_j\}$.
- Faces of a fixed *type* $\alpha=(|B_1|,\dots,|B_r|)$ are exactly the cosets $wS_\alpha$ of the Young subgroup $S_\alpha$, which permutes positions within consecutive blocks. Such a coset is an interval of the right weak order on $S_n$ (covers $w\lessdot ws_k$ when $\ell(ws_k)=\ell(w)+1$), whose Hasse diagram, unoriented, is the graph of $\Pi_n$ with our edges (Björner and Brenti 2005, Chs. 2–3).
- The hypersimplex $\Delta(k,n)=\mathrm{conv}\{e_S:|S|=k\}$ is a generalized permutohedron, and its normal fan coarsens the braid fan (Postnikov 2009). A generic $y$ is maximised over $\Delta(k,n)$ at $e_S$ with $S$ the $k$ largest $y_i$: "top $k$" is the normal-fan map of $\Delta(k,n)$. Hypersimplices are defined explicitly already in MacPherson's 1977 seminar account (§1; pointed out by the referee) and are studied in Gelfand, Goresky, MacPherson and Serganova (1987).

### 8.3 Rules whose dependence on position is block-constant

**Proposition 8.1 (block invariance) [proved].** Let $\alpha=(\alpha_1,\dots,\alpha_r)$ be a composition of $n$, cutting the positions into consecutive blocks $P_1,\dots,P_r$. Its cut labels are $c_t=\alpha_1+\dots+\alpha_t$ for $t<r$. Suppose $F(ws_k)=F(w)$ for every $w$ and every label $k$ that is not a cut label. Then:

- (a) $F$ is constant on the vertex set of every face of type $\alpha$, $\{w: w(P_t)=B_t,\ t=1..r\}$. These faces partition the vertices. There are $n!/\prod\alpha_t!$ of them, each has $\prod\alpha_t!$ vertices, and the graph of each is connected.
- (b) Every boundary edge has a cut label. Exactly a fraction $(r-1)/(n-1)$ of all edges leave their face, and at most that fraction are boundary edges.
- (c) If $r=2$, the faces are facets of type $(\alpha_1,\alpha_2)$, one for each $\alpha_1$-set $A$ of acts. Every edge with the cut label joins the facets of $A$ and $A-i+j$ ($i\in A$, $j\notin A$). The quotient graph is the Johnson graph $J(n,\alpha_1)$, and each adjacent pair of facets is joined by exactly $(\alpha_1-1)!(\alpha_2-1)!$ edges.

*Proof.*

- (a) The $s_k$ with $k$ not a cut label generate the Young subgroup $S_\alpha=S_{P_1}\times\dots\times S_{P_r}$, so $F$ is constant on each coset $wS_\alpha=\{w': w'(P_t)=w(P_t)\ \forall t\}$, which has $\prod\alpha_t!$ elements. Its graph is a Cayley graph of $S_\alpha$, hence connected.
- (b) An edge with a non-cut label stays in its coset. Each label carries exactly $n!/2$ edges, and there are $r-1$ cut labels.
- (c) A cut edge exchanges $i$ at position $\alpha_1$ with $j$ at $\alpha_1+1$, so $A$ becomes $A-i+j$ (Johnson adjacency). The edges joining $A$ and $A-i+j$ fix $i,j$ there and arrange the other acts freely on each side: $(\alpha_1-1)!(\alpha_2-1)!$ edges. As a check, $\binom n{\alpha_1}\frac{\alpha_1\alpha_2}2(\alpha_1-1)!(\alpha_2-1)!=n!/2$. $\square$

All statements were also checked by enumeration (`theory_check.py`, Table 8.1), and confirmed by the referee.

**Corollary 8.2 (the forecasting model of the companion paper) [proved, under the stated condition].** *Condition:* the forecast depends on the running order only through the set of acts in positions 1–3. This is Proposition 1 of the companion forecasting paper (AMR-2026-009), where the running order enters only as the indicator "position $\le3$". Take $n=10$ and $\alpha=(3,7)$. Then:

- Its classes are unions of the $\binom{10}3=120$ facets of type $(3,7)$, each $\cong\Pi_3\times\Pi_7$ with $3!\,7!=30{,}240$ vertices. These are 120 of the $2^{10}-2=1022$ facets of $\Pi_{10}$.
- Only label-3 edges (3rd and 4th acts swapped) can change the forecast: $1/9$ of the $16{,}329{,}600$ edges, each of which changes the early set.
- The 120 early sets form the Johnson graph $J(10,3)$, with 1,260 edges and 21 neighbours each. Every adjacent pair is joined by $2!\,6!=1440$ edges of $\Pi_{10}$.

**Proposition 8.3 (rules that see position only through the penalty) [proved].** Suppose each act's total depends on the order only through the penalty at its own position: $T_i(w)=h_i(p_{x_i})$ for some functions $h_i$, with ties broken by fixed act-attached keys. This holds for R0 and R1 of AMR-2026-007, §12.2 with a penalty $p_k$ subtracted from the target, regime (N), no learning, no revision: $s_{ij}=\mathrm{clip}(\mathrm{rnd}(L_j+\kappa_jz_{ij}-p_{x_i}))$, unrounded for R0. Then:

- (a) If $p_k=p_{k+1}$, no edge with label $k$ is a boundary edge.
- (b) If $p$ is constant on the consecutive blocks of $\alpha$, $F$ factors through the faces of type $\alpha$ (Proposition 8.1).
  - For the step "low start" on the first $k_0$ positions, $\alpha=(k_0,n-k_0)$. The classes are unions of facets, and only label-$k_0$ swaps can change the outcome.
  - If $p$ is constant, $F$ is constant on all of $\Pi_n$. This is AMR-2026-007, Theorems 12.1 and 12.7(d), seen on the permutohedron.

*Proof.* Swapping positions $k$ and $k+1$ changes only $x_i$ and $x_j$ for the two acts involved. With $p_k=p_{k+1}$, both totals are unchanged. Apply Proposition 8.1. $\square$

The hypothesis $T_i=h_i(p_{x_i})$ cannot be weakened to mere separability, $T_i=g_i(x_i)$; this was pointed out by the referee. *Counterexample:* $n=4$, constant $p$, and $g_1(k)=k$, $g_2\equiv1.5$, $g_3\equiv10$, $g_4\equiv11$. With acts 1 and 2 in positions 1 and 2, the top 3 is $\{2,3,4\}$. After swapping them it is $\{1,3,4\}$.

**Proposition 8.4 (additive penalties: the hypersimplex fan) [proved].** *Assumptions:* the order enters *only* through an additive penalty, $T_i(w)=A_i-Jp_{x_i}$, where $A_i$ collects everything order-free (R0, regime (N), no learning, no revision). Ties are broken by fixed act-attached keys $u_i$. Put $v_w=(p_{x_1},\dots,p_{x_n})$, the vertex of the "permutohedron of $p$", $\Pi(p)=\mathrm{conv}\{\text{permutations of }p\}$, that corresponds to $w$. Then
$$F(w)=\text{top-3 set of }A-Jv_w\quad(\text{ties by }u),$$
a vertex of $\Delta(3,n)$ maximising the functional $A-Jv_w$.

- (a) $F$ is the vertex map $\Pi_n\to\Pi(p)$ followed by the normal-fan map of $\Delta(3,n)$.
- (b) Suppose equal penalty values occupy *consecutive* blocks of positions, of sizes $\alpha$ (for example, $p$ weakly monotone). Then the vertices of $\Pi(p)$ are in bijection with the faces of $\Pi_n$ of type $\alpha$, and the vertex map collapses each such face to a vertex. Otherwise the fibres need not be faces: for $p=(0,1,0,1)$ a fibre fixes the pair of acts in positions $\{1,3\}$.
- (c) For a *linear* penalty $p_k=\beta k$ ($\beta>0$), $\Pi(p)=\beta\,\Pi_n$. On $\mathbb R^n$ the set where $S$ wins *strictly* (no ties at the cut) is
$$\frac{A}{J\beta}-\mathrm{int}\,C_S,\qquad C_S=\{z:\ z_s\ge z_t\ \ (s\in S,\ t\notin S)\},$$
  where $C_S$ is the normal cone of $\Delta(3,n)$ at $e_S$. The walls lie on the translated braid hyperplanes $x_s-x_t=(A_s-A_t)/(J\beta)$. The fixed tie keys assign the boundary pieces, so the complete decision regions are not open cones.

*Proof.* Substitute and use Fact 8.B. For (b), two permutations of $p$ coincide iff they give every act the same value. When each value occupies a consecutive block of positions, this is the condition $w(P_t)=w'(P_t)$ that defines a face of type $\alpha$. For (c), $x\mapsto A-J\beta x$ lies in $\mathrm{int}\,C_S$ iff $x\in A/(J\beta)-\mathrm{int}\,C_S$, because $C_S$ is a cone. $\square$

**Proposition 8.5 (connected classes under monotone position effects) [proved; statement and proof by the referee, checked line by line by us].** Suppose $T_i(w)=g_i(x_i)$, where every $g_i$ is weakly monotone in the position, *in the same direction for all acts*, and ties are broken by fixed act keys (compare $(g_i,u_i)$ lexicographically). Then every nonempty class "the top $k$ is $S$" induces a connected subgraph of the graph of $\Pi_n$.

*Proof.* Reverse positions if necessary, so that every $g_i$ weakly decreases (earlier is better). Fix an order $w$ in the class of $S$.

1. *Winners to the front.* Swap any loser directly preceding a winner: the winner weakly improves, the loser weakly worsens, so $S$ stays the top set. This ends with $S$ in positions $1..k$.
2. *Separate.* Now winners' scores depend only on the prefix arrangement and losers' only on the suffix; the class condition is "worst winner beats best loser". Fix a prefix arrangement $W$ maximising the worst winner, and a suffix arrangement $L$ minimising the best loser. Any combination of current or optimal prefix with current or optimal suffix is in the class.
3. *Install $W$, right to left.* For $t=k,\dots,1$, slide $W$'s act for position $t$ rightwards to $t$. Its score falls to its value in $W$, which beats every loser, so it beats them throughout; passed winners improve; filled positions are not disturbed.
4. *Install $L$, left to right.* Symmetrically, the sliding loser rises only to its value in $L$, which every winner of $W$ beats; passed losers get worse.

Every swap stays in the class, and every order of the class reaches the same order $WL$. $\square$

*Consequence.* Under R0/R1 with any weakly monotone penalty (step or linear), totals are weakly monotone in position in the same direction, since rounding and clipping are monotone, so all classes are connected. This explains why no disconnected class appeared in 910 linear-penalty draws (900 in the referee's runs). Proposition 8.1 alone gives connectivity of faces, not of unions of faces.

### 8.4 Order-dependent rules: computation

Under R3, HEAP-b and disclosure (A) an act's score depends on earlier acts, so none of the propositions applies.

- **Mechanisms** (AMR-2026-007, §12.11): R1; R3 base; step $\eta=1.5$ (anchor set) under R0, R1, R3; R3 with $\theta=0.5$, $\eta=2$; HEAP-b; R3 under disclosure (A), $\lambda=1$, level and spread; and R0 with a linear penalty $0.3(k-1)$ points per judge.
- **Exact enumeration** ($J=7$, scores 80–99) [computed for the given draws]. At $n=5,6,7$, all vertices and edges for 300 draws per mechanism; at $n=10$, all $10!=3{,}628{,}800$ vertices and $16{,}329{,}600$ edges for 10 draws per mechanism (seeds 1000–1009; `perm_enum.py`).
- **Sampling.** We also sampled 2,000 draws at $n=10$, with 30 random vertices each and all their edges (`perm_sample.py`, seed 50000).

**Table 8.2. Boundary edges by label at $n=10$** (sampled, 2,000 draws; the share of edges with label $k$ whose two ends advance different sets. SE ≤ 0.004 for the boundary shares; ≤ 0.007 for stable vertices; ≤ 0.011 for the last column)

| mechanism | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | all | stable vertices | true top 3 advance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 (no order mechanism) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | order-free |
| R0 + step | 0 | 0 | .359 | 0 | 0 | 0 | 0 | 0 | 0 | .040 | .641 | .391 |
| R1 + step | 0 | 0 | .360 | 0 | 0 | 0 | 0 | 0 | 0 | .040 | .639 | .386 |
| R0 + linear | .102 | .100 | .094 | .092 | .085 | .078 | .071 | .061 | .052 | .082 | .620 | .320 |
| R3 base | .018 | .021 | .022 | .019 | .017 | .014 | .011 | .010 | .007 | .016 | .900 | .522 |
| R3 + step | .025 | .031 | .224 | .040 | .032 | .025 | .019 | .014 | .011 | .047 | .709 | .478 |
| R3, θ=0.5, step 2 | .001 | .001 | .317 | .010 | .007 | .005 | .004 | .003 | .002 | .039 | .670 | .444 |
| HEAP-b | .210 | .179 | .098 | .062 | .044 | .032 | .026 | .019 | .016 | .076 | .626 | .466 |
| R3 + disclosure (A) | .199 | .167 | .099 | .070 | .048 | .034 | .025 | .019 | .015 | .075 | .668 | .509 |

For the 57% of draws in which the 3rd and 4th best qualities are less than 0.25 SD apart, the overall boundary share rises for every mechanism. The relative rise is 12–24% (overall) for the step and history-dependent rules, but only 9% for the linear penalty, whose label-8 and label-9 shares do not rise at all (0.061, 0.052). The share of vertices at which the true top 3 advance falls by 28–30% relative (`out_sample_n10.txt`).

**Table 8.3. Shape of the classes at $n=10$** (exact enumeration of all vertices and edges, 10 draws per mechanism; means over the draws)

| mechanism | draws with constant $F$ | classes | connected components | draws with a disconnected class | eff. number of classes | largest class share |
|---|---|---|---|---|---|---|
| R1 | 2/2 | 1 | 1 | 0 | 1 | 1 |
| R0 + step | 1/10 | 5.8 | 5.8 | 0 | 3.82 | .60 |
| R1 + step | 1/10 | 5.7 | 5.7 | 0 | 3.80 | .60 |
| R0 + linear | 0/10 | 13.7 | 13.7 | 0 | 6.41 | .44 |
| R3 base | 5/10 | 2.0 | 2.7 | 3/10 | 1.03 | .99 |
| R3 + step | 1/10 | 4.5 | 18.6 | 9/10 | 2.09 | .77 |
| R3, θ=0.5, step 2 | 1/10 | 4.5 | 5.1 | 2/10 | 2.78 | .68 |
| HEAP-b | 1/10 | 6.4 | 127.5 | 9/10 | 2.37 | .71 |
| R3 + disclosure (A) | 2/10 | 4.4 | 595.9 | 8/10 | 1.48 | .89 |

The effective number of classes is $\exp$ of the entropy of the class sizes.

The same pattern holds in the exact runs at $n=5,6,7$ (`out_enum_summary.txt`), which the referee reproduced independently for HEAP-b, R3 + step and the linear penalty:

- separable rules: never a disconnected class;
- HEAP-b: disconnected classes in 33%, 60% and 78% of draws;
- disclosure (A): in 39%, 54% and 72%.

**What the computations show** (for these draws and parameters):

1. **Penalty-only rules behave as proved.** Under R0/R1 with the step, only label 3 carries boundary edges (Proposition 8.3). About 36% of the label-3 edges are boundaries, so about 64% of vertices are stable. The classes are unions of the facets of Corollary 8.2, and they are connected (Proposition 8.5).
2. **R3 spreads the effect thinly**: 1.6% of edges without a penalty. With the step, label 3 dominates (0.22) and the neighbouring labels get 2–4%; $\theta=0.5$ concentrates the effect on label 3 again.
3. **History-dependent rules are early-heavy.** Under HEAP-b and (A), boundary shares fall with the label, from about 0.2 (positions 1–2) to about 0.015 (positions 9–10): early acts fix the reference points for all later scores.
4. **History-dependent rules fragment the classes**, into up to several hundred components at $n=10$; for R0/R1 with a monotone penalty, step or linear, each class is connected (Proposition 8.5).

### 8.5 Summary

- Penalty constant on consecutive blocks: the outcome is constant on faces of the corresponding type, and only the fraction $(r-1)/(n-1)$ of swaps across block boundaries matters ($1/9$ for "first three or not" at $n=10$). Additive penalty: a hypersimplex normal-fan map on a vertex of $\Pi(p)$; monotone penalty: connected classes.
- Scores depending on earlier acts: every swap can matter, mostly early ones for rank-only and disclosure rules, and the classes break into many pieces.

**Table 8.1. Counting checks** (`out_theory_check.txt`, exhaustive)

| $n$ | type $\alpha$ | faces (formula) | vertices per face | components | labels leaving faces | boundary fraction |
|---|---|---|---|---|---|---|
| 5–8 | $(3,n-3)$ | $\binom n3$ ✓ | $3!(n-3)!$ ✓ | = faces | {3} | $1/(n-1)$ ✓ |
| 7 | (1,2,4) | 105 ✓ | 48 | 105 | {1,3} | 1/3 ✓ |
| 8 | (2,3,3) | 560 ✓ | 72 | 560 | {2,5} | 2/7 ✓ |

For $\alpha=(3,n-3)$: quotient $J(n,3)$, $2!(n-4)!$ edges per adjacent pair ✓.

## 9 Pairwise majorities among three acts: when cycles vanish and when they sharpen

### 9.1 Setting

There are three acts $a,b,c$ and $J$ judges. Judge $j$ has a private value $x_{ij}$ for act $i$ (a perception), and possibly an integer score $s_{ij}$.

- **Pairwise majority.** Act $a$ *beats* $b$ if strictly more judges prefer $a$ to $b$ than the reverse; with integer scores, equal scores mean abstention, and equal counts mean *no* majority.
- **Cycle and Condorcet winner.** A *cycle* is three strict majorities forming a cycle. A *Condorcet winner* (CW) beats both other acts. Under scores, "no CW" also includes missing pairwise majorities.
- **Total-score winner:** the largest sum of scores, ties broken at random.
- **Plurality winner:** each judge votes for the act it perceives as best; the most votes wins, ties broken at random.
- **CW:** defined from perceptions.

### 9.2 Impartial culture [known]

Under *impartial culture*, each judge's ranking is uniform over the $3!=6$ orders, independently across judges.

- For odd $J$, $P(\text{cycle})$ rises from $1/18$ at $J=3$ to
$$\lim_{J\to\infty}P(\text{cycle})=\tfrac14-\tfrac3{2\pi}\arcsin\tfrac13\approx0.0877 .$$
  For even $J$ it is smaller; at $J=4$ a strict cycle is impossible. Each margin is even, the three cyclic margins sum to at most $J$, and a cycle would need all three to be $\ge2$.
- The limit is due to Guilbaud (1952). Exact finite-$J$ values go back to Garman and Kamien (1968), Niemi and Weisberg (1968) and Gehrlein and Fishburn (1976). For a survey see Gehrlein (2002).
- *Reason.* One judge's cyclic indicators have covariance $-1/12$, so the signed votes have unit variance and covariance $-1/3$; the scaled cyclic margins tend to a normal vector with these moments, and the orthant formula gives $2(\frac18+\frac3{4\pi}\arcsin(-\frac13))$.
- In the infinite-electorate limit, impartial culture maximises the cycle probability among cultures with a transitive weak population majority (Tsetlin, Regenwetter and Grofman 2003).

**Table 9.1** [computed exactly by convolution over judges; reproduced exactly by the referee, e.g. $5/72$ at $J=5$]

| $J$ | 3 | 5 | 7 | 9 | 15 | 25 | 51 | ∞ |
|---|---|---|---|---|---|---|---|---|
| $P(\text{cycle})$ | .05556 | .06944 | .07502 | .07798 | .08198 | .08432 | .08607 | .08774 |

**Scoring rules and the CW [known].** Condorcet efficiency of scoring rules under impartial culture is studied by Gehrlein and Fishburn (1978) and Gehrlein and Lepelley (2011). For three candidates the large-electorate limits are tabulated as $0.7572$ (plurality) and $0.9012$ (Borda); we take these values from the referee's check of a published table and have not read the table ourselves. The exact values at $J=5$ are $166/201=0.8259$ and $377/402=0.9378$ (referee's enumeration).

Our Monte Carlo (400,000 profiles per $J$) gives $0.825$/$0.938$ at $J=5$ and $0.761$/$0.902$ at $J=1001$ (finite-$J$ estimates; the referee's $J=100{,}001$ run gives $0.7579$/$0.9011$); plurality and Borda disagree in 23–24% of profiles.

### 9.3 A common value plus noise: cycles vanish

**Model C.**

$x_{ij}=\mu_i+\sigma e_{ij}$ ($\sigma>0$), with common values $\mu_i=q_i+\tau c_i$ independent of the errors, and $e_{ij}$ i.i.d. continuous. Then $D=e_a-e_b$ is symmetric; neither Gaussian nor symmetric errors are needed. Judge levels and slopes do not affect comparisons.

**Theorem 9.1 (cycles vanish) [proved].**

(a) *Fixed values.* Suppose the $\mu_i$ are distinct, and $p_{ab}=P(x_a>x_b)>\frac12$ whenever $\mu_a>\mu_b$; this holds when $D$ has positive density near 0. Then
$$P(\text{the majority relation is not the strict order of }\mu)\le\sum_{\text{pairs}}\exp\{-J(2p_{ab}-1)^2/2\},$$
where a missing majority counts as a failure. The exact exponential rate of this failure probability is
$$\min_{ab}\bigl[-\tfrac12\log(4p_{ab}(1-p_{ab}))\bigr]$$
(binomial tail rates; the referee's remark). This is a rate for order failure, which may be faster for the smaller event "cycle".

*Integer scores.* The same bound holds for integer scores with abstention, with $2p_{ab}-1$ replaced by the score margin $\rho_{ab}=P(s_a>s_b)-P(s_b>s_a)$, **provided** $\rho_{ab}>0$ for every pair oriented by $\mu$. Gaussian errors with the R1 quantiser of AMR-2026-007, §12.2 satisfy this. Monotone quantisers in general need not: "the scores separate the two acts with positive probability" is *not* enough. (Corrected after the referee's report.)

*Counterexample (the referee's; checked).* Let $e=K+U$, with $K$ uniform on $\{0,10,20\}$ and $U$ uniform on $[-0.1,0.1]$, let $\sigma=1$, take values $0, 0.01, 0.02$, and score by rounding. Every score equals its own $K$. So scores differ with probability $2/3$, yet every population margin is 0. The signed cyclic votes have variance $2/3$ and covariance $-8/27$, i.e. correlation $-4/9$, and
$$P(\text{cycle})\to\tfrac14-\tfrac3{2\pi}\arcsin\tfrac49=0.0301 .$$

(b) *Random values.* Suppose $\mu_a,\mu_b,\mu_c$ are i.i.d. with a bounded continuous density $g$, independent of the errors, and $D$ has a density $f_D$ that is finite, positive and continuous at 0. Then, along odd or even $J$,
$$J\cdot P(\text{cycle})\longrightarrow C=\frac{\sigma^2\int g^3}{8f_D(0)^2}.$$
For Gaussian errors and $\mu\sim N(0,s^2)$ this is $C=\sigma^2/(4\sqrt3\,s^2)$. The common noise $\tau$ enters only through $s^2=1+\tau^2$.

*Proof of (b).*

1. The labelled gaps $d=(\mu_a-\mu_b,\mu_b-\mu_c)$ have density $h$ with $h(0)=\int g^3$ and $h\le\|g\|_\infty^2$. Put $d=\sigma m/(2f_D(0)\sqrt J)$.
2. The cyclic vote vectors are bounded, so a triangular-array central limit theorem applies. The scaled margins tend to a normal vector with means $(m_1,m_2,-m_1-m_2)$, unit variances and covariances $-1/3$: near equal values each judge's order is uniform. Hence $P(\text{cycle}\mid d)\to G(m)$, the probability of the positive or negative orthant. Boundary (tie) probabilities vanish in the limit, so odd and even $J$ give the same limit.
3. Let $R=\max\mu-\min\mu$. A cycle needs the reversal of a pair whose gap is at least $R/2$. By (a), $P(\text{cycle}\mid d)\le A\exp(-cJ\min(R^2,1))$.
4. Splitting at $|d|\le\epsilon$ (the complement contributes $O(Je^{-cJ})$), dominated convergence gives $J\,P\to h(0)\frac{\sigma^2}{4f_D(0)^2}\iint G$.
5. **Lemma:** $\iint G\,dm=\frac12$. For fixed $Z$, the set of $m$ with $Z+(m_1,m_2,-m_1-m_2)$ in the positive orthant is the triangle $m_1>-Z_1$, $m_2>-Z_2$, $m_1+m_2<Z_3$. Its area is $S_+^2/2$, where $S=Z_1+Z_2+Z_3$; the negative orthant gives $S_-^2/2$. So the integral is $E[S^2]/2=(3-6\cdot\frac13)/2=\frac12$.
6. In the Gaussian case, $f_D(0)=1/(2\sqrt\pi)$ and $\int g^3=1/(2\pi\sqrt3 s^2)$. $\square$

Two kinds of decay must be kept apart:

- for fixed distinct gaps, the decay is exponential;
- unconditionally, it is $C/J$, and the leading contribution comes from gaps of order $J^{-1/2}$.

Finite-$J$ parity effects are large. For example, the referee finds $J\cdot P=0.046$ at $J=50$ against $0.094$ at $J=51$. For finalists (the top 3 of 10 acts, which are dependent order statistics) the constant is not the $C$ above. We have not computed it.

**Table 9.2. $P(\text{cycle}\mid\text{gaps})$, Gaussian errors** [computed: exact in the judges, Gaussian orthant probabilities; reproduced by the referee]. Gaps $\mu_a-\mu_b$, $\mu_b-\mu_c$ in units of $\sigma$.

| gaps | J=5 | 7 | 9 | 15 | 51 | ∞ |
|---|---|---|---|---|---|---|
| 0, 0 | .0694 | .0750 | .0780 | .0820 | .0861 | .0877 |
| .1, .1 | .0672 | .0717 | .0736 | .0746 | .0629 | 0 |
| .2, .2 | .0608 | .0625 | .0619 | .0562 | .0246 | 0 |
| .3, .3 | .0514 | .0499 | .0465 | .0352 | .0053 | 0 |
| .5, .5 | .0303 | .0243 | .0187 | .0080 | .00005 | 0 |
| 1, 1 | .0027 | .0009 | .0003 | .00001 | 0 | 0 |

At small nonzero gaps the probability first rises with $J$ toward the impartial-culture value, then falls to 0. At equal values (first row) the limit is the impartial-culture value.

**Table 9.3. Unconditional $P(\text{cycle})$, Gaussian errors, i.i.d. $N(0,s^2)$ values** [simulated, $4\times10^5$ triples per cell, seed 20261219+J, SE ≤ 0.0003; the referee's independent runs agree within 2 SE]

| $\sigma$, $\tau$ | J=5 | 7 | 9 | 15 | 51 | 151 | $C$ |
|---|---|---|---|---|---|---|---|
| .83, 0 | .0119 | .0098 | .0082 | .0059 | .0019 | .00067 | .0994 |
| $J\cdot P$ | .060 | .069 | .074 | .089 | .099 | .101 | |
| .83, .5 | .0098 | .0080 | .0067 | .0048 | .0016 | .00052 | .0795 |
| 1.5, 0 | .0282 | .0249 | .0216 | .0160 | .0059 | .0021 | .3248 |

**Finalists and integer scores** [simulated, $N=2\times10^5$].

- *Design.* The three acts are the top 3 of ten i.i.d. $N(0,1)$ qualities. Scores follow rule R1 with the base calibration ($\sigma=0.833$, scale 80–99). The referee reproduced the magnitudes with $N=6\times10^5$.
- *Cycles in perceptions:* $0.032$, $0.029$, $0.026$, $0.020$, $0.009$ for $J=5,7,9,15,51$.
- *Cycles in scores* are rarer ($\approx0.005$ at $J=5$), because abstentions break strict majorities.
- *"No strict CW" in scores* is common: $0.17$ at $J=5$, $0.08$ at $J=15$, $0.027$ at $J=51$, mostly from pairwise ties.
- *Width.* Points per SD leave perception cycles exactly unchanged (run differences are noise); halving them removes most score cycles ($0.0007$ at $J=5$) and raises "no CW" to $0.19$.

### 9.4 Heterogeneous judges: the population decides

Judges are i.i.d. draws from a fixed *population*. Examples are type bonuses $b_{jg}$ for an act's style $g$, or $x_{ij}=\langle w_j,q_i\rangle+\sigma e_{ij}$ with weights $w_j$. Let
$$\rho_{ab}=P(a\succ_jb)-P(b\succ_ja)$$
for a random judge.

**Theorem 9.2 (trichotomy) [proved].**

- (i) *Strict population, transitive.* If $\rho_{ab},\rho_{bc},\rho_{ca}$ are all nonzero and the population relation is transitive, then $P(\text{cycle})\le\sum\exp(-J\rho^2/2)\to0$.
- (ii) *Strict population, cyclic.* If they are all nonzero and the relation is cyclic, then $P(\text{cycle})\ge1-\sum\exp(-J\rho^2/2)\to1$.
- (iii) *Population ties.* If some $\rho=0$, the limit depends on the distribution. Three examples (the referee's; checked):
  - equal mass on $abc$ and $acb$ gives 0 for every $J$, because $a$ wins unanimously;
  - masses $\frac12,\frac14,\frac14$ on $abc,bca,cab$ give cyclic margins $(\frac12,\frac12,0)$, and the limit is $\frac12$;
  - impartial culture gives $0.0877$.

*Winners.* Assume the scores have finite mean and the population maximisers are unique. Then:

- the total-score winner converges to the act with the largest mean score;
- the plurality winner converges to the act most often perceived best;
- if a population CW exists, the sample CW equals it with probability $\to1$.

Disagreement between two rules then tends to 1 if their population winners differ, and to 0 if they coincide. In a cyclic population there is no population CW; disagreement *conditional on a sample CW* conditions on an increasingly rare event and is not covered.

*Proof.* Hoeffding's inequality for each pair, and the law of large numbers for mean scores and vote shares. For (iii), see the examples. $\square$

**Proposition 9.3 (sufficient conditions for a transitive population relation) [proved unless marked].**

- (a) *Model C* with i.i.d. continuous errors whose difference has positive density near 0. The population order is the order of $\mu$.
- (b) *Centrally symmetric weights.* Let $x_{ij}=\langle w_j,q_i\rangle+\sigma e_{ij}$, with $w-w_0$ centrally symmetric and independent of the i.i.d. errors. Put $Y=\langle w-w_0,q_a-q_b\rangle+\sigma(e_a-e_b)$ and $c=\langle w_0,q_a-q_b\rangle\ne0$. Then $Y$ is symmetric and
$$\rho_{ab}=E[\mathrm{sign}(c+Y)]=\mathrm{sign}(c)\bigl[P(|Y|<|c|)+\tfrac12P(|Y|=|c|)\bigr].$$
  If $P(|Y|<|c|)>0$ for each pair, the population order is the order of $\langle w_0,q_i\rangle$. This is the linear-utility analogue of the results for symmetric distributions of ideal points (Davis, DeGroot and Hinich 1972). For instability without symmetry, see McKelvey (1976).
- (c) *One dimension, same-sign weights* ($w_j\ge0$, with positive mass on $w_j>0$, and i.i.d. errors as in (a)). Given $w$, each pair's margin has the sign of $w(q_a-q_b)$ or is 0, and averaging keeps the direction. This is a separate condition: nonnegative weights need not be centrally symmetric, so (b) does not cover it.
- (d) *One dimension without noise* [known]. If $x_{ij}=w_jq_i$ (single-crossing) or $x_{ij}=-|q_i-\theta_j|$ (single-peaked), every sample majority relation is transitive (Black 1948; Gans and Smart 1996). For linear utilities the margin is $(\#\{w>0\}-\#\{w<0\})\,\mathrm{sign}(q_a-q_b)$. With individual indifference (e.g. $w_j=0$), majority ties can occur even for odd $J$, so the relation need not be complete and strict.

**Population cycles do occur.** The examples below use Gaussian errors, $\sigma=0.833$ (the base set), and $N=2\times10^5$ ($2\times10^4$ for $J\ge151$). The referee's recomputation ($\sigma=0.83$) gives the same relations.

- **H1 (type bonuses).** The common values are equal. Three equally likely judge types give the three styles bonuses $1.5\cdot(2,1,0)$, $1.5\cdot(0,2,1)$ and $1.5\cdot(1,0,2)$: a Latin square, i.e. Condorcet's profile with noise. Each pairwise population probability is $0.601$, so the relation is cyclic.
- **H2 (one dimension, mixed signs).** The qualities are $0$, $0.79$, $1.59$, and $w=+1$ (probability 0.6) or $-3$ (probability 0.4). For a gap $\delta>0$, $\rho(\delta)=2[0.6\Phi(\delta/\sigma\sqrt2)+0.4\Phi(-3\delta/\sigma\sqrt2)]-1$ is negative for $0<\delta<\delta_*$ and positive above, with $\delta_*=1.13$. The two small gaps therefore go one way and the large gap the other, giving a population cycle with $\rho\approx0.08$–$0.09$. Without noise the relation would be transitive, by (d).
- **H3 (two dimensions, Gaussian weights).** Acts at $(1,0)$, $(0,1)$, $(0.6,0.6)$; weights $N((1,0.8),0.7^2I)$. The relation is transitive by (b): $c>a>b$.
- **H4 (intense minority).** 75% of judges give act $a$ +1.0; 25% give act $b$ +4.0; act $c$ has +0.2. The relation is transitive, $a>b>c$, and the population CW is $a$. But $b$ has the largest mean *perceived value*, $1.00$ against $0.75$ (unrounded perceptions). Totals in this example sum perceptions.

**Table 9.4. Heterogeneous examples** [simulated; SE ≤ 0.002 for $J\le51$, ≤ 0.004 beyond]. The values are in `out_cycles_hetero.txt` (see Reproducibility).

| example | quantity | J=5 | 9 | 15 | 51 | 151 | 501 |
|---|---|---|---|---|---|---|---|
| H1 | cycle | .184 | .288 | .407 | .786 | .982 | 1.000 |
| H2 | cycle | .062 | .102 | .147 | .332 | .618 | .924 |
| H3 | cycle | .062 | .067 | .065 | .041 | .011 | .0002 |
| H3 | plurality ≠ CW (given a CW) | .173 | .186 | .207 | .257 | .328 | .486 |
| H4 | cycle | .043 | .039 | .028 | .003 | .0001 | 0 |
| H4 | total ≠ CW (given a CW) | .295 | .360 | .435 | .691 | .887 | .989 |

In H3 the population CW is $(0.6,0.6)$ but the plurality favourite is $(1,0)$ (36.3% against 35.2%), so they separate, slowly, as $J$ grows. H2 approaches 1 slowly because its margins are small.

### 9.5 Total score, plurality and the CW in Model C

**Table 9.5. Finalists (top 3 of 10), R1 scores (base set), $\tau=0$** [simulated, $N=2\times10^5$ per cell]

| quantity | J=5 | 7 | 9 | 15 | 51 |
|---|---|---|---|---|---|
| total ≠ plurality | .210 | .187 | .176 | .145 | .086 |
| total ≠ CW (given a CW) | .155 | .146 | .138 | .116 | .072 |
| plurality ≠ CW (given a CW) | .094 | .088 | .086 | .078 | .052 |
| all three agree (given a CW) | .781 | .799 | .808 | .837 | .897 |
| total picks the best act | .726 | .758 | .778 | .821 | .898 |
| plurality picks the best act | .679 | .715 | .737 | .785 | .875 |
| CW is the best act | .686 | .720 | .740 | .788 | .877 |

Width variants (points per SD $\times0.5$, $\times2$, continuous) change entries by at most $0.025$. With $\tau=0.5$, disagreements are smaller (total ≠ plurality $0.171$ at $J=5$, $0.063$ at $J=51$), but every rule finds the best act less often ($0.60$–$0.66$), since common noise affects all judges alike. By Theorem 9.2 and Proposition 9.3(a) all disagreements tend to 0 in Model C. At every simulated $J$ the total score picks the best act most often, a property of this design.

### 9.6 Summary (under the stated assumptions)

- Model C: exponential decay of cycles for fixed distinct values; $P(\text{cycle})\sim C/J$ unconditionally, from gaps of order $J^{-1/2}$.
- Strict population relation: more judges remove cycles if it is transitive and make them certain if it is cyclic; population ties are a third, distribution-dependent case. Transitivity holds under Model C, centrally symmetric weights, same-sign one-dimensional weights, and noiseless one-dimensional preferences, and can fail otherwise.
- With unique population winners, the same alternatives govern agreement of the total-score, plurality and Condorcet winners.

## 10 Fourier decomposition of the running-order effect over the symmetric group

This section studies a **property of the scoring model** of AMR-2026-007, §12 (with the type mechanisms of AMR-2026-007, §12.12). It uses no contest data and says nothing about any real performer, judge or edition. Types are neutral labels A and B. **[proved]** marks results proved here, **[known]** cited facts, and [computed] program output (seeds in Reproducibility). The method is the spectral analysis of functions on the symmetric group (Diaconis 1988, 1989); we claim no novelty for it. A related recent use concerns order effects in language-model selection (Yuan and Yuan 2026).

### 10.1 The question

Fix $n$ acts with qualities $q_1,\dots,q_n$ and types $g_1,\dots,g_n$ (a "field"). For a running order $\pi\in S_n$, with $\pi(a)$ the position of act $a$, let

$$f_i(\pi)=P(\text{act } i \text{ is among the three selected}\mid \pi),$$

the probability over all other randomness of the model (judge noise, levels, slopes, tie-breaks). As $\pi$ ranges over $S_n$, $f_i$ varies. We ask how much of this variation is explained

- (α) by act $i$'s own position $\pi(i)$ alone ($n$ numbers);
- (β) by additive position effects of all acts, $\sum_a A_a(\pi(a))$ (the whole first-order part);
- by pairs of acts: the unordered component (which two positions a pair occupies) and the ordered component (what ordered positions add after the lower parts are removed; this is not all of "which comes first", since $1[\pi(a)<\pi(b)]$ has a first-order part);
- and what is left beyond pairs.

"Predicting from running position" can mean (α) or (β). The two differ when an act's chance depends on where *other* acts stand.

### 10.2 The decomposition

Let $L^2(S_n)$ carry the uniform measure, with $\langle f,h\rangle=E_\pi[f h]$. Define the nested subspaces

$$U_0=\text{constants}\subset U_1=\operatorname{span}\{1[\pi(a)=k]\}\subset U_{2u}=\operatorname{span}\{1[\{\pi(a),\pi(b)\}=\{k,l\}]\}\subset U_{2o}=\operatorname{span}\{1[\pi(a)=k,\pi(b)=l]\}.$$

**Fact 10.1 [known].** Let $W_\lambda\subset L^2(S_n)$ be the isotypic component of the irreducible representation $S^\lambda$ (under left and right translation), of dimension $d_\lambda^2$. Then
$U_1=W_{(n)}\oplus W_{(n-1,1)}$, $U_{2u}=U_1\oplus W_{(n-2,2)}$ and $U_{2o}=U_{2u}\oplus W_{(n-2,1,1)}$.

This follows from Young's rule for $M^{(n-1,1)}$, $M^{(n-2,2)}$, $M^{(n-2,1,1)}$ (Diaconis 1988, ch. 8; Diaconis 1989, §§2–3). The computed ranks of the spanning sets equal $\sum d_\lambda^2$: 26/107/207 ($n=6$), 37/233/458 ($n=7$), 82/1307/2603 ($n=10$).

We report shares of $\operatorname{Var}_\pi f_i>0$ (pooled: of the sum over acts, $>0$):

- $(n-1,1)=\|P_{U_1}f\|^2-\mu^2$;
- $(n-2,2)=\|P_{U_{2u}}f\|^2-\|P_{U_1}f\|^2$, the effect of the unordered positions of pairs;
- $(n-2,1,1)=\|P_{U_{2o}}f\|^2-\|P_{U_{2u}}f\|^2$, what ordered-pair positions add beyond the lower components;
- "rest" $=\|f\|^2-\|P_{U_{2o}}f\|^2$, the components $(n-3,3)$, $(n-3,2,1)$, … (three or more acts jointly);
- (α), which is a part of $(n-1,1)$.

By Plancherel the four disjoint components $(n-1,1)$, $(n-2,2)$, $(n-2,1,1)$, rest add up to 1; (α) lies inside $(n-1,1)$.

**Proposition 10.2 (first-order part) [proved].** Let $\mu=E f$, $M(a,k)=E[f\mid\pi(a)=k]$ and $C=M-\mu$. Then the rows and columns of $C$ sum to 0, and

$$P_{U_1}f(\pi)=\mu+\frac{n-1}{n}\sum_a C(a,\pi(a)),\qquad \|P_{U_1}f-\mu\|^2=\frac{n-1}{n^2}\sum_{a,k}C(a,k)^2 .$$

*Proof.* Row sums: $\sum_k M(a,k)=n\,E[f]$ because $\sum_k P(\pi(a)=k)=1$ and each $P(\pi(a)=k)=1/n$. Column sums: $\sum_a M(a,k)=n\,E[f\sum_a 1[\pi(a)=k]]=nE f$. Put $h(\pi)=\sum_b A(b,\pi(b))$ with $A=\frac{n-1}{n}C$. For $b\ne a$, given $\pi(a)=k$ the position $\pi(b)$ is uniform on the other $n-1$ positions. Since the rows of $A$ sum to 0, $E[A(b,\pi(b))\mid\pi(a)=k]=-A(b,k)/(n-1)$. Summing over $b\ne a$ and using that the columns of $A$ sum to 0 gives $E[h\mid\pi(a)=k]=A(a,k)+A(a,k)/(n-1)=\frac{n}{n-1}A(a,k)=C(a,k)$. Hence $E[(f-\mu-h)\,1[\pi(a)=k]]=0$ for all $a,k$, and $h\in U_1$, so $\mu+h=P_{U_1}f$. Finally $\|h\|^2=E[h(f-\mu)]=\sum_b\sum_k A(b,k)\,C(b,k)/n=\frac{n-1}{n^2}\sum C^2$. $\square$

**Proposition 10.3 (own position, α) [proved].** The projection of $f_i$ onto $\operatorname{span}\{1[\pi(i)=k]\}_k$ is $M(i,\pi(i))$. Its variance $\frac1n\sum_k C(i,k)^2$ is at most the first-order variance $\frac{n-1}{n^2}\sum_{a,k}C(a,k)^2$.

*Proof.* The indicators $1[\pi(i)=k]$ are orthogonal with squared norm $1/n$, so the projection is the conditional mean. The inequality holds because this span is contained in $U_1$. $\square$

The difference between (β) and (α) is the variance explained by where the *other* acts stand, additively.

**Proposition 10.4 (exchangeable acts) [proved].** If all acts have the same quality and type, then $f_i(\pi)=M(i,\pi(i))$. All variation is then (α), and every higher component is 0.

*Proof (coupling).* The whole pipeline of AMR-2026-007, §12, including history-dependent scoring, outcome tie-breaks and the earliest-position revision rule, uses an act only through its quality and type. Feed two orders the same position-indexed random inputs: with identical qualities and types, the scores and selected positions coincide. So the selection probability of position $k$ is the same for every order, and $f_i$ depends only on $\pi(i)$. (Label-dependent tie rules would break this.) $\square$

[computed, check] Six equal acts under step: (α) = 1.0000; higher components unresolved, below $1.5\times10^{-6}$ against a total of 0.98.

**Proposition 10.5 (effects that depend only on who is early) [proved].** Let $0\le m\le n$ and suppose $f(\pi)$ depends on $\pi$ only through the set $E_m(\pi)$ of acts in positions $1,\dots,m$. Then $f\in\bigoplus_{j=0}^{\min(m,n-m)}W_{(n-j,j)}$. In particular its $(n-2,1,1)$ component is 0; for $m=3$ its rest is the $(n-3,3)$ component when $n\ge6$ and is 0 when $n<6$.

*Proof.* Such $f$ is invariant under $\pi\mapsto\sigma\circ\pi$ for $\sigma$ in the Young subgroup $H=S_m\times S_{n-m}$, which permutes positions within the two blocks. In $W_\lambda\cong S^\lambda\otimes S^\lambda$ (left $\otimes$ right), the $H$-invariant functions form $(S^\lambda)^H\otimes S^\lambda$. By Frobenius reciprocity, $(S^\lambda)^H\ne0$ if and only if $S^\lambda$ occurs in $\operatorname{Ind}_H^{S_n}1=M^{(n-m,m)}$. By Young's rule this happens exactly for $\lambda=(n-j,j)$ with $j\le\min(m,n-m)$. $\square$

The step low start lowers the targets of the first three acts. In our configuration (anchor set, R1, no learning, disclosure N, no revision, exchangeable noise and tie-breaks) permuting positions within $1..3$ and within $4..n$ leaves the outcome law unchanged, so Proposition 10.5 applies; R1 alone, with other mechanisms on, would not suffice. [computed] At $n=7$ (field E) the $(n-2,1,1)$ estimate is $3.4\times10^{-7}$ (SE $2.5\times10^{-7}$).

**Proposition 10.6 (predecessor effects are second order) [proved].** Let $h(\pi)=\psi(\pi(i),\,\text{type of the act at position }\pi(i)-1)$, with $\psi(1,\cdot)$ constant. Then $h\in U_{2o}$.

*Proof.* $h=\psi(1,\varnothing)1[\pi(i)=1]+\sum_{k\ge2}\sum_{b\ne i}\psi(k,g_b)\,1[\pi(i)=k,\pi(b)=k-1]$, a linear combination of ordered-pair indicators. $\square$

Take $h_{\rm prev}=1[\text{predecessor of }i\text{ has the other type}]$, with $m_o$ acts of the other type. Then $E[h_{\rm prev}\mid\pi(i)=k]$ is 0 for $k=1$ and $c:=m_o/(n-1)$ for $k\ge2$: its own-position part is only the boundary at position 1, with variance $c^2(n-1)/n^2$.

**The reversal pattern.** Suppose an act of type A gains from following an act of type B at position $k_1$, and loses from it at position $k_2$ (in the example that motivated this section, $k_1=3$, $k_2=8$). Write $s(k)=+1$ at $k_1$, $-1$ at $k_2$ and $0$ elsewhere, and

$$h_{\rm rev}(\pi)=s(\pi(i))\,\bigl(h_{\rm prev}(\pi)-c\bigr).$$

**Proposition 10.7 [proved].** Let $k_1\ne k_2$, both in $\{2,\dots,n\}$, and $0<m_o<n-1$. Then $E[h_{\rm rev}\mid\pi(i)=k]=0$ for every $k$, and $E[h_{\rm rev}\mid\text{predecessor of the other type}]=E[h_{\rm rev}\mid\text{predecessor of the same type}]=0$.

So this centred function is invisible to tables by own position and by predecessor type. That is a property of the centring and the exact $\pm1$ cancellation, not of sign reversal as such (see $h_{\rm int}$ and Vpm below).

*Proof.* Given $\pi(i)=k\ge2$, the predecessor is uniform among the other $n-1$ acts, so $E[h_{\rm prev}\mid\pi(i)=k]=c$. Given that the predecessor has the other type (an event of positive probability since $m_o>0$), $\pi(i)$ is uniform on $\{2,\dots,n\}$, and $s$ takes $+1$ and $-1$ once each there. The same holds given the same type (positive probability since $m_o<n-1$). $\square$

[computed, exact; `out/adjacency.txt`] Shares for a focal act of type A; $h_{\rm pos}=s(\pi(i))$, $h_{\rm int}=s(\pi(i))h_{\rm prev}$ (uncentred). $n=7$: $k_1=3,k_2=6$, others 4 B and 2 A; $n=10$: $k_1=3,k_2=8$, others 4 B and 5 A.

| $n$ | function | variance | (α) | $(n-1,1)$ | $(n-2,2)$ | $(n-2,1,1)$ | rest |
|---|---|---|---|---|---|---|---|
| 7 | $h_{\rm prev}$ | 0.24490 | 0.2222 | 0.2444 | 0.3111 | 0.4444 | 0.0000 |
| 7 | $h_{\rm rev}$ | 0.06349 | 0.0000 | 0.2114 | 0.3600 | 0.4286 | 0.0000 |
| 7 | $h_{\rm int}$ | 0.19048 | 0.6667 | 0.7371 | 0.1200 | 0.1429 | 0.0000 |
| 7 | $h_{\rm pos}$ | 0.28571 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 |
| 10 | $h_{\rm prev}$ | 0.24000 | 0.0741 | 0.0856 | 0.4051 | 0.5093 | 0.0000 |
| 10 | $h_{\rm rev}$ | 0.04938 | 0.0000 | 0.1281 | 0.4219 | 0.4500 | 0.0000 |
| 10 | $h_{\rm int}$ | 0.08889 | 0.4444 | 0.5156 | 0.2344 | 0.2500 | 0.0000 |
| 10 | $h_{\rm pos}$ | 0.20000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 |

The rest is 0 throughout (Proposition 10.6). For $h_{\rm prev}$ the own-position share is the boundary term, e.g. $(4/9)^2\cdot9/100/0.24=0.0741$ at $n=10$. $h_{\rm rev}$ has no own-position part; its first-order part, 0.21 ($n=7$) and 0.13 ($n=10$), comes from other acts' positions (a type-B act at $k_1-1$ makes $i$ likelier at $k_1$); the remaining 0.79–0.87 is split roughly evenly between the two pair components. So in the example that motivated this section (other type helps at position 3, hurts at 8) the centred reversal is invisible to both marginal tables. The uncentred $h_{\rm int}$ carries the same reversal with own-position share 4/9 at $n=10$; which form a mechanism takes is empirical (§10.4).

**Proposition 10.9 (bound on the first-order leak of a predecessor effect; proposed by the referee) [proved].** Let $h(\pi)=\phi(\pi(i),\text{act at position }\pi(i)-1)$ with $\phi(1,\cdot)$ constant, and $r=h-E[h\mid\pi(i)]$. For $n\ge4$, $\|P_{U_1}r\|^2\le\frac{n}{(n-2)^2}\|r\|^2$; at $n=10$ this is 15.625%.

*Proof.* Write $r=u_b(k)$ when $\pi(i)=k\ge2$ and the predecessor is $b$; $r=0$ when $\pi(i)=1$. Given $\pi(i)=k$ the predecessor is uniform, so $\sum_{b\ne i}u_b(k)=0$. Set $u_b(1)=u_b(n+1)=0$ and $T_b=\sum_k u_b(k)$. With $C$ as in Proposition 10.2, $C(i,l)=0$. Given $\pi(b)=l$, $\pi(i)$ is uniform on the other $n-1$ positions; if $\pi(i)=l+1$ the predecessor is $b$, and if $\pi(i)=k\notin\{l,l+1\}$ the predecessor is uniform on the $n-2$ acts other than $i,b$, with conditional mean $-u_b(k)/(n-2)$. Hence $C(b,l)=\frac{(n-1)u_b(l+1)+u_b(l)-T_b}{(n-1)(n-2)}$. The numerator is $D_l-\bar D$ with $D_l=(n-1)u_b(l+1)+u_b(l)$, since $\sum_l D_l=nT_b$; so its squared norm over $l$ is at most $\|D\|^2\le n^2\|u_b\|^2$. By Proposition 10.2, $\|P_{U_1}r\|^2\le\frac{n-1}{n^2}\sum_b\frac{n^2\|u_b\|^2}{(n-1)^2(n-2)^2}=\frac{\sum_b\|u_b\|^2}{(n-1)(n-2)^2}$, while $\|r\|^2=\frac{1}{n(n-1)}\sum_b\|u_b\|^2$. $\square$

Consistent with the table: 0.2114 ≤ 7/25 ($n=7$), 0.1281 ≤ 0.15625 ($n=10$). Without removing own position no such bound holds ($h_{\rm int}$).

### 10.3 Estimation

$f_i$ is known only through simulation; squared norms are estimated as products of independent estimates.

**Proposition 10.8 [proved].** Let $\hat f^{(1)},\hat f^{(2)}$ be independent unbiased estimates of $f$ (on all of $S_n$, or of the moment vectors $b=E[f\,X]$ for the indicator columns $X$). Then $\langle P\hat f^{(1)},P\hat f^{(2)}\rangle$, and $\hat b^{(1)\top}G^+\hat b^{(2)}$ with $G=E[XX^\top]$, are unbiased for $\|Pf\|^2$.

*Proof.* Both expressions are bilinear and the factors are independent, so $E[\langle P\hat f^{(1)},P\hat f^{(2)}\rangle]=\langle Pf,Pf\rangle$. Also $\|Pf\|^2=b^\top G^+b$ for the orthogonal projection onto the span of the columns. $\square$

At $n=10$, $\operatorname{Var}_\pi f$ is estimated by the U-statistic $\bigl(\sum_s\hat f^{(1)}_s\hat f^{(2)}_s-\sum_s\hat f^{(1)}_s\sum_s\hat f^{(2)}_s/S\bigr)/(S-1)$, unbiased for the same reason. Shares, as ratios, are not exactly unbiased.

- $n=6,7$: all $n!$ orders, 8 independent replicates, cross-products averaged over the 28 pairs.
- $n=10$: exact $G$ from $P(m\text{ given acts at given positions})=(n-m)!/n!$, using symmetric and antisymmetric pair columns. Moments from two independent halves of $1.5\times10^6$ orders (one contest each); total variance from $10^4$ orders × 200 draws × 2; 16 groups.
- Step at $n=10$ also via Proposition 10.5: $f_i$ is a function of the 120 early-three sets (16 replicates × 2,000 contests per set, `step120.py`), decomposed into Johnson-scheme components $j=0..3$, i.e. $(n),(n-1,1),(n-2,2),(n-3,3)$.
- **SEs** are delete-one-replicate (group) jackknife SEs in which the pooled sums *and* the ratio to the pooled total are recomputed in each deletion, so covariances between acts and the denominator's error are included. With 8–16 groups they are rough.

**Reporting rule (an operational convention, not a calibrated test).** If the pooled total is not larger than its SE the row is *not measurable*. If a component's pooled estimate is not larger than its SE (or negative) it is *unresolved* and not read.

### 10.4 Results

Fields: **E**, normal-quantile qualities, one type; **Talt**, same qualities, types alternating by rank; **Tpair** ($n=6$), three quality levels each held by one A and one B; **Q0**, all equal. Mechanisms (AMR-2026-007, §12.3 parameter sets): R1 (base, no order mechanism, control); R3 (base); step (1.5-point low start per judge on positions 1–3, anchor set, R1); HEAPb; A (R3, disclosure λ = 0.25); P, C, F, V (R3 with one AMR-2026-007, §12.12 type mechanism: ρ = 0.6, γ = 0.25, $d_F$ = 1, $d_V$ = 1); stepV (step plus V); Vpm, R1Vpm (constructed for this section, on R3 and R1: +1 point per judge after a type change at positions $\le n/2$, −1 after; not part of AMR-2026-007, §12).

Shares are pooled over acts, with pooled-ratio jackknife SEs in parentheses (0.000 means below 0.0005). Missed by own position $=1-(\alpha)$; by first order $=1-(n-1,1)$.

#### All orders, $n=6,7$ [computed]

**n = 6, field Q0** (`out/ex_n6_Q0.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| step | 9.85e-01 (SE 2.2e-04) | 1.000 (0.000) | 1.000 (0.000) | unresolved | unresolved | unresolved | 0.000 | 0.000 |
| R3 | 6.58e-06 (SE 6.4e-06) | unresolved | unresolved | unresolved | unresolved | unresolved | — | — |

**n = 7, field E** (`out/ex_n7_E.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| R1 | -6.11e-07 (SE 1.9e-06) | not measurable | | | | | | |
| R3 | 3.53e-05 (SE 1.4e-06) | 0.198 (0.010) | 0.275 (0.018) | 0.175 (0.024) | 0.506 (0.020) | 0.044 (0.035) | 0.802 | 0.725 |
| step | 2.42e-01 (SE 3.9e-05) | 0.778 (0.000) | 0.919 (0.000) | 0.074 (0.000) | 0.000 (0.000) | 0.008 (0.000) | 0.222 | 0.081 |
| HEAPb | 1.64e-02 (SE 3.6e-05) | 0.358 (0.001) | 0.478 (0.001) | 0.178 (0.001) | 0.315 (0.001) | 0.029 (0.000) | 0.642 | 0.522 |
| A | 7.91e-05 (SE 4.3e-06) | 0.093 (0.006) | 0.136 (0.010) | 0.023 (0.008) | 0.817 (0.037) | unresolved | 0.906 | 0.864 |

**n = 7, field Talt** (`out/ex_n7_Talt.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| R3 | 3.39e-05 (SE 2.8e-06) | 0.202 (0.011) | 0.289 (0.017) | 0.190 (0.027) | 0.462 (0.041) | 0.059 (0.049) | 0.798 | 0.711 |
| P | 4.87e-04 (SE 4.8e-06) | 0.047 (0.001) | 0.118 (0.003) | 0.709 (0.004) | 0.112 (0.002) | 0.061 (0.004) | 0.953 | 0.882 |
| C | 5.46e-02 (SE 5.9e-05) | 0.010 (0.000) | 0.088 (0.000) | 0.182 (0.000) | 0.606 (0.000) | 0.124 (0.000) | 0.990 | 0.912 |
| F | 2.95e-02 (SE 2.5e-05) | 0.153 (0.000) | 0.245 (0.001) | 0.104 (0.000) | 0.555 (0.001) | 0.096 (0.001) | 0.847 | 0.754 |
| V | 2.44e-02 (SE 3.6e-05) | 0.278 (0.000) | 0.403 (0.000) | 0.136 (0.001) | 0.437 (0.001) | 0.024 (0.000) | 0.722 | 0.597 |
| stepV | 3.56e-01 (SE 9.3e-05) | 0.634 (0.000) | 0.737 (0.000) | 0.093 (0.000) | 0.129 (0.000) | 0.040 (0.000) | 0.366 | 0.263 |
| Vpm | 3.15e-02 (SE 4.1e-05) | 0.413 (0.001) | 0.652 (0.001) | 0.062 (0.000) | 0.267 (0.001) | 0.019 (0.000) | 0.587 | 0.348 |
| R1Vpm | 1.87e-01 (SE 1.1e-04) | 0.447 (0.000) | 0.636 (0.000) | 0.102 (0.000) | 0.226 (0.000) | 0.037 (0.000) | 0.553 | 0.364 |

**n = 6, field Tpair** (`out/ex_n6_Tpair.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| R3 | 3.83e-05 (SE 2.6e-06) | 0.002 (0.002) | 0.012 (0.011) | 0.254 (0.053) | 0.664 (0.058) | unresolved | 0.998 | 0.988 |
| C | 6.50e-02 (SE 7.1e-05) | 0.000 (0.000) | 0.157 (0.001) | 0.075 (0.000) | 0.722 (0.001) | 0.046 (0.000) | 1.000 | 0.843 |
| F | 3.64e-02 (SE 7.7e-05) | 0.147 (0.001) | 0.281 (0.001) | 0.072 (0.001) | 0.588 (0.001) | 0.059 (0.001) | 0.853 | 0.719 |
| V | 3.92e-02 (SE 7.0e-05) | 0.282 (0.001) | 0.475 (0.001) | 0.100 (0.001) | 0.417 (0.001) | 0.008 (0.000) | 0.718 | 0.525 |
| Vpm | 5.47e-02 (SE 1.1e-04) | 0.405 (0.001) | 0.751 (0.001) | 0.033 (0.000) | 0.207 (0.001) | 0.010 (0.000) | 0.595 | 0.249 |

#### Random orders, $n=10$ [computed]

**n = 10, field E** (`out/sa_n10_E.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| R1 | -3.09e-05 (SE 1.3e-05) | not measurable | | | | | | |
| R3 | 1.51e-04 (SE 2.5e-05) | 0.662 (0.091) | 0.846 (0.163) | unresolved | unresolved | 1.227 (0.823) | 0.338 | 0.154 |
| step | 2.43e-01 (SE 1.3e-03) | 0.809 (0.005) | 0.946 (0.006) | 0.050 (0.001) | unresolved | unresolved | 0.191 | 0.054 |
| HEAPb | 2.77e-02 (SE 6.6e-04) | 0.595 (0.014) | 0.733 (0.018) | 0.116 (0.005) | 0.141 (0.006) | unresolved | 0.405 | 0.267 |
| A | 2.51e-04 (SE 2.5e-05) | 0.398 (0.047) | 0.496 (0.092) | unresolved | unresolved | 0.685 (0.469) | 0.602 | 0.504 |

**n = 10, field Talt** (`out/sa_n10_Talt.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| R3 | 1.11e-04 (SE 2.0e-05) | 0.881 (0.189) | 0.999 (0.284) | unresolved | unresolved | unresolved | 0.119 | 0.001 |
| P | 1.06e-03 (SE 3.0e-05) | 0.102 (0.004) | 0.146 (0.016) | 0.768 (0.068) | unresolved | unresolved | 0.898 | 0.854 |
| C | 8.29e-02 (SE 9.1e-04) | 0.063 (0.001) | 0.119 (0.002) | 0.210 (0.003) | 0.481 (0.005) | 0.190 (0.009) | 0.937 | 0.881 |
| F | 3.28e-02 (SE 3.8e-04) | 0.135 (0.002) | 0.183 (0.003) | 0.165 (0.005) | 0.529 (0.006) | 0.122 (0.011) | 0.865 | 0.817 |
| V | 2.71e-02 (SE 1.8e-04) | 0.261 (0.003) | 0.342 (0.003) | 0.195 (0.003) | 0.445 (0.005) | 0.018 (0.008) | 0.739 | 0.658 |
| stepV | 3.74e-01 (SE 1.7e-03) | 0.574 (0.003) | 0.655 (0.003) | 0.121 (0.001) | 0.169 (0.001) | 0.055 (0.005) | 0.426 | 0.345 |
| Vpm | 3.01e-02 (SE 3.2e-04) | 0.398 (0.004) | 0.561 (0.006) | 0.100 (0.002) | 0.322 (0.006) | 0.018 (0.011) | 0.602 | 0.439 |
| R1Vpm | 2.33e-01 (SE 1.4e-03) | 0.446 (0.003) | 0.576 (0.004) | 0.143 (0.001) | 0.250 (0.002) | 0.031 (0.006) | 0.554 | 0.424 |

Step at $n=10$ through the 120 early-three sets (Proposition 10.5):

**n = 10, field E** (`out/step120_n10_E.txt`)

| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |
|---|---|---|---|---|---|---|---|---|
| step | 2.43e-01 (SE 2.0e-04) | 0.809 (0.000) | 0.947 (0.000) | 0.050 (0.000) | 0 (Prop. 10.5) | 0.004 (0.000) | 0.191 | 0.053 |

**Not read at $n=10$:** R3 (both fields) and A. Their totals are measurable, but share SEs are 0.05–0.82 and some estimates fall outside $[0,1]$. Other resolved shares at $n=10$ have SEs ≤ 0.018, except P's $(n-2,2)$ (0.068). Sampled step (0.809/0.946) agrees with the 120-set calculation (0.809/0.947).

**Reading the tables** (attributions to mechanisms are heuristic readings, not proofs of cause).

1. **Controls.** R1 is not measurable at $n=7,10$, as it must be: scores depend only on own perceptions. With equal acts, step is all own-position (Proposition 10.4); R3 has no resolved component.
2. **Low start.** First order 0.919 ($n=7$), 0.947 ($n=10$), of which about 0.14 is other acts' positions (a strong act in the first three helps the others). $(n-2,1,1)=0$ (Proposition 10.5). Own position alone misses 0.222 and 0.191.
3. **Rank-keeping rules.** HEAP-b: first order 0.478 ($n=7$), 0.733 ($n=10$); pair components 0.493, 0.257. R3's total ($3.5\times10^{-5}$ at $n=7$) is one to four orders of magnitude below the others.
4. **Disclosure (A).** $(n-2,1,1)$ = 0.817 (SE 0.037) at $n=7$: ordered-pair information beyond lower parts, not the whole of "whose scores were shown first".
5. **Type mechanisms.** P is mainly $(n-2,2)$ (0.709, 0.768), consistent with a symmetric pair effect. C and F are mainly $(n-2,1,1)$ (0.48–0.72), with 0.05–0.19 beyond pairs. V: own position 0.26–0.28, $(n-2,1,1)$ 0.42–0.45. Own position alone misses 0.72–1.00; the additive first-order model misses 0.53–0.91.
6. **Vpm.** Own position 0.40–0.45; other acts' first-order part 0.13–0.35; pair components 0.24–0.42. Its built-in reversal is therefore **not** invisible to a position table, unlike the centred $h_{\rm rev}$.

### 10.5 Which arrangements carry the second-order part

**Where the second-order mass sits** ($n=7$, Talt, `cells.py`, 4 replicates × 500 contests) [computed]. $R_i(a,b;k,l)$ is the mean of $f_i$ given $\pi(a)=k,\pi(b)=l$ minus that of its first-order projection. $\sum R^2$ is estimated without bias from replicate cross-products, pooled over all acts without selection; we report its fraction in cells with $|k-l|=1$ (baseline 12/42 = 0.286), with jackknife SEs of the ratio. This is a **descriptive** enrichment, not a Plancherel allocation or a test.

| mechanism | adjacent share, pairs containing act $i$ | adjacent share, pairs of two other acts |
|---|---|---|
| R3 | 0.545 (0.017) | 0.585 (0.011) |
| P | 0.678 (0.002) | 0.688 (0.003) |
| C | 0.672 (0.000) | 0.669 (0.000) |
| F | 0.877 (0.000) | 0.849 (0.000) |
| V | 0.896 (0.000) | 0.847 (0.000) |
| Vpm | 0.817 (0.001) | 0.768 (0.001) |

For type mechanisms the mass is 2.3–3.1 times the baseline on adjacent cells, both for pairs containing $i$ and for pairs of two other acts: $i$'s chance also depends on whether *other* acts are adjacent.

**Controlled swaps** ($n=10$, Tpair, focal act of type A at position $k$, common random numbers, 400,000 orders per $k$, `swap.py`) [computed]. The act at a **prespecified** position $d$ is exchanged with its equal-quality twin (at a random position not adjacent to $k$), changing only types. $D(d)$ is the change in $P(\text{top }3)$ when the type at $d$ differs from the focal act's. Distance 1 is the predecessor; far positions are $k-2,k-3$ (or $k+2,k+3$ when $k\le3$; for $k=3$, $d=1$ and 6).

| mechanism | distance | $k=2$ | $k=3$ | $k=5$ | $k=8$ | $k=10$ |
|---|---|---|---|---|---|---|
| R3 (no type mechanism) | 1 | 0 | 0 | 0 | 0 | 0 |
| R3 | 2 | 0 | 0 | 0 | 0 | 0 |
| R3 | 3 | 0 | 0 | 0 | 0 | 0 |
| P | 1 | -0.004 | -0.002 | -0.002 | -0.003 | -0.003 |
| P | 2 | -0.001 | 0.000 | -0.001 | 0.000 | 0.000 |
| P | 3 | 0.000 | 0.000 | -0.001 | 0.000 | 0.000 |
| C | 1 | -0.160 | -0.077 | -0.005 | +0.005 | +0.005 |
| C | 2 | -0.002 | -0.101 | -0.011 | +0.006 | +0.006 |
| C | 3 | -0.001 | +0.017 | -0.017 | +0.004 | +0.003 |
| F | 1 | +0.205 | +0.229 | +0.178 | +0.138 | +0.126 |
| F | 2 | -0.008 | +0.066 | +0.051 | +0.029 | +0.020 |
| F | 3 | +0.010 | -0.004 | +0.006 | 0.000 | -0.002 |
| V | 1 | +0.237 | +0.204 | +0.157 | +0.127 | +0.117 |
| V | 2 | +0.004 | +0.010 | +0.004 | +0.001 | -0.002 |
| V | 3 | +0.005 | +0.003 | +0.004 | -0.002 | -0.004 |
| Vpm | 1 | +0.242 | +0.211 | +0.158 | -0.091 | -0.084 |
| Vpm | 2 | +0.026 | +0.032 | +0.016 | -0.015 | -0.012 |
| Vpm | 3 | -0.001 | -0.009 | +0.016 | -0.016 | -0.013 |
| stepV | 1 | +0.143 | +0.140 | +0.377 | +0.376 | +0.370 |
| stepV | 2 | +0.001 | +0.013 | +0.003 | +0.004 | -0.004 |
| stepV | 3 | +0.001 | 0.000 | -0.010 | +0.010 | +0.004 |

SEs are 0.0004–0.0009; R3 is exactly 0 (nothing changes without a type mechanism).

- **The predecessor matters most, but not alone.** Under F, distance 2 still gives +0.020 to +0.066 ($k\ge3$). Under C at $k=3$, position 1 (distance 2) matters more than the predecessor (−0.101 vs −0.077). Distance-3 effects are all within ±0.017.
- **Sign changes.** Vpm: +0.21 at position 3, −0.09 at 8. C, a mechanism of AMR-2026-007, §12, also changes sign: −0.160 at $k=2$, +0.005 at $k=8,10$ (about six SEs). F and V keep one sign and shrink with $k$.
- A sign change does not imply invisibility in marginal tables (Vpm, §10.4); the zero marginals of Proposition 10.7 belong to $h_{\rm rev}$.

### 10.6 What this section does not show

- All numbers are **model properties** at the stated parameters, not evidence about real contests.
- Fields are stylised; shares depend on field and $n$.
- Share SEs rest on 8–16 groups and are rough; the one-SE rule is a convention (step's $(n-2,1,1)$ at $n=7$ passes it at 1.4 SE although it is 0 by Proposition 10.5).
- "Rest" lumps all components beyond pairs.
- Each swap also changes the type at the twin's random position, so $D(d)$ contrasts two type sequences, not position $d$ in isolation.
- Vpm and R1Vpm are constructed, not estimated.

## 11 Limitations

The limits stated in each section are collected here; statements that were repeated in several sections are given once. Common to all sections: the data are 21 contests in which panels, periods and score distributions changed together, so they are not independent draws from one process; the data sections are descriptive and exploratory, and judge-level tables are kept out of the public outputs; the model is calibrated to the same data, so comparisons with the data are not validation; and no human has checked any proof or computation.

### 11.1 The final round (§3)

The final round is scored by vote, not by points, so there is no final-round margin finer than whole votes. The quality of the second piece is not observed separately from the vote, so the analysis cannot tell whether a vote reflects the second piece, the first, or both. The running order of the final round depends on first-round place in most contests, so the order and the place cannot be separated. Both definitions of a first appearance use only the contests in these data. With 20 contests of three finalists, a difference of two or three wins between places is within what chance alone produces. All comparisons here are exploratory.

### 11.2 Cycles in the data (§4)

The shares in Table 4.3 average dependent subsets of the same judges, so they are not estimates with known precision. No permutation reference is used in §4. Draws are frequent because scores are coarse and judges abstain on equal scores, which makes the split between strict cycles and cycles with draws sensitive to ties. A model of how often cycles should arise is given in §9.

### 11.3 Judge weights (§5)

The weights are hypothetical; the rules fix equal weights. The realisable sets describe the geometry of the published score vectors, not alternative outcomes of the contest. The boxes $W_\delta$ are one of many ways to measure distance from equal weighting. Both strict and tie-allowed passing are reported because integer scores often tie. All counts are descriptive, and no hypothesis test is made.

### 11.4 Votes on the last finalist place (§6)

Only Propositions 6.3–6.5 assume R0 and one fixed pair; Propositions 6.1–6.2 hold for the simulated rules. Sincere, independent votes and the memory model (one value, 0.5) are assumptions; penalty sizes are those of AMR-2026-007, §12.11, not estimated. Accuracy is measured against the model's quality only.

### 11.5 Allocations (§7)

The theorem and the variance formulas of §7 hold only under their stated assumptions; results with rounding, R3, HEAP and penalties are simulated only. Penalty forms, lengths and sizes are assumptions. No swap-sensitivity measure (AMR-2026-007, §12.11) was computed for allocations. Judges do not change with the number of acts they see.

### 11.6 Running orders and cycle theory (§§8–9)

Each statement of §§8 and 9 carries its own assumptions. The computations of §8.4 hold for the given draws and parameters. In §9 the constant $C$ is for i.i.d. values, not for finalists, whose constant has not been computed, and the finite-$J$ parity effects are large.

### 11.7 Fourier decomposition (§10)

The limits of §10 are listed in §10.6. In brief: the shares are model properties at the stated parameters and depend on the stylised fields and on $n$; their SEs rest on 8–16 jackknife groups and are rough, and the reporting rule is a convention; the swap contrasts compare two type sequences; and the mechanisms Vpm and R1Vpm are constructed, not estimated.

## 12 Related work

Background used inside the sections is cited where it is used: the faces and normal fans of the permutohedron and the hypersimplex in §8.2 (Facts 8.A and 8.B), cycle probabilities under impartial culture and Condorcet efficiency of scoring rules in §9.2, restricted $k$-sets and the geometry of positional voting in §5.2, spectral analysis on the symmetric group and a related decomposition of order effects in §10, and the Condorcet winners of the data in AMR-2026-007, §11.5. The related work of §§6–7 follows.

### 12.1 Votes, juries and run-offs (§6)

That a majority of independent voters who are each better than chance tends to be right, and how this depends on group size and competence, is the Condorcet jury theorem; Grofman, Owen and Feld (1983, *Theory and Decision* 15(3), 261–278) state and extend it. Nitzan and Paroush (1982, *International Economic Review* 23(2), 289–297, doi 10.2307/2526438) characterise optimal weighted majority rules for dichotomous choice. In the Gaussian setting of Proposition 6.4 without a penalty, the likelihood-ratio rule is the unweighted sum of the judges' perception differences; the slope-weighted sum of scores attains it only for equal slopes, and the majority, which is the natural rule when only each judge's preference is reported, never does for $J\ge3$. Shapley and Grofman (1984, *Public Choice* 43(3), 329–343) treat dependent voters (here votes are conditionally independent only for $\tau=0$). Austen-Smith and Banks (1996, *American Political Science Review* 90(1), 34–45) show that sincere voting need not be an equilibrium; all votes here are assumed sincere. Balinski and Laraki (2011, *Majority Judgment*, MIT Press, doi 10.7551/mitpress/9780262015134.001.0001) compare aggregation of grades with other rules; this is background, not support for the Gaussian propositions. Lepelley and Merlin (2001, *Economic Theory* 17(1), 53–80) study paradoxes of run-off procedures based on scoring rules, and Harrison-Trainor (2020, arXiv:2009.02979) analyses random elections with many voters. Their electoral models do not directly bear on this contest model. The proof of Proposition 6.3 is a standard Neyman–Pearson argument and is not claimed as new. Proposition 6.5, proposed by the referee, is likewise not claimed as new. We cite no work on re-examining close results in sequential contests, having verified none.

### 12.2 Block designs, comparison of experiments and paired comparisons (§7)

Incomplete block designs, their efficiency factor and the intra-block (least-squares) analysis are due to Yates (1936, *Annals of Eugenics* 7(2), 121–140) [known]; the BIBDs of §7.1 belong to the families constructed by Bose (1939, *Annals of Eugenics* 9(4), 353–399) [known]. Yates (1940, *Annals of Eugenics* 10(1), 317–325) recovers inter-block information by combining intra-block and raw-mean estimates; we do not implement that combination, which may be more accurate than both (a) and (c). Fisher (1940, *Annals of Eugenics* 10(1), 52–75) studies their possible solutions. Kiefer (1958, *Annals of Mathematical Statistics* 29(3), 675–699) proves optimality properties of balanced designs among designs with the same block structure [known]. Theorem 7.2 compares designs with different block sizes and uses Blackwell's (1953, *Annals of Mathematical Statistics* 24(2), 265–272) comparison of experiments through a garbling argument; we do not claim the argument as new. Paired-comparison aggregation follows Bradley and Terry (1952, *Biometrika* 39(3/4), 324–345, doi 10.2307/2334029), fitted by the MM algorithm of Hunter (2004, *Annals of Statistics* 32(1), 384–406). Partial assignment of graders with individual biases and reliabilities has precedents in peer assessment, e.g. Piech et al. (2013, "Tuned Models of Peer Assessment in MOOCs", arXiv:1307.2579). We cite no work on judge allocation in sequential performance contests, having verified none.

### 12.3 References

Bibliographic data were checked against publisher, index or arXiv records.

- Austen-Smith, D., Banks, J. S. Information aggregation, rationality, and the Condorcet jury theorem. *American Political Science Review* 90(1) (1996) 34–45.
- Balinski, M., Laraki, R. *Majority Judgment: Measuring, Ranking, and Electing*. MIT Press, 2011. doi 10.7551/mitpress/9780262015134.001.0001.
- Björner, A., Brenti, F. *Combinatorics of Coxeter Groups*. GTM 231, Springer, 2005.
- Black, D. On the rationale of group decision-making. *J. Political Economy* 56 (1948) 23–34.
- Blackwell, D. Equivalent comparisons of experiments. *Annals of Mathematical Statistics* 24(2) (1953) 265–272.
- Bose, R. C. On the construction of balanced incomplete block designs. *Annals of Eugenics* 9(4) (1939) 353–399.
- Bradley, R. A., Terry, M. E. Rank analysis of incomplete block designs: I. The method of paired comparisons. *Biometrika* 39(3/4) (1952) 324–345. doi 10.2307/2334029.
- Davis, O. A., DeGroot, M. H., Hinich, M. J. Social preference orderings and majority rule. *Econometrica* 40 (1972) 147–157.
- Diaconis, P. *Group Representations in Probability and Statistics*. IMS Lecture Notes–Monograph Series 11. Institute of Mathematical Statistics, Hayward, CA, 1988.
- Diaconis, P. A generalization of spectral analysis with application to ranked data. *Annals of Statistics* 17(3) (1989) 949–979.
- Erdős, P., Lovász, L., Simmons, A., Straus, E. G. Dissection graphs of planar point sets. In *A Survey of Combinatorial Theory*, North-Holland, 1973, 139–149.
- Fisher, R. A. An examination of the different possible solutions of a problem in incomplete blocks. *Annals of Eugenics* 10(1) (1940) 52–75.
- Gans, J. S., Smart, M. Majority voting with single-crossing preferences. *J. Public Economics* 59 (1996) 219–237.
- Garman, M. B., Kamien, M. I. The paradox of voting: probability calculations. *Behavioral Science* 13 (1968) 306–316.
- Gehrlein, W. V. Condorcet's paradox and the likelihood of its occurrence: different perspectives on balanced preferences. *Theory and Decision* 52 (2002) 171–199.
- Gehrlein, W. V., Fishburn, P. C. The probability of the paradox of voting: a computable solution. *J. Economic Theory* 13 (1976) 14–25.
- Gehrlein, W. V., Fishburn, P. C. Coincidence probabilities for simple majority and positional voting rules. *Social Science Research* 7 (1978) 272–283.
- Gehrlein, W. V., Lepelley, D. *Voting Paradoxes and Group Coherence*. Studies in Choice and Welfare, Springer, 2011.
- Gelfand, I. M., Goresky, R. M., MacPherson, R. D., Serganova, V. V. Combinatorial geometries, convex polyhedra, and Schubert cells. *Adv. Math.* 63 (1987) 301–316.
- Grofman, B., Owen, G., Feld, S. L. Thirteen theorems in search of the truth. *Theory and Decision* 15(3) (1983) 261–278.
- Guilbaud, G.-Th. Les théories de l'intérêt général et le problème logique de l'agrégation. *Économie appliquée* 5(4) (1952), from p. 501. The archive lists pp. 501–584, while the reprint's note gives 501–551; we leave this unresolved. Reprinted in *Revue économique* 63(4) (2012) 659–720.
- Harrison-Trainor, M. An analysis of random elections with large numbers of voters. arXiv:2009.02979 (2020).
- Helly, E. Über Mengen konvexer Körper mit gemeinschaftlichen Punkten. *Jahresbericht der Deutschen Mathematiker-Vereinigung* 32 (1923) 175–176.
- Hunter, D. R. MM algorithms for generalized Bradley–Terry models. *Annals of Statistics* 32(1) (2004) 384–406.
- Kiefer, J. On the nonrandomized optimality and randomized nonoptimality of symmetrical designs. *Annals of Mathematical Statistics* 29(3) (1958) 675–699.
- Lepelley, D., Merlin, V. Scoring run-off paradoxes for variable electorates. *Economic Theory* 17(1) (2001) 53–80.
- MacPherson, R. The combinatorial formula of Gabrielov, Gelfand and Losik for the first Pontrjagin class. *Séminaire Bourbaki* 1976/77, exposé 497, 105–124.
- McKelvey, R. D. Intransitivities in multidimensional voting models and some implications for agenda control. *J. Economic Theory* 12 (1976) 472–482.
- Niemi, R. G., Weisberg, H. F. A mathematical solution for the probability of the paradox of voting. *Behavioral Science* 13 (1968) 317–323.
- Nitzan, S., Paroush, J. Optimal decision rules in uncertain dichotomous choice situations. *International Economic Review* 23(2) (1982) 289–297. doi 10.2307/2526438.
- Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., Koller, D. Tuned models of peer assessment in MOOCs. arXiv:1307.2579 (2013).
- Postnikov, A. Permutohedra, associahedra, and beyond. *IMRN* 2009, 1026–1106.
- Saari, D. G. *Basic Geometry of Voting*. Springer, 1995.
- Shapley, L., Grofman, B. Optimizing group judgmental accuracy in the presence of interdependencies. *Public Choice* 43(3) (1984) 329–343.
- Tsetlin, I., Regenwetter, M., Grofman, B. The impartial culture maximizes the probability of majority cycles. *Social Choice and Welfare* 21 (2003) 387–398.
- Yates, F. Incomplete randomized blocks. *Annals of Eugenics* 7(2) (1936) 121–140.
- Yates, F. The recovery of inter-block information in balanced incomplete block designs. *Annals of Eugenics* 10(1) (1940) 317–325.
- Yuan, W., Yuan, X. Rotation is not enough: precedence cycles and the design of order averaging for LLM readers and judges. arXiv:2611.40896 (v2, 6 Dec 2026). Related work on permutation decompositions of order effects in language-model selection; its content was not checked by us.
- Ziegler, G. M. *Lectures on Polytopes*. GTM 152, Springer, 1995.

## Verification: who checked what

"Author" is the AI system that wrote the text (Anthropic Claude); "referee" is the second AI system (OpenAI Codex). The proof reviews were not blind: the referee read our proofs. The numerical checks were independent: the referee wrote its own programs. No section has been refereed again after its revision, and no human has checked any proof or computation.

| section | report | proofs | numbers | after the report |
|---|---|---|---|---|
| §3 final round | ANS-289 | – (descriptive) | reproduced independently by the referee | two rounding errors and the definition of a first appearance corrected; not re-refereed |
| §4 cycles in the data | ANS-289 | – (descriptive) | reproduced independently by the referee | the description of unresolved places and the top-five convention corrected, explanations of closeness and panel size weakened; not re-refereed |
| §5 judge weights | ANS-290 | LP duality and the radius formula: author, checked by the referee; the formula for radii above 1 follows the referee | LP classifications certified exactly, the failure certificates and pair witnesses checked exactly, radii recomputed by the referee | radii above 1 and one dependent mean corrected, terminology corrected; not re-refereed |
| §6 votes | ANS-289 | Propositions 6.1–6.4: author, checked line by line by the referee; the general derivative in Proposition 6.4 and the cubic expansion supplied by the referee; Proposition 6.5 proposed by the referee, proof checked by the author | reproduced independently by the referee | the derivative statement and the count of slope draws corrected; not re-refereed |
| §7 allocations | ANS-290 | Proposition 7.1 and Theorem 7.2: author, checked by the referee, scope of Theorem 7.2 stated as the referee required; Propositions 7.3–7.5: author, hypotheses added after the referee | reproduced independently by the referee from the published three-decimal parameters (different seed); the pair thresholds recomputed to ten digits | the SE of the variance check and several summaries corrected; not re-refereed |
| §8 permutohedron | ANS-290 | Propositions 8.1, 8.3, 8.4 and Corollary 8.2: author, checked by the referee; the counterexample after Proposition 8.3 and the statement and proof of Proposition 8.5 by the referee, checked line by line by the author | enumerations reproduced independently by the referee (HEAP-b, R3 + step, linear penalty) | Proposition 8.3 restricted, Proposition 8.4 qualified, Proposition 8.5 added; not re-refereed |
| §9 cycle theory | ANS-291 | Theorems 9.1–9.2 and Proposition 9.3: author, checked by the referee; the integer-score counterexample, the examples of Theorem 9.2(iii) and the exact rate in Theorem 9.1(a) by the referee | Tables 9.1–9.2 reproduced exactly, Table 9.3 within 2 SE, the finalist and heterogeneous examples recomputed by the referee | integer-score condition, population ties, Proposition 9.3(b)–(c) corrected; not re-refereed |
| §10 Fourier decomposition | ANS-292 | Fact 10.1 [known]; Propositions 10.2–10.8: author, checked by the referee; Proposition 10.9 proposed by the referee, proof checked by the author | recomputed independently by the referee (own decomposition and estimation code) | standard errors of the shares recomputed, a distant-swap contrast that was 0 by construction withdrawn and rebuilt with prespecified positions, claims about sign changes and the marginal tables corrected; not re-refereed |

## Reproducibility

In the public repository this paper is `papers/selection-and-order/paper.md`. Scripts and outputs are placed as follows; script names in the sections refer to these folders.

- §§3–5: scripts in `scripts/data/`, outputs in `outputs/data/`; the published rules of the contest in `data/rules.md`.
- §§6–7: `scripts/order/`, with each output next to its script; the model engine is `scripts/order/m1order.py` (the engine of AMR-2026-007, §12, unchanged).
- §8: `scripts/theory/permutohedron/` (`theory_check.py`, `perm_enum.py`, `perm_sample.py`, and the outputs `out_theory_check.txt`, `out_enum_summary.txt`, `out_sample_n10.txt`).
- §9: `scripts/theory/cycles/`.
- §10: `scripts/theory/fourier/`, outputs in `scripts/theory/fourier/out/` (the paths `out/...` in §10).
- Referee reports: `reviews/ANS-289`, `reviews/ANS-290`, `reviews/ANS-291`, `reviews/ANS-292`.

The section-level notes follow.

- §3. *Program outputs used:* `outputs/data/final_summary.md`, `outputs/data/final_year.csv`, `outputs/data/final_by_place.csv` (`scripts/data/finalround.py`).
- §4. *Program outputs used:* `outputs/data/cycles_summary.md`, `outputs/data/cycles_year.csv`, `outputs/data/cycles_spread.csv`, `outputs/data/cycles_k.csv`, `outputs/data/cycles_final.csv` (`scripts/data/cycles.py`); `outputs/data/condorcet.csv` (`scripts/data/analyze.py`).
- §5. *Program outputs used:* `outputs/data/weights_summary.md`, `outputs/data/weights_year.csv`, `outputs/data/weights_sets.csv`, `outputs/data/weights_helly.csv`, `outputs/data/weights_discrete.csv` (`scripts/data/weights.py`).
- §6. All files are in `scripts/order/`: `runoff.py` (seed 2851501; 165 s, < 1 GB) → `out_runoff.json`; `runoff_rev.py` → `out_runoff_rev.txt`; `runoff_theory.py` (seed 2851502) → `out_runoff_theory.txt`; `runoff_tables.py` → `out_runoff_tables.txt`; `runoff_check289.py` → `out_runoff_check289.txt`; `runoff_v1swap.py` → `out_runoff_v1swap.txt`. The engine `m1order.py` was not modified.
- §7. `scripts/order/alloc.py` (designs, all cells; seed 2851601) → `out_alloc.json`, `out_alloc_log.txt`; `scripts/order/alloc_tables.py` → `out_alloc_tables.txt`; `scripts/order/alloc_theory.py` (seed 2851602; 53 s; SE of the variance check corrected after ANS-290, other output lines unchanged) → `out_alloc_theory.txt`; `scripts/order/alloc_check290.py` (seeds 2901001–2901004) → `out_alloc_check290.txt`. `scripts/order/m1order.py` unchanged.
- §9. *Reproduction note.* The scripts are `cycles_exact.py`, `cycles_sim.py` (with `calib_base.json`) and `ic_efficiency.py`. The heterogeneous section of `out_cycles_sim.txt` uses other H1/H4 settings ($\beta=0.5$; 60%/40% bonuses) and is not used in §9; Table 9.4 is from `out_cycles_hetero.txt`.

§10. Runs are sequential (each under 20 minutes and 4 GB); `m1order.py`, `style.py` and calibration files are unchanged copies from AMR-2026-007, §12.

```
sh run_v2.sh    # fourier.py n=6 Q0 (12), n=7 E (20261220), n=7 Talt (20261221), n=6 Tpair (20261222); sampled.py n=10 E (20261230), Talt (20261231)
sh run_v2b.sh   # step120.py (20261260); cells.py (20261240); swap.py (20261250)
python3 adjacency.py > out/adjacency.txt; python3 tables.py out/ex_*.txt > out/tables_exhaustive.md
```
