# When the order of review changes the evaluation and reviewers anticipate the rule: limits on fair, incentive-compatible selection, an exact finite model verified in Lean, and a simulation

2026-12-20 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). The material was refereed by a second AI system (OpenAI Codex): §2–§3 in report ANS-297, and §5, §6 and the revision of §2–§3 in report ANS-298. ANS-298 also recomputed the exact values of §5 independently, checked the 422 numerical entries of the simulation tables against the outputs, and reran part of the simulation with other seeds. The sections were revised after these reports and have not been refereed again. A proof assistant (Lean 4 with Mathlib) checked only the three theorems on the finite model M4 stated in §4; none of the general results of §2 and none of the results of §5 is formalised. **No human has checked any proof or computation.** We do not claim novelty for any statement; where we say that we found no earlier treatment, this refers only to the records we searched. Every statement is a property of a stylised model. Nothing here is a claim about how any real judge, reviewer, act or contest behaves, and no rule, design or procedure is recommended. No judge or act is named. Labels: **[known]** from the cited literature; **[proved]** a proof is given here; **[computed]** exact rational computation, each optimum certified by an exactly feasible primal and an exactly feasible dual with equal objective; **[simulated]** floating-point or Monte Carlo computation (replicates and seeds stated). The data, the sequential-scoring model and its calibration, and the contrast mechanism used in §6 are documented in AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order".

## Abstract

Reviewers judge acts one at a time, their perception can depend on what they saw before, and some may misreport to change the selected set. We ask what fairness across running orders and approximate incentive compatibility cost together beyond their separate costs. For general models we prove lower bounds on the error of any mechanism under order effects and strategic reviewers, and give a construction (random review order, sealed reports, exponential mechanism); they do not match. Exact optima are obtained only in a finite model, M4 (four acts, one dropped, one strategic judge), by certified linear programs; three theorems on M4 are verified in Lean. In M4 the second difference of the minimal errors, the joint cost beyond the two separate costs, is negative without re-review (−1/240) and positive with one honest re-review: 0.0025 when the re-reviewed act cannot depend on the report and 0.0181 when it can. Its sign depends on the order-effect family (floating-point checks). For a context effect between re-reviews, an extended finite model has a smaller second difference at the points computed (not shown to lower manipulation gains), and a calibrated simulation with an oracle-selected misreport detected no significant increase in the re-review-steering part of the gain (estimates under a normalised contrast are positive, compatible with a modest increase). Strategic re-reviewers are not modelled. At 10 acts and 70 scorings the construction, with the finite tolerances tried (all at least 1, where its guarantee is vacuous), selects a wrong top three with probability 0.946 to 0.991.

## 1 Introduction

In a judged contest, each reviewer sees the acts in a running order and scores each one once. Two effects make the outcome depend on more than the acts' qualities. The evaluation of an act can depend on the act seen just before it (a contrast effect), so the running order matters; and a reviewer who wants a particular act in or out of the selected set may misreport, anticipating how the rule uses the reports. A rule can be asked to be *fair*, in the sense that permuting the running order does not change any act's selection probability by much, and *incentive compatible*, in the sense that no reviewer can change the probability of a desired event by much. This paper asks:

1. *How do the two requirements limit the accuracy of selection, separately and together?* (§2, §3) We define, for a family of order effects, the minimal error under four combinations of requirements and the second difference $e_{11}-e_{10}-e_{01}+e_{00}$, the part of the joint cost not explained by the separate costs (§2.2). For general models we prove lower bounds that hold for every mechanism (Theorems 3 and 4) and give a construction (Theorem 5). The lower and upper bounds are compared term by term but do not match (Corollary 6). Exact optima are obtained only in the finite model M4 (§3, Proposition 7): the second difference is $-1/240$ without re-review, $32893/12925440\approx0.0025$ with one honest re-review whose target does not depend on the report, and about $0.0181$ when it may depend on the report. Floating-point checks find its sign to depend on the family of order effects.
2. *Are the exact values on M4 machine-checked?* (§4) Three theorems giving the four optimal values and the second difference in each of the three mechanism classes are verified in Lean 4, by checking exact dual certificates (lower bounds) and exact feasible mechanisms (attainment). The intermediate value used to split the second difference into its two terms, the extended model of §5 and all general theorems are not formalised.
3. *Does a second channel, in which a misreport changes which acts are re-reviewed and so the context of later re-reviews, enlarge the joint cost?* (§5, §6) We found no amplification in the cases examined, and neither result excludes it. In the finite model M4c, switching on a context effect between two re-reviews makes the second difference smaller in every mechanism class and setting computed (Proposition 8); this does not show that the gain from manipulation becomes smaller. In a simulation calibrated to the scores of a televised contest, one judge's misreport is selected from a restricted grid with oracle information (§6.2). Under the stated search and evaluation protocol, the part of its gain that depends on steering the re-review showed no statistically significant increase with the contrast effect; with the contrast normalised, all ten estimated changes are positive and compatible with a modest increase.

*What is proved, what matches exactly, what is open* (§7). Proved in general: the linear-programming structure of finite problems, the decomposition of the joint cost, the two lower bounds and the construction. Exact (and for M4 machine-checked): the optimal values in the finite models. Open: matching general bounds; a lower bound in which order effects weaken the strategic term, as they do in the construction; strategic re-reviewers, whose own later context a misreport could influence; and fairness when the first viewing is forced, beyond the finite models. The construction of Theorem 5 is fair and incentive compatible by design, but in the simulation of §6, at 10 acts and 70 scorings, its probability of selecting a wrong top three is between 0.946 and 0.991 for the finite incentive tolerances tried; all of them are at least 1, where its additive incentive guarantee is vacuous.

**Contents.** §2 setting and general results; §3 the finite model M4; §4 the Lean formalisation; §5 context between re-reviews (M4c); §6 simulation; §7 what is proved and what is open, and related work; Files and reproducibility; References.

## 2 Setting and general results

### 2.1 Setting

There are $n$ acts with qualities $\theta\in\mathbb R^n$, and $K$ acts are to be selected. $S^*(\theta)$ is the top-$K$ set, and $\Theta_\Delta$ is the set of $\theta$ whose $K$-th and $(K{+}1)$-th qualities differ by at least $\Delta>0$.

**Mechanisms.** A mechanism is a review plan with budget $B$. At each step $t\le B$ it chooses, possibly at random and depending on everything it has received so far, a pair (reviewer $j_t$, act $a_t$). The reviewer privately observes
$$X_t=\theta_{a_t}+c_t+\sigma\xi_t,$$
and reports $R_t$. At the end the mechanism outputs a set $S$ with $|S|=K$. The noise $\xi_t$ is independent of the history before step $t$. Each theorem states its noise assumption: Theorem 3(b) assumes standard Gaussian noise, and Theorem 5 assumes bounded signals with conditionally sub-Gaussian noise. Re-reviews (the same pair twice) are allowed. Some reviewers may be *honest*, meaning they report $X_t$; the others are *strategic*.

**Order (context) effects.** The term $c_t=c(H_t)$ is a function of the review history $H_t$ of the reviewer at step $t$: its earlier requests and its own earlier observations. A *family* $\mathcal C$ of such functions is admissible. Two kinds of family are used:

- the rich family $\mathcal C_\kappa^{\rm all}$: all history functions with $|c|\le\kappa$;
- structured families, such as the contrast mechanism of AMR-2026-007, §12.12, where $c_t$ depends on the act seen immediately before.

The designer knows $\mathcal C$ but not which $c\in\mathcal C$ operates.

**Incentives (I$_\delta$).** A *stake type* of a strategic reviewer is an act $a$ and a sign: the reviewer's utility is the 0/1 indicator of $a\in S$, or of $a\notin S$. A mechanism is *$\delta$-IC in dominant strategies* if, for every strategic reviewer, stake type, $c\in\mathcal C$, realisation of all signals and fixed strategies of the others, no reporting strategy raises the probability of the desired event above truthful reporting by more than $\delta$. Probabilities are over the mechanism's randomisation; the condition is not required separately for each value of the mechanism's random seed. Equivalently, every event $\{a\in S\}$ moves by at most $\delta$. The finite model of §3 uses the weaker *interim* (Bayesian) version, which is defined there.

**Fairness (F$_\varepsilon$).** Hold $\theta$ and $c$ fixed and permute the initial running order. Then no act's selection probability changes by more than $\varepsilon$. For a randomised plan this is an ex-ante statement, over the plan's randomisation.

**Target.** The worst-case error
$$\mathrm{err}^*(B,\varepsilon,\delta,\mathcal C)=\inf_M\ \sup_{\theta\in\Theta_\Delta,\,c\in\mathcal C}P(S\ne S^*(\theta)),$$
over mechanisms satisfying (F$_\varepsilon$) and (I$_\delta$). Throughout, $P(S\ne S^*)$ is computed **under truthful reporting** by all reviewers. Approximate incentive compatibility does not force truthful play, so every error value in this section is an error under truthful reporting. §3 uses the Bayes analogue with a prior on $\theta$.

### 2.2 Structure of the problem and the overlap term

**Proposition 1 [proved].** Assume a finite extensive form:

- finitely many reviewers, requests, observations, reports and disclosure messages, and a finite horizon;
- information sets with perfect recall for the mechanism and for each reviewer;
- finitely many environment laws over which the worst case is taken (for example finitely many pairs $(\theta,c)$, or finitely many context models with a fixed prior on $\theta$).

Write a mechanism through its *realisation weights*: for each history, the product of the mechanism's own action probabilities along it, excluding chance moves and reviewers' moves [Koller, Megiddo and von Stengel 1996]. Then the set of mechanisms is a polytope in these weights. Each error, each (F$_\varepsilon$) constraint, and each interim or ex-post (I$_\delta$) constraint for a fixed deviation is linear in them. There are finitely many pure deviations, and a mixed deviation's gain is an average of pure ones, so finitely many constraints suffice. The worst case over the finitely many laws is therefore an LP with an epigraph variable. Consequences:

- $\mathrm{err}^*$ is attained.
- It is convex and nonincreasing in $(\varepsilon,\delta)$, and nonincreasing in $B$.
- Any dual-feasible vector certifies a lower bound (weak duality), and an optimal dual vector, whose bound equals $\mathrm{err}^*$, exists (strong LP duality).

*Proof.* Behaviour strategies of the mechanism correspond to realisation weights satisfying linear consistency constraints, and for a fixed environment law and fixed reviewer strategies each outcome probability is the realisation weight times chance and reviewer probabilities [Koller et al. 1996]. Convexity in the right-hand side follows from mixing feasible mechanisms. $\square$

