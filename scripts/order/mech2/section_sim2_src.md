## SIM2. Misreporting with limited information, several strategic judges, a confirmation run for the trigger part, and format variants

*Status.* [simulated] throughout, except one [proved] statement in SIM2.4: Monte Carlo with the stated numbers of contests and seeds; standard errors (SE) are over contests. Everything is a property of the calibrated model of section SIM; nothing here concerns any real contest, judge or act, and no format is recommended. Scripts and outputs: `scripts/sim2/mech/` (outputs in `out/`). The model, the formats F1–F5, the contrast and the measures are those of SIM.1–SIM.2 unless stated otherwise; this section addresses limits stated there (the oracle-style information of the misreporting judge, a single strategic judge, the width of the intervals for the trigger part).

### SIM2.1 Misreporting with limited information

*Information.* The misreporting judge (the first of the panel) wants an act $T$ to advance ($T$ = the act of true rank 4, or an act drawn uniformly) and knows which act is $T$. It knows the rule, its own honest scores (a function of its perceptions and of its own level and slope; the perceptions cannot be recovered exactly from them because of rounding, clipping and the order-consistent rule R3) and what is disclosed. Two disclosure conditions, as in AMR-2026-007: **(N)** no other judge's score is shown during the first round; **(A)** after each act all scores on that act are shown. In both conditions the re-review decision and the re-reviewed set are public, since they are announced; under (A) the first-round totals are then also known. The judge does not know the qualities, the common performance effects or the other judges' perceptions. The honest judges do not react to disclosed scores (as in the calibrated base), so their scores are the same under (N) and (A).

*Policies.* A policy is fixed before the contest and maps the judge's observations, in running order, to its reports. The family has six parameters:
- $a\in\{0,1,2,3\}$ points added to $T$;
- $c\in\{0,1,2,3\}$ points subtracted from "competitors";
- the competitor rule before $T$ is scored: none; honest score at least the judge's level plus half its slope (roughly, not exactly, a perception half a standard deviation above the mean); or all acts;
- the competitor rule after $T$ is scored: none; honest score at least that of $T$ minus 2; at least that of $T$; or all acts;
- $e\in\{0,3\}$: in re-review, $+e$ on $T$ and $-e$ on the other re-reviewed acts;
- under (A) only, a gate: a competitor scored after $T$ is not penalised if at least three other acts have been scored and, on the scores shown so far, $T$'s total is more than 6 points ahead of the third-best of them; otherwise it is penalised. (The first version of the program also suppressed the penalty when fewer than three other acts had been scored, contrary to this specification; the (A) results below are from the corrected program, retrained and re-evaluated on the same seeds.)

Each first-round score moves by at most 3 points and is clipped to 80–99, as in the oracle grid of SIM.2. The family has 272 policies under (N) and 488 under (A).

*Budget variant.* At most $K=2$ first-round scores may differ from the honest ones (one is reserved for $T$ when $a>0$; competitors are penalised in running order while the budget lasts). Two further thresholds are added (before $T$: at least the level plus one slope; after $T$: at least the score of $T$ plus 2); 464 policies under (N) and 848 under (A). For comparison, the oracle grid of SIM.2 is restricted to shifts in $\{-3,0,+3\}$ on $T$ and on at most one other act, which the oracle chooses among the nine (58 strategies, the same oracle information and the same 32/32 split of 64 inner draws as in SIM.2; 4,000 contests, seeds 6120101 for the true 4th and 6120201 for the random act).

*Selection and evaluation.* For each format and $\gamma$ the policy with the largest mean advance probability of $T$ is selected on training contests (40,000; 15,000 for the budget variant; seed 7100001) and evaluated on 40,000 separate contests (seed 7600001), paired with honest reporting on the same contests and re-review draws. The trigger part is defined as in SIM.2 (a separately selected trigger-blind policy; the difference is not an additive decomposition and can be negative).

