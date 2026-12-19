# Choosing, rewriting and ranking: a running-order game, robustness of score aggregation to rewritten judges, and ranking models for the scores of a televised contest

2026-12-19 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). Each of §§2–4 was refereed once by a second AI system (OpenAI Codex): §2 in report ANS-293, §3 in ANS-294, §4 in ANS-295. Each section was revised after its report and has not been refereed again. **No human has checked any proof or computation.** We do not claim novelty for any statement; where we say that we found no earlier treatment, this refers only to the literature we searched. Statements about models (§2, §3.1–§3.6, the model parts of §4) are properties of mathematical models; statements about the published scores (§3.7, the data parts of §4) describe those scores and nothing else. Nothing in this paper is a claim about how any real judge behaves, about any real performer, or about how any real contest is or should be run, and no rule, design or procedure is recommended. No judge or act is named. Labels: **[known]** from the cited literature; **[proved]** a proof is given here; **[computed]** exact or deterministic computation (for §2: numerical integration checked against Monte Carlo and an independent integrator, without certified error bounds); **[numerical]** deterministic computation with a discretisation error (§4); **[simulated]** Monte Carlo with a fixed seed (standard errors in parentheses where given). The model, the calibration and the data are documented in AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order"; selection rules and running orders are studied in AMR-2026-010, "Who advances, and how robustly?".

## Abstract

We study three questions about a format in which judges score acts once, in running order, and the three highest totals advance to a one-vote final. (1) When finalists choose final-round slots in order of first-round rank, additive slot effects increasing with the slot give a unique subgame-perfect equilibrium with the first-ranked act performing last. With a quality-dependent last-slot effect or contrast to the preceding act, the first-ranked act may take the middle slot. The first-ranked act chose the last slot in 14 of 15 editions with chosen slots, which the model cannot separate from a convention. (2) No aggregation rule recovers the top three when half the panel or more is rewritten arbitrarily; on noise-free panels the median, Copeland and Kemeny attain this bound while the sum tolerates no rewritten judge on an unbounded scale, and with noise every rule has error lower bounds. For the published scores, one judge rewritten within 0–100 suffices to make an outside act a sure member of the set selected by the sum in all 21 contests. (3) For Mallows, Plackett–Luce and Thurstone models of the judges' rankings, exploratory diagnostics did not detect a departure from the calibrated Plackett–Luce or Thurstone references; a Mallows top–bottom discrepancy (pooled p = 0.010) does not remain below 0.05 after Holm's adjustment. These diagnostics do not establish independent noise, and simulated group differences can escape them. No statement concerns a real judge, and nothing is recommended.

## 1 Introduction

The first round of the contest studied here works as follows. Each act performs once, each judge scores it right after the performance, and the three acts with the highest totals advance to a final round. There the three finalists perform again and each judge casts one vote. The companion papers describe the data and a model of sequential scoring (AMR-2026-007) and study selection rules and running orders in that model (AMR-2026-010). This paper adds three questions. Each answer below summarises the section named, under that section's assumptions and qualifications.

1. *In a model where the finalists choose their final-round slots in order of first-round rank, which slots do they choose, and what does the observed choice frequency say?* (§2) If slot effects are additive and increase with the slot, the unique subgame-perfect equilibrium has the first-ranked act performing last and the second-ranked act in the middle (Proposition 1). This follows from a swap-monotonicity property of plurality voting with Gaussian noise (Theorem 3). Outside the additive case the prediction can fail: with a quality-dependent last-slot effect or with contrast to the preceding act, the first-ranked act may take the middle slot (Proposition 4). In the data, the first-ranked act chose the last slot in 14 of 15 editions with chosen slots. In the model this is consistent both with choosers who believe in additive slot effects and with a convention among indifferent choosers, and the frequency alone cannot separate the two accounts.
2. *How many judges, rewritten arbitrarily, can an aggregation rule tolerate?* (§3) No rule recovers the top three when half the panel or more is rewritten (Proposition 5). On noise-free panels the median, Copeland and Kemeny attain this bound, while the sum tolerates no rewritten judge on an unbounded scale (Propositions 7–9, Corollary 11). With noise there are lower bounds on the error of every rule (Proposition 12). In the calibrated model one rewritten judge changes the sum's top three in more than two thirds of the contests under each of the three rewrites tried, at seven and at nine judges (§3.6). Among the rules tried, Copeland and Kemeny are the most accurate under the worst of these rewrites at each tested number of rewritten judges, at a cost of about 0.03 in accuracy without rewrites. For the published scores, one judge rewritten within 0–100 suffices to make an act outside the published finalists a sure member of the set selected by the official sum in all 21 contests. These are worst-case calculations, not statements about any judge.
3. *Do the judges' first-round rankings look like a common value plus independent noise, the assumption behind the cycle results of AMR-2026-010?* (§4) The question is examined descriptively, with three ranking models fitted to each contest and with the singular values of the score table. Ties are treated as unobserved orders; for Mallows this gives a closed form (Lemma 13), and in six contests the Plackett–Luce and Thurstone likelihoods have no finite maximiser (Proposition 15). Once mean agreement is matched, the diagnostics did not detect a departure from the Thurstone or Plackett–Luce reference. They detected a top–bottom discrepancy from the Mallows reference (pooled $p=0.010$), which does not remain below 0.05 after Holm's adjustment over nine pooled tests. The first axis of the score table exceeds the permutation reference in all 21 contests; the second axis is not detected against a one-factor reference after Holm's adjustment. These results do not establish independent noise or the common-value model, and the simulations of §4.1.5 and §4.2.3 show that substantial group differences between judges can pass the ranking diagnostics.

*Limits.* The game of §2 is stylised: the slot effects and their sizes are illustrative, and the choosers' beliefs are not observed. The rewrites of §3 are hypothetical worst cases by an omniscient adversary, and its simulations use three fixed rewrite strategies. The diagnostics of §4 are exploratory, were partly revised after size checks, and have limited power at 9–10 acts and 5–9 judges. §5 collects these limits.

**Contents.** §2 the running-order game; §3 robustness of aggregation rules to rewritten judges; §4 ranking models and the dimension of the score table; §5 limits and summary; Files and reproducibility; References.

## 2 Choosing the running order of a three-act final as a sequential game

### 2.1 Setting

Three finalists carry first-round ranks $r=1,2,3$ (1 = best first-round score). In the order $r=1,2,3$, each act picks one of the remaining performance slots $k\in\{1,2,3\}$ (1 = performs first); the last act takes what is left. Each act maximises its own probability of winning. The acts then perform, and each of $J$ judges casts one vote. The act with the most votes wins; equal top counts go to the better first-round rank. Throughout, $J$ is 7 or 9 unless stated, and all quantities are in units of the standard deviation of quality across the field.

The only empirical fact used (data report AMR-2026-010, §3.1): in the 15 editions with chosen slots, the first-ranked act chose the last slot 14 times and the middle slot once.

**Perception model.** Judge $j$ perceives act $i$, placed in slot $k=\mathrm{pos}(i)$, as
$$y_{ij}=q_i+\lambda_k\,(q_i-\bar q)+a_k+b_{r(i)}+\tau c_i+\sigma e_{ij},$$
where $q_i$ is quality, $\bar q$ the finalists' mean quality, $a_k$ a slot effect, $b_r$ a carry-over from the first round (a prior bonus depending on first-round rank), $c_i\sim N(0,1)$ the act's performance on the day (common to all judges), and $e_{ij}\sim N(0,1)$ i.i.d. judge noise. Optionally, a contrast with the immediately preceding act acts on the perception of the act in slot $k\ge2$:
$$x_{(k)j}=y_{(k)j}+\gamma\,\bigl(y_{(k)j}-y_{(k-1)j}\bigr),$$
which is the three-act, nearest-neighbour version of the contrast mechanism (C) of AMR-2026-007, §12.12 (there, contrast is with the most recent act of the same style). Each judge votes for the act with the highest $x$. Default values are $\sigma=0.83$ (the judge-noise level calibrated in AMR-2026-007) and $\tau=0.5$ (illustrative).

The *additive* case is $\lambda\equiv0$, $\gamma=0$, $a_1<a_2<a_3$.

**Computation [computed].** Given $c$, judges are i.i.d., so the vote vector is multinomial$(J,\pi)$, where $\pi_i$ is the probability that one judge's perception of $i$ is the largest. With $\gamma\ne0$, perceptions are a fixed linear map of Gaussian vectors, so $\pi_i$ is a bivariate normal orthant probability. We evaluate it by 96-point Gauss–Legendre quadrature, sum the multinomial exactly with the tie rule, and integrate $c$ by a $9^3$-point Gauss–Hermite rule. This gives the $6\times3$ matrix $W$ of win probabilities (one row per assignment); the subgame-perfect equilibrium (SPE) follows by backward induction. A Monte Carlo check with every mechanism switched on ($4\times10^5$ draws, three assignments) agrees to within 0.0008 in every entry (`out_check_mc.txt`).

### 2.2 The additive case: last and middle

Write $(s_1s_2s_3)$ for the assignment in which rank $r$ performs in slot $s_r$. "First-ranked act last, second-ranked act in the middle" is $(321)$.

**Proposition 1 [proved].** In the additive model with $a_1<a_2<a_3$ and $\sigma>0$, for any qualities and carry-overs, the unique subgame-perfect equilibrium of the choice game has the first-ranked act taking the last slot and the second-ranked act the middle slot; the outcome is $(321)$. More generally, for any fixed order of choosing, the $m$-th chooser takes the $m$-th latest slot in the unique SPE. In particular, reverse choice (ranks 3→2→1) gives $(123)$.

*Proof.* Take the order $r=1,2,3$. The third-ranked act has no choice. Whatever the first-ranked act has taken, the second-ranked act chooses between two outcomes that differ by an exchange with the third-ranked act. By Theorem 3 it strictly prefers the later slot. Hence the first-ranked act's three options lead to $(321)$, $(231)$ and $(132)$. $(231)\to(321)$ is an exchange in which rank 1 gets the later slot, and so is $(132)\to(231)$. By Theorem 3, $W_{(132),1}<W_{(231),1}<W_{(321),1}$. All choices are strict in every subgame, so the SPE is unique. For any other order, relabel the choosers. $\square$

**Condition (S) (swap monotonicity).** Suppose two acts exchange slots, and the third act keeps its slot. Then the act that moves to the later slot strictly gains win probability.

**Lemma 2 [proved].** Take any perturbation of the per-judge vote probabilities that weakly raises $\pi_i$ and weakly lowers both other components. It weakly raises $i$'s plurality win probability, for every $J$ and with the tie rule above.