*Scope.* Proposition 1 does not apply to the minimax over the continuous set $\Theta_\Delta$ of §2.1, which is in general a semi-infinite problem. It applies to finite models such as M4.

**Definition (decomposition).** Assume $c_0\in\mathcal C$, where $c_0$ denotes "no order effect". Write $E(\mathcal C_{\rm err},\mathcal C_{\rm IC})$ for the optimum when the error is taken in the worst case over $\mathcal C_{\rm err}$ and (I$_\delta$) is required under every $c\in\mathcal C_{\rm IC}$. (F$_\varepsilon$) is always required under every $c\in\mathcal C_{\rm err}$. The four basic values are:

| value | definition | meaning |
|---|---|---|
| $e_{00}$ | $E(\{c_0\},\emptyset)$ | neither effect |
| $e_{10}$ | $E(\mathcal C,\emptyset)$ | order effect only |
| $e_{01}$ | $E(\{c_0\},\{c_0\})$ | strategic constraint only |
| $e_{11}$ | $E(\mathcal C,\mathcal C)$ | both |

Then
$$e_{11}-e_{01}=\underbrace{E(\mathcal C,\{c_0\})-E(\{c_0\},\{c_0\})}_{\text{robustness term}}+\underbrace{E(\mathcal C,\mathcal C)-E(\mathcal C,\{c_0\})}_{\text{belief term}}.$$

**Proposition 2 [proved].** Assume $c_0\in\mathcal C$.

(a) Both terms are nonnegative.

(b) The belief term is zero when $\delta\ge1$ (utilities are 0/1 indicators, so no incentive constraint binds) and when $\mathcal C=\{c_0\}$ (no order effect).

(c) The second difference $e_{11}-e_{10}-e_{01}+e_{00}$ equals
$$\text{belief term}+\bigl[\text{robustness term}-(e_{10}-e_{00})\bigr].$$

*Proof.* (a) Since $c_0\in\mathcal C$, enlarging $\mathcal C_{\rm err}$ enlarges the adversary's choices and adds (F) constraints, and enlarging $\mathcal C_{\rm IC}$ adds constraints; neither can lower a minimum. (b) In both cases the two constraint sets coincide. (c) Rearrangement. $\square$

"Belief term" is a name. It is the cost of requiring (I$_\delta$) under the order models in addition to $c_0$. The coefficients of an incentive constraint contain the reviewer's posterior given its observations, but also the continuation of the mechanism after each report (here: which re-review follows and how its outcome is used). So the term is not a function of posterior beliefs alone. §3 shows that in an exact finite model this term is the whole of the overlap.

### 2.3 General bounds for the rich family

**Theorem 3 (order effects, any mechanism) [proved].** Let $\mathcal C\supseteq\{c_t=\beta_{a_t}:|\beta_a|\le\kappa\}$, the act-dependent constant shifts. Errors are under truthful reporting.

(a) If $2\kappa\ge\Delta$, every mechanism has worst-case error at least $1/2$, whatever $B$, $\varepsilon$, $\delta$ and the noise law.

(b) If $2\kappa<\Delta$ and the noise is standard Gaussian, every mechanism, adaptive or not, has worst-case error at least
$$\tfrac14\exp\!\Bigl(-\frac{B\,n\,(\Delta-2\kappa)^2}{2\sigma^2K(n-K)}\Bigr).$$

*Proof.* Let $\theta^0$ place all $K$ top acts at $m+\Delta/2$ and the others at $m-\Delta/2$. In world 0, take $\theta^0$ with bias $-\kappa$ on top acts and $+\kappa$ on the others. For a top act $a$ and an outside act $b$, world $ab$ swaps $a$ and $b$ and uses the analogous bias. Then only the signals of $a$ and $b$ differ between the worlds, each by $g=\Delta-2\kappa$ in mean. History-dependent members of $\mathcal C$ play no role: the bound uses only this constant-bias subfamily.

(a) If $2\kappa\ge\Delta$, shrink instead by exactly $\Delta/2$. The two worlds then have identical observation kernels. By induction over the transcript, the laws of everything observed, and of the output, coincide under any adaptive randomised policy, while $S^*$ differs. So the two errors sum to at least 1.

(b) For Gaussian noise the mechanism's own kernels cancel in the likelihood ratio, and the divergence decomposition for adaptive sampling [Lattimore and Szepesvári 2020, ch. 15] gives
$$\mathrm{KL}(P_0\,\|\,P_{ab})=E_0[N_a+N_b]\,\frac{g^2}{2\sigma^2}.$$
Since $\sum_aE_0N_a\le B$, there exist $a$ with $E_0N_a\le B/K$ and $b$ with $E_0N_b\le B/(n-K)$. The Bretagnolle–Huber inequality [Bretagnolle and Huber 1978; Lattimore and Szepesvári 2020] gives $P_0(\text{err})+P_{ab}(\text{err})\ge\frac12e^{-\mathrm{KL}}$. $\square$

*Remark.* Part (b) is false if "Gaussian" is replaced by "sub-Gaussian". Take $n=2$, $K=1$, $B=2$, $\kappa=0$, $\sigma=1$, $\Delta=3$ and Rademacher noise. Reviewing each act once and selecting the larger observation has error 0, because the noise difference has magnitude at most 2. Sub-Gaussianity bounds tails but gives no upper bound on KL; any noise law with $\mathrm{KL}$ per observation at most $g^2/(2\sigma^2)$ for mean shift $g$ would do in place of the Gaussian.

**Theorem 4 (strategic reviewers, any mechanism) [proved].** Assume:

- all reviews are by $J$ strategic reviewers, and the mechanism is $\delta$-IC in dominant strategies, with 0/1 inclusion utilities;
- each reviewer's information sets are specified, and at each information set the reviewer's observation is defined in both worlds below (complete contingent observations), so that the reviewer's truthful response table in either world, a map from its information sets to reports, is an admissible reporting strategy in the other world.

Then for any two worlds and any act $a$, $|P(a\in S)-P'(a\in S)|\le J\delta$. Hence the worst-case error is at least $(1-J\delta)/2$, for every $B$ and every $\kappa$.

If, in addition, honest reviewers are present, and given the world their noises are independent of the strategic reviewers' noises, the bound becomes $(1-J\delta-\tau_h)/2$. Here $\tau_h$ is the largest, over fixed report tables of the strategic reviewers, total-variation distance between the two worlds' laws of the joint transcript of the mechanism's actions (including the randomness it uses for requests) and the honest observations.

*Proof.* Draw a response-table profile $\omega'$ from the second world and keep it fixed. Starting from truthful play in the first world, replace the reviewers' truthful strategies by their tables in $\omega'$, one reviewer at a time. By the admissibility assumption each table is a fixed strategy. Dominant-strategy $\delta$-IC holds against arbitrary fixed strategies of the others, with the probability taken over the mechanism's randomisation, so each replacement moves $P(a\in S)$ by at most $\delta$ (one stake sign gives each direction). After $J$ replacements the reports are those of $\omega'$. Averaging over $\omega'$, the output law is that of the second world under truthful reporting. For the honest part, with the strategic tables fixed, the output is a function of the joint transcript, so it moves by at most $\tau_h$. A total-variation distance between bare observed values would not suffice, because sampling one of two swapped acts at random can give identical observed values while the action–observation pairs differ. With the swap worlds, $1-\mathrm{err}-\mathrm{err}'\le J\delta+\tau_h$. $\square$

**Theorem 5 (a construction) [proved].** Assume signals lie in $[-L,L]$, which restricts qualities and biases to a bounded range and requires bounded, conditionally sub-Gaussian noise. Reports are clipped to $[-L,L]$, $B$ is divisible by $n$ and by $J$, and the $J$ reviewers are strategic. Consider the following mechanism:

- Each act is reviewed $m=B/n$ times, and each reviewer performs $B/J$ reviews.
- The whole request schedule is drawn uniformly at random before any review, independently of all reports. It does not use the initial running order.
- Reports are sealed until all reviews are finished. No report-dependent disclosure, feedback or request is made to any reviewer.
- Let $T_a$ be the sum of the reports on act $a$ and $u(S)=\sum_{a\in S}T_a$. Output $S$ with probability proportional to $\exp(\beta u(S))$, with $\beta=\ln(1+\delta)\,J/(4LB)$ (the exponential mechanism [McSherry and Talwar 2007]).

Then:

(i) The mechanism is $\delta$-IC in dominant strategies, for every stake type and every $c$.

(ii) It satisfies (F$_0$) ex ante, provided the initial running order affects neither the assignments nor any reviewer's context (biases depend only on review histories generated by the schedule).

(iii) Under truthful reporting, for $\mathcal C_\kappa^{\rm all}$ with $g=\Delta-2\kappa>0$,
$$\mathrm{err}\le 2n\,e^{-Bg^2/(32n\sigma^2)}+\binom nK e^{-\ln(1+\delta)\,Jg/(8Ln)}.$$

*Proof.* (i) Because reports are sealed and nothing is disclosed, the other reviewers' fixed strategies produce the same reports whatever one reviewer does. That reviewer changes only its own $B/J$ entries, each by at most $2L$, so $u(S)$ moves by at most $2LB/J$. Hence every $P(S)$ changes by a factor of at most $e^{4\beta LB/J}=1+\delta$, and any event's probability moves by at most $\delta$, also for randomised deviations. This is the known "differential privacy implies approximate truthfulness" step [McSherry and Talwar 2007; Dwork and Roth 2014]. Without sealing this step is not available: if the others' fixed strategies react to what they are told, one reviewer's report can shift many entries, and the sensitivity bound no longer holds.

(ii) The initial order is not an input, and by assumption it does not enter any reviewer's context.

(iii) Fix $c$. The bias in each average is at most $\kappa$. The noise sums are martingales with sub-Gaussian increments, because $\xi_t$ is independent of $H_t$. So with probability at least $1-2ne^{-mg^2/(32\sigma^2)}$, every average is within $\kappa+g/4$ of its quality. On that event, $u(S^*)-u(S)\ge mg/2$ for every $S\ne S^*$, and the exponential mechanism errs with probability at most $\binom nK e^{-\beta mg/2}$. Substituting $\beta$ and $m$ gives the bound. $\square$

**Corollary 6 (comparison of the displayed terms) [proved, as a comparison of formulas only].** Fix $n$ and $K$, and let $g=\Delta-2\kappa$.