**Table SIM2.1.** Gain in the advance probability of the true 4th ($D=3$) [simulated]. Oracle grid: SIM.2 (82 strategies, 4,000 contests). (N) policy: selected on the training contests, evaluated on 40,000 others. With $K=2$ both are restricted to at most two changed first-round scores. The difference uses independent contests, so its SE is $\sqrt{SE_1^2+SE_2^2}$.

{{TABLE_REAL}}

The full tables (both targets, $\gamma=0.25$, (A), the selected policies, the in-sample training values) are in `out/table_real.md` and `out/real_*.csv`.

*Observations* (model properties at these settings):

- **Without a budget the information does not matter for the selected policy.** For every format, $\gamma$, target and disclosure condition the selected policy was $+3$ on $T$ and $-3$ on every other act, with $\pm3$ in re-review (F1 has no re-review, so that part does not apply there). This policy uses no observation. A possible interpretation, not tested separately: each score is bounded but no misreport has a cost, so lowering every other act never lowers $T$'s chance in these formats.
- **Oracle against limited information, without a budget.** For the true 4th, the (N) policy's gain is within two combined SE of the oracle grid's in F1, F2, F5 and F4 with $b=4$ at every $\gamma$. In F3 and F4 with $b=1$ at $\gamma=0$ the oracle grid's gain is larger by $0.0153\pm0.0062$ and $0.0120\pm0.0060$; in F3 and F4 with $b=1$ at $\gamma=0.25$ and $0.5$ the oracle grid's gain is larger by 0.0195–0.0337 (each more than three combined SE; F3 at $\gamma=0.5$: 0.3040 ± 0.0056 against 0.2703 ± 0.0022). For the random target every difference is within two combined SE (largest in absolute value $-0.0075\pm0.0048$, F1 at $\gamma=0.5$).
- **With the budget $K=2$** the oracle's gain is larger in every cell: by 0.0578–0.1150 for the true 4th and by 0.0168–0.0406 for the random act (each more than four combined SE).
- **Two protocols, not the value of information.** The oracle grid and the policy family differ in information *and* in the actions allowed. Without a budget the family can lower all nine other acts while the grid moves five of them in three groups; with $K=2$ the family can spend both changes on other acts when it does not raise $T$, while the grid allows $T$ and at most one other act; shift sizes, directions and the re-review part also differ. The differences above compare the two protocols and are not estimates of the value of the oracle's information.
- **(A) against (N).** With the corrected gate, the selected policy was the same under (A) and (N) in all 72 cells (2 targets × 2 budgets × 18), so the evaluated gains are identical (same evaluation contests). In this family, the scores disclosed during the first round did not increase the gain. (With the faulty gate, one cell had differed: budget, true 4th, F5, $\gamma=0.5$, where a gated policy had been selected.) A possible interpretation: under (A) the judge sees the scores of acts already scored, not those of the act it is scoring.
- **Is the oracle on the upper side?** In no cell was the oracle's gain below the limited-information gain by more than two combined SE (the largest standardised excess of the (N) policy is 1.53); with the budget it was above in every cell. This is a numerical observation for this family and this grid. It does not make the oracle value an upper bound on the best response (SIM.2): the family and the grid are different restrictions of the action set.
- **Trigger part with limited information.** For the (N) policy the trigger part is (the oracle grid's value in parentheses, Table SIM.1):

{{TABLE_REAL_TRIG}}

It is at most the oracle grid's value in every cell, and with the contrast as in §12.12 it falls with $\gamma$ in every format (paired change at $\gamma=0.5$ between $-0.0315\pm0.0017$ for F2 and $-0.0157\pm0.0018$ for F4 with $b=4$; `out/real_t4_N.csv`).

### SIM2.2 Several strategic judges

The first $k$ judges of the panel ($k=1,2,3$) want $T$ to advance, the others are honest. Opposed interests: judge 1 wants $T$ to advance and judge 2 wants $T$ not to advance. Every strategic judge uses the policy selected in SIM2.1 without a budget ($+3$ on $T$, $-3$ on the others, $\pm3$ in re-review). The opposing judge uses its mirror image ($-3$ on $T$, $+3$ on the others), or, in the variant "T only", only $-3$ on $T$ in the first round (and $-3$ on $T$, $+3$ on the other re-reviewed acts in re-review). 400,000 contests per target (seed 7400001 for the true 4th, 7500001 for the random act), paired with honest scoring on the same contests and draws. "err" is P(selected set ≠ true top 3).

**Table SIM2.2.** Change in the advance probability of the true 4th, and in err, from honest scoring [simulated]. Interaction = (opposed, T only) − (1 judge) − (the opposing judge alone, T only).

{{TABLE_COAL}}

- **Coalitions.** The gain grows with the number of judges but by less than proportionally in the re-review formats (F2 at $\gamma=0$: 0.5010, 0.6929, 0.7189 for 1, 2, 3 judges, with three judges the true 4th advances with probability 0.9977). In F1, with seven judges, the values are 0.3374, 0.5803 and 0.6736. The error rises accordingly (F2, $\gamma=0$: $+0.3810$ with one judge, $+0.5754$ with three).
- **Opposed interests.** With the mirror policy the two judges' shifts cancel on every act up to clipping at 80 and 99, and the change in $T$'s advance probability is at most 0.0009 in absolute value (target true 4th). With the opposing judge lowering only $T$, the effects do not cancel and do not add: the interaction term is negative in every cell (between $-0.1324\pm0.0012$, F2 at $\gamma=0$, and $-0.0143\pm0.0007$, F1 at $\gamma=0.5$, for the true 4th).
- For the random target (`out/table_coal.md`) the mirror policies change $T$'s advance probability by at most 0.0003 in absolute value, and the interaction term with the opposing judge lowering only $T$ is again negative in every cell (between $-0.0281\pm0.0008$ and $-0.0055\pm0.0005$).

### SIM2.3 The trigger part with more contests: a confirmation run on fresh random streams

*Exploratory runs and an error in them.* After the first run of SIM.4 (seed 6120101), further runs were made with seeds 6130101–6200101. Each run of 4,000 contests consists of 16 batches with seeds $s+1000b$; with run seeds 10,000 apart, adjacent runs shared six of their sixteen batches (identical contests and draws). These runs were therefore not independent, their pooled SEs were too small, and the conclusions drawn from them in the first version of this section are withdrawn. They are not used below.

*Confirmation design.* Fixed before the runs (recorded in the notes of this analysis; not an independently time-stamped registration):
- seeds $s_k=20{,}000{,}101+1{,}000{,}000\,k$, $k=0,\dots,7$; a program checks that their seed sets are disjoint from each other and from every earlier run of this experiment, and that the contests drawn differ;
- the discovery run and all exploratory runs are excluded;
- primary family: the change of the trigger part from $\gamma=0$ to $\gamma=0.25$ and to $0.5$ under the normalised contrast in both stages, for F2, F3, F4 ($b=1$, $b=4$) and F5 (ten changes), with a two-sided Bonferroni threshold of 2.81 SE; 32,000 contests (8 runs), no extension;
- secondary, reported with unadjusted 95% intervals: the contrast as in §12.12 (16,000 contests, $k=0,\dots,3$); the normalised contrast in the first round only and in re-review only (32,000 contests, the same contests and inner draws as the primary runs), and the paired stage contrast "change with the contrast in re-review only minus change with the contrast in the first round only", computed contest by contest.

The oracle-grid protocol is that of SIM.2 (true 4th, $D=3$, 64 inner draws split 32/32; the strategy is reselected in every condition). Per-contest values are pooled across runs, and SE = SD of the per-contest paired changes / $\sqrt{\text{contests}}$.

*Normalisation.* The normalised contrast divides $(1+\gamma)X-\gamma Y$ by $\sqrt{(1+\gamma)^2+\gamma^2}$, where $X$ is the current and $Y$ the previous perception. Its variance is $\bigl[(1+\gamma)^2\mathrm{Var}X+\gamma^2\mathrm{Var}Y-2\gamma(1+\gamma)\mathrm{Cov}(X,Y)\bigr]/\bigl[(1+\gamma)^2+\gamma^2\bigr]$, which equals that of a single perception only when $X$ and $Y$ are uncorrelated with equal variances; re-reviewed acts are selected, so this need not hold in re-review.

**Table SIM2.3.** Paired changes from $\gamma=0$ of the oracle grid's gain and of its trigger part; confirmation runs [simulated]. z = estimate / SE.

{{TABLE_CONF}}

- **Primary family (normalised contrast, both stages).** All ten changes are positive. At $\gamma=0.5$ all five exceed 2.81 SE (from $0.0067\pm0.0012$ for F4 with $b=4$ to $0.0136\pm0.0017$ for F2). At $\gamma=0.25$ four of five exceed it (F2, F3, F4 with $b=1$, F5); F4 with $b=4$ ($0.0029\pm0.0011$, z = 2.69) does not. Within this model, under the normalised contrast and the oracle-grid protocol of SIM.2, the trigger part increases with $\gamma$; the total gain still falls ($-0.0588$ to $-0.0711$ at $\gamma=0.5$).
- The confirmation estimates at $\gamma=0.5$ are larger than those of the first run (SIM.4; e.g. F2: 0.0136 against 0.0072), and at $\gamma=0.25$ they are close to or below them (F2: 0.0052 against 0.0076).
- **Contrast as in §12.12.** The trigger part falls with $\gamma$ at $\gamma=0.5$ in every format (intervals exclude 0; from $-0.0057\pm0.0026$ for F4 with $b=1$ to $-0.0255\pm0.0022$ for F5). At $\gamma=0.25$ the intervals contain 0 for F3 and F4 with $b=1$.
- **One stage at a time.** With the normalised contrast in the first round only, and with it in re-review only, the trigger part increases at $\gamma=0.5$ in every format (intervals exclude 0); the increase *can occur* with either stage alone. The paired stage contrast is within its 95% interval of 0 in nine of the ten cells; the exception (F5, $\gamma=0.5$: $-0.0036\pm0.0017$, z = $-2.10$) is not beyond 2.81 SE. These runs therefore do not show that one stage contributes more than the other, and they do not identify a causal path; the oracle strategy is reselected in each condition, and the one-stage interventions change more than one channel at a time (for example, removing the first-round contrast also changes which acts are re-reviewed).
- In the first-round-only condition F2 and F5 coincide, as they must: they differ only in the order of re-review, which matters only through a re-review contrast.

### SIM2.4 Format variants: accuracy, position effect and manipulation gain

Variants with 5 judges in the first round and the same 5 judges in re-review (at most 70 scorings): the acts at provisional places $lo..hi$ are re-reviewed, the places before $lo$ advance, and of the re-reviewed acts the $3-(lo-1)$ with the largest sums advance; sets (2–5) as in F2–F4, (3–4), (2–4), (1–4), (3–6). Trigger: always, or provisional 3rd–4th gap $\le h+\tfrac12+bL$ with $h\in\{0,\dots,4\}$, $b\in\{0,0.5,1,2,4\}$ (set 2–5 with $h=2$, $b=0$ is F3). 130 variants and F1. Measures: err on 300,000 random fields (seed 7300001); F (cv) on the fixed field as in SIM.2 (600,000 contests, seed 7800001); gain in the true 4th's advance probability from the policy of SIM2.1 for one judge (200,000 contests, seed 8200001, paired). The gain here is a property of one fixed policy, not of a best response.

**Table SIM2.4.** Summary per $\gamma$ [simulated]. Each variant is given as err, F (cv), gain. "2 SE": the difference from F1 exceeds two combined SE in both measures.

{{TABLE_PARETO}}

- **No searched variant is below F1 in all three measures.** At every $\gamma$, F1 has the smallest gain of the 131 variants (0.3382, 0.2495, 0.1824); the smallest gain among the re-review variants is 0.4229, 0.3229, 0.2436 (set 3–4 with the narrowest trigger). Every one of the 390 variant-against-F1 gain differences is positive, and the smallest of them is 32.21 times the *sum* of the two SEs (a bound that does not assume any covariance).
- **Why the fixed policy suffices for this comparison [proved].** In F1 the policy "$+D$ on $T$, $-D$ on every other act" is pointwise optimal for one misreporting judge whose scores may move by at most $D$ (clipped to the scale): for every feasible report vector it gives $T$ a total at least as large and every other act a total at most as large, so, with the same tie-breaking draws, $T$ is in the top three whenever it is under the other report. Hence the best-response gain in F1 equals the fixed policy's gain, while in every variant the best-response gain is at least the fixed policy's gain. A variant whose fixed-policy gain exceeds F1's therefore also has a larger best-response gain than F1 (within this action set; for the estimates, up to the Monte Carlo error stated above). A numerical check found no exception: over 20,000 contests at $\gamma=0$ and $0.5$, 8,000,000 random feasible report vectors, of which 2,395,130 let $T$ advance, the fixed policy never did worse (`check_f1_opt.py`).
- Many variants have both a lower error and a smaller position effect than F1: 24, 78 and 93 variants at the three values of $\gamma$ pass a screen of more than two combined SE in both. These are unadjusted screening counts over many variants, not simultaneous findings.
- A possible interpretation, not tested by a separate experiment: in F1 each judge contributes one of seven scores per act, in the variants one of five in the first round, and the re-review gives a second chance to move scores.
- The full list of variants on the Pareto front of the point estimates (97, 75 and 54 of 131) is in `out/table_pareto.md` and `out/pareto.csv`. It is descriptive: the gain is that of one fixed policy (not a best response), F (cv) estimates the contrast chosen on a training half (not the maximum over positions; SIM.2), and membership is decided on rounded point estimates with SE about 0.0036 for F (cv), so many memberships, particularly at $\gamma=0$, are within noise. The statements concern the searched variants only.

### SIM2.5 Limits

- One calibrated model and one contrast mechanism, as in SIM.6. The misreporting judges have no cost of misreporting and a per-score bound of 3 points; the budget $K=2$ is one alternative restriction.
- The limited-information family is one parametric family; a richer family could do better. The oracle grid and the family restrict the actions differently, so neither value bounds the best response with the stated information.
- In SIM2.3 the increase concerns the oracle-grid protocol of SIM.2 under the normalised contrast; the selection there uses information beyond the scores (SIM.2). The confirmation family was fixed after the exploratory runs had shown a positive pattern, so the choice of what to confirm was informed by them.
- Coalitions and opposed judges use fixed policies, not equilibrium strategies.
- In SIM2.4 the gain is that of one fixed policy (its comparison with F1 is supported by the optimality argument above); the F (cv) values at $\gamma=0$ are close to the noise level.

### SIM2.6 Reproduction

All commands in `scripts/sim2/mech/`; `mech.py`, `m1order.py`, `calib_base.json` and `run_inc.py` are copies of those of SIM with the additions stated in their headers (format "G", several manipulating judges, set "K2", `MECH_CTX`); F1–F5 are unchanged.

| output | command | time |
|---|---|---|
| checks | `python3 test_sim2.py` | seconds |
| (1) limited information | `chain1.sh` (`run_real.py 40000 40000 7100001 {t4,rand} {N,A} [2]`; training 15,000 with `2`) | about 50 min |
| (1) budget oracle | `run_inc.py 4000 64 3 {6120101 t4, 6120201 rand} 0 review K2` | 6 min each |
| (3) seed check | `python3 check_seeds.py` | seconds |
| (3) confirmation runs | `chain5.sh` (second part; `run_inc.py 4000 64 3 s_k t4` with `MECH_NORM=1` and `MECH_CTX`) | about 7 min per run, 28 runs |
| (3) pooled table | `python3 pool_conf.py` → `out/table_conf.md` | seconds |
| (1) (A) with the corrected gate | `chain5.sh` (first part) | about 25 min |
| F1 optimality check | `python3 check_f1_opt.py` | 1 min |
| (2) | `run_coal.py 400000 7400001 t4`, `run_coal.py 400000 7500001 rand` | 1 min each |
| (4) | `run_pareto.py 300000 600000 200000 7300001` | 9 min |
| tables | `sum_real.py`, `sum_pareto.py`, `make_section.py` | seconds |