*Proof.* Couple the votes judge by judge. A judge who voted for $k$ switches to $i$ with probability $(\pi_k-\pi'_k)/\pi_k$, and likewise for $l$; a category with $\pi=0$ is omitted. Votes only move into $i$. So if $i$ had the most votes, or was tied for the most with priority, it still does. $\square$

**Theorem 3 [proved; proof supplied by the referee (ANS-293), checked step by step by the author].** In the additive model with $\sigma>0$, Condition (S) holds strictly for every $J\ge1$, every $\tau\ge0$, all qualities and all carry-overs.

*Proof.* Condition on the common noise $c$; then judges vote independently with the same probabilities. Let $i$ and $j$ exchange slots, with $i$ moving to the later slot. Write their conditional means as $\mu_i=m+t$ and $\mu_j=m-t$, and keep the third act's mean $\mu_k$ fixed. The exchange keeps $m$ and raises $t$ by $\Delta=a_{\rm late}-a_{\rm early}>0$. Let $p_i(t),p_j(t),p_k(t)$ be one judge's vote probabilities.

(i) *Log-concavity.* For each $r$, the event "act $r$'s perception is largest" is an intersection of half-spaces that are affine in $(t,e)$, because the means are affine in $t$. Its indicator times the Gaussian density of $e$ is log-concave in $(t,e)$. By Prékopa's theorem on marginals of log-concave functions (see the review [Saumard and Wellner 2014]) its integral over $e$, $p_r(t)$, is log-concave in $t$.

(ii) *Symmetry.* The noise is exchangeable, and replacing $t$ by $-t$ swaps the two means. Hence $p_j(t)=p_i(-t)$ and $p_k(t)=p_k(-t)$. So $p_ip_j$ and $p_k$ are even and log-concave, hence nondecreasing on $t\le0$ and nonincreasing on $t\ge0$. Since all densities are positive, $p_i$ is strictly increasing and $p_j$ strictly decreasing.

(iii) *$t\le0$.* Every vote vector at which $i$ wins satisfies $n_i\ge n_j$. A winner has the largest count, and the tie rule only selects among the acts with the largest count. The set of such vectors does not depend on $t$, and the probability of each is
$$\tfrac{J!}{n_i!\,n_j!\,n_k!}\,(p_ip_j)^{n_j}\,p_i^{\,n_i-n_j}\,p_k^{\,n_k}.$$
Each factor is nondecreasing on $t\le0$, so the sum is too. It is strictly increasing because it contains the term $p_i^J$.

(iv) *$t\ge0$.* Here $p_i$ rises and $p_j$, $p_k$ do not rise, so Lemma 2 gives a weak increase. The increase is strict, because with positive probability every judge voted for $j$ before the change and every judge switches to $i$ under the coupling.

(v) An exchange that moves $t$ from $t_0$ to $t_1=t_0+\Delta$ with $t_0<0<t_1$ is split at $0$; (iii) and (iv) apply on $[t_0,0]$ and $[0,t_1]$. Averaging the strict inequality over $c$ completes the proof. $\square$

Checks by the author: (i) needs only means affine in $t$; in (ii), $p_k$ depends on the pair of means only as an unordered pair; in (iii), $\{i\text{ wins}\}\subseteq\{n_i\ge n_j\}$ under any tie priority and all exponents are nonnegative; (iv) needs $p_k$ nonincreasing only on $t\ge0$. Oddness of $J$ is never used.

The carry-over $b_r$ enters exactly like a change in quality, so it never changes the equilibrium (example: Proposition 4(d)). 

*Caution.* Theorem 3 concerns mean-preserving exchanges. Lowering a single opponent alone can hurt an act under plurality voting: with $J=3$, $\sigma=0.5$, $\tau=0$ and $q=(-0.151,-0.182,0.277)$, lowering the second act by 1.283 reduces the first act's win probability from 0.2559 to 0.1838: it loses three-way ties (1–1–1), which it would win on the tie rule (`out_swap.txt`).

**Numerical checks [computed].**
- 72,000 exchange checks in 4,000 random instances ($J\in\{1,3,\dots,15\}$, $\tau\in\{0,0.3,0.8\}$, $\sigma\in\{0.3,0.83,2\}$): most negative change $-1.9\times10^{-15}$ (rounding); every SPE is $(321)$ (`out_swap.txt`, `out_search_additive.txt`).
- $W$ as a function of $t$ in 400 configurations ($J\in\{1,\dots,5,7,9,11\}$, steps of 0.1 on $[-2,2]$): all 14,742 steps with $W\in(10^{-9},1-10^{-9})$ are strict increases, the smallest by 2.6% of $\min(W,1-W)$ (`out_checks293.txt`).

**Table 1. Win probabilities for the six assignments, additive effects $a=(0,0.1,0.2)$, qualities $q=(2d,d,0)$ for ranks 1–3** [computed] (`out_matrices.txt`). Entries are P(rank 1 wins) / P(rank 2 wins) / P(rank 3 wins).

| $J$ | $d$ | (123) | (132) | (213) | (231) | (312) | (321) |
|---|---|---|---|---|---|---|---|
| 7 | 0 | .306/.336/.359 | .306/.403/.291 | .369/.272/.359 | .369/.397/.234 | .442/.267/.291 | .442/.324/.234 |
| 7 | 0.25 | .477/.318/.206 | .466/.375/.159 | .551/.249/.200 | .529/.353/.118 | .618/.232/.150 | .607/.279/.114 |
| 7 | 0.5 | .637/.267/.097 | .615/.314/.071 | .708/.201/.090 | .667/.285/.048 | .759/.179/.062 | .740/.216/.045 |
| 7 | 1 | .848/.142/.011 | .822/.171/.007 | .894/.097/.009 | .850/.146/.004 | .914/.081/.005 | .896/.101/.003 |
| 9 | 0 | .309/.324/.367 | .309/.396/.295 | .374/.259/.367 | .374/.391/.235 | .450/.255/.295 | .450/.315/.235 |
| 9 | 0.25 | .485/.309/.206 | .474/.370/.157 | .562/.238/.200 | .537/.348/.115 | .631/.222/.147 | .619/.271/.111 |
| 9 | 0.5 | .649/.259/.092 | .625/.308/.067 | .722/.192/.086 | .678/.278/.044 | .773/.170/.057 | .752/.207/.041 |
| 9 | 1 | .859/.133/.009 | .833/.162/.005 | .904/.089/.007 | .860/.137/.003 | .923/.073/.004 | .906/.092/.002 |

All 20 grid matrices (two effect sizes, $a=(0,0.1,0.2)$ and $(0,0.25,0.5)$; $d\in\{0,0.25,0.5,1,2\}$; $J=7,9$) give the SPE $(321)$, as Proposition 1 requires. Two further features: the first-ranked act's win probability also depends on where the others perform (for $d>0$ it is higher in $(312)$ than in $(321)$, but rank 2 takes the middle); and the value of the last slot to the first-ranked act is not monotone in $d$, but it eventually becomes small. At $J=9$, $W_{(321),1}-W_{(132),1}$ is 0.141, 0.145, 0.127, 0.073 for $d=0,0.25,0.5,1$, and at $d=2$ it is 0.011.

With equal qualities ($d=0$) at $J=9$, the first-ranked act wins 0.450 under $(321)$, the second-ranked act 0.315 and the third-ranked act 0.235. Two asymmetries produce this spread: the order of choosing, and the tie priority. The tie priority alone, with equal qualities and no slot effects, gives $(0.378537, 0.322951, 0.298512)$ in every assignment (`out_checks293.txt`).

### 2.3 Where the prediction breaks

**Proposition 4 [computed; items (a)–(b) are counterexamples to the conclusion of Proposition 1 outside the additive model].** All at $J=9$, $\sigma=0.83$, $\tau=0.5$ unless stated (`out_counter.txt`).

(a) *Quality-dependent effect.* The last slot magnifies deviations from the finalists' mean ($\lambda=(0,0,1)$, $a=(0,0.05,0.1)$). If the first-ranked act is the weakest finalist in quality, $q=(0,0.6,0.4)$, the SPE is $(231)$: it takes the middle slot. Its win probability is 0.1205 there, against 0.1025 in $(321)$. With $q=(0.6,0,0.4)$ the SPE is $(321)$ again.

(b) *Contrast with the preceding act.* Take $\gamma>0$ and no level effect. In the configurations of Table 2 and in the three vectors below, the first-ranked act takes the *middle* slot. With $q=(0.5,0.25,0)$ the SPE is $(231)$ at $\gamma=0.25$ and at $\gamma=0.5$. With $q=(1,0,0)$ and $q=(0.3,0.3,-1)$ it is $(213)$. The contrast map changes the means (an act gains by following a weaker act) and the noise: acts after the first have judge-noise variance $((1+\gamma)^2+\gamma^2)\sigma^2$, and adjacent perceptions become correlated. Both matter: in the $(0.3,0.3,-1)$, $(213)$ example rank 1 follows an act of equal quality. We do not decompose the effect. The same holds when contrast is combined with an increasing level effect: with $\gamma=0.5$, $a=(0,0.1,0.2)$ and $q=(1,0,0)$, the SPE is $(231)$, with win probability 0.8714 against 0.8424 for the last slot. Here (S) fails, and so does the conclusion of Proposition 1. The middle slot is not optimal everywhere, however. With $q=(-3,0.3,0)$, $\gamma=0.5$ and $J=9$, the SPE is $(321)$: rank 1 wins with probability 0.00001797, against 0.00001704 if it takes the middle slot (`out_checks293.txt`).

(c) *Dominant first-ranked act (not a counterexample).* Take $q=(4,0,-0.5)$, $\sigma=0.5$ and $\tau=0$. Proposition 1 still gives the unique SPE $(321)$, and computing with loss probabilities confirms it. Rank 1 loses with probability $5.3\times10^{-41}$ in the last slot, $2.0\times10^{-37}$ in the middle and $1.1\times10^{-35}$ in the first slot (`out_checks293.txt`). The differences are strict but negligible in practice. So the model can explain another choice by such an act only with an added behavioural assumption, for example optimisation only up to a small tolerance. 

(d) *Carry-over with additive effects (consistent with Proposition 1).* With $b=(0.3,0.15,0)$, $a=(0,0.1,0.2)$ and equal qualities, the SPE is $(321)$.

**Table 2. Rank 1's equilibrium slot as its own quality varies** ($q_2=0.3$, $q_3=0$, $J=9$) [computed] (`out_signal.txt`).

| $q_1$ | −0.6 | −0.3 | 0 | 0.15 | 0.3 | 0.6 | 1.0 | 2.0 |
|---|---|---|---|---|---|---|---|---|
| additive $a=(0,.1,.2)$ | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| $\lambda=(0,0,1)$, $a=(0,.05,.1)$ | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 3 |
| contrast $\gamma=0.5$ | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

### 2.4 Does the choice reveal quality? (remark)

The game above has complete information and a fixed voting rule. This remark records only fixed-payoff calculations, not an equilibrium in which judges update on the choices. That would need a prior over qualities, information sets for acts and judges, a rule by which updated beliefs change votes, and beliefs off the equilibrium path. None is specified here, and once judges update, the payoff matrices change.

*Fixed payoffs, additive effects.* With the voting rule held fixed, the best slot is "last" for every quality of the first-ranked act (Proposition 1; Table 2, first row). The choice is then constant and adds nothing to what the first-round ranking already reveals.

*Fixed payoffs, quality-dependent effect.* At the eight points of Table 2, the best slot is 2 for $q_1\le-0.3$ and 3 for $q_1\ge0$. Eight points neither prove a single threshold nor show that the choice stays optimal once judges react. A threshold policy would split qualities into two pools; it would not reveal a continuous quality. Under contrast, the best slot is constant at the eight points (third row).

We did not compute any equilibrium of the incomplete-information game.

### 2.5 Rules for assigning the order

We compare four rules: *choice* (the SPE, ranks choose 1→2→3), *lottery* (each assignment with probability 1/6), *fixed* (rank 3 first, rank 1 last, $(321)$) and *reverse choice* (ranks choose 3→2→1). The field has 10 acts with $q\sim N(0,1)$. The first-round score is $q+\tau c+\sigma\bar e$, with $\bar e$ the mean of $J$ judges' noise, and the top three become the finalists, ranked by score; the final uses fresh noise. For each field draw the conditional win probabilities are numerically integrated. We average over $N=24{,}000$ draws (seed 293401), common to all rules, and give paired SEs for differences (`rules24k.py`, `out_rules24k.txt`).

**Table 3. P(best finalist wins) / P(rank-1 finalist wins) under four rules** [simulated over fields]. SEs of entries are 0.0010–0.0020.

| $J$ | mechanism | choice | lottery | fixed (321) | reverse |
|---|---|---|---|---|---|
| 7 | none | .6756/.5681 | = | = | = |
| 7 | additive $a=(0,.1,.2)$ | .6911/.6148 | .6730/.5665 | = choice | .6550/.5190 |
| 7 | additive $a=(0,.25,.5)$ | .7054/.6792 | .6596/.5583 | = choice | .6145/.4426 |
| 7 | contrast $\gamma=0.5$ | .6848/.6178 | .6608/.5597 | .6616/.5439 | .6464/.4760 |
| 7 | $\lambda=(0,0,1)$, $a=(0,.05,.1)$ | .7571/.6725 | .7207/.5846 | .7559/.6689 | .6961/.5057 |
| 9 | none | .6828/.5771 | = | = | = |
| 9 | additive $a=(0,.1,.2)$ | .6984/.6245 | .6800/.5753 | = choice | .6617/.5270 |
| 9 | additive $a=(0,.25,.5)$ | .7122/.6895 | .6655/.5663 | = choice | .6197/.4487 |
| 9 | contrast $\gamma=0.5$ | .6923/.6278 | .6674/.5683 | .6682/.5515 | .6525/.4829 |
| 9 | $\lambda=(0,0,1)$, $a=(0,.05,.1)$ | .7630/.6810 | .7270/.5928 | .7619/.6777 | .7024/.5131 |

Model properties (paired SEs in parentheses, $J=7$; $J=9$ is similar):

- *No slot effect.* All rules coincide exactly. The rank-1 finalist still wins more than 1/3 of the time, because it is more often the best finalist.
- *Additive effects.* Choice equals fixed (Proposition 1). Relative to the lottery, both raise P(best finalist wins) by +0.0181 (0.0003) and P(rank-1 wins) by +0.0483 (0.0001) for $a=(0,.1,.2)$. Reverse choice lies below the lottery by about the same amounts.
- *Contrast.* Choice minus fixed is +0.0232 (0.0006) for the best finalist and +0.0739 (0.0004) for rank 1. Lottery minus fixed is resolved for rank 1, +0.0159 (0.0006), but not for the best finalist: −0.0007 (0.0006). On the original 6,000 draws this difference had the opposite sign, so its sign is not resolved.
- *Quality-dependent effect.* Choice minus fixed is small but resolved: +0.0011 (0.0002) for the best finalist and +0.0036 (0.0001) for rank 1.
- *Best of the whole field.* Every rule ordering resolved above has the same sign for P(best of the field wins). The one exception is contrast lottery minus fixed: −0.00003 (0.0006), not resolved.

These are model comparisons with illustrative effect sizes, not estimates for any real contest.

### 2.6 Relation to the observed frequency

In the model, the observed 14 of 15 is consistent with at least two different accounts, and the frequency alone cannot tell them apart.

1. *Additive slot effects, believed by the choosers.* Proposition 1 predicts "last" in every edition. A single exception then needs something outside the model: an effect of the kind in Proposition 4(a)–(b), approximate optimisation when the payoff differences are small (Proposition 4(c)), or a random deviation.
2. *Convention.* Suppose slots have no effect ($a\equiv0$, $\gamma=0$, $\lambda=0$). All six assignments then give identical win probabilities (by exchangeability). Every act is exactly indifferent, and any choice is an equilibrium. A choice rule such as "the first-ranked act takes the last slot" reproduces 14 of 15 equally well.

The equilibrium is driven by what the *choosers believe* the slot effects to be. Choices carry information about beliefs at most, in general without identifying them uniquely, and do not identify the effects operating on judges; that needs outcomes, such as votes by slot under random assignment. Treat the editions as independent trials with one common deviation probability. Then one deviation in 15 gives an exact binomial 95% interval of 0.0017–0.3195 for that probability (`out_ci.txt`). The interval says nothing about which behavioural account produced the deviations.

### 2.7 Related work

Sequential selection of items by agents in a fixed order has been studied as a game of sequential choice [Kohler and Chandrasekaran 1971] and for sports drafts, where naive and sophisticated picking can differ [Brams and Straffin 1979]. Our game differs in that the "items" (slots) have values that depend on who takes the other slots. Order effects on judged performance are documented in field data [known]: later positions were judged more favourably in song-contest and figure-skating evaluations [Bruine de Bruin 2005, 2006]; a televised singing contest showed both primacy and recency effects [Page and Page 2010]; order effects were also found in a classical music competition [Glejser and Heyndels 2001]. In penalty shoot-outs, where the kicking order follows a coin toss, kicking first was associated with a higher winning rate [Apesteguia and Palacios-Huerta 2010]. The probability that a majority of independent noisy voters picks the better alternative is the subject of the Condorcet jury theorem and its extensions [Grofman, Owen and Feld 1983]. Our plurality vote over three acts, with a common day noise, is a variant in which judges are not independent given quality. The order in which jurors vote, rather than the order in which candidates perform, has been optimised in a model of sequential juries [Alpern and Chen 2021]. Our search was limited: Crossref keyword queries on 2026-12-19 (combinations of performance or running order, order of appearance, sequential choice, contest, serial position and equilibrium), plus the records cited here. Within it we did not find the three-act slot-choice game with plurality voting analysed as here. This is not a claim that no such analysis exists.

## 3 Aggregating judges' scores as decoding: how many arbitrarily rewritten judges can a rule tolerate?

This section studies **mathematical properties of aggregation rules under hypothetical rewrites** of some judges' scores. Nothing here says or suggests that any real judge is biased, has manipulated scores or would do so; the published scores are only inputs to a worst-case calculation. No judge or act is named, and no table lists which judge's scores would have to change. We claim no novelty: the results specialise robust statistics, coding theory and the manipulability of voting rules to this setting.

### 3.1 Setting

$J$ judges score $n$ acts; $s_{ja}$ is judge $j$'s score for act $a$. A rule $A$ maps the $J\times n$ score matrix to a ranking of the acts, possibly with ties. Its *sure top $K$* is the set of acts that have fewer than $K$ other acts ranked at least as high. Throughout, $K=3$ (2 in the first contest of the data), $n\in\{9,10\}$ and $J\in\{5,7,9,10\}$.

**Coding view.** Judges are coordinates and the true top $K$ is the message; without noise the codeword is a $J$-fold repetition. An adversary who knows everything *rewrites* the rows of $t$ judges of its choice: within a scale $[L,H]$ ($R=H-L$), without bound, or within the observed range. *Erasures* remove judges.

**Two ways of failing.** For a reference set $S$ with $|S|=K$:

- the rewrite *breaks* $S$ (B) if some act outside $S$ becomes a sure member of $A$'s top $K$;
- it *defeats recovery* (R) if $A$'s sure top $K$ is not exactly $S$, so that a tie at the cut also counts.

(B) implies (R). For a matrix $M$ with sure top $K$ equal to $S$, the **failure threshold** $\tau_A(M)$ is the smallest $t$ at which some rewrite defeats recovery, and the **profile radius** is $\rho_A(M)=\tau_A(M)-1$. For a family $\mathcal T$ of truths (here noise-free panels: all honest rows equal), the **uniform radius** is $\rho_A(\mathcal T)=\min_{M\in\mathcal T}\rho_A(M)$. Only the uniform radius is bounded by Proposition 5: a constant selector has profile radius $J$ at its preferred set. The data tables report $\tau$ for (B) and (R).

### 3.2 Limits that hold for every rule

**Proposition 5 (no rule corrects half the panel) [proved].** Let $t\ge J/2$, and suppose that two truths with different top-$K$ sets are possible, each with all honest judges reporting the same scores. Then for every rule, deterministic or randomised, an adversary can make the observed matrix identical under both truths. Hence the rule is wrong with probability at least 1/2 under one of them. So the uniform radius satisfies $\rho_A(\mathcal T)\le\lceil J/2\rceil-1=\lfloor (J-1)/2\rfloor$ whenever $\mathcal T$ contains two truths with different top-$K$ sets.

*Proof.* Let the truths have rows $u,u'$. Under $u$, $t$ judges report $u'$; under $u'$, the $J-t\le t$ judges who reported $u$ are among the rewritten ones and keep reporting $u$. The observed matrices coincide, so any rule has the same output law under both truths. $\square$

This is the repetition-code bound: minimum distance $J$ corrects $\lfloor(J-1)/2\rfloor$ errors, detects $J-1$ and fills $J-1$ erasures (MacWilliams and Sloane 1977, ch. 1) [known]. Likewise:

**Proposition 6 (detection and erasures without noise) [proved].** If honest judges report identical rows, then (i) for $t\le J-1$, any rewrite that changes the information makes two rows differ, so "flag if two rows differ" detects it; (ii) up to $J-1$ erasures leave the top $K$ recoverable from any remaining row. At $t=J$ neither is possible. $\square$

### 3.3 Rule by rule

For the sum, ${\rm Tr}_k$ and the median, each act's value depends only on its own column and is non-decreasing in it, so the strongest rewrite puts the target at one extreme and every other act at the other. This is false for rank rules: with three identical ballots $A>B>C>D$ and Borda, replacing one ballot by $B>(A=C=D)$ only ties $A$ and $B$, while $B>C>D>A$ makes $B$ the unique winner. For rank rules we therefore search over all weak orders (§3.7).

**Proposition 7 (sum) [proved].** (a) *Unbounded scale.* $\rho_{\rm sum}=0$: one judge can give any act a score larger than every gap.

(b) *Within $[L,H]$, exact condition (plain sum; the official secondary tie-break is handled numerically in §3.7).* $S$ survives every rewrite of $t$ judges if and only if, for every $y\in S$ and every set $T$ of $t$ judges,
$$\#\Big\{a\ne y:\ \textstyle\sum_{j\notin T}(s_{ja}-s_{jy})+tR\ge0\Big\}\le K-1 .$$

(c) *Influence.* If original and replacement scores lie in $[L,H]$, one judge moves the total difference of a pair by at most $2R$. So $S$ survives whenever every member leads every non-member by more than $2tR$ (sufficient, not necessary).

(d) *Without noise.* If honest judges report identical scores $v_a$, and $g$ is the gap between the $K$-th and $(K+1)$-th scores, then $\rho_{\rm sum}=\lceil Jg/(g+R)\rceil-1\le\lceil J/2\rceil-1$.

*Proof.* Member $y$ loses sureness iff at least $K$ other acts can reach its total; $y$ at $L$ and all others at $H$ on $T$ maximise every difference at once, giving (b). (c) is $|\Delta(s_{ja}-s_{jy})|\le2R$. In (d) the binding pair is the $K$-th against the $(K+1)$-th act: recovery fails iff $(J-t)g\le tR$. $\square$

**Proposition 8 (trimmed sums and the median) [proved].** Let ${\rm Tr}_k$ drop each act's $k$ highest and $k$ lowest scores ($J>2k$); the median is $k=\lfloor (J-1)/2\rfloor$. Fix $T$ with $|T|=t\le k$, and let $h_{(1)}\le\dots\le h_{(J-t)}$ be act $a$'s honest scores. Then every rewrite leaves ${\rm Tr}_k(a)$ in
$$\Big[\textstyle\sum_{i=k-t+1}^{J-k-t}h_{(i)},\ \sum_{i=k+1}^{J-k}h_{(i)}\Big],$$
and both ends are attained on an unbounded scale (on $[L,H]$ when $L$, $H$ are beyond all honest scores). Consequently:

(a) $S$ survives iff, for every $y\in S$ and every $T$, fewer than $K$ other acts have upper end at least $y$'s lower end.

(b) On an unbounded scale $\rho\le k$: with $t>k$, at least one rewritten score of a non-member survives the trimming.

(c) If the honest rows are *numerically* identical and the $K$-th and $(K+1)$-th values differ, $\rho=k$ on an unbounded scale; the median attains Proposition 5. Identical rankings do not suffice: rows $(2,1),(100,99),(50,49)$ with the last replaced by $(0,101)$ move the medians from $(50,49)$ to $(2,99)$.

(d) For $k\ge1$, one judge moves ${\rm Tr}_k(a)$ by at most $h_{(J-k)}-h_{(k)}$ (order statistics of $a$'s other $J-1$ scores). A pair difference can move by the sum of the two columns' spreads (rows $(0,0),(10,10)$, third row $(0,10)\to(10,0)$: the median difference moves by 20). For even $J$, ${\rm Tr}_{J/2-1}$ is twice the averaged median (factor 1/2).

*Proof.* ${\rm Tr}_k$ is monotone; rewritten values below (above) all honest ones are trimmed with the $k-t$ lowest and $k$ highest (symmetrically), giving the interval. Columns are separable, so different acts can sit at different ends, giving (a). (b): $k+1$ values at $+\infty$ leave one untrimmed. (c): the interval is a point and the gap is strict. (d) is $t=1$. $\square$

On a bounded scale the radius of ${\rm Tr}_k$ can exceed $k$ [computed, `out/theory.txt` (a)].

**Proposition 9 (Borda) [proved].** With average ranks for ties, one judge moves the Borda difference of a pair by at most $2(n-1)$. If all honest judges report the same strict ranking, $\rho_{\rm Borda}=\lceil J/n\rceil-1$, which is $0$ whenever $J\le n$.

*Proof.* A judge gives a pair a difference in $[-(n-1),n-1]$. The honest $K$-th/$(K+1)$-th difference is $J-t$; the $(K+1)$-th first and the $K$-th last adds $-t(n-1)$, and the other $K-1$ leaders stay above. $\square$

**Lemma 10 (pairwise-margin certificate) [proved].** Let $m^{T}_{yx}$ be the number of judges outside $T$ who rank $y$ above $x$ minus the number who rank $x$ above $y$. If $m^{T}_{yx}>t$ for every $T$ with $|T|=t$, every $y\in S$ and every $x\notin S$, then $S$ remains the sure top $K$ of Copeland and of every Kemeny-optimal ranking under every rewrite of $t$ judges.

*Proof.* Each rewritten judge adds at least $-1$, so every member–non-member margin stays $\ge m^T_{yx}-t>0$. Copeland: members score at least $n-K$, non-members at most $n-K-1$. Kemeny: an adjacent non-member-above-member pair could be swapped with positive gain. $\square$

**Corollary 11 [proved].** Copeland and Kemeny have one-judge pair influence 2. If honest judges share a strict ranking, $\rho=\lfloor(J-1)/2\rfloor$ for both, which attains Proposition 5.

**Per-judge influence on one pair (summary).** The last column is the profile radius at a noise-free panel; its minimum over noise-free panels is the uniform radius (0 for the sum and Borda, since $g$ can be small).

| rule | largest change of one pair's comparison by one judge | noise-free radius |
|---|---|---|
| sum | unbounded scale: unbounded; within $[L,H]$: $2R$ | $0$; $\lceil Jg/(g+R)\rceil-1$ |
| trimmed ${\rm Tr}_k$ ($k\ge1$) | one column: $h_{(J-k)}-h_{(k)}$; a pair: the sum of the two columns' spreads | $k$ (unbounded scale, numerically identical rows) |
| median | as ${\rm Tr}_k$ with $k=\lfloor(J-1)/2\rfloor$ (factor 1/2 for the averaged median, even $J$) | $\lfloor(J-1)/2\rfloor$ (numerically identical rows) |
| Borda | $2(n-1)$ | $\lceil J/n\rceil-1$ |
| Copeland, Kemeny | margin changes by 2 | $\lfloor(J-1)/2\rfloor$ |

*Checks [computed, `out/theory.txt`].* Exhaustive search over all rewrites on 9 small instances ($n\le4$, $J\le7$, scale $0..R$, $R\le3$; 54 instance–rule pairs) matches every applicable formula (capped searches give a consistent lower bound); ${\rm Tr}_1$ on a bounded scale had radius 2 in 3 instances. Proposition 7(b) agreed on 46/46 random instances, Proposition 8(a) on 28/28, and Lemma 10 was followed by robustness in 4/4.

### 3.4 With noise: unavoidable errors

Honest judges now disagree. For one pair, judge $j$'s difference $D_j$ is i.i.d. $N(\mu,v^2)$, $\delta=|\mu|/v$ ($=\Delta/(\sigma\sqrt2)$ under R0 with equal slopes; AMR-2026-010, Proposition 6.3); decide the sign of $\mu$ after $t$ values are replaced.

**Proposition 12 (one pair) [proved].** Every rule, with prior 1/2 on $\pm\delta$, errs with probability at least
$$\max\Big\{\tfrac12\,P\big({\rm Bin}(J,\,2\Phi(\delta)-1)\le 2t\big),\ \Phi(-\sqrt J\,\delta)\Big\}.$$
The sign majority (the sign of the median difference) errs, against its worst rewrite, with probability $P\big({\rm Bin}(J,\Phi(\delta))\le (J-1)/2+t\big)$ for odd $J$. As $J\to\infty$ with $t/J\to\varepsilon$, the smallest worst-case error tends to 0 if $\delta>\Phi^{-1}(\tfrac12+\varepsilon)$ (attained by the sign majority) and to 1/2 if $\delta<\Phi^{-1}(\tfrac12+\varepsilon)$.

*Proof.* Couple $X$ (under $+\delta$) and $X'$ (under $-\delta$) by the coordinatewise maximal coupling; $X_j\ne X'_j$ independently with probability ${\rm TV}=2\Phi(\delta)-1$. When the $m$ disagreements number at most $2t$, split them into groups of sizes $\lfloor m/2\rfloor,\lceil m/2\rceil$: under $+\delta$ the adversary replaces the first group by $X'$ (sampled from the conditional law given $X$), under $-\delta$ the second by $X$. These are admissible channels producing the same observation, so the two error probabilities sum to at least 1 on that event; averaging gives 1/2. The second term is the testing error without rewrites. The majority fails when $t$ positive signs are turned negative (odd $J$). Limit ($0\le\varepsilon<1/2$): with ${\rm TV}<2\varepsilon$ the collision event has probability $\to1$ and a coin attains 1/2; with $\Phi(\delta)>\tfrac12+\varepsilon$ the honest positive count exceeds $J/2+t$ with probability $\to1$. $\square$

The threshold is the median's asymptotic shift under *adaptive replacement* of a fraction $\varepsilon$; under *mixture contamination* $(1-\varepsilon)N(\mu,1)+\varepsilon H$ (Huber 1964) the median bias is the smaller $\Phi^{-1}(1/(2(1-\varepsilon)))$.

*One pair [computed, `out/theory.txt` (2)].* The table gives the error probability.

| $J$ | $t$ | $\delta$ | lower bound, any rule | sign majority, worst rewrite | sum, $t=0$ |
|---|---|---|---|---|---|
| 7 | 0 | 0.5 | 0.0929 | 0.1374 | 0.0929 |
| 7 | 1 | 0.5 | 0.2288 | 0.3724 | — |
| 7 | 2 | 0.5 | 0.4597 | 0.6884 | — |
| 7 | 3 | 0.5 | 0.4994 | 0.9244 | — |
| 7 | 1 | 1.0 | 0.0183 | 0.0848 | — |
| 7 | 2 | 1.0 | 0.1962 | 0.3077 | — |
| 9 | 0 | 0.5 | 0.0668 | 0.1096 | 0.0668 |
| 9 | 1 | 0.5 | 0.1326 | 0.2901 | — |
| 9 | 2 | 0.5 | 0.3840 | 0.5598 | — |
| 9 | 1 | 1.0 | 0.0030 | 0.0409 | — |
| 9 | 2 | 1.0 | 0.0607 | 0.1599 | — |
| 9 | 3 | 1.0 | 0.2913 | 0.4303 | — |

The limit thresholds $\Phi^{-1}(\tfrac12+t/J)$ are 0.3661, 0.7916 and 1.4652 for $J=7$, $t=1,2,3$, and 0.2822, 0.5895 and 0.9674 for $J=9$, $t=1,2,3$.

*Top 3 [computed / simulated, `out/theory.txt` (3)].* Fixed field: qualities at the normal quantiles of $n=10$, R0, $\sigma=0.8329$; $\delta_{34}=0.2455$, below every threshold above. Lower bound (any rule): Proposition 12 for the two fields differing by a 3rd/4th swap, averaged. Upper bound (Copeland, Kemeny): by Lemma 10 the top 3 is kept when every finalist/non-finalist pair has more than $(J-1)/2+t$ honest votes for the better act; the failure probability is simulated ($N=10^6$, seed 20261221).

| $J$ | $t$ | lower bound, any rule | upper bound, Copeland / Kemeny (SE) |
|---|---|---|---|
| 7 | 0 | 0.2580 | 0.4733 (0.0005) |
| 7 | 1 | 0.4311 | 0.8379 (0.0004) |
| 7 | 2 | 0.4980 | 0.9883 (0.0001) |
| 7 | 3 | 0.5000 | 1.0000 (0.0000) |
| 9 | 0 | 0.2307 | 0.4117 (0.0005) |
| 9 | 1 | 0.3771 | 0.7470 (0.0004) |
| 9 | 2 | 0.4914 | 0.9540 (0.0002) |
| 9 | 3 | 0.4999 | 0.9983 (0.0000) |

For this pair of fixed fields, adaptive replacement of one row forces an average error of at least 0.4311 ($J=7$) or 0.3771 ($J=9$) on every rule. These are absolute errors, not increases caused by the replacement (0.2580 and 0.2307 without it), and they do not exclude useful robustness differences between rules (§3.6 shows some). They are not comparable with the random-field simulation.

### 3.5 The price of robustness

Without rewrites, raw totals are optimal: under R0 with a common slope and no position penalty, no rule based on the scores has a higher prior-averaged probability of the exact top 3 (AMR-2026-010, Theorem 7.2), and for one pair the sum beats the majority (AMR-2026-010, Proposition 6.3). This does **not** mean robustness must cost accuracy. Rule H, "if more than $J/2$ judges report numerically identical rows, rank by that row; otherwise sum", has uniform radius $\lfloor(J-1)/2\rfloor$ on noise-free panels [proved: the honest row is the unique majority row] and coincides with the sum almost surely in a continuous model; in the R3 model no such majority occurred in $2\times10^5$ contests for $J=7$ or 9 (draws of §3.6) [simulated, `out/hybrid.txt`]. The losses below are empirical findings for the rules tried. For Gaussian location the median's efficiency is $2/\pi\approx0.637$ [known; variance $\pi/(2J)$ vs $1/J$]; for one pair ($J=7$, $\delta=0.5$) the sum errs with probability 0.0929, the sign majority 0.1374.

*Trade-off [simulated, §3.6; `out/tradeoff.md`]:* $P$(top 3 correct) without rewrites, its minimum over the three rewrites at $t=1,2,3$, and the noise-free radius.

| rule | $J=7$: no rewrite | $t=1$ | $t=2$ | $t=3$ | radius | $J=9$: no rewrite | $t=1$ | $t=2$ | $t=3$ | radius |
|---|---|---|---|---|---|---|---|---|---|---|
| sum | 0.5268 | 0.0026 | 0.0000 | 0.0000 | 0 | 0.5694 | 0.0143 | 0.0000 | 0.0000 | 0 |
| ${\rm Tr}_1$ | 0.5101 | 0.1510 | 0.0000 | 0.0000 | 1 | 0.5587 | 0.2154 | 0.0002 | 0.0000 | 1 |
| ${\rm Tr}_2$ | 0.4808 | 0.1830 | 0.0190 | 0.0000 | 2 | 0.5404 | 0.2544 | 0.0482 | 0.0000 | 2 |
| ${\rm Tr}_3$ | — | — | — | — | — | 0.5125 | 0.2609 | 0.0718 | 0.0051 | 3 |
| median | 0.4150 | 0.1742 | 0.0306 | 0.0006 | 3 | 0.4488 | 0.2366 | 0.0777 | 0.0102 | 4 |
| Borda | 0.5170 | 0.2373 | 0.0401 | 0.0001 | 0 | 0.5592 | 0.3210 | 0.1121 | 0.0125 | 0 |
| Copeland | 0.4975 | 0.2987 | 0.1091 | 0.0124 | 3 | 0.5383 | 0.3670 | 0.1918 | 0.0638 | 4 |
| Kemeny | 0.4908 | 0.2871 | 0.1113 | 0.0135 | 3 | 0.5336 | 0.3603 | 0.1924 | 0.0647 | 4 |

Radii of the sum and ${\rm Tr}_k$ are for an unbounded scale (on 80–99 the sum's is $\lceil Jg/(g+19)\rceil-1$). SEs $\le0.0011$. Without rewrites the sum is most accurate, consistent with AMR-2026-010, Theorem 7.2 (proved under R0; simulated here under R3).

Accuracy lost relative to the sum without rewrites:

| rule | radius | $J=7$ | $J=9$ |
|---|---|---|---|
| median | $\lfloor(J-1)/2\rfloor$ | 0.1118 | 0.1206 |
| Copeland | $\lfloor(J-1)/2\rfloor$ | 0.0293 | 0.0311 |
| Kemeny | $\lfloor(J-1)/2\rfloor$ | 0.0360 | 0.0358 |
| Borda | 0 | 0.0098 | 0.0102 |

Borda (radius 0) is close to Copeland at $t=1$ because the fixed rewrites are not its worst case. Among the rules tried, Copeland and Kemeny are most accurate under the worst of the three rewrites at each tested budget $t=1,2,3$, at a cost of about 0.03 without rewrites.

### 3.6 Simulation in the calibrated model

*Setting [simulated].*
The engine of AMR-2026-007 §12.2 with the base set (rule R3, $\kappa=2.654$, $\sigma=0.8329$, $\beta=1.0189$, $\omega=0.2563$, $\theta=0.1123$), $n=10$, integer scores 80–99, $J\in\{7,9\}$, $N=200{,}000$ contests per $J$ (seed 20261219), all rules and rewrites on the same contests. Judges $1..t$ are rewritten (judges are exchangeable in the model). The three rewrites are hypothetical strategies within the scale, not models of behaviour:
- **(a) push:** the act of true rank 4 gets 99 and every other act gets 80;
- **(b) random:** every score is independently 80 or 99;
- **(c) swap:** the true top 3 get 80 and the others 99.

Rules: ${\rm Tr}_k$; the median (middle score; §3.7 uses the majority-judgment tie-break); Borda (average ranks); Copeland (draws 1/2); Kemeny exactly by a subset dynamic programme (checked against the §3.7 solver on 300 random profiles). Ties at the cut are broken by a shared random key, except for Kemeny, where among optimal orders the programme keeps the first maximiser in act-index order (`sim.py`, `kemeny_key`). Full tables: `out/sim.txt`.

*Selected results, $J=7$.* Each cell gives $P$(top 3 correct) / $P$(top 3 differs from the same contest without rewrite).

| rule | none | (a) $t=1$ | (a) $t=2$ | (b) $t=1$ | (b) $t=3$ | (c) $t=1$ | (c) $t=2$ |
|---|---|---|---|---|---|---|---|
| sum | 0.5268 | 0.0103 / 0.7258 | 0.0000 / 0.7573 | 0.1844 / 0.7717 | 0.0571 / 0.9360 | 0.0026 / 0.9666 | 0.0000 / 0.9997 |
| ${\rm Tr}_1$ | 0.5101 | 0.2344 / 0.4725 | 0.0000 / 0.7630 | 0.4143 / 0.4376 | 0.0738 / 0.9176 | 0.1510 / 0.5880 | 0.0000 / 0.9992 |
| median | 0.4150 | 0.2558 / 0.4115 | 0.0950 / 0.6917 | 0.3624 / 0.4107 | 0.2212 / 0.7229 | 0.1742 / 0.5008 | 0.0306 / 0.8520 |
| Borda | 0.5170 | 0.3165 / 0.3589 | 0.1131 / 0.6271 | 0.4549 / 0.3279 | 0.2916 / 0.6306 | 0.2373 / 0.4404 | 0.0401 / 0.8084 |
| Copeland | 0.4975 | 0.3590 / 0.3158 | 0.1972 / 0.5347 | 0.4527 / 0.3058 | 0.3307 / 0.5697 | 0.2987 / 0.3703 | 0.1091 / 0.6830 |
| Kemeny | 0.4908 | 0.3529 / 0.3197 | 0.1976 / 0.5337 | 0.4439 / 0.3093 | 0.3232 / 0.5732 | 0.2871 / 0.3794 | 0.1113 / 0.6813 |

*$J=9$, same columns.*

| rule | none | (a) $t=1$ | (a) $t=2$ | (b) $t=1$ | (b) $t=3$ | (c) $t=1$ | (c) $t=2$ |
|---|---|---|---|---|---|---|---|
| sum | 0.5694 | 0.0337 / 0.7072 | 0.0000 / 0.7563 | 0.2659 / 0.6767 | 0.0965 / 0.8918 | 0.0143 / 0.9147 | 0.0000 / 0.9992 |
| ${\rm Tr}_1$ | 0.5587 | 0.2944 / 0.4149 | 0.0010 / 0.7581 | 0.4782 / 0.3644 | 0.1203 / 0.8657 | 0.2154 / 0.5067 | 0.0002 / 0.9935 |
| median | 0.4488 | 0.3120 / 0.3401 | 0.1601 / 0.5976 | 0.4093 / 0.3364 | 0.3083 / 0.5932 | 0.2366 / 0.4085 | 0.0777 / 0.7364 |
| Borda | 0.5592 | 0.3876 / 0.2915 | 0.1961 / 0.5352 | 0.5134 / 0.2602 | 0.3975 / 0.4934 | 0.3210 / 0.3477 | 0.1121 / 0.6719 |
| Copeland | 0.5383 | 0.4191 / 0.2576 | 0.2785 / 0.4416 | 0.5055 / 0.2452 | 0.4200 / 0.4476 | 0.3670 / 0.2977 | 0.1918 / 0.5539 |
| Kemeny | 0.5336 | 0.4153 / 0.2585 | 0.2781 / 0.4412 | 0.4993 / 0.2485 | 0.4140 / 0.4514 | 0.3603 / 0.3016 | 0.1924 / 0.5544 |

*Reading.*
- **One rewritten judge** changes the sum's top 3 in 68–97% of contests and ${\rm Tr}_1$'s in 36–59%.
- **Two rewritten judges.** ${\rm Tr}_1$ then behaves like the sum (correct top 3 about 0 under (a), (c)); qualitatively consistent with Proposition 8(b), which does not predict these bounded-scale probabilities.
- **Pairwise rules.** Under (a) and (c), Copeland and Kemeny keep the highest $P$(correct) at each tested $t$. Under (b), Borda is highest at $t=1$ and Copeland at $t=2,3$.
- **Noise.** One rewrite changes Copeland's top 3 in 25–37% of contests although its noise-free radius is 3 or 4; this is a probability of *change*, not the error bounded in Proposition 12.

### 3.7 The published scores

*Status, repeated.* Every number here is the size of a **hypothetical** rewrite in a worst-case calculation on published inputs. It is not an estimate that any score was or could have been influenced, says nothing about any judge, and only *numbers* of judges are reported.

*Data and method [computed].*
- **Data.** The 21 contests of `data/m1_scores.csv`; the first has $K=2$ and 10 voters, three of them audience venues.
- **Quantity.** Thresholds $\tau_B,\tau_R$ for the published finalists; profile radius $\tau_R-1$. "0" in both means an outsider is already sure for that rule; where the rule's sure set is a *proper subset* of the published set (Kemeny, three contests), $\tau_R=0$ and $\tau_B$ is computed literally (marked *).
- **Score rules** (official sum with its tie-break, ${\rm Tr}_1$, majority-judgment median): the dominant rewrite is exact; all $\binom{J}{t}$ sets and targets are enumerated for 0–100, the contest's range and each judge's own range.
- **Borda, Copeland.** Every weak order is admissible (each contest uses at least 12 levels), so 0–100 and contest range coincide. Borda: a necessary polymatroid screen (average-rank vectors lie in the permutohedron), then a mixed-integer programme over weak orders. An earlier *sufficient* integer screen was invalid (integer points of the permutohedron need not be rankings) and was removed; no count changed. Copeland: certificate Lemma 10, then a mixed-integer programme with pairwise outcome indicators.
- **Kemeny.** The sure set is computed exactly (subset dynamic programme). The lower bound comes from Lemma 10 (or is 1 at a baseline tie), the upper bound from explicit rewrites. The two coincide in every (R) case and differ by one in 8 of 21 (B) cases, shown as "1–2".
- **Validation.** Exhaustive search agreed on 166 random small profiles (both semantics), and on 300 + 300 random instances of the Borda feasibility routines against all weak orders (`out/check_data_methods.txt`).

*Agreement with earlier tables.* Single-judge results (own range and 0–100) and single erasures agree with the earlier manipulation and leave-one-out tables in all 21 contests (`out/consistency.txt`).

*Counts over the 21 contests* (value: number of contests; reference = published finalists; `out/data_tables.md` also gives each rule's own set as reference):

| rule | (B) any score 0–100 | (B) contest range | (R) any score 0–100 |
|---|---|---|---|
| sum (official) | 1: 21 | 1: 20, 2: 1 | 1: 21 |
| ${\rm Tr}_1$ | 0: 1, 1: 17, 2: 3 | same | 0: 1, 1: 18, 2: 2 |
| median (MJ) | 0: 2, 1: 17, 2: 2 | same | same as (B) |
| Borda | 0: 2, 1: 17, 2: 2 | same | same as (B) |
| Copeland | 0: 3, 1: 8, 2: 8, 3: 2 | same | 0: 3, 1: 14, 2: 3, 3: 1 |
| Kemeny | 0: 3, 1: 7 (3 of them *), 1–2: 7, 2: 2, 2–3: 1, 3: 1 | same | 0: 6, 1: 11, 2: 3, 3: 1 |

For the sum, (R) within the contest range and (B) within each judge's own observed range both give 1: 20, 2: 1; for the other rules (R) is the same in both scales. Erasures (number of removed judges): sum 1: 9, 2: 7, 3: 3, 5: 2; median 0: 2, 1: 4, 2: 12, 3: 1, 4: 1, 5: 1; Copeland 0: 3, 1: 7, 2: 6, 3: 3, 5: 2.

The per-contest values are in the output file `out/data_exact.csv` and are not repeated here. Kemeny entries marked * are contests where the optimal orders do not determine a unique top 3 ($\tau_R=0$; $\tau_B=1$ under the literal definition).

*Reading.*
- **Sum.** In every contest one judge rewritten within 0–100 suffices (20 of 21 within the observed range): the observed gaps are small compared with $2R$ (Proposition 7(c)).
- **Trimmed sum, median, Borda.** Mostly 1: one judge's bounded influence (Propositions 8(d), 9) still exceeds the gaps at the cut.
- **Copeland and Kemeny.** Breaking (B) needs at least 2 judges ($\tau_B\ge2$) in 10 of the 18 contests where Copeland's own set is the published one, and recovery (R) in 4 of them. (pair influence 2 against the margins at the cut).
- **Profile radii.** With matching baselines, $\rho=\tau_R-1$ is 0 in most contests: sum 21 of 21 (0–100), Copeland 14 of 18 (1 in 3, 2 in 1), Kemeny 11 of 15 (1 in 3, 2 in 1). The largest is 2; Proposition 5 bounds uniform, not profile, radii.
- **Erasures.** A first change after 5 erasures (two contests for the sum and Copeland, one for the median) means safety through 4 (Proposition 6 allows up to $J-1$).

### 3.8 Relation to other work, and what this section does not show

*Robust statistics.* The breakdown point is the smallest fraction of replaced observations that can carry an estimator arbitrarily far (Hampel 1971; finite-sample form, Donoho and Huber 1983): $1/J$ for the mean, $(k+1)/J$ for ${\rm Tr}_k$, $\lceil J/2\rceil/J$ for the median [known]. Propositions 7–8 apply the idea to a selection, with the scale bound $R$ in the role of a bounded influence.

*Social choice.* Gibbard (1973) and Satterthwaite (1975) show that every deterministic, non-dictatorial single-winner rule on unrestricted preferences with at least three attainable outcomes has *some* profile at which a single voter can manipulate [known]; it need not be manipulable at every profile. Closest are bribery (Faliszewski, Hemaspaandra and Hemaspaandra 2009), the cheapest change of voters' preferences making a chosen candidate win, and the margin of victory (Xia 2012), the fewest voters whose change alters the winner; $\tau_R$ here is a margin of victory for a top-$K$ set under specific rules and scales, computed for 21 small profiles. For Lemma 10 we verified no reference; no novelty is claimed.

*Codes on rankings.* Rank modulation stores data in the order of cell levels (Jiang, Mateescu, Schwartz and Bruck 2009); Barg and Mazumdar (2010) study its codes under Kendall $\tau$ [known]. Those protect *one* permutation against adjacent transpositions; the panel is a repetition code over $J$ permutations against whole-coordinate errors, with Proposition 5 as the bound.

*Agreement and robust aggregation.* In the synchronous oral-message model, Byzantine agreement needs more than two-thirds loyal participants (Lamport, Shostak and Pease 1982) [known]; with a central aggregator that sees every report, a strict majority suffices (Proposition 5). Robust rank aggregation (Kolde et al. 2012) tests items against a null of uninformative lists, and Byzantine-robust learning (Yin et al. 2018) bounds the statistical error of median and trimmed-mean aggregation; both are statistical guarantees, not exact top-$K$ replacement tolerance.

*What is not shown.*
- Radii describe *worst-case* rewrites by an omniscient adversary, not probabilities of anything that happened.
- Kemeny (B) thresholds in the data are intervals in 8 contests; Kemeny (R) values are exact.
- The simulated rewrites are three fixed strategies, not the worst case for each rule in each contest.
- No rule is recommended. Robustness need not cost accuracy in general (rule H of §3.5); for the rules tried it did in the simulation, and which trade-off is appropriate is not a mathematical question.

## 4 Do the first-round rankings look like "common value plus independent noise"?

The cycle theory of AMR-2026-010, §9.3, assumes Model C. There each judge's perception of an act is a common value plus noise that is independent across judges and acts. This section examines the first-round scores of the 21 contests against that assumption with (A) probability models for the judges' rankings and (B) the singular values of the judge-by-act score table. The analysis is descriptive and exploratory. With 9–10 acts and 5–9 judges per contest, the diagnostics detect some departures and miss others (§4.1.5 and §4.2.3 measure detection rates for stated alternatives); a non-rejection means only that no departure was detected.

Only judges are used (in the first contest the seven judges; the audience venues used another scale). Acts are numbered #1, #2, … by the judges' total; only per-contest aggregates are reported. Every number is copied from the outputs in `scripts/data/rank/out/` (scripts in `scripts/data/rank/`).

### 4.1 Permutation models for the judges' rankings

#### 4.1.1 Rankings with ties

A judge's scores give a weak order: blocks of tied acts, ordered from best to worst. The order inside a block is treated as **unobserved**: the probability of a weak order is the total probability of the full rankings consistent with it. This is an observation model for ranks, not the likelihood of rounded scores. It is used for all three models.

1. **Mallows** (Mallows 1957). $P(\pi)\propto e^{-\theta d(\pi,\sigma)}$, with $d$ the Kendall distance, centre $\sigma$ and dispersion $\theta\ge0$; a smaller $\theta$ means more dispersed rankings.
2. **Plackett–Luce** (Luce 1959; Plackett 1975). Acts are chosen from the top down, each with probability proportional to its worth $w_i$.
3. **Thurstone** (Thurstone 1927). Each judge perceives $x_i=\mu_i+e_i$ with independent $e_i\sim N(0,1)$ and ranks by $x$. This is the rank version of Model C with Gaussian noise; $\mu_i$ is in noise units.

**Lemma 13 [proved].** Let a judge's weak order have blocks of sizes $m_1,\dots,m_r$. Under Mallows, its probability is
$$\frac{e^{-\theta D}\prod_k [m_k]_q!}{[n]_q!},\qquad q=e^{-\theta},\quad [m]_q!=\prod_{i=1}^m\frac{1-q^i}{1-q},\quad [m]_1!=m!,$$
where $D$ is the number of pairs in different blocks that the judge orders against $\sigma$.

*Proof.* Pairs in different blocks contribute $D$ in every consistent ranking. Within a block the orders run over all $m_k!$ permutations, and their inversions against $\sigma$ have generating function $[m_k]_q!$, whichever order $\sigma$ induces on the block. The normaliser is $[n]_q!$. At $q=1$ each factor is read by continuity, $[m]_1!=m!$. $\square$

**Corollary 14 [proved].** For $\theta>0$ the likelihood depends on $\sigma$ only through $\sum_j D_j(\sigma)$, so the maximum-likelihood centre is a Kemeny median (Kemeny 1959) for the weights "number of judges who score $a$ strictly above $b$". At $\theta=0$ every centre gives the same likelihood.

- **Mallows [computed].** The centre is found exactly by dynamic programming over subsets ($n\le10$, checked by brute force). $\theta$ has a finite maximum in every contest.
- **Plackett–Luce [computed].** For a tied block, the probability that its acts are the next choices, in any order, is computed exactly by a dynamic programme over subsets of the block.
- **Thurstone [numerical].** One- or two-dimensional integrals on a grid of step 0.04; on random test cases these agree with Monte Carlo ($4\times10^5$ draws) within about two standard errors (`test_models.py`), a check rather than an error bound.

#### 4.1.2 Separation and the fitted values

**Proposition 15 [proved].** Suppose a set $T$ of acts is such that no judge scores an act outside $T$ strictly above an act in $T$, and some judge scores an act in $T$ strictly above one outside. Then the Plackett–Luce and Thurstone likelihoods have no finite maximiser.

*Proof.* Both models rank latent values $x_i=v_i+e_i$ (Gumbel errors for Plackett–Luce), and a weak order is the event that $x_u>x_v$ for every pair with $u$ in a higher block than $v$. Adding $t>0$ to $v_i$ for $i\in T$ relaxes each such inequality with $u\in T$, $v\notin T$, and leaves the others unchanged; none has $u\notin T$, $v\in T$. Every observed probability is therefore non-decreasing in $t$, strictly for a judge with a strict comparison across the cut, and the likelihood tends to a supremum that is not attained. $\square$

**[computed]** Exhaustive search finds such a set in six contests: $T=\{\#1,\#2\}$ in 2003 and 2010, $T=\{\#1\}$ in 2004, 2006, 2009 and 2019. Finite unpenalised spreads there reflect only where an optimiser stopped.

**Fits used below.** Mallows: maximum likelihood. Plackett–Luce and Thurstone, in every contest: penalised likelihood (posterior mode, MAP) with independent $N(0,2^2)$ priors on the log-worths and means; Thurstone keeps the better of two starts. Unpenalised maxima for the 15 contests without separation are in `a_year.csv`.

**Table 4.** Fitted dispersion by contest [computed; Thurstone numerical]. SDs are the spread of the MAP values; $c^*$ is the Thurstone calibration factor (§4.1.3).

| year | acts × judges | $\theta$ | separating set | PL log-worth SD | Thurstone $\mu$ SD | $c^*$ |
|---|---|---|---|---|---|---|
| 2001 | 10 × 7 | 0.504 | — | 1.04 | 0.92 | 0.947 |
| 2002 | 9 × 7 | 0.549 | — | 1.17 | 1.08 | 0.834 |
| 2003 | 9 × 7 | 0.979 | {#1,#2} | 2.09 | 1.92 | 1.033 |
| 2004 | 9 × 7 | 1.013 | {#1} | 2.04 | 1.87 | 1.097 |
| 2005 | 9 × 7 | 1.118 | — | 2.02 | 1.89 | 1.093 |
| 2006 | 9 × 7 | 1.203 | {#1} | 2.20 | 2.00 | 1.091 |
| 2007 | 9 × 7 | 0.685 | — | 1.44 | 1.22 | 0.944 |
| 2008 | 9 × 7 | 0.729 | — | 1.30 | 1.29 | 0.983 |
| 2009 | 9 × 7 | 1.044 | {#1} | 1.98 | 1.73 | 1.112 |
| 2010 | 9 × 7 | 0.939 | {#1,#2} | 1.96 | 1.84 | 1.051 |
| 2015 | 9 × 9 | 0.443 | — | 0.73 | 0.76 | 0.819 |
| 2016 | 9 × 5 | 0.742 | — | 1.40 | 1.26 | 0.920 |
| 2017 | 10 × 7 | 0.575 | — | 1.25 | 1.12 | 0.953 |
| 2018 | 10 × 7 | 0.804 | — | 1.61 | 1.42 | 1.021 |
| 2019 | 10 × 7 | 0.758 | {#1} | 1.78 | 1.54 | 1.026 |
| 2020 | 10 × 7 | 0.547 | — | 1.16 | 1.05 | 0.914 |
| 2021 | 10 × 7 | 0.494 | — | 1.01 | 0.94 | 0.821 |
| 2022 | 10 × 7 | 0.596 | — | 1.35 | 1.20 | 0.937 |
| 2023 | 10 × 7 | 0.625 | — | 1.27 | 1.10 | 0.984 |
| 2024 | 10 × 9 | 0.489 | — | 1.28 | 1.07 | 0.909 |
| 2025 | 10 × 9 | 0.552 | — | 1.12 | 1.10 | 0.943 |

- **Likelihood.** In the 15 contests without separation, Thurstone has the largest maximised log-likelihood in 8 and Plackett–Luce in 7; Mallows has the smallest in 12. With separation the comparison is undefined.
- **Period.** The median $\theta$ is 0.959 in 2001–2010 and 0.575 in 2015–2025 (later rankings more dispersed). The median Thurstone MAP spread is 1.783 against 1.099; without separation, the median unpenalised spread is 1.348 (5 contests) against 1.177 (10). The MAP spreads of separated contests depend on the prior: with prior SD 1, 2 and 4 their median Thurstone spread is 1.317, 1.855 and 2.224, against 0.914, 1.099 and 1.163 for the other 15 contests (`a_prior_sensitivity.csv`). The early-period MAP median depends on the prior, because five of its ten contests are separated.

**Top three [computed].** All Kemeny medians share the judges' total's top three in 14 of 21 contests and some median in 17 (3 contests have several top-three sets); the Borda count (average ranks for ties) does in 18. Neither aggregate ties third and fourth anywhere.

#### 4.1.3 Statistics and references

Each simulated judge draws a full ranking, and the judge's observed tie pattern (block sizes by position) is imposed. Statistics: **cycles** (three-act majority cycles, strict and with draws, as in AMR-2026-010, §4); **agreement** (mean Kendall $\tau_b$ over pairs of judges); **heterogeneity** (variance across judges of each judge's mean $\tau_b$ with the others); **top versus bottom** (share of judge–pair comparisons against the Borda order within the top half, minus that within the bottom half).

**Calibration.** Fitted dispersions are distorted at these sizes: refitting on simulated data inflated unpenalised spreads (Thurstone 1.44 → 2.35 in one contest) and Mallows $\theta$ by 4–11% (`a_bias_check.csv`, 20 replicates, five contests) [simulated]. The reference therefore multiplies the dispersion by $c^*$, chosen by bisection with common random numbers (300 profiles, 16 steps) so that the simulated mean $\tau_b$ equals the observed one. Mean agreement is thus matched by construction and not tested. This does not calibrate the other statistics; §4.1.5 measures their null behaviour. Plug-in results stay in the outputs.

**The frozen procedure.** Fit (§4.1.2), calibrate, simulate 1,000 reference profiles; one-sided $p$ for cycles and heterogeneity, two-sided for top–bottom (`run_a.py`, seed 20261221). The standardised statistics are summed over contests. The sum's reference is the null distribution obtained by applying the whole procedure to simulated pools (§4.1.5), which accounts for refitting and calibration; the sum of standardised replicates, which treats each contest's reference as exact, is kept only for comparison. Pooled $p$-values are exploratory.

#### 4.1.4 Results

**Table 5.** Calibrated references: contests with $p<0.05$ (of 21), and the pooled $p$ from the whole-procedure null [simulated].

| model | cycles | heterogeneity | top − bottom (two-sided) |
|---|---|---|---|
| Mallows | 1; pooled 0.020 | 1; pooled 0.81 | 2; pooled 0.010 |
| Plackett–Luce | 1; pooled 0.35 | 1; pooled 0.45 | 0; pooled 0.97 |
| Thurstone | 1; pooled 0.46 | 2; pooled 0.27 | 0; pooled 0.18 |

- **Mallows.** The observed rankings are more concordant among the leading acts than among the trailing ones, and Mallows, whose dispersion does not depend on position, under-predicts the magnitude of this negative contrast. In the two contests with $p<0.05$ the observed contrasts are $-0.286$ and $-0.238$, against $-0.012$ and $-0.014$ predicted. Mallows also predicts fewer cycles than observed. The pooled $p$ is 0.010 for the top–bottom contrast and 0.020 for cycles; after Holm's adjustment over the nine pooled tests of Table 5 they are 0.090 and 0.16, so neither remains below 0.05.
- **Plackett–Luce and Thurstone.** No pooled departure is detected. Per-contest counts are read against each test's simulated null rate (§4.1.5), not $21\times0.05$; for example, 0.10 contests are expected for PL top–bottom. The smallest single-contest $p$ under Thurstone are 0.024 (cycles; 8 cycles observed) and 0.013 (heterogeneity), 0.50 and 0.27 after Holm's adjustment over 21 contests.

#### 4.1.5 Size and power of the ranking diagnostics

**Design [simulated].** Pools of 21 contests were simulated from each model as fitted to each contest, with dispersion $c^*$, the observed numbers of judges and tie patterns; the whole frozen procedure was applied to each pool (`check_size_a.py`). Null pools: 400 (Mallows, Plackett–Luce) and 100 (Thurstone). The alternative splits each contest's judges into the first $\mathrm{round}(4J/7)$ and the rest. For Plackett–Luce and Thurstone the groups add $+g$ and $-g$ to the latent values, $g$ alternating in sign along the fitted order with root mean square 1, so the groups differ by RMS 2 in noise units. For Mallows the second group's centre reverses consecutive blocks of four positions. Alternative pools: 100, 100, 30.

**Table 6.** Rejection rates at the 5% level; pooled tests use the whole-procedure reference [simulated].

| model, statistic | null, per contest | alternative, per contest | alternative pools rejected (pooled test) |
|---|---|---|---|
| Mallows, cycles | 2.1% | 8.1% | 65/100 |
| Mallows, heterogeneity | 4.2% | 2.3% | 0/100 |
| Mallows, top − bottom | 4.0% | 5.3% | 72/100 |
| PL, cycles | 1.3% | 2.1% | 6/100 |
| PL, heterogeneity | 4.0% | 2.1% | 0/100 |
| PL, top − bottom | 0.45% | 0.62% | 8/100 |
| Thurstone, cycles | 1.2% | 1.7% | 0/30 |
| Thurstone, heterogeneity | 4.1% | 1.7% | 0/30 |
| Thurstone, top − bottom | 0.19% | 0.32% | 3/30 |

- **Size.** Per contest, cycles and top–bottom are conservative under Plackett–Luce and Thurstone; heterogeneity is near nominal. The replicate-sum pooled reference is not calibrated: under the Plackett–Luce null the pooled top–bottom sum has mean $-3.38$, not 0 (`tables_for_section.md`).
- **Power.** Groups of judges differing by RMS 2 were rarely detected by the Plackett–Luce and Thurstone diagnostics, and heterogeneity rejected no alternative pool under any model; these diagnostics are directional. The Mallows split was detected through cycles and top–bottom in most pools.

#### 4.1.6 Reading for Model C

Once mean agreement is matched, the diagnostics did not detect a departure from the Thurstone or Plackett–Luce reference. This does not establish independent noise or Model C: §4.1.5 shows that substantial differences between groups of judges can pass them. The Mallows reference, which spreads disagreement evenly over positions, departs from the observed top–bottom contrast (pooled $p=0.010$; 0.090 after Holm's adjustment over nine pooled tests).

### 4.2 The dimension of the score table

#### 4.2.1 Method

For each contest, take the acts × judges table, and centre and scale each judge's column (population SD). Let $s_1\ge s_2\ge\cdots$ be its singular values. Then $\sum_k s_k^2=nJ$ [proved: each column has squared norm $n$, for non-constant columns as here]. The share of axis $k$ is $s_k^2/(nJ)$. Three references are used.

- **(a) Edge guide [known].** For an $n\times J$ matrix with independent identically distributed entries of mean 0, variance 1 and finite fourth moment, the largest singular value divided by $\sqrt n$ tends almost surely to $1+\sqrt y$ as $n,J\to\infty$ with $J/n\to y$ (Yin, Bai and Krishnaiah 1988; the limiting spectrum is that of Marchenko and Pastur 1967). We use $\sqrt{n-1}+\sqrt J$ for centred columns. Standardised, rounded 9–10 × 5–9 tables do not meet these assumptions; this is a rough guide, and no decision is based on it.
- **(b) Permutation.** Each judge's scores are permuted independently, 2,000 times; a reference for $s_1$ only.
- **(c) One-factor model.** $z_{ij}=\lambda_j f_i+e_{ij}$, fitted from the leading singular pair. It is simulated on each judge's own scale, rounded to integer scores and re-standardised, as the data were, with 2,000 tables per contest (seed 20261220).

Two changes to (c) were made after checking its size; they are part of the frozen procedure.

- **Shrinking the loadings.** Fitted loadings absorb noise: simulating at them rejected 8% of true one-factor tables at 5%, with pooled null mean 16.2 for standardised $s_2$ (`b_size_check.md`). The loadings are shrunk by $\kappa$ (bisection, 200 tables) so that the mean simulated $s_1$ equals the observed $s_1$; median $\kappa$ 0.925.
- **Changing the statistic.** After shrinking, $s_2$ was conservative (1.1% at 5%). Matching $E s_1$ does not match $E[s_1^2]=(E s_1)^2+\operatorname{Var}s_1$, hence not the expected remaining variance $nJ-s_1^2$; the source of the conservativeness was not analysed further. The second axis is tested by its share of the remaining variance,
$$r_2=\frac{s_2^2}{\sum_{k\ge2}s_k^2},$$
against the shrunk model.

#### 4.2.2 Results

**Table 7.** First and second axes by contest [computed; $p$-values simulated].

| year | acts × judges | share of axis 1 | share of axis 2 | $r_2$ | $p(r_2)$, one-factor |
|---|---|---|---|---|---|
| 2001 | 10 × 7 | 0.520 | 0.195 | 0.407 | 0.573 |
| 2002 | 9 × 7 | 0.634 | 0.168 | 0.458 | 0.615 |
| 2003 | 9 × 7 | 0.832 | 0.075 | 0.444 | 0.674 |
| 2004 | 9 × 7 | 0.813 | 0.095 | 0.510 | 0.285 |
| 2005 | 9 × 7 | 0.845 | 0.063 | 0.407 | 0.818 |
| 2006 | 9 × 7 | 0.823 | 0.077 | 0.437 | 0.664 |
| 2007 | 9 × 7 | 0.693 | 0.127 | 0.413 | 0.784 |
| 2008 | 9 × 7 | 0.664 | 0.163 | 0.485 | 0.395 |
| 2009 | 9 × 7 | 0.776 | 0.098 | 0.436 | 0.728 |
| 2010 | 9 × 7 | 0.776 | 0.109 | 0.488 | 0.331 |
| 2015 | 9 × 9 | 0.456 | 0.268 | 0.494 | 0.030 |
| 2016 | 9 × 5 | 0.631 | 0.150 | 0.408 | 0.961 |
| 2017 | 10 × 7 | 0.627 | 0.144 | 0.387 | 0.735 |
| 2018 | 10 × 7 | 0.739 | 0.155 | 0.593 | 0.043 |
| 2019 | 10 × 7 | 0.765 | 0.152 | 0.648 | 0.006 |
| 2020 | 10 × 7 | 0.603 | 0.154 | 0.387 | 0.734 |
| 2021 | 10 × 7 | 0.523 | 0.228 | 0.477 | 0.243 |
| 2022 | 10 × 7 | 0.640 | 0.160 | 0.445 | 0.429 |
| 2023 | 10 × 7 | 0.600 | 0.163 | 0.406 | 0.595 |
| 2024 | 10 × 9 | 0.600 | 0.182 | 0.456 | 0.113 |
| 2025 | 10 × 9 | 0.589 | 0.156 | 0.380 | 0.517 |

**The first axis.** $s_1$ exceeds the edge guide and the permutation reference ($p<0.01$) in all 21 contests. Its share averages 0.674 (range 0.456–0.845): 0.738 in 2001–2010, 0.616 in 2015–2025, in line with the larger rank dispersion of the later period (§4.1.2).

**The second axis.** $s_2$ is below the edge guide and below the permutation 95% point in every contest. Against the shrunk one-factor model, $r_2$ has $p<0.05$ in 3 contests (0.030, 0.043, 0.0065); none remains below 0.05 after Holm's adjustment over 21 contests. The pooled sum of standardised $r_2$ is 2.00, with $p=0.19$ against the whole-procedure null (400 pools). Under that null, 16 of 400 pools had 3 or more contests with $p<0.05$.

#### 4.2.3 Size and power of the second-axis test

**Design [simulated].** Pools of 21 tables were simulated from each contest's shrunk one-factor model, with an added second component:
$$x_{ij}=\mathrm{round}\{m_j+\mathrm{sd}_j(\kappa\lambda_j f_i+\delta h_j g_i+\psi_j^{1/2}e_{ij})\},$$
where $g$ is the centred square of $f$ scaled to mean square 1, $h_j=+1$ for the first $\mathrm{round}(4J/7)$ judges and $-1$ for the rest, and $e_{ij}\sim N(0,1)$. The whole frozen procedure was applied (`check_size_b.py`, seed 29620).

**Table 8.** Second-axis test at the 5% level [simulated].

| $\delta$ | variance share of the added term | per contest | pools, replicate-sum $p<0.05$ | pools, whole-procedure $p<0.05$ |
|---|---|---|---|---|
| 0 (null) | 0 | 3.3% | 8/400 | 19/400 |
| 0.2 | 3.8% | 5.4% | 8/100 | 18/100 |
| 0.5 | 20% | 65% | 100/100 | 100/100 |
| 1 | 50% | 87% | 100/100 | 100/100 |

The variance share is $\delta^2/(1+\delta^2)$ of the latent table. The per-contest test is somewhat conservative; a component with about 4% of the variance was rarely detected (5.4% of contests, 18/100 pools), and components with 20% or more were detected in every pool. Under the null the pooled sum had mean $-1.53$, so the replicate-sum reference is not calibrated.

#### 4.2.4 Limits

The axes are not interpreted, and no act or judge is placed on them. Standardising removes differences in judges' level and spread. The one-factor reference was changed twice after size checks (unchanged versions in the outputs). Pooling assumes independence across contests.

### 4.3 Summary

The tables contain shared score structure. These exploratory diagnostics detect a top–bottom discrepancy from the calibrated Mallows reference (pooled $p=0.010$, not below 0.05 after Holm's adjustment over nine pooled tests), and do not detect a departure from the calibrated Plackett–Luce or Thurstone references; mean agreement is matched by construction. They do not establish independent errors or Model C. The tested alternatives show that substantial group differences can escape the ranking diagnostics, while a small second component can escape the score-table test.

## 5 Limits and summary

*The running-order game (§2).* The game has complete information and a fixed voting rule. The slot effects ($a$, $\lambda$, $\gamma$) and the noise levels other than the calibrated judge noise are illustrative, and the comparisons of assignment rules (Table 3) are model comparisons, not estimates for any contest. The win probabilities are computed by quadrature without certified error bounds, checked against Monte Carlo. The remark of §2.4 records fixed-payoff calculations only; no equilibrium in which judges update on the choices was computed. The observed frequency (14 of 15) is consistent with more than one account (§2.6), and choices carry information at most about the choosers' beliefs, not about the effects operating on judges.

*Robustness to rewritten judges (§3).* The radii describe worst-case rewrites by an adversary who knows everything; they are not probabilities of anything that happened. The simulated rewrites are three fixed strategies, not the worst case for each rule in each contest, and the Kemeny breaking thresholds in the data are intervals in 8 contests. Robustness need not cost accuracy in general (rule H of §3.5); for the rules tried it did in the simulation.

*Ranking models and the score table (§4).* The analysis is descriptive and exploratory, and its pooled $p$-values assume independence across contests. Ties are modelled as unobserved orders, not as rounded scores. Fitted dispersions are distorted at these sizes, so the references are calibrated to the observed mean agreement, which is then not tested. Six contests have no finite Plackett–Luce or Thurstone maximum, and their penalised fits depend on the prior. The one-factor reference was changed twice after size checks. The tested alternatives show that substantial differences between groups of judges can pass the ranking diagnostics and that a small second component can pass the score-table test; a non-rejection means only that no departure was detected. The axes of the score table are not interpreted.

*Summary.* Under additive slot effects the model predicts the first-ranked finalist performing last, and the observed choices agree with this prediction but cannot distinguish it from a convention. A single judge's scores can change the sum's selection in every published contest, while rank-based rules tolerate more rewritten judges at some cost in accuracy without rewrites. In the judges' rankings the diagnostics did not detect a departure from the calibrated Plackett–Luce or Thurstone references, and the Mallows top–bottom discrepancy does not remain below 0.05 after Holm's adjustment; this does not establish independent noise, and some departures are not detectable. None of these results is a statement about a real judge, act or contest, and none is a recommendation.

## Files and reproducibility

The scripts, their outputs and the referee reports are in the public repository of the companion papers.

*§2 (running-order game): `scripts/theory/finalorder/`.* `game.py` computes the win-probability matrices and the subgame-perfect choices; `finalorder.py matrices|swap|counter|signal|rules` writes `out_matrices.txt` (Table 1), `out_swap.txt` (exchange checks and the caution example), `out_counter.txt` (Proposition 4), `out_signal.txt` (Table 2) and `out_rules.txt` (an earlier comparison with 6,000 fields); `search_additive.py` writes `out_search_additive.txt`; `check_mc.py` writes `out_check_mc.txt` (Monte Carlo check); `checks293.py` writes `out_checks293.txt` (checks added after the referee report); `rules24k.py 24000 293401` writes `out_rules24k.txt` (Table 3); `out_ci.txt` holds the binomial interval of §2.6. Referee report: `reviews/ANS-293`.

*§3 (robustness to rewritten judges): `scripts/theory/robust/`.* Referee report: `reviews/ANS-294`.

All commands run in `scripts/theory/robust/` (Python 3, numpy, scipy); outputs are in its `out/`. Each run is single-process and uses well under 4 GB.

| program | output | content |
|---|---|---|
| `theory.py` | `out/theory.txt` | exhaustive radius checks, checks of Propositions 7(b), 8 and Lemma 10, pair and top-3 bounds |
| `check_data_methods.py` | `out/check_data_methods.txt` | integer programmes and attacks vs exhaustive search |
| `data_exact.py` | `out/data_exact.csv`, `.txt` | per-contest smallest numbers (B, R, erasures) |
| `consistency.py` | `out/consistency.txt` | agreement with the earlier manipulation and leave-one-out tables |
| `data_tables.py` | `out/data_tables.md` | the tables of §3.7 |
| `sim.py 200000 20261219` | `out/sim.txt`, `out/sim.json` | §3.6 |
| `hybrid.py 200000 20261219` | `out/hybrid.txt` | rule H of §3.5 |
| `tradeoff.py` | `out/tradeoff.md` | trade-off table of §3.5 |

The engine `m1order.py` and `calib_base.json` are unchanged copies of those used in AMR-2026-007 and AMR-2026-010.

*§4 (ranking models and the dimension of the score table): `scripts/data/rank/`.* Referee report: `reviews/ANS-295`. `models.py` holds the likelihoods (Lemma 13, the Plackett–Luce subset recursion, the Thurstone grid integrals), the exact Kemeny centre and the search for separating sets (Proposition 15); `test_models.py` checks them by brute force and Monte Carlo. `run_a.py` fits the models and writes the calibrated tests (`out/a_year.csv`, `out/a_tests.csv`, `out/a_pooled.csv`; seed 20261221); `check_bias.py` writes `out/a_bias_check.csv`; `prior_sensitivity.py` writes `out/a_prior_sensitivity.csv`; `check_size_a.py` writes `out/a_size_mallows.csv`, `out/a_size_pl.csv` and `out/a_size_thurstone.csv`. `run_b.py` writes `out/b_year.csv` and `out/b_summary.md` (seed 20261220); `check_size_b.py` writes `out/b_size.csv` (seed 29620). `summarize.py` computes the whole-procedure pooled $p$-values and Holm's adjustments and writes `out/tables_for_section.md`, the source of Tables 4–8. `out/a_summary.md`, `out/a_size_check.md` and `out/b_size_check.md` are kept from runs before the changes described in §4.1.3 and §4.2.1 (the unshrunk one-factor check of §4.2.1 is in `out/b_size_check.md`). The analysis scripts take the data directory and the output directory as arguments.

## References

- Alpern, S. and Chen, B. (2021). Optimizing voting order on sequential juries: a median voter theorem and beyond. *Social Choice and Welfare* 58, 527–565.
- Apesteguia, J. and Palacios-Huerta, I. (2010). Psychological pressure in competitive environments: evidence from a randomized natural experiment. *American Economic Review* 100(5), 2548–2564.
- Barg, A. and Mazumdar, A. (2010). Codes in permutations and error correction for rank modulation. *IEEE Trans. Inform. Theory* 56(7), 3158–3165.
- Brams, S. J. and Straffin, P. D. (1979). Prisoners' dilemma and professional sports drafts. *American Mathematical Monthly* 86(2), 80–88.
- Bruine de Bruin, W. (2005). Save the last dance for me: unwanted serial position effects in jury evaluations. *Acta Psychologica* 118, 245–260.
- Bruine de Bruin, W. (2006). Save the last dance II: unwanted serial position effects in figure skating judgments. *Acta Psychologica* 123, 299–311.
- Doignon, J.-P., Pekeč, A. and Regenwetter, M. (2004). The repeated insertion model for rankings: missing link between two subset choice models. *Psychometrika* 69, 33–54.
- Donoho, D. L. and Huber, P. J. (1983). The notion of breakdown point. In *A Festschrift for Erich L. Lehmann*, Wadsworth, 157–184.
- Faliszewski, P., Hemaspaandra, E. and Hemaspaandra, L. A. (2009). How hard is bribery in elections? *J. Artificial Intelligence Res.* 35, 485–532.
- Gibbard, A. (1973). Manipulation of voting schemes: a general result. *Econometrica* 41(4), 587–601.
- Glejser, H. and Heyndels, B. (2001). Efficiency and inefficiency in the ranking in competitions: the case of the Queen Elisabeth Music Contest. *Journal of Cultural Economics* 25(2), 109–129.
- Grofman, B., Owen, G. and Feld, S. L. (1983). Thirteen theorems in search of the truth. *Theory and Decision* 15(3), 261–278.
- Hampel, F. R. (1971). A general qualitative definition of robustness. *Ann. Math. Statist.* 42(6), 1887–1896.
- Huber, P. J. (1964). Robust estimation of a location parameter. *Ann. Math. Statist.* 35(1), 73–101.
- Jiang, A., Mateescu, R., Schwartz, M. and Bruck, J. (2009). Rank modulation for flash memories. *IEEE Trans. Inform. Theory* 55(6), 2659–2673.
- Kemeny, J. G. (1959). Mathematics without numbers. *Daedalus* 88, 577–591.
- Kohler, D. A. and Chandrasekaran, R. (1971). A class of sequential games. *Operations Research* 19(2), 270–277.
- Kolde, R., Laur, S., Adler, P. and Vilo, J. (2012). Robust rank aggregation for gene list integration and meta-analysis. *Bioinformatics* 28(4), 573–580.
- Lamport, L., Shostak, R. and Pease, M. (1982). The Byzantine generals problem. *ACM TOPLAS* 4(3), 382–401.
- Luce, R. D. (1959). *Individual Choice Behavior: A Theoretical Analysis*. Wiley, New York.
- MacWilliams, F. J. and Sloane, N. J. A. (1977). *The Theory of Error-Correcting Codes*. North-Holland.
- Mallows, C. L. (1957). Non-null ranking models. I. *Biometrika* 44, 114–130.
- Marchenko, V. A. and Pastur, L. A. (1967). Distribution of eigenvalues for some sets of random matrices. *Mathematics of the USSR-Sbornik* 1, 457–483.
- Page, L. and Page, K. (2010). Last shall be first: a field study of biases in sequential performance evaluation on the Idol series. *Journal of Economic Behavior & Organization* 73(2), 186–198.
- Plackett, R. L. (1975). The analysis of permutations. *Journal of the Royal Statistical Society, Series C (Applied Statistics)* 24, 193–202.
- Satterthwaite, M. A. (1975). Strategy-proofness and Arrow's conditions. *J. Econom. Theory* 10(2), 187–217.
- Saumard, A. and Wellner, J. A. (2014). Log-concavity and strong log-concavity: a review. *Statistics Surveys* 8, 45–114.
- Thurstone, L. L. (1927). A law of comparative judgment. *Psychological Review* 34, 273–286.
- Xia, L. (2012). Computing the margin of victory for various voting rules. *Proc. 13th ACM Conf. Electronic Commerce (EC '12)*, doi:10.1145/2229012.2229086.
- Yin, D., Chen, Y., Ramchandran, K. and Bartlett, P. (2018). Byzantine-robust distributed learning: towards optimal statistical rates. *Proc. ICML*, PMLR 80, 5650–5659.
- Yin, Y. Q., Bai, Z. D. and Krishnaiah, P. R. (1988). On the limit of the largest eigenvalue of the large dimensional sample covariance matrix. *Probability Theory and Related Fields* 78, 509–521.

*Companion reports.* AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order" (the data and the model). AMR-2026-010 (version 1), "Who advances, and how robustly? Selection rules, panel designs and running orders in a model of sequential scoring, with data from a televised contest".