1. *Order term.* In both Theorem 3(b) and Theorem 5(iii) the order effect enters only through $g$, and the displayed statistical exponents differ by the factor $16n^2/(K(n-K))$ (about 76 for $n=10$, $K=3$). The two theorems concern different experiments (Gaussian noise with unbounded signals, and bounded signals), so they do not form a matching pair. Because the upper bound also contains a strategic term, this comparison does not bound how much adaptivity can reduce the total error.
2. *Strategic term.* For a target error $\eta$, Theorem 4 requires $J\delta\ge1-2\eta$. For its second term to be at most $\eta/2$, Theorem 5 requires
$$J\ln(1+\delta)\ge\frac{8Ln}{g}\log\frac{2\binom nK}{\eta}.$$
Dividing the second requirement by the first gives $\frac{8Ln}{g}\log\frac{2\binom nK}{\eta}\cdot\frac{\delta}{(1-2\eta)\ln(1+\delta)}$. The second factor is close to 1 only for small $\delta$ and $\eta$ bounded away from $1/2$; in that range the requirements differ by a factor of order $\frac{Ln}{g}\log\frac{\binom nK}{\eta}$. We do not know which side is loose.
3. *Overlap in the displayed upper bound.* In Theorem 5 the strategic exponent carries the factor $g$. This factor equals $\Delta$ when $\kappa=0$ and is irrelevant when $\delta=\infty$. Whether a lower bound has the same factor is **open**. Theorem 4's hybrid bound does not depend on $\kappa$.
4. *Fairness.* In the model of Theorem 5, where every review is scheduled at random and the initial order affects neither assignments nor contexts, (F$_0$) holds with no change in the displayed bounds. When the first viewing is forced in the running order, as in M4, this argument does not apply; that case is treated only in the finite model.

## 3 An exact finite model with a strictly positive overlap term

### 3.1 Model and mechanism classes

**Model M4.**

- *Acts.* Four acts are reviewed by one strategic judge, and one act is dropped ($K=3$). Exactly one act is weak, at a uniformly random position $\theta$.
- *First pass.* The judge sees the acts in running order (forced). Each viewing gives one bit, with $P(1)=3/4$ for a strong act and $1/4$ for the weak act. Under the contrast model $c_1$ ($\kappa=1/4$), a strong act right after the weak one gets $+\kappa$, the weak act right after a strong one gets $-\kappa$, and the first position is unshifted.
- *Designer's uncertainty.* The designer does not know whether $c_0$ (no effect) or $c_1$ holds: $\mathcal C=\{c_0,c_1\}$.
- *Re-review.* After the report, the mechanism may assign one re-review ($R=1$, $B=5$) of one act to an honest reviewer without context. With $R=0$ there is no re-review ($B=4$). Two classes are compared at $R=1$:
  - *general:* the choice of the re-reviewed act may depend on the report (adaptive targeting allowed);
  - *report-independent:* the probability $p_c$ of re-reviewing act $c$ (and of no re-review) is the same for every report.

  In both classes the final drop decision may use the report and the re-review bit.
- *(F).* $\varepsilon=1/10$ on pass probabilities across running orders.
- *(I).* Interim $\delta$-BIC with $\delta=1/4$ for all 8 stake types, under the judge's posterior given its first-pass bits.

*Objective.* The error is the Bayes error under truthful reporting, with a uniform prior on $\theta$, in the worst case over the context models in the family. (F) and (I) are imposed separately under each context model. This is not a prior mixture over context models.

### 3.2 Exact values and the decomposition

Each minimal error is the optimum of an LP with at most 581 variables and up to 3,986 constraints (`mech4.py`; the report-independent class adds 60 equalities, `fixed_rr.py`). All values below are exact. Sources: `exact.py`, `out_exact.txt`, `out_exact_channel.txt` and certificates `cert_exact_*.json`; `fixed_rr.py`, `out_fixed_rr.txt` and certificates `cert_fixed_*.json`.

**Table 1. Minimal error under truthful reporting in M4** [computed]

| | $R=0$ ($B=4$) | $R=1$, report-independent re-review | $R=1$, general re-review |
|---|---|---|---|
| $e_{00}$ (neither) | $59/128=0.460938$ | $403/1024=0.393555$ | $179/512=0.349609$ |
| $e_{10}$ (order only) | $893/1920=0.465104$ | $403/1024=0.393555$ | $179/512=0.349609$ |
| $e_{01}$ (strategic only) | $173/256=0.675781$ | $5939/10880=0.545864$ | $1147/2176=0.527114$ |
| $E(\mathcal C,\{c_0\})$ (IC under $c_0$ only) | $173/256$ | $5939/10880$ | $1147/2176$ |
| $e_{11}$ (both) | $173/256=0.675781$ | $1417685/2585088=0.548409$ | $\frac{90442011295760902586273}{165898096415751904632320}=0.545166058260$ |
| second difference | $-1/240$ | $32893/12925440=0.002545>0$ | $+0.018052087671>0$ |
| belief term | $0$ | $0.002545$ | $0.018052087671$ |

**Proposition 7 [computed].** In M4 at $(\kappa,\varepsilon,\delta)=(1/4,1/10,1/4)$:

(a) In the general class at $R=1$, the order effect alone costs nothing ($e_{10}=e_{00}$), and the robustness term is 0. The whole overlap $e_{11}-e_{01}$ is the belief term, which is strictly positive.

(b) At $R=0$, the belief term is 0 and the second difference is negative. The order effect costs $1/240$ through (F) alone, and this cost disappears under (I).

(c) In the report-independent class at $R=1$, again $e_{10}=e_{00}$ and the robustness term is 0, and the second difference is $32893/12925440>0$. So a strictly positive second difference occurs without any report-dependent choice of the re-reviewed act. Allowing that choice raises the second difference from $0.0025$ to $0.0181$ in this instance.

*What the comparison does and does not show.* Parts (a) and (b) are a literal comparison of two mechanism classes. Passing from $R=0$ to $R=1$ changes three things at once: the budget, access to an honest signal, and permission to adapt. The comparison isolates none of them. Part (c) separates the last one: a positive overlap already arises with the extra honest signal and no adaptive targeting. In particular, it is not the case in this model that the increment appears only when an adaptive re-review is allowed.

### 3.3 Further checks and the sign of the overlap

Further floating-point checks for the general class (`out_channel.txt`) [simulated]:

- Imposing (I) only under $c_0$ removes the overlap entirely, so $e_{11}$ falls to $e_{01}$.
- Imposing (I) only under $c_1$ keeps $0.017765$ of it.
- Dropping (F) keeps $0.017215$.

Of the 40 nonzero dual multipliers on incentive constraints in the optimal general-class certificate, 35 belong to the contrast model. In the report-independent certificate, 19 of 29 do.

*Interpretation (not a proved statement).* The criterion used here is only this: for every first-pass report $s$, the judge's posterior on $\theta$ under $c_1$ differs from that under $c_0$ (checked for all 16 reports). We do not claim that either model is more informative in the Blackwell sense. Because the posteriors differ, the set of reports that would profitably move the drop probability of a given act differs between the models, and a mechanism must satisfy (I) under both, since the designer cannot rule either out. In the general class part of the resulting cost can be read as lost report-dependent targeting of the re-review. The report-independent class shows that a positive belief term remains when no targeting is possible, through the way the final decision combines the report with the re-review bit. In M4 the re-reviewer has no context, so the "re-review → context → other acts" path is absent by construction.

**Robustness of the sign [simulated] (`out_scan2.txt`, `out_scan3.txt`).** These checks are for the general class.

- *Family $\{c_0,c_1\}$ ($\kappa=1/4$) with $R=1$.* The second difference is positive at all 20 tested combinations of base probabilities $(3/4,1/4)$ and $(2/3,1/3)$, $\varepsilon\in\{1/10,\text{none}\}$ and $\delta\in\{1/5,\dots,2/3\}$. It ranges from 0.0037 to 0.0258. With $R=0$ it is $\le0$ in every case.
- *Low-start family* (first position shifted). At $R=1$ the values are small and of either sign, from $-0.012$ to $+0.007$.
- *Symmetric family $\{-\kappa,0,+\kappa\}$.* The values are negative.

So the sign of the overlap depends on the family. The exact claims are limited to the certified instance.

## 4 Formalisation of the finite model M4 in Lean

### 4.1 What is formalised

The model M4 of §3.1, its three mechanism classes and the four optimal values in each class are formalised in Lean 4 with Mathlib (files in `lean/M4/`). Three theorems are proved: Theorem A for the general class with one re-review ($R=1$), Theorem B without re-review ($R=0$), and Theorem C for the report-independent class at $R=1$. Each states that the four values $e_{00},e_{10},e_{01},e_{11}$ of the corresponding column of Table 1 are attained and are lower bounds (Mathlib's `IsLeast` on the set of attainable worst-case errors), together with the value of the second difference as an identity of rationals; Theorems A and C also state that it is positive, and the negative sign at $R=0$ is stated in `interaction_R0` and `interaction_sign`. The model is stated over the rationals; the lower bounds quantify over all rational-valued mechanisms of the class.

**Table 2.** Objects of §3.1 and their Lean names (`lean/M4/Basic.lean`, `Opt.lean`, `Fixed.lean`).

| object | Lean |
|---|---|
| positions, position of the weak act, first-pass reports | `Pos := Fin 4`, `Theta := Fin 4`, `Bits := Fin 4 → Bool` |
| order models $c_0$, $c_1$ | `Ctx.none`, `Ctx.contrast` |
| first-pass bit probabilities (with contrast $\kappa=1/4$) | `p1`, `P1` |
| honest, context-free re-review | `Pb` |
| mechanism: no re-review and drop $d$; re-review of $c$, bit $b$, drop $d$ | `Mech` with fields `x r d`, `y r c b d` |
| validity (probabilities, normalisation, re-review chosen before its bit is seen, $R=0$) | `Valid R M` |
| drop probability, error, pass probability | `D`, `Drop`, `Err`, `Pass` |
| (F$_\varepsilon$) over position pairs | `FairF` |
| interim $\delta$-BIC for all 8 stake types (gain multiplied by $P(s)$) | `Gain`, `Ps`, `IC` |
| feasibility for a family; no (I) as `δ = none` | `Feasible Φ ε δ R M` |
| worst-case error over the family | `MaxErr` |
| report-independent re-review | `FixedRR`, `FeasibleF` |
| attainable worst-case errors | `Attain`, `AttainF` |

Two definitions, as they appear in the files:

```lean
def Feasible (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (M : Mech) : Prop :=
  Valid R M ∧ ∀ ctx ∈ Φ, FairF ctx ε M ∧ ∀ d, δ = some d → IC ctx d M
```

```lean
def FixedRR (M : Mech) : Prop :=
  ∀ r r' c, ∑ d, M.y r c false d = ∑ d, M.y r' c false d
```

### 4.2 The three theorems

The statements, copied from `lean/M4/ThmA.lean`, `ThmB.lean` and `ThmC.lean` (`1/10` is $\varepsilon$, `1/4` is $\delta$, `none` means no (I)):

```lean
theorem thmA :
    IsLeast (Attain {Ctx.none} (1/10) none 1) (179/512) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 1) (179/512) ∧
    IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 1) (1147/2176) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1)
      (90442011295760902586273/165898096415751904632320) ∧
    (90442011295760902586273/165898096415751904632320 : ℚ) - 179/512 - 1147/2176 + 179/512
      = 50911718677408511050461/2820267639067782378749440 ∧
    (0 : ℚ) < 50911718677408511050461/2820267639067782378749440
```

```lean
theorem thmB :
    IsLeast (Attain {Ctx.none} (1/10) none 0) (59/128) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 0) (893/1920) ∧
    IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 0) (173/256) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 0) (173/256) ∧
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 = -1/240
```

```lean
theorem thmC :
    IsLeast (AttainF {Ctx.none} (1/10) none) (403/1024) ∧
    IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) none) (403/1024) ∧
    IsLeast (AttainF {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) (some (1/4))) (1417685/2585088) ∧
    (1417685/2585088 : ℚ) - 403/1024 - 5939/10880 + 403/1024 = 32893/12925440 ∧
    (0 : ℚ) < 32893/12925440
```

`lean/M4/Main.lean` adds `interaction_sign`, the conjunction of the positive sign at $R=1$ (general class) and the negative sign at $R=0$.

### 4.3 How the values are checked

- *Lower bounds.* Weak duality is proved once (`lean/M4/Duality.lean`): the LP rows are linear functionals of the drop probabilities, the error bound and the band floors of (F), and `lower_of_cert` turns a finite certificate check `CertOK` into the statement that every feasible mechanism has worst-case error at least the certified value. For Theorem C, `lower_of_certF` (`lean/M4/Fixed.lean`) adds the free-sign dual variables of the report-independence rows.
- *Attainment.* A mechanism is given by rational tables (`ofTables`); a finite check `TablesOK` and the theorem `feasible_of_tables` give feasibility, and its worst-case error is computed exactly.
- *Certificates.* The dual vectors and the tables are the exact certificates of §3.2, translated into Lean files by `lean/gen/gen.py`. The dual combination of the drop-probability columns is recomputed by the generator and re-checked in Lean, so it carries no trust.
- *Checking.* Every finite check is closed by `decide +kernel`, that is, by evaluation in the Lean kernel; no `native_decide` and no `Lean.ofReduceBool` is used. To keep memory below 2.3 GB per file, the checks are split into one theorem per block (per $(\theta,a)$, per $\theta$, per report).
- *Formalisation choices.* Lower bounds are over rational-valued mechanisms; no (I) is encoded as `δ = none`; of the equivalence between the pairwise form of (F) and its band form, only the direction used by weak duality is proved.

### 4.4 Axioms and build

The axioms used, as printed by `#print axioms` in `lean/M4/Axioms.lean`:

```
'M4.belief_term_R1_fixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.feasible_of_tables' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.interaction_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.lower_of_cert' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.thmA' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.thmB' depends on axioms: [propext, Classical.choice, Quot.sound]
'M4.thmC' depends on axioms: [propext, Classical.choice, Quot.sound]
```

These are the standard axioms of Lean's logic and Mathlib; there is no `sorry` and no added axiom. A clean build of all files, one at a time, takes about 10 minutes (Lean v4.33.1; Mathlib from a separate Lean project used read-only, as described in `lean/build.sh`). Independently of that build, all 46 Lean files, including those of Theorems A, B and C, were recompiled in a separate location on 2026-12-19 (23:48 JST): no errors, no warnings, only the three standard axioms above, and a peak memory of 2.3 GB.

### 4.5 What is not formalised

- The intermediate value $E(\mathcal C,\{c_0\})$ of the decomposition (Table 1, fourth row) in all three classes. So the split of the second difference into the robustness term (0) and the belief term rests on the certified LP computation of §3.2, not on Lean. Lean's `belief_term_R1_fixed` states only that $1417685/2585088-5939/10880>0$; that $5939/10880=E(\mathcal C,\{c_0\})$ in the report-independent class is computed, not formalised.
- The floating-point checks of §3.3 and the interpretation in §3.3.
- The extended model M4c of §5.
- All general results of §2 (Propositions 1–2, Theorems 3–5, Corollary 6).

## 5 Context between re-reviews and the overlap: a finite test (M4c)

Every value marked [computed] is an exact rational, certified by an exactly feasible primal and dual with equal objectives (`c_exact.py` → `out_c_exact.txt`, `out_c_values.json`, certificates `out_c_cert_*.json`). `c_exact.py` is not self-contained: it imports `mech4.py`, `mech4c.py` and `exact.py`, and `exact.py` imports `certify.py`; all five files must be in the same directory. [simulated] marks floating-point checks. Model properties only. Claims are limited to the settings computed.

### 5.1 Model M4c

M4c keeps the first pass and the single strategic judge of M4 (§3). It adds up to two honest re-reviews, so $R=2$ and $B=6$.

- After the report, the mechanism may stop, or ask for a re-review of act $a_1$. This re-review has no context and gives bit $b_1$.
- It may then stop, or ask for a second re-review of act $a_2$, giving bit $b_2$. The choice of $a_2$ may depend on $b_1$. The same act may be re-reviewed twice.

**Re-review context.** Under the order model $c_1$ (in this section $c_0,c_1$ always denote the order models, and $a_1,a_2$ the re-reviewed acts), the second re-review is judged against the first re-reviewed act. Let $\kappa_2$ be the size of this effect.

- Setting (i): $\kappa_2=0$, no re-review context.
- Setting (ii): $\kappa_2=+1/4$, contrast. A strong act after a weak one gets $+\kappa_2$, and a weak act after a strong one gets $-\kappa_2$. This is the requested setting.
- Setting (iii): $\kappa_2=-1/4$, assimilation, the reversed sign.

The first-pass contrast is $\kappa=1/4$ under $c_1$, as in M4. Under $c_0$ there is no effect anywhere. Other parameters are as in M4: base probabilities $3/4$ and $1/4$, $\varepsilon=1/10$, $\delta=1/4$, interim $\delta$-BIC for the 8 stake types.

**Independence assumptions.** Given the position $\theta$ of the weak act and the order model, every viewing bit (first pass, first re-review, second re-review) is a fresh Bernoulli draw, conditionally independent of all other bits, also when the same act is re-reviewed twice. Its success probability depends only on the act's quality and, for the second re-review under $c_1$, on the quality of the first re-reviewed act. The judge's stake type carries no information about $\theta$, so the judge's posterior is computed from the first-pass bits alone.

**Mechanism classes.**

- A: fully adaptive.
- N: the second step does not depend on $b_1$, so which pair is re-reviewed and in which order is fixed by the report.
- NS: N, plus the order of the pair is symmetrised: $P(a_1=u,a_2=v\mid r)=P(a_1=v,a_2=u\mid r)$.

**Completeness of the LP representation [proved].** The LP variables are joint weights $x(r,d)$, $y_1(r,u,b,d)$ and $y_2(r,u,b,v,b',d)$ (stop at once; stop after the first re-review of $u$ with bit $b$; drop $d$ after the second re-review of $v$ with bit $b'$). They satisfy normalisation for each report $r$, and two families of consistency equations. (1) For each $(r,u)$, the total mass of the branch $(r,u,b)$ is the same for $b=0,1$. (2) For each $(r,u,b,v)$, $\sum_d y_2(r,u,b,v,b',d)$ is the same for $b'=0,1$. Every nonnegative vector satisfying these equations is realised by a mechanism with the stated timing, and every such mechanism produces such a vector.

*Proof.* Let $z_{rubv}=\sum_d y_2(r,u,b,v,0,d)$, which by (2) equals the same sum with $b'=1$, and let $p_{ru}=\sum_d y_1(r,u,b,d)+\sum_v z_{rubv}$, which by (1) does not depend on $b$. Given $r$: stop and drop $d$ with probability $x(r,d)$, or re-review $u$ with probability $p_{ru}$; these sum to 1 by normalisation. After bit $b$: stop and drop $d$ with probability $y_1(r,u,b,d)/p_{ru}$, or request $v$ with probability $z_{rubv}/p_{ru}$; these sum to 1. After bit $b'$: drop $d$ with probability $y_2(r,u,b,v,b',d)/z_{rubv}$; these sum to 1 by (2). Branches of zero mass are completed arbitrarily. By construction, the probability of each path given $r$ and the observed bits equals the corresponding weight, so with the independence assumptions each drop probability is the linear form used in the LP (the weight times the product of the bit probabilities). Conversely, for any mechanism with this timing, the products of its own choice probabilities along each path are nonnegative and satisfy normalisation, (1) and (2), because the mechanism chooses $u$ before seeing $b$ and $v$ before seeing $b'$. $\square$

Class N adds, for each $(r,u,v)$, $z_{ru0v}=z_{ru1v}$; class NS adds, for $u\ne v$, $z_{ru0v}=z_{rv0u}$. Both keep randomisation available.

**Size.** 4,677 variables. Up to 3,906 inequality rows and 592 equality rows in class A, plus the extra equality rows of N and NS. No reduction was needed. Each exact solve took seconds to minutes.

**Context contrast.** We use two descriptive measures.

1. The change in the second difference $e_{11}-e_{10}-e_{01}+e_{00}$ when the re-review context is switched on: setting (ii) or (iii) minus setting (i).
2. The change in $\delta^*$, the least manipulation tolerance at which the error-optimal mechanism without (I) remains attainable. $\delta^*$ is the largest interim gain the judge can obtain from misreporting against accuracy-optimal play, minimised over such mechanisms.

These are contrasts between optimised problems. They do not isolate the causal path "report → choice of re-review → context". Switching the context on also changes the honest re-review experiment itself (the law of the second bit) and therefore the continuation policies that are worth using, under both the strategic and the unconstrained problem. So a sign of measure 1 is a fact about the optimised values, not a measurement of how much a misreport gains through the context.

### 5.2 Results

**Table 3. Exact values ($e_{00}=1333/4096$ and $e_{10}=1333/4096$ throughout; $e_{01}=1753/4096$ for A and $887/2048$ for N and NS)** [computed]

| class | setting | $e_{11}$ | second difference | belief term | robustness term | $\delta^*$ |
|---|---|---|---|---|---|---|
| A | (i) none | 0.450882 | +0.022903 | +0.022903 | 0 | 15/16 |
| A | (ii) contrast | 0.432764 | +0.004785 | +0.004785 | 0 | 15/16 |
| A | (iii) assimilation | 0.430375 | +0.002396 | +0.002396 | 0 | 7/8 |
| N | (i) | 0.450957 | +0.017852 | +0.017852 | 0 | 15/16 |
| N | (ii) | 0.439243 | +0.006138 | +0.006138 | 0 | 15/16 |
| N | (iii) | 0.435684 | +0.002578 | +0.001965 | +0.000613 | 7/8 |
| NS | (i) | 0.450957 | +0.017852 | +0.017852 | 0 | 15/16 |
| NS | (ii) | 0.443818 | +0.010713 | +0.010713 | 0 | 15/16 |
| NS | (iii) | 0.437811 | +0.004706 | +0.002564 | +0.002141 | 7/8 |

All entries are exact rationals; the long ones are given in `out_c_exact.txt`.

**Proposition 8 [computed].** In M4c at the stated parameters:

(a) *The context contrast is negative.* Switching on the re-review context leaves $e_{00}$, $e_{10}$ and $e_{01}$ unchanged in every class (the values in the caption of Table 3); only $e_{11}$ changes, and it falls. So the second difference falls in every class. The changes (exact values in `out_c_exact.txt`) are:

| class | (ii) − (i) | (iii) − (i) |
|---|---|---|
| A | −0.018118 | −0.020507 |
| N | −0.011714 | −0.015273 |
| NS | −0.007139 | −0.013146 |

$\delta^*$ is unchanged in (ii), at $15/16$, and equals $7/8$ in (iii).

(b) *The overlap remains positive.* In every setting and class the second difference is strictly positive. It is entirely the belief term, except in N and NS under (iii), where a small robustness term appears.

(c) *The order effect alone costs nothing.* $e_{10}=e_{00}$ in all nine cells.

(d) *Symmetrising the order.* Class NS does not remove the overlap. The difference NS − A in $e_{11}$ combines two restrictions, non-adaptivity (N − A) and the order symmetry added on top of N (NS − N). The latter is the effect of symmetry alone:

| setting | NS − A | N − A (non-adaptivity) | NS − N (symmetry alone) |
|---|---|---|---|
| (i) | $+0.000076$ | $+0.000076$ | $0$ |
| (ii) | $+0.011054$ | $+0.006479$ | $+0.004575$ |
| (iii) | $+0.007437$ | $+0.005309$ | $+0.002128$ |

In (ii) the second difference is 0.004785 in A, 0.006138 in N and 0.010713 in NS. These are values for the specified classes at one parameter point; they do not establish a general effect of balancing the order of reviews.

(e) *Known order model.* If the designer knows that $c_1$ holds, the order effect helps. In (ii) the error without (I) is 0. Without (I) it is $219/2240$ in (i) and (iii). With (I) it is 0.376592 in (i), 0.263276 in (ii) and 0.422093 in (iii) (class A). The corresponding second differences, $k_{11}-k_{10}-e_{01}+e_{00}$ with $k$ the known-$c_1$ values, are $96799207/549104640=0.176286$ in (i), $28129366321/175002926080=0.160737$ in (ii) and $206669/931840=0.221786$ in (iii); in classes N and NS they lie between 0.157 and 0.223. They measure a benefit lost to (I), not an added limit. That the contrast drives the unconstrained error to 0 in (ii) illustrates that switching the context on changes the information available, which is the confound noted in §5.1; it is not a general ordering of experiments.

**Sign check over parameters [simulated]** (`out_c_scan2.txt`). We checked classes A and NS, $\delta\in\{1/5,1/3,1/2\}$ and $\kappa_2\in\{\pm1/8,\pm1/4\}$, 24 combinations in all. In every one the context contrast was negative, between $-0.0042$ and $-0.0223$.

### 5.3 Reading

The question was whether the channel "a misreport changes which acts are re-reviewed and in which order, and therefore the context of the later re-review" enlarges the overlap. At the points examined, switching on the context between re-reviews made the second difference smaller. This does not show that the gain from manipulation becomes smaller: an optimal-error contrast is not a manipulation gain, and $\delta^*$, the only gain-type measure computed, did not fall in (ii).

A possible reading, which we have not proved and which the confound of §5.1 leaves open, has two parts:

- The context makes the honest second re-review depend on the order that the mechanism chooses. This gives the mechanism one more instrument whose effect differs between the two order models.
- The overlap is a belief term: (I) must hold under the contrast model's posterior. An instrument that behaves differently under that model helps the mechanism satisfy both sets of incentive constraints.

### 5.4 Limits

- *Honest re-reviewer.* The re-reviewer is honest. A strategic re-reviewer, whose own later context the judge could influence, is not modelled. With 0/1 outcome utilities its preferred report would not depend on its signal. Exact IC ($\delta=0$) would then force the decision to ignore its report; approximate IC ($\delta>0$, here $\delta=1/4$) only limits the report's effect to $\delta$ and does not make the re-review uninformative. The honest re-reviewer is a modelling choice that keeps the re-review signal usable, not a consequence of (I).
- *Single parameter point.* The exact results are for one parameter point. The floating-point sign check covers 24 further points. Larger panels, other first-pass effects, and contexts that persist over more than one review are untested.
- *Measure 2.* $\delta^*$ is close to 1 in every setting, so it discriminates poorly here.
- *Causal reading.* The context contrast compares optimised problems whose honest experiments differ; it is not a decomposition of a causal path.
- *Scope.* Nothing here shows that amplification cannot occur in other models. The claim is limited to M4c.

## 6 Re-review formats under a contrast effect: accuracy, fairness and one judge's gain from misreporting

*Status.* [simulated] throughout: Monte Carlo with the stated replicates and seeds; standard errors (SE) are given for differences and gains. Everything is a property of a model. Nothing here concerns any real contest, judge or act, and no format is recommended. Scripts and outputs: `scripts/order/mech/` (outputs in `out/`). The fairness and incentive quantities measured here are defined in §6.2; they are weaker than, and different from, the requirements (F$_\varepsilon$) and (I$_\delta$) of §2.1. Three incentive quantities are kept apart: the dominant-strategy tolerance $\delta$ of §2.1 (and of the construction F6), the interim (Bayesian) tolerance of the finite model in §3, and the *average gain of an oracle-selected grid strategy* measured here.

### 6.1 Model

*First round.* $n=10$ acts with qualities $q_i\sim N(0,1)$ in a uniformly random running order. Each judge perceives $x_{ji}=q_i+\tau c_i+\sigma e_{ji}$ and scores in running order with the calibrated base of AMR-2026-007 (integer scores 80–99, judge levels and slopes, order-consistent rule R3; $\tau=0$ in the base).

*Contrast.* Mechanism C of AMR-2026-007, §12.12, without types: the act seen immediately before is the reference,
$$x'_{jk}=x_{jk}+\gamma\,(x_{jk}-x_{j,k-1}),\qquad k\ge2,$$
with raw perceptions on the right, $\gamma\in\{0,0.25,0.5\}$. As in AMR-2026-007, §12.12 the contrasted perception is not re-standardised, so for $\gamma>0$ later perceptions are more spread out. A variant (*normalised*) divides by $\sqrt{(1+\gamma)^2+\gamma^2}$, which keeps the variance of a perception when the two perceptions involved are independent with equal variance.

*Re-review.* A re-reviewing judge perceives the act again with new individual noise, $x^{(2)}_{ji}=q_i+\tau c^{(2)}_i+\sigma e^{(2)}_{ji}$, with $c^{(2)}_i=c_i$ (*review*: the same performance looked at again) or a new draw (*reperform*). With $\tau=0$ the two coincide. The contrast acts in re-review too: the reference for the first re-reviewed act is the raw first-round perception of the last act in the running order, and after that the raw re-perception of the previously re-reviewed act. Re-review scores are absolute (the judge's level and slope, rounded and clipped to 80–99) on a separate sheet.

*Formats* (at most 70 scorings):

- **F1** 7 judges × 10 acts; the top 3 by total advance.
- **F2** 5 × 10 = 50 scorings; the acts at provisional places 2–5 are re-reviewed by the 5 judges (20 scorings) in running order. The provisional first advances; of the four re-reviewed acts, the two with the larger sum of first-round and re-review scores advance.
- **F3** as F2, but only if the provisional 3rd–4th gap (integer totals) is at most $h=2$; otherwise the provisional top 3 advance. $h=2$ is the median gap at $\gamma=0$.
- **F4** as F3 with the trigger "gap $\le h+\tfrac12+bL$", $L$ standard Laplace, $b\in\{1,2,4\}$; the threshold is centred between integers, so $b\to0$ gives F3.
- **F5** as F2, with the re-review order balanced: judges 1, 3, 5 in running order, judges 2, 4 in reverse.
- **F6** the construction of Theorem 5: 7 judges each score every act once, in their own uniformly random viewing order, independent of the running order and of all reports (the contrast acts along each judge's viewing order). The selected set $S$ is drawn with probability proportional to $\exp(\beta u(S))$, $u(S)$ the sum of the totals in $S$, $\beta=\ln(1+\delta)J/(4LB)$ with $J=7$, $B=70$, $L=9.5$ (half the range of the scale). $\delta=\infty$ means the top 3 by total with random viewing orders (no exponential mechanism).

Ties are broken at random.

### 6.2 Measures

- **(A) Accuracy.** $P(\text{selected set}\ne\text{true top 3})$ and $P(\text{true best advances})$; random fields, 400,000 contests (seed 6120001).
- **(F) Position effect on one fixed field.** Fixed field $q_i=\Phi^{-1}((i-0.5)/10)$, uniformly random running order; $p_{ik}=P(\text{act } i\text{ advances}\mid\text{act } i\text{ at position }k)$, averaged over the positions of the other acts; $F=\max_i(\max_kp_{ik}-\min_kp_{ik})$. This is weaker than (F$_\varepsilon$) of §2.1, which bounds the change between any two complete running orders and for every quality vector; it concerns one quality vector and conditions on one act's position only. To remove the upward bias of an in-sample maximum, the act and the pair of positions are chosen on one half of 1,000,000 contests and the signed difference for that choice is re-estimated on the other half (seed 6620001 for this part; reported "F (cv)"). F (cv) is an unbiased estimate of the contrast chosen on the first half, not an estimate of the population maximum; it can be negative, and the chosen pair need not be the maximising one. Without any position effect the in-sample maximum is about 0.006 at this size (F6: 0.0056–0.0074).
- **(I) Average gain of an oracle-selected grid strategy.** One judge (the first in the panel) wants a target act to advance: the act of true rank 4, or an act drawn uniformly. Each of its scores may move by at most $D=3$ points. Grid: with $L$ the other acts in the honest provisional order, shifts in $\{-D,0,+D\}$ on the target, on $L_{1..2}$, on $L_3$ and on $L_{4..5}$ (80 nonzero vectors); whenever the judge deviates it also adds $D$ to the target and subtracts $D$ from the other re-reviewed acts in re-review; one more strategy manipulates only the re-review. With honest reporting this gives 82 strategies (clipping can make some coincide). For each contest the advance probability of the target under each strategy is estimated from 64 re-review draws (common to all strategies); the strategy is chosen on 32 of them and its gain over honest reporting is estimated on the other 32. 4,000 contests per cell (seeds 6120101 for the true 4th, 6120201 for the random act); the same contests and draws for all $\gamma$ and formats, so differences are paired, and SEs are computed from contest-level gains.
  *Information.* The inner draws that choose the strategy condition on the contest's actual qualities, common performance effects, judge levels and slopes and raw first-round perceptions; only the re-review noise and the trigger noise are drawn. This is an oracle-style strategy-selection experiment: the selecting procedure has more information than a judge who knows the other judges' scores. For a fixed information set, optimising over a restricted grid gives a lower bound on the unrestricted best response, but the selection on 32 draws adds optimisation error, and the information here is enlarged. The reported gains are therefore neither upper nor lower bounds on the best response of a judge who has only the other judges' scores: enlarging the information and restricting the actions work in opposite directions.
- **Trigger part.** The same grid is optimised again with the re-review decision and the re-reviewed set fixed at their honest values ("trigger-blind"). In the trigger-blind evaluation the act that advances without re-review is the highest *reported* total among the acts outside the honest re-review set. Trigger part = gain − trigger-blind gain. The two gains are optimised separately, so the difference compares two counterfactual problems; it is not an additive decomposition of one deviation's gain, and it can be negative. It indicates how much the gain depends on being able to change whether, and which acts, are re-reviewed (and hence the order and context of the re-review).

### 6.3 Results ($\tau=0$)

**Table 4.** Formats × contrast × three measures [simulated]. I: average gain in the target's advance probability of the grid strategy selected as in §6.2 ($D=3$), with SE over contests.

| $\gamma$ | format | scorings | P(top 3 wrong) | P(best advances) | F (cv) ± SE | I, true 4th ± SE | trigger part ± SE | I, random act ± SE | trigger part ± SE |
|---|---|---|---|---|---|---|---|---|---|
| 0 | F1 | 70.00 | 0.4724 | 0.9721 | 0.0162 ± 0.0028 | 0.3365 ± 0.0075 | 0 | 0.1253 ± 0.0052 | 0 |
| 0 | F2 | 70.00 | 0.4231 | 0.9797 | 0.0068 ± 0.0028 | 0.4984 ± 0.0044 | 0.0995 ± 0.0040 | 0.1856 ± 0.0045 | 0.0557 ± 0.0029 |
| 0 | F3 | 60.39 | 0.4483 | 0.9761 | 0.0122 ± 0.0027 | 0.4910 ± 0.0057 | 0.1132 ± 0.0047 | 0.1908 ± 0.0051 | 0.0590 ± 0.0033 |
| 0 | F4, $b=1$ | 59.84 | 0.4558 | 0.9743 | 0.0149 ± 0.0027 | 0.4803 ± 0.0054 | 0.0998 ± 0.0039 | 0.1861 ± 0.0049 | 0.0514 ± 0.0028 |
| 0 | F4, $b=4$ | 59.38 | 0.4686 | 0.9712 | 0.0092 ± 0.0028 | 0.4656 ± 0.0054 | 0.0762 ± 0.0028 | 0.1828 ± 0.0048 | 0.0383 ± 0.0019 |
| 0 | F5 | 70.00 | 0.4231 | 0.9797 | 0.0068 ± 0.0028 | 0.4984 ± 0.0044 | 0.0995 ± 0.0040 | 0.1856 ± 0.0045 | 0.0557 ± 0.0029 |
| 0.25 | F1 | 70.00 | 0.5293 | 0.9631 | 0.1380 ± 0.0027 | 0.2455 ± 0.0068 | 0 | 0.1050 ± 0.0048 | 0 |
| 0.25 | F2 | 70.00 | 0.4593 | 0.9753 | 0.0400 ± 0.0028 | 0.3908 ± 0.0042 | 0.0855 ± 0.0034 | 0.1459 ± 0.0038 | 0.0410 ± 0.0024 |
| 0.25 | F3 | 58.92 | 0.5009 | 0.9685 | 0.0837 ± 0.0027 | 0.3881 ± 0.0057 | 0.1137 ± 0.0043 | 0.1544 ± 0.0047 | 0.0512 ± 0.0032 |
| 0.25 | F4, $b=1$ | 58.55 | 0.5060 | 0.9669 | 0.0862 ± 0.0027 | 0.3763 ± 0.0053 | 0.0998 ± 0.0036 | 0.1504 ± 0.0044 | 0.0456 ± 0.0027 |
| 0.25 | F4, $b=4$ | 58.53 | 0.5148 | 0.9640 | 0.0844 ± 0.0027 | 0.3578 ± 0.0051 | 0.0723 ± 0.0024 | 0.1430 ± 0.0042 | 0.0327 ± 0.0018 |
| 0.25 | F5 | 70.00 | 0.4541 | 0.9758 | 0.0549 ± 0.0027 | 0.3957 ± 0.0041 | 0.0845 ± 0.0034 | 0.1472 ± 0.0038 | 0.0409 ± 0.0024 |
| 0.5 | F1 | 70.00 | 0.6051 | 0.9464 | 0.2189 ± 0.0031 | 0.1852 ± 0.0061 | 0 | 0.0920 ± 0.0046 | 0 |
| 0.5 | F2 | 70.00 | 0.5140 | 0.9675 | 0.0546 ± 0.0029 | 0.3005 ± 0.0039 | 0.0707 ± 0.0030 | 0.1162 ± 0.0033 | 0.0336 ± 0.0021 |
| 0.5 | F3 | 57.82 | 0.5715 | 0.9545 | 0.1457 ± 0.0027 | 0.3040 ± 0.0056 | 0.1078 ± 0.0044 | 0.1268 ± 0.0044 | 0.0437 ± 0.0032 |
| 0.5 | F4, $b=1$ | 57.55 | 0.5754 | 0.9530 | 0.1459 ± 0.0027 | 0.2915 ± 0.0051 | 0.0936 ± 0.0036 | 0.1209 ± 0.0040 | 0.0377 ± 0.0026 |
| 0.5 | F4, $b=4$ | 57.81 | 0.5790 | 0.9507 | 0.1430 ± 0.0027 | 0.2729 ± 0.0046 | 0.0656 ± 0.0023 | 0.1151 ± 0.0036 | 0.0275 ± 0.0016 |
| 0.5 | F5 | 70.00 | 0.5016 | 0.9691 | 0.0868 ± 0.0028 | 0.3088 ± 0.0038 | 0.0690 ± 0.0029 | 0.1183 ± 0.0033 | 0.0329 ± 0.0020 |

SE of P(top 3 wrong) is 0.0008. F4 with $b=2$ and the per-act fairness tables are in the outputs. F3/F4 re-review rates: 0.519/0.492/0.469 ($\gamma=0$; F3, F4 $b=1$, $b=4$) and 0.391/0.378/0.391 ($\gamma=0.5$).

**Table 5.** The construction F6 [simulated]. For finite $\delta$ the target's advance probability given a contest is computed exactly over the 120 sets; the average over contests is Monte Carlo, and its SE is shown.

| $\gamma$ | $\delta$ | P(top 3 wrong) | P(best advances) | F (cv) ± SE | I, true 4th ± SE | I, random act ± SE |
|---|---|---|---|---|---|---|
| 0 | 1 | 0.9910 | 0.3097 | −0.0003 ± 0.0029 | 0.0018 ± 2.4e-06 | 0.0018 ± 3e-06 |
| 0 | 100 | 0.9857 | 0.3662 | 0.0029 ± 0.0029 | 0.0124 ± 1.7e-05 | 0.0119 ± 2.3e-05 |
| 0 | $10^6$ | 0.9640 | 0.5003 | 0.0029 ± 0.0031 | 0.0402 ± 6.6e-05 | 0.0356 ± 0.00012 |
| 0 | $\infty$ | 0.4729 | 0.9722 | −0.0018 ± 0.0028 | 0.3364 ± 0.0070 | 0.1306 ± 0.0051 |
| 0.5 | 1 | 0.9907 | 0.3128 | 0.0004 ± 0.0029 | 0.0017 ± 4.4e-06 | 0.0017 ± 4.8e-06 |
| 0.5 | $10^6$ | 0.9458 | 0.5615 | 0.0009 ± 0.0031 | 0.0397 ± 0.00011 | 0.0329 ± 0.00016 |
| 0.5 | $\infty$ | 0.5099 | 0.9654 | −0.0004 ± 0.0029 | 0.2252 ± 0.0062 | 0.0892 ± 0.0043 |

All finite $\delta$ shown satisfy $\delta\ge1$. With 0/1 utilities a probability cannot rise by more than 1, so the additive incentive guarantee of Theorem 5(i) is vacuous at these values; the small measured gains are numerical observations about the grid strategies, not consequences of the guarantee.

Observations (model properties at these settings):

- **Accuracy.** With honest scores, re-reviewing places 2–5 (F2, F5) has a lower error than F1 at every $\gamma$ (0.4231 against 0.4724 at $\gamma=0$; 0.5140 and 0.5016 against 0.6051 at $\gamma=0.5$). F3 and F4 use about 58–60 scorings and lie between. F6 with $\delta=\infty$ is close to F1 at $\gamma=0$ (0.4729) and below it at $\gamma=0.5$ (0.5099). With the finite $\delta$ shown, the exponential mechanism at $B=70$ has error 0.9458–0.9910 and lets the best act advance with probability 0.3097–0.5615, against 0.3 under uniform selection of three acts; $\beta$ is small (0.0018 points$^{-1}$ at $\delta=1$).
- **Position effect (F as measured).** In F1 it grows with $\gamma$ (F 0.0162, 0.1380, 0.2189). Re-review reduces it (F2: 0.0068, 0.0400, 0.0546). The balanced order F5 does not reduce it further: 0.0549 and 0.0868 against 0.0400 and 0.0546 for F2, while its error at $\gamma=0.5$ is lower (0.5016 against 0.5140). F3 and F4 are in between. F6 does not use the running order, and its F is within noise of 0, consistent with Theorem 5(ii) for this construction.
- **Grid gain.** With re-review the gain is larger than in F1 (true 4th, $\gamma=0$: 0.4984 for F2 against 0.3365). A possible interpretation, not tested by a separate experiment: the five-judge first round gives each judge more weight, and the re-review gives a second chance to shift scores. The trigger part is 0.0762–0.1132 for the true 4th at $\gamma=0$; it is largest for the deterministic threshold F3 and smallest with the noisiest trigger F4, $b=4$. F6 with finite $\delta$ has gains of 0.0017–0.0402, with the accuracy stated above.

### 6.4 Does the contrast enlarge the trigger-aimed manipulation?

**Table 6.** Paired differences from $\gamma=0$ (same contests and draws), true 4th, $D=3$ [simulated].

| format | contrast | $\Delta$ gain, $\gamma=0.25$ | $\Delta$ gain, $\gamma=0.5$ | $\Delta$ trigger part, $\gamma=0.25$ | $\Delta$ trigger part, $\gamma=0.5$ |
|---|---|---|---|---|---|
| F2 | as AMR-2026-007, §12.12 | −0.1076 ± 0.0039 | −0.1979 ± 0.0048 | −0.0140 ± 0.0039 | −0.0288 ± 0.0044 |
| F3 | as AMR-2026-007, §12.12 | −0.1029 ± 0.0058 | −0.1870 ± 0.0069 | 0.0005 ± 0.0056 | −0.0054 ± 0.0061 |
| F4, $b=1$ | as AMR-2026-007, §12.12 | −0.1040 ± 0.0053 | −0.1888 ± 0.0063 | −0.0000 ± 0.0046 | −0.0063 ± 0.0051 |
| F4, $b=4$ | as AMR-2026-007, §12.12 | −0.1078 ± 0.0052 | −0.1927 ± 0.0060 | −0.0039 ± 0.0030 | −0.0106 ± 0.0034 |
| F5 | as AMR-2026-007, §12.12 | −0.1027 ± 0.0037 | −0.1896 ± 0.0047 | −0.0150 ± 0.0039 | −0.0305 ± 0.0044 |
| F2 | normalised | −0.0326 ± 0.0039 | −0.0679 ± 0.0050 | 0.0076 ± 0.0042 | 0.0072 ± 0.0047 |
| F3 | normalised | −0.0310 ± 0.0055 | −0.0697 ± 0.0067 | 0.0061 ± 0.0056 | 0.0050 ± 0.0060 |
| F4, $b=1$ | normalised | −0.0329 ± 0.0051 | −0.0699 ± 0.0062 | 0.0040 ± 0.0047 | 0.0055 ± 0.0050 |
| F4, $b=4$ | normalised | −0.0336 ± 0.0050 | −0.0709 ± 0.0060 | 0.0033 ± 0.0031 | 0.0036 ± 0.0034 |
| F5 | normalised | −0.0254 ± 0.0038 | −0.0559 ± 0.0047 | 0.0068 ± 0.0041 | 0.0062 ± 0.0047 |

- With the contrast as in AMR-2026-007, §12.12, the total gain falls as $\gamma$ grows in every format. The trigger part falls for F2, F5 and F4 with $b=4$. For F3 and F4 with $b=1$ the changes are within two SE of 0, and a non-increase is not established there (approximate 95% intervals, ±1.96 SE: F3 $[-0.0105, 0.0115]$ and $[-0.0174, 0.0066]$; F4, $b=1$, $[-0.0090, 0.0090]$ and $[-0.0163, 0.0037]$, at $\gamma=0.25$ and $0.5$). For the random target the trigger part falls in these runs (−0.0221 ± 0.0031 for F2, −0.0153 ± 0.0042 for F3 at $\gamma=0.5$; outputs). With $D=1$ the changes have the same signs (F3: −0.0136 ± 0.0038 at $\gamma=0.5$).
- An interpretation of part of the fall, not separately tested: without re-standardisation the contrast spreads the scores, so a shift of $D$ points is smaller relative to the gaps. With the normalised contrast the total gain still falls, and all ten changes of the trigger part are positive, between +0.0033 and +0.0076, each within two SE of 0 (SE 0.0031–0.0060). The upper ends of their approximate 95% intervals are 0.0094–0.0171 (for F2 at $\gamma=0.5$: $[-0.0020, 0.0164]$).
- Because the total gain falls, the trigger part is a larger *share* of it at $\gamma=0.5$ (F3: 0.1132/0.4910 = 0.23 at $\gamma=0$ and 0.1078/0.3040 = 0.35 at $\gamma=0.5$, computed from Table 4).

These runs did not detect a statistically significant increase of the trigger part with $\gamma$ under the stated search and evaluation protocol; the normalised estimates are positive and remain compatible with modest increases, including increases above 0.01. The quantity studied is the path "misreport → re-review decision and set → order and context of the re-review" (open item 3 of §7.1). This simulation does not separate a belief channel. The "belief term" of §2.2 and §3 is a name for a difference of minimal errors (requiring (I) under every order model rather than only under the model without an order effect); it is not a quantity measured here.

### 6.5 Review against re-performance ($\tau=0.5$; outside the calibration)

**Table 7.** True 4th, $D=3$ [simulated; same seeds as above].

| $\gamma$ | format | mode | P(top 3 wrong) | F (cv) ± SE | I ± SE | trigger part ± SE |
|---|---|---|---|---|---|---|
| 0 | F1 | (either) | 0.6894 | 0.0126 ± 0.0025 | 0.2387 ± 0.0067 | 0 |
| 0 | F2 | review | 0.6753 | 0.0046 ± 0.0031 | 0.3269 ± 0.0050 | 0.0730 ± 0.0034 |
| 0 | F2 | reperform | 0.6049 | 0.0170 ± 0.0029 | 0.3769 ± 0.0040 | 0.1129 ± 0.0039 |
| 0 | F3 | review | 0.6826 | 0.0066 ± 0.0031 | 0.3305 ± 0.0058 | 0.0810 ± 0.0041 |
| 0 | F3 | reperform | 0.6415 | 0.0117 ± 0.0031 | 0.3754 ± 0.0055 | 0.1317 ± 0.0044 |
| 0.5 | F1 | (either) | 0.7473 | 0.1761 ± 0.0031 | 0.1370 ± 0.0054 | 0 |
| 0.5 | F2 | review | 0.7075 | 0.0347 ± 0.0030 | 0.2143 ± 0.0040 | 0.0523 ± 0.0027 |
| 0.5 | F2 | reperform | 0.6597 | 0.0521 ± 0.0030 | 0.2371 ± 0.0034 | 0.0760 ± 0.0029 |
| 0.5 | F3 | review | 0.7323 | 0.1114 ± 0.0031 | 0.2221 ± 0.0053 | 0.0751 ± 0.0039 |
| 0.5 | F3 | reperform | 0.7126 | 0.1234 ± 0.0029 | 0.2435 ± 0.0050 | 0.1049 ± 0.0040 |

A review supplies a new observation through the fresh individual noise, while the common performance noise of the act persists; a re-performance also refreshes the common component. In the model, re-performance lowers the error of the re-review formats (F2 at $\gamma=0$: 0.6049 against 0.6753) and raises the grid gain and its trigger part (0.1129 against 0.0730). The full table, including F4 and F5, is in the outputs.

### 6.6 Limits

- One calibrated model, one contrast mechanism (the act seen immediately before), $n=10$, three values of $\gamma$, one threshold $h$, and fixed re-review sets of four acts. Re-review scores use the absolute rule on a separate sheet; the first round uses the order-consistent rule.
- The strategy is selected by an oracle-style procedure (§6.2) over a grid of 82 strategies with a bound $D$ per score; this is neither the worst case nor a model of a judge's beliefs. Other judges are honest. Gains are averages over contests, distinct from the dominant-strategy tolerance of §2.1 and the interim tolerance of §3.
- The position effect is measured on one fixed field (normal quantiles), conditioning on one act's position; the cross-validated value estimates the contrast chosen on the training half, not the maximum.
- F6 follows Theorem 5 with the scale's half-range as $L$. Its guarantee is a worst-case bound, vacuous for the values $\delta\ge1$ shown; at this budget its error is 0.9458–0.9910 for those values.
- $\tau=0.5$ is outside the calibration.

## 7 What is proved and what is open

§7.1 is the summary for §2–§3; §7.2 adds the formalisation, the extended finite model and the simulation; §7.3 is related work.

### 7.1 What is proved, what is compared, what is open

- **Proved, general.** The LP characterisation for finite extensive forms, and the decomposition with its vanishing conditions (Propositions 1–2). Lower bounds valid for every mechanism under the rich family: Theorem 3(a) for any noise, Theorem 3(b) for Gaussian noise, and Theorem 4 under the stated admissibility assumption. A non-adaptive, sealed, ex-ante fair, $\delta$-IC construction (Theorem 5).
- **Compared, not matched.** The displayed statistical exponents differ by a factor depending only on $(n,K)$, but the lower and upper bounds concern different experiments. For small $\delta$ and $\eta$ bounded away from $1/2$, the strategic requirements differ by a factor of order $\frac{Ln}{g}\log\frac{\binom nK}{\eta}$.
- **Exact special case.** M4 gives the exact optima of three mechanism classes and a strictly positive overlap in both $R=1$ classes, equal to the belief term (Proposition 7).
- **Open.**
  1. A lower bound in which the order effect weakens the strategic term, as it does in the construction.
  2. A general characterisation of the belief term for structured families.
  3. The size of the context-amplification channel, when re-reviews change the context of later reviews by strategic reviewers.
  4. Interim versus dominant-strategy versions of Theorem 4.
  5. Fairness when the first viewing is forced, beyond the finite model.
  6. A lower bound for bounded signals that matches Theorem 5's statistical term.

### 7.2 The formalisation, the extended model and the simulation

- **Machine-checked.** Theorems A, B and C of §4: the four optimal values of M4 in each of the three mechanism classes, and the value and sign of the second difference. Nothing else in this paper is machine-checked.
- **Exact, not machine-checked.** The intermediate value $E(\mathcal C,\{c_0\})$, hence the split into robustness and belief terms (§3.2); the values of M4c (§5, Proposition 8).
- **Floating-point only.** The sign checks over parameters and order-effect families (§3.3, §5.2) and the simulation (§6).
- **Findings on the context path, limited to the models examined.** In M4c the second difference became smaller at the points examined when the context effect between re-reviews is switched on (Proposition 8(a)); this does not show that the gain from manipulation becomes smaller (§5.3). The simulation detected no statistically significant increase, with the contrast, of the part of an oracle-selected grid misreport's gain that depends on steering the re-review; with the contrast normalised, all ten estimates are positive and compatible with a modest increase, and for two formats a non-increase is not established even without normalisation (§6.4). Neither result shows that amplification cannot occur in other models.
- **Not modelled.** Strategic re-reviewers: in §3 and §5 the re-reviewer is honest, and in §6 only one judge misreports while the others are honest.
- **Accuracy of the construction at small size.** For the finite tolerances tried, all at least 1 so that its additive incentive guarantee is vacuous, the construction of Theorem 5 selected a wrong top three with probability 0.946 to 0.991 in the simulation, and the best act advanced with probability 0.310 to 0.562, against 0.3 under uniform selection (§6.3, Table 5). The small incentive gains measured there are numerical observations, not consequences of the guarantee.

### 7.3 Related work

- *Mechanism design and differential privacy* [known]. Differential privacy gives approximate truthfulness [McSherry and Talwar 2007]. It has been combined with exact incentives through punishment and gap arguments [Nissim, Smorodinsky and Tennenholtz 2012] and used in large games [Kearns, Pai, Roth and Ullman 2014]; see the survey [Dwork and Roth 2014].
- *Strategyproof selection by peers* [known]. Impartial and strategyproof selection from among the selectors is studied in [Alon, Fischer, Procaccia and Tennenholtz 2011] and [Holzman and Moulin 2013], and impartial peer review in [Kurokawa, Lev, Morgenstern and Procaccia 2015], with a reading list in [Lev, Lyon and Mattei 2024]. Strategic selection with noisy assessments is studied in [Lev, Mattei, Turrini and Zhydkov 2023]. Strategyproof conference review is studied in [Xu, Zhao, Shi and Shah 2019], and randomised reviewer assignment against manipulation in [Jecmen, Zhang, Liu, Shah, Conitzer and Fang 2020]. These works constrain reviewers' stakes in their own outcomes. In the records we consulted, these works do not model order or context effects of the kind used here.
- *Fixed-budget identification* [known]. Lower bounds by change of measure, divergence decomposition and Bretagnolle–Huber are standard [Lattimore and Szepesvári 2020; Bretagnolle and Huber 1978; Kaufmann, Cappé and Garivier 2016]. Pure exploration with a fixed budget goes back to [Bubeck, Munos and Stoltz 2009; Audibert, Bubeck and Munos 2010].
- *Order effects in judged contests* [known]. See [Bruine de Bruin 2005; Page and Page 2010] and AMR-2026-007.
- *Linear-programming formulation of adaptive plans.* Sequence form [Koller, Megiddo and von Stengel 1996].

These are relevant comparisons; none of them is evidence about whether the M4 decomposition was established before. Search scope: Crossref keyword queries and publisher records on 2026-12-19, and the records cited. Within that scope we did not find an analysis that combines history-dependent order effects with incentive constraints on the reviewers, or that isolates a belief term of this kind. This is not a claim that none exists.

## Files and reproducibility

The scripts, their outputs, the Lean files and the referee reports are in the public repository of the companion papers.

*§2–§3 and §5 (exact finite models): `scripts/theory/mech/`.* `mech4.py` builds the M4 linear programs and `mech4c.py` those of M4c; `certify.py` checks primal and dual certificates in exact rational arithmetic. `exact.py` writes `out_exact.txt` and the certificates `cert_exact_R{0,1}_e*.json` (Table 1, general class and $R=0$); `exact_channel.py` writes `out_exact_channel.txt` (the value $E(\mathcal C,\{c_0\})$); `fixed_rr.py` writes `out_fixed_rr.txt` and `cert_fixed_F_e*.json` (report-independent class); `channel.py` writes `out_channel.txt`; `scan.py`, `scan2.py`, `scan3.py` write `out_scan1.txt`, `out_scan2.txt`, `out_scan3.txt` (§3.3); `sizes.py` writes `out_sizes.txt`. For §5, `c_exact.py` writes `out_c_exact.txt`, `out_c_values.json` and the certificates `out_c_cert_*.json` (Table 3, Proposition 8), and `c_scan2.py` writes `out_c_scan2.txt` (sign check). Referee reports: `reviews/ANS-297` (§2–§3) and `reviews/ANS-298` (§5, §6 and the revision of §2–§3).

*§4 (Lean): `lean/M4/`.* `Basic.lean` (definitions), `Duality.lean` (weak duality, `lower_of_cert`), `Achieve.lean` (`feasible_of_tables`), `Opt.lean` (`Attain`, `IsLeast`), `Fixed.lean` (report-independent class), `Cert/` (generated certificate files: `R{0,1}e{00,10,01,11}{Data,Lower,Achieve}.lean` and `F{00,10,01,11}{Data,Lower,Achieve}.lean`), `ThmA.lean`, `ThmB.lean`, `ThmC.lean`, `Main.lean`, `Axioms.lean`. The certificate files are generated from the JSON certificates by `lean/gen/gen.py`. `lean/build.sh` compiles files one at a time against a Mathlib-enabled Lean project given in `LEAN_PROJ`; `lean/build_all.sh` compiles everything in dependency order and `lean/build_log.txt` records a clean build with the axiom lines of §4.4.

*§6 (simulation): `scripts/order/mech/`.* `mech.py` (formats), `run_af.py` (accuracy and fairness), `run_inc.py` (incentives), `summarize.py` (tables), `test_mech.py` (consistency checks), with the engine `m1order.py` and `calib_base.json` of AMR-2026-007.

All commands run in `scripts/order/mech/`; engine `m1order.py` and `calib_base.json` as in AMR-2026-007.

| output | command | time |
|---|---|---|
| consistency checks | `python3 test_mech.py` | seconds |
| (A), (F), F1–F5 | `python3 run_af.py 400000 1000000 6120001` → `out/af_tau0_review.csv` | 3 min |
| (A), (F), F6 | `python3 run_af.py 400000 1000000 6120001 0 review F6` → `out/af_F6_tau0_review.csv` | 3 min |
| (I), true 4th | `python3 run_inc.py 4000 64 3 6120101 t4` (add `0 review F6` for F6) | 6 min |
| (I), random act | `python3 run_inc.py 4000 64 3 6120201 rand` (add `0 review F6` for F6) | 6 min |
| normalised contrast | the same with `MECH_NORM=1` → `*_norm.csv` | |
| $D=1$ | `python3 run_inc.py 4000 64 1 6120101 t4` | 6 min |
| $\tau=0.5$ | `python3 run_af.py 400000 1000000 6120001 0.5 review` (and `reperform`); `python3 run_inc.py 4000 64 3 6120101 t4 0.5 review` (and `reperform`) | |
| tables | `python3 summarize.py`, `python3 summarize.py _norm` → `out/table_main.md`, `out/table_main_norm.md` | |

## References

- Alon, N., Fischer, F., Procaccia, A. and Tennenholtz, M. (2011). Sum of us: strategyproof selection from the selectors. *Proc. 13th Conf. on Theoretical Aspects of Rationality and Knowledge*, 101–110.
- Audibert, J.-Y., Bubeck, S. and Munos, R. (2010). Best arm identification in multi-armed bandits. *Proc. Conference on Learning Theory (COLT 2010)*.
- Bretagnolle, J. and Huber, C. (1978). Estimation des densités : risque minimax. *Lecture Notes in Mathematics* (Séminaire de Probabilités XII), 342–363.
- Bruine de Bruin, W. (2005). Save the last dance for me: unwanted serial position effects in jury evaluations. *Acta Psychologica* 118, 245–260.
- Bubeck, S., Munos, R. and Stoltz, G. (2009). Pure exploration in multi-armed bandits problems. *Lecture Notes in Computer Science* (ALT 2009), 23–37.
- Dwork, C. and Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in Theoretical Computer Science* 9(3–4), 211–487. DOI 10.1561/0400000042. (Journal version; pagination as in the metadata record for this DOI.)
- Holzman, R. and Moulin, H. (2013). Impartial nominations for a prize. *Econometrica* 81(1), 173–196.
- Jecmen, S., Zhang, H., Liu, R., Shah, N., Conitzer, V. and Fang, F. (2020). Mitigating manipulation in peer review via randomized reviewer assignments. *Advances in Neural Information Processing Systems* 33, 12533–12545.
- Kaufmann, E., Cappé, O. and Garivier, A. (2016). On the complexity of best-arm identification in multi-armed bandit models. *Journal of Machine Learning Research* 17(1), 1–42.
- Kearns, M., Pai, M., Roth, A. and Ullman, J. (2014). Mechanism design in large games: incentives and privacy. *American Economic Review* 104(5), 431–435.
- Koller, D., Megiddo, N. and von Stengel, B. (1996). Efficient computation of equilibria for extensive two-person games. *Games and Economic Behavior* 14, 247–259.
- Kurokawa, D., Lev, O., Morgenstern, J. and Procaccia, A. D. (2015). Impartial peer review. *Proc. 24th International Joint Conference on Artificial Intelligence*, 582–587.
- Lattimore, T. and Szepesvári, C. (2020). *Bandit Algorithms*. Cambridge University Press.
- Lev, O., Lyon, H. and Mattei, N. (2024). Impartial peer selection: an annotated reading list. *ACM SIGecom Exchanges* 22(1), 113–117.
- Lev, O., Mattei, N., Turrini, P. and Zhydkov, S. (2023). PeerNomination: a novel peer selection algorithm to handle strategic and noisy assessments. *Artificial Intelligence* 316, 103843.
- McSherry, F. and Talwar, K. (2007). Mechanism design via differential privacy. *Proc. 48th IEEE FOCS*, 94–103.
- Nissim, K., Smorodinsky, R. and Tennenholtz, M. (2012). Approximately optimal mechanism design via differential privacy. *Proc. 3rd Innovations in Theoretical Computer Science Conf.*, 203–213.
- Page, L. and Page, K. (2010). Last shall be first: a field study of biases in sequential performance evaluation on the Idol series. *Journal of Economic Behavior & Organization* 73(2), 186–198.
- Xu, Y., Zhao, H., Shi, X. and Shah, N. B. (2019). On strategyproof conference peer review. *Proc. 28th IJCAI*, 616–622.

*Companion report.* AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order" (the data, the sequential-scoring model and its calibration). The contrast mechanism is that of AMR-2026-007, §12.12.
