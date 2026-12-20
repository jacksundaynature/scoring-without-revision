# Order effects and strategic reviewers, continued: matching bounds for two acts, interim against dominant-strategy incentives, strategic re-reviewers, when the overlap changes sign, and serial association in published scores

2026-12-20 (version 1)

> **Status.** Written by an AI system (Anthropic Claude). Each body section was refereed once by a second AI system (OpenAI Codex): §3–§4 in report ANS-299, §5–§6 in report ANS-300, §8 in report ANS-301 (part B), and the simulation of §9 in report ANS-301 (part A). The sections were revised after these reports and have not been refereed again; this assembled paper has not been refereed as a whole. **No human has checked any proof or computation.** A proof assistant (Lean 4 with Mathlib) checked only theorems about the finite models M4 and M4c listed in §7; no general result of §2–§4, no result of §5–§6 outside those listed, and nothing in §8–§9 is formalised. We do not claim novelty for any statement; where we say that we found no earlier treatment, this refers only to the records we searched. Every mathematical statement is a property of a stylised model. §8 is a descriptive analysis of published scores; it makes no claim about any individual judge, act or edition, and no rule, design or procedure is recommended anywhere. Labels: **[known]** from the cited literature; **[proved]** a proof is given here; **[computed]** exact rational computation, each optimum certified by an exactly feasible primal and an exactly feasible dual with equal objective (or an exact evaluation of a proved closed form, where stated); **[float]** a closed form or linear program evaluated in floating point, not certified; **[simulated]** Monte Carlo (replicates and seeds stated); **[heuristic]** an explanation that is not a proved statement; **[conjecture]** supported by computation, not proved; **[Lean]** checked by the proof assistant. Companion papers: AMR-2026-013 (version 1), "When the order of review changes the evaluation and reviewers anticipate the rule", cited as [013]; AMR-2026-007 (version 3), "Scoring without revision", cited as [007].

## Abstract

This paper continues [013] on selecting $K$ of $n$ acts when perceptions depend on what reviewers saw before and some reviewers misreport. Under a stated reading of dominant-strategy incentive compatibility, we prove a strategic lower bound in which the order effect enters through the per-reviewer information, exact for two acts: the minimal error is $\frac12(1-J\delta\tau)$, attained by a sealed vote ramp. For general $n$ and $K$ the bound becomes $\frac{\max(K,n-K)}n(1-J\delta\tau)$, attained when reviewers' tables are noiseless. With binary signals, the interim cost of incentives follows a pivot probability falling exponentially in the number of reviewers; the dominant-strategy cost is linear. In the model M4 of [013], the sign of the joint cost beyond the separate costs depends on the order-effect family and on re-review: positive for contrast with a re-review, nonpositive without re-review for informative signals (proved), and negative for weak assimilation and mixed-sign families. A strategic re-reviewer lowers this joint cost as a separate reviewer with 0/1 stakes, and raises it about 49-fold when the judge re-reviews its own acts in one utility family. Lean now checks the split of the joint cost in M4, the values over any linearly ordered field, and part of M4c. In published scores, serial association shows no detected pooled departure from a fixed model, inside which uniform contrast at the tested strengths is incompatible with the data. In simulation, the part of an oracle-grid misreport's gain that steers re-review rises with a normalised contrast and, at the larger strength, falls without normalisation.

## 1 Introduction

### 1.1 What [013] left open

[013] defined, for a family $\mathcal C$ of order (context) effects, four minimal errors $e_{00},e_{10},e_{01},e_{11}$ (neither effect, order effect only, strategic constraint only, both) and the second difference $e_{11}-e_{10}-e_{01}+e_{00}$, the part of the joint cost not explained by the two separate costs. It split $e_{11}-e_{01}$ into a robustness term and a belief term. For general models it proved two lower bounds and a construction that do not match ([013], Theorems 3–5, Corollary 6), and it computed exact optima only in a finite model M4 (four acts, one strategic judge), where the second difference was $-1/240$ without re-review and positive with one honest re-review. Its §7.1 listed six open items:

1. a lower bound in which the order effect weakens the strategic term, as it does in the construction;
2. a general characterisation of the belief term for structured families;
3. the size of the context-amplification channel when re-reviews are performed by strategic reviewers;
4. interim against dominant-strategy versions of the strategic bound ([013], Theorem 4);
5. fairness when the first viewing is forced, beyond the finite model;
6. a lower bound for bounded signals that matches the statistical term of the construction.

It also left unformalised the intermediate value used for the split, the extended model M4c and all general results, and it modelled no strategic re-reviewer.

### 1.2 What this paper establishes, and what it does not

- **Items 1 and 6, for two acts** (§3). Under a stated reading of the dominant-strategy requirement (the stream interpretation, §2.2), a coupling argument gives a strategic lower bound $\frac12(1-J\delta\tau)$, where $\tau$ is the total-variation distance between one reviewer's two possible tables of potential observations; it depends on $\kappa$ through $g=\Delta-2\kappa$. For $n=2$, $K=1$, a cap of $m$ reviews per (reviewer, act) and $J\delta\le1$, this is the exact minimal error, in a Gaussian and a Bernoulli model, attained by a sealed vote ramp (Theorem 4). For general $(n,K)$ the bound becomes $\frac{\max(K,n-K)}n(1-J\delta\tau)$ and is attained when tables are noiseless (Theorem 8, Proposition 9). For bounded (Bernoulli) signals the paper's statistical lower bound carries over with the Bernoulli divergence (Theorem 10). Not settled: $J\delta>1$, general $(n,K)$ with noise, and whether the exponential amplification in the strategic requirement of [013], Theorem 5 is necessary.
- **Item 4, in a binary model** (§4). With one binary signal per reviewer and a fixed prior, the interim optimum is a one-constraint linear program whose cost is governed by a pivot probability $\pi_J$; for $J\ge3$ perfectly informed reviewers, majority is exactly incentive compatible in the interim sense. The dominant-strategy optimum reaches the unconstrained optimum only at $\delta\ge1$ (odd $J$), $\delta\ge\frac12$ (even $J$) or $\delta\ge1/J$ (perfect signals). Not settled: continuous signals, uncertainty about the context model.
- **Item 2, partly** (§5). In M4, without re-review the belief term is 0 whenever all order models share the support of reports, and the second difference is nonpositive for every family when the signal is informative enough (proved). A sufficient condition for a zero belief term is proved; the natural characterisation "posteriors differ and the incentive constraint binds" is refuted by two certified instances. Phase tables and a small-effect study show the sign of the second difference across families and mechanism classes. Not settled: a necessary and sufficient condition; the low-information range without re-review.
- **Item 3, partly** (§6). In a model M4s with a strategic re-reviewer, the answer depends on who re-reviews and on the utility family, and there is a certified example in which a context between re-reviews raises the incentive-constrained error only when the re-reviewer is strategic. Not settled: a gain-type measure, larger models.
- **Formalisation** (§7). Lean now checks the split of the second difference into robustness and belief terms in all three M4 classes, two structural facts of [013], Proposition 2 for M4, the M4 values for mechanisms with values in any linearly ordered field, and M4c in class A for two settings.
- **Data** (§8). How much of the uncertainty about order effects that the analysis assumes is left by published scores, for one family of patterns (serial association with the preceding act).
- **Simulation** (§9). In the calibrated model of [013], §6: a misreporting judge with limited information, using a simple parametric family of policies, obtains, without a score budget, gains within two combined SE of the oracle-selected grid's except in F3 and F4 with $b=1$ for the true 4th, and smaller gains in every cell with a budget of two changed scores (a comparison of two protocols, not a value of information); disclosing the other judges' first-round scores did not change the selected policy; in the re-review formats coalitions add less than proportionally, and opposed judges interact negatively; confirmation runs on non-overlapping random streams show that the trigger part of the oracle grid's gain increases with a normalised contrast and decreases at $\gamma=0.5$ with the unnormalised one, without attributing the increase to either stage; and none of 130 format variants has a smaller fixed-policy gain than F1. Not settled: best responses with limited information, other contrast mechanisms, equilibrium behaviour of several judges.
- Item 5 is not treated.

### 1.3 Statements of [013] that this paper corrects or limits

**Table 1.** Statements of [013] and their status here. In the first column, section, theorem and corollary numbers are those of [013]; in the other two columns, those of this paper.

| statement in [013] | status here | where |
|---|---|---|
| The simulation detected no statistically significant increase, with the contrast, of the trigger part of an oracle-selected grid misreport's gain (abstract, §6.4, §7.2). | Limited. With 32,000 contests on random streams that do not overlap earlier runs, and a family of ten changes with a two-sided Bonferroni threshold of 2.81 SE fixed before the runs, the normalised contrast gives an increase: all ten changes are positive, all five at $\gamma=0.5$ exceed the threshold (z from 5.06 to 7.93), and at $\gamma=0.25$ four of five do (F4 with $b=4$: z = 2.69). This holds for the normalised contrast, in this model and under the oracle-grid protocol of [013], §6.2; [013]'s runs used 4,000 contests. With the unnormalised contrast of [007], §12.12 the trigger part decreases at $\gamma=0.5$ in every format; at $\gamma=0.25$ the intervals for F3 and F4 with $b=1$ contain 0. Which stage of the contrast carries the increase is not identified. | §9.3 |
| The intermediate value $E(\mathcal C,\{c_0\})$, and hence the split into robustness and belief terms, is computed but not formalised (§4.5). | Formalised for all three M4 classes at the main instance. | §7 |
| M4c is not formalised (§4.5). | Formalised for class A, settings (i) and (ii), including the comparison of their second differences. Setting (iii) and classes N, NS remain unformalised. | §7 |
| No general result of §2 is formalised (§4.5). | Still true for the general results. [013], Proposition 2(a) and two cases of [013], Proposition 2(b) are formalised for M4 only. | §7 |
| Lower bounds quantify over rational-valued mechanisms (§4.1). | Extended to mechanisms with values in any linearly ordered field (for example the reals), at the main instance. | §7 |
| The model's "strictly positive overlap term" (title of §3) and "Its sign depends on the order-effect family (floating-point checks)" (abstract). | Limited and made precise: positive for the contrast family with a re-review; nonpositive without re-review for every family when $p\ge(1+\sqrt{13})/6$ (proved); negative on the whole grid for the symmetric and weak-assimilation families; of first order in $\kappa$ at the points computed. A positive overlap is a property of some families and classes, not of the model. | §5 |
| Low-start family at $R=1$: "small and of either sign, from $-0.012$ to $+0.007$" (§3.3). | Not contradicted, but conditional: the negative values in [013]'s scans occur at $\kappa=1/4$ with $\varepsilon\in\{0,1/20\}$; on the grid of §5.3 ($\varepsilon=1/10$) the general class is positive in all 27 cells. | §5.3 |
| Interpretation in §3.3: the belief term arises because posteriors differ between order models. | The difference of posteriors (or supports) is necessary for a positive belief term (Proposition 20), but not sufficient, even when the incentive constraint binds (Example 21). | §5.4 |
| $\delta$-IC in dominant strategies quantifies over "every realisation of all signals" ([013], §2.1), and [013], Theorem 4 assumes admissible response tables. | The requirement depends on how latent observations are coupled across the mechanism's counterfactual branches; equal observable laws do not fix it (Example 1). We adopt one coupling (streams per reviewer, act and occurrence); under it the admissibility assumption is supplied. All dominant-strategy results here are extensions under that interpretation. | §2.2 |
| Whether a strategic lower bound carries the factor $g$ is open, and the hybrid bound of [013], Theorem 4 does not depend on $\kappa$ ([013], Corollary 6, item 3). | For per-pair caps, the strategic lower bound depends on $\kappa$ through $\tau$, and for two acts it is attained. | §3.1–§3.2 |
| "We do not know which side is loose" for the strategic requirements ([013], Corollary 6, item 2). | For $J\delta\le1$: for two acts both sides are attained by a vote ramp; for noiseless general $(n,K)$ the exact value is known. The factor of order $\frac{Ln}g\log\binom nK$ in the construction's requirement is not needed in that regime. For $J\delta>1$ it remains open. | §3.2–§3.3 |
| The statistical exponents differ by $16n^2/(K(n-K))$ between two different experiments ([013], Corollary 6, item 1). | In one bounded (Bernoulli) experiment, the displayed exponent coefficients differ by at most $16n^2/(K(n-K)(1-g^2))$; for two acts the unconstrained statistical term is exact. | §3.4 |
| Interim against dominant strategy (open item 4). | Answered in a binary-signal model with a fixed prior only. | §4 |
| Strategic re-reviewers are not modelled (§5.4, §7.2). | Modelled in M4s; the effect on the overlap depends on who re-reviews and on the utility family. | §6 |

**Contents.** §2 setting and notation; §3 matching strategic bounds; §4 interim against dominant-strategy incentives; §5 the sign of the overlap in M4; §6 a strategic re-reviewer (M4s); §7 the Lean formalisation; §8 serial association in published scores; §9 simulation with limited information, several strategic judges, confirmation runs for the trigger part, and format variants; §10 related work; §11 synthesis; §12 open problems; Files; References.

## 2 Setting and notation

### 2.1 The setting of [013]

We use [013], §2.1 without change unless stated. There are $n$ acts with qualities $\theta\in\mathbb R^n$; $K$ are selected; $S^*(\theta)$ is the top-$K$ set and $\Theta_\Delta$ the set of $\theta$ whose $K$-th and $(K{+}1)$-th qualities differ by at least $\Delta>0$. A mechanism with budget $B$ chooses at each step a pair (reviewer, act); the reviewer privately observes $X_t=\theta_{a_t}+c_t+\sigma\xi_t$ and reports $R_t$; the mechanism outputs $S$, $|S|=K$. The context term $c_t=c(H_t)$ is a function of the reviewer's own review history; $\mathcal C^{\rm all}_\kappa$ is the family of all such functions with $|c|\le\kappa$, and $c_0$ denotes "no order effect". There are $J$ strategic reviewers with 0/1 stake types (an act $a$ and a sign: utility $\mathbf 1\{a\in S\}$ or $\mathbf 1\{a\notin S\}$). Fairness (F$_\varepsilon$) and incentive compatibility (I$_\delta$) are as in [013]; errors are always under truthful reporting. We write $g=\Delta-2\kappa$ and assume $g>0$ (for $g\le0$, [013], Theorem 3(a) gives error at least $\frac12$).

The decomposition of [013], §2.2: $E(\mathcal C_{\rm err},\mathcal C_{\rm IC})$ is the optimum when the error is taken in the worst case over $\mathcal C_{\rm err}$ and (I$_\delta$) is required under every model in $\mathcal C_{\rm IC}$; $e_{00}=E(\{c_0\},\emptyset)$, $e_{10}=E(\mathcal C,\emptyset)$, $e_{01}=E(\{c_0\},\{c_0\})$, $e_{11}=E(\mathcal C,\mathcal C)$. We abbreviate
$$\mathrm{OC}=e_{10}-e_{00}\ \text{(order cost)},\qquad \mathrm{RT}=E(\mathcal C,\{c_0\})-e_{01}\ \text{(robustness term)},\qquad \mathrm{BT}=e_{11}-E(\mathcal C,\{c_0\})\ \text{(belief term)},$$
so that, by [013], Proposition 2(c), the second difference is
$$e_{11}-e_{10}-e_{01}+e_{00}=\mathrm{BT}+\mathrm{RT}-\mathrm{OC}.\tag{2.1}$$
"Belief term" is a name for a difference of optimal values; its incentive constraints also contain the mechanism's continuation after each report ([013], §2.2).

### 2.2 Observations in stream form, and the reading of the dominant-strategy requirement

**Observation model.** Reviewer $j$'s $k$-th review of act $a$ yields

- *Gaussian model:* $X_{j,a,k}=\theta_a+c+\sigma\xi_{j,a,k}$, with all $\xi_{j,a,k}$ i.i.d. standard normal;
- *Bernoulli model:* $X_{j,a,k}=\mathbf 1\{U_{j,a,k}<\frac12+\theta_a+c\}$, with all $U_{j,a,k}$ i.i.d. uniform on $(0,1)$, and qualities restricted to $|\theta_a|\le\frac12-\kappa$ so that every success probability lies in $[0,1]$.

Here $c=c(h)$ is the context at the reviewer's history $h$ at that moment, $|c|\le\kappa$. In the Gaussian model each observation, given the history, has the law of [013], §2.1, so every observable experiment is the same as there. The Bernoulli model is a different experiment: a conditional Bernoulli law with mean $\frac12+\theta_a+c$, not an additive noise independent of the history.

**The reading of "every realisation of all signals".** The dominant-strategy requirement of [013], §2.1 fixes the realisation of all signals and averages only over the mechanism's randomisation. It therefore depends on how latent observations are held fixed across the mechanism's counterfactual branches (which act is requested, and how often). Equal observable laws do not fix this.

**Example 1 (two couplings with the same observable laws) [proved].** One reviewer, one review, a constant-bias Gaussian environment in which a review of act $a$ has mean $\theta_a+c_a$ ($a=1,2$). The mechanism requests act $A\in\{1,2\}$ uniformly and selects act 1 if and only if either $A=1$ and the report exceeds $\theta_1+c_1$, or $A=2$ and the report is at most $\theta_2+c_2$. (i) If the single review has one noise variable $Z$ whatever act is requested, then for every fixed $Z$ truthful reporting selects act 1 with probability exactly $\frac12$, so no deviation raises any probability by more than $\frac12$. (ii) If each act has its own potential noise $Z_a$, then at a realisation with $Z_1<0<Z_2$ truthful reporting selects act 1 with probability 0, while the strategy "report above $\theta_1+c_1$ when asked about act 1 and at most $\theta_2+c_2$ when asked about act 2" selects it with probability 1. The observable law under every strategy is the same in (i) and (ii), but the mechanism is $\frac12$-IC under (i) and not under (ii). $\square$

We **adopt** the stream form above, one latent variable per (reviewer, act, occurrence), as the counterfactual interpretation of "every realisation of all signals". All dominant-strategy results of §3 are extensions of [013]'s results under this interpretation; we do not claim them under other readings.

**Ex-post $\delta$-IC.** For every reviewer, stake type, environment $(\theta,c)$, realisation of all stream variables ($\xi$ or $U$) and profile of fixed strategies of the others, no strategy raises the probability of the desired event above truthful reporting by more than $\delta$. Probabilities are over the mechanism's (and the strategies') randomisation, unconditionally, as in [013]: the requirement is not imposed on each realised branch of the mechanism's randomisation.

**Tables and table strategies.** Under a constant-bias environment, reviewer $j$'s *table* is $\Omega_j=(X_{j,a,k})_{a\le n,\,k\le m}$, its potential observations up to a cap of $m$ reviews per act. For a vector $\omega_j$ of this shape the *table strategy* $T(\omega_j)$ reports $\omega_{j,a,k}$ at the $k$-th request of act $a$ and ignores everything else. It uses only the requested act and the reviewer's own count of earlier requests of it, so it is an admissible strategy in every environment; and under a constant-bias environment, fixing the streams fixes every potential observation independently of the request history, so truthful play coincides pathwise with $T(\Omega_j)$. Under the adopted interpretation this supplies the admissibility assumption of [013], Theorem 4.

**Resources.** *Per-pair cap $m$:* in every run, each reviewer reviews each act at most $m$ times. *Total budget $B$:* at most $B$ reviews in every run, as in [013]. Mechanisms are otherwise arbitrary (adaptive, randomised, any disclosure).

### 2.3 Notation

**Table 2.** Symbols. Symbols of [013] keep their meaning; the others are introduced here.

| symbol | meaning | from |
|---|---|---|
| $n,K,\theta,S^*,\Theta_\Delta,\Delta,B,J,\sigma,\kappa,\delta,\varepsilon$ | as in [013], §2.1 | [013] |
| $\mathcal C^{\rm all}_\kappa$, $c_0$; $\mathcal C^{\rm const}_\kappa$ | rich family; no effect; act-dependent constant biases (defined below the table) | [013]; here |
| $e_{00},e_{10},e_{01},e_{11}$, $E(\cdot,\cdot)$ | the four minimal errors and the two-family optimum | [013], §2.2 |
| $\mathrm{OC},\mathrm{RT},\mathrm{BT}$ | order cost, robustness term, belief term, (2.1) | here |
| $g=\Delta-2\kappa$ | effective gap | [013] |
| $m$ | per-pair cap (reviews per reviewer and act); in [013], Theorem 5, $m=B/n$ reviews per act | here |
| $\tau$; $\tau_G,\tau_t,\tau_B,\tau_0$ | one reviewer's total-variation distance between the two tables of a swap pair (§3.1) | here |
| $\nu=\sqrt{m/2}/\sigma$ | scale in the Gaussian two-act formulas | here |
| $q$, $\pi_J$, $\delta_{\rm DS}$ | binary signal accuracy, pivot probability, dominant-strategy threshold (§4) | here |
| $p$ | M4 base probability of a 1-bit for a strong act ([013]: $p=3/4$) | here |
| R0, report-independent, general | M4 classes without re-review, with a re-review whose target does not / may depend on the report | [013], §3.1 |
| $\kappa_2$; A, N, NS | M4c re-review context; M4c classes | [013], §5 |
| $\kappa_1,\lambda,\mu$ | M4s same-judge re-review context, outcome weight, accuracy bonus (§6) | here |
| $A_{\rm res},A_{\rm pan}$, $\gamma$ | serial-association statistics (§8); contrast strength of [007], §12.12 | here; [007] |

$\mathcal C^{\rm const}_\kappa=\{c(h)=b_a\text{ for a review of act }a:\ |b_a|\le\kappa\}$ is the family of act-dependent constant biases used in [013], Theorem 3. In [013], $\beta$ denotes the parameter of the exponential mechanism; we use it only in that sense. In [013], §6, $\tau$ also denotes the weight of the common performance component in the simulation; that use does not occur outside §9.

## 3 Strategic lower bounds that match

All results of this section are [proved] under the stream interpretation of §2.2, unless labelled otherwise. Scripts: `scripts/theory/mech/bounds/`.

### 3.1 A coupling lemma and an information-weighted strategic bound

For a profile $\omega=(\omega_1,\dots,\omega_J)$ of tables let $f_a(\omega)$ be the probability, over the mechanism's randomisation, that $a\in S$ when every reviewer $i$ plays $T(\omega_i)$. It depends on the mechanism only.

**Lemma 2 (coupling) [proved].** Let $e,e'$ be two constant-bias environments with table laws $L=\bigotimes_jL_j$ and $L'=\bigotimes_jL'_j$. If the mechanism is ex-post $\delta$-IC in $e$, then for every act $a$
$$\bigl|P_e(a\in S)-P_{e'}(a\in S)\bigr|\le\min\Bigl(1,\ \delta\sum_{j=1}^J\mathrm{TV}(L_j,L'_j)\Bigr).$$

*Proof.* (i) *Lipschitz property.* Let $d_H(\omega,\omega')$ be the number of reviewers whose tables differ. If every $\omega_i$ is the table of some realisation of the streams in $e$ (true with probability 1 for $\omega\sim L$), then $|f_a(\omega)-f_a(\omega')|\le\delta\,d_H(\omega,\omega')$. Indeed, consider the hybrids $\chi^{(i)}=(\omega'_1,\dots,\omega'_i,\omega_{i+1},\dots,\omega_J)$. Passing from $\chi^{(i-1)}$ to $\chi^{(i)}$ changes only reviewer $i$'s table. Take the realisation of $e$ in which reviewer $i$'s table is $\omega_i$, so that its truthful strategy is $T(\omega_i)$, and fix the others at the table strategies of $\chi^{(i-1)}$. The deviation $T(\omega'_i)$ is admissible, so ex-post $\delta$-IC with stake "$a\in S$" gives $f_a(\chi^{(i)})-f_a(\chi^{(i-1)})\le\delta$, and the stake "$a\notin S$" gives the reverse inequality. Sum over $i$.

(ii) *Coupling.* Under truthful play $P_e(a\in S)=E\,f_a(\Omega)$ with $\Omega\sim L$, and likewise in $e'$. For any coupling $\pi$ of $L$ and $L'$, $|P_e-P_{e'}|\le E_\pi|f_a(\Omega)-f_a(\Omega')|\le\delta\sum_jP_\pi(\Omega_j\ne\Omega'_j)$. Couple the reviewers independently, each by a maximal coupling, so that $P_\pi(\Omega_j\ne\Omega'_j)\le\mathrm{TV}(L_j,L'_j)$. The bound 1 is trivial. $\square$

**Swap pairs.** As in the proof of [013], Theorem 3: acts $a\in S^*$ and $b\notin S^*$ have qualities $\bar\theta\pm\Delta/2$ and biases $\mp\kappa$, so their review means are $\bar\theta\pm(\Delta/2-\kappa)$; in $e'$ the two acts are exchanged. Under a per-pair cap $m$, one reviewer's two table laws differ only in the entries of $a$ and $b$, and their total-variation distance $\tau$ is:

- Gaussian: $\tau_G(m,g;\sigma)=2\Phi\bigl(g\sqrt{m/2}/\sigma\bigr)-1$ (written $\tau_G(m,g)$ when $\sigma$ is fixed);
- Bernoulli at level $t$ (success probabilities $p_\pm=\frac12+t\pm\frac g2$ on the two acts, exchanged in $e'$): $\tau_t(m,g)$, the total-variation distance between $\mathrm{Bin}(m,p_+)\otimes\mathrm{Bin}(m,p_-)$ and $\mathrm{Bin}(m,p_-)\otimes\mathrm{Bin}(m,p_+)$; and $\tau_B(m,g;\Delta,\kappa)=\min_{|t|\le\frac12-\kappa-\frac\Delta2}\tau_t(m,g)$ (requires $\frac\Delta2+\kappa<\frac12$). $\tau_0$ is the value at level 0.

*Proof of the formulas.* In the Gaussian model the likelihood ratio depends only on $D=\sum_kX_{j,a,k}-\sum_kX_{j,b,k}$, which is $N(\pm mg,2m\sigma^2)$ under the two laws; the other entries have the same law in both and are independent of these. In the Bernoulli model the total variation of the table equals that of the pair of counts, because given the counts the arrangement of successes is uniform in both environments. $\square$

**Theorem 3 (information-weighted strategic bound) [proved].** Let $e,e'$ be constant-bias environments in $\Theta_\Delta\times\mathcal C$ and $a\in S^*(e)\setminus S^*(e')$. For every mechanism that is ex-post $\delta$-IC in $e$,
$$\max(\mathrm{err}_e,\mathrm{err}_{e'})\ge\max\Bigl(0,\ \tfrac12\bigl(1-\delta\textstyle\sum_j\mathrm{TV}(L_j,L'_j)\bigr)\Bigr).$$
For a swap pair under a per-pair cap $m$ this is $\max(0,\frac12(1-J\delta\tau))$. On the range $J\delta\tau<1$ it increases strictly with $\kappa$ (through $g$) whenever $J\delta>0$.

*Proof.* $\mathrm{err}_e+\mathrm{err}_{e'}\ge P_e(a\notin S)+P_{e'}(a\in S)=1-(P_e(a\in S)-P_{e'}(a\in S))$, and Lemma 2. $\square$

*Remarks.* (1) Without a cap, $\tau\le1$ gives back [013], Theorem 4, $\frac12(1-J\delta)$; under the stream interpretation no separate admissibility assumption is needed. (2) Only ex-post IC in $e$ is used, with no restriction on adaptivity or disclosure. (3) The constant-bias environments are only the lower-bound instances; Theorem 4 shows that the bound is attained over all of $\mathcal C^{\rm all}_\kappa$ for two acts.

### 3.2 Two acts: the exact solution

**Mechanism $M_{\rm vote}$ (sealed vote ramp).** $n=2$, $K=1$, $J\delta\le1$. Each reviewer reviews each act exactly $m$ times, on a schedule fixed in advance (using neither the reports nor the initial running order); nothing is disclosed to any reviewer. Reviewer $j$'s vote is $V_j=\mathbf 1\{D_j>0\}+\frac12\mathbf 1\{D_j=0\}$, $D_j=\sum_kR_{j,1,k}-\sum_kR_{j,2,k}$. Act 1 is selected with probability $\frac12+\delta\sum_j(V_j-\frac12)\in[\frac{1-J\delta}2,\frac{1+J\delta}2]$.

**Theorem 4 (two acts) [proved].** Let $n=2$, $K=1$, $J\delta\le1$, a per-pair cap $m$, $g>0$ and $\mathcal C^{\rm const}_\kappa\subseteq\mathcal C\subseteq\mathcal C^{\rm all}_\kappa$. Over all mechanisms that are ex-post $\delta$-IC (stream interpretation) under every $c\in\mathcal C$, the minimal worst-case error is
$$\mathrm{err}^*=\tfrac12(1-J\delta\tau),\qquad\tau=\tau_G(m,g)\ \text{(Gaussian)},\quad \tau=\tau_B(m,g;\Delta,\kappa)\ \text{(Bernoulli, }\tfrac\Delta2+\kappa<\tfrac12).$$
In the Gaussian model $\mathrm{err}^*=\frac{1-J\delta}2+J\delta\,\Phi(-g\nu)$, $\nu=\sqrt{m/2}/\sigma$. The value is attained by $M_{\rm vote}$, which is ex-post $\delta$-IC for every $c\in\mathcal C^{\rm all}_\kappa$ and satisfies (F$_0$) under the proviso of [013], Theorem 5(ii); so adding (F$_\varepsilon$) does not change $\mathrm{err}^*$. That the Bernoulli minimum over levels is attained at $t=0$ is only a [conjecture] (§3.6) and is not used.

*Proof.* *Lower bound:* Theorem 3 with a swap pair (Bernoulli: at a level attaining the minimum, which exists by continuity on a compact interval).

*Incentives of $M_{\rm vote}$:* the schedule is fixed and nothing is disclosed, so the others' reports are fixed by the realisation and their strategies; reviewer $j$ changes only $V_j\in\{0,\frac12,1\}$, which moves every probability by at most $\delta$, also for randomised deviations.

*Error of $M_{\rm vote}$:* let act 1 be better ($\theta_1-\theta_2\ge\Delta$) and $c\in\mathcal C^{\rm all}_\kappa$. Then $P(S=\{2\})=\frac{1-J\delta}2+\delta\sum_j(1-EV_j)$, so it suffices that $1-EV_j\le\frac{1-\tau}2$.

- *Gaussian.* $D_j=m(\theta_1-\theta_2)+\sum_kc_{j,1,k}-\sum_kc_{j,2,k}+\sigma Z_j$ with $Z_j\sim N(0,2m)$ whatever the contexts, so $D_j\ge mg+\sigma Z_j$ pointwise. $D_j$ has no atom: the last review entering it adds $\pm\sigma$ times a fresh standard normal variable to a quantity determined before it. Hence $1-EV_j=P(D_j<0)\le\Phi(-mg/(\sigma\sqrt{2m}))=\frac{1-\tau_G}2$.
- *Bernoulli.* Each act-1 success probability is at least $p_1=\frac12+\theta_1-\kappa$ and each act-2 success probability at most $p_2=\frac12+\theta_2+\kappa$, so pointwise $D_j\ge\tilde D_j$, the difference of independent $\mathrm{Bin}(m,p_2+g)$ and $\mathrm{Bin}(m,p_2)$ counts (after lowering $p_1$ to $p_2+g\le p_1$). The vote is nondecreasing in $D$, so $EV_j\ge Ev(\tilde D_j)$ with $v(d)=\mathbf 1\{d>0\}+\frac12\mathbf 1\{d=0\}$. Put $t=\theta_2+\frac\Delta2$; then $|t|\le\frac12-\kappa-\frac\Delta2$. For $0<p_-<p_+<1$ the likelihood ratio between the two swap laws is $r^{\tilde D}$ with $r>1$, so $\tau_t=P(\tilde D>0)-P'(\tilde D>0)$ and, by the exchange symmetry, $P'(\tilde D>0)=P(\tilde D<0)$; hence $Ev(\tilde D)=\frac{1+\tau_t}2$. At the endpoints $p_-=0$ or $p_+=1$ (possible when $\kappa=0$) both sides are continuous in $(p_+,p_-)$ on a finite sample space, so the identity extends. Thus $1-EV_j\le\frac{1-\tau_t}2\le\frac{1-\tau_B}2$.

*Fairness:* the initial order is not an input of $M_{\rm vote}$ and, by the proviso, does not affect any observation. $\square$

**Corollary 5 (when [013], Theorem 4 is attained) [proved].** In the models of Theorem 4, $\mathrm{err}^*-\frac12(1-J\delta)=\frac12J\delta(1-\tau)$. So the bound $\frac12(1-J\delta)$ is attained exactly when $J\delta(1-\tau)=0$: for every $\tau$ if $\delta=0$, and only for $\tau=1$ if $J\delta>0$. In the Gaussian model $\tau<1$ for finite $m$ and $\sigma>0$, so for $J\delta>0$ the bound is not attained, and the gap $J\delta\,\Phi(-g\nu)$ tends to 0 as $m\to\infty$ or $\sigma\to0$: [013], Theorem 4 is the noiseless limit of an exact formula. Outside these models it can be attained at finite $m$: with the Rademacher noise of the remark after [013], Theorem 3 and $g>2\sigma$, every vote of $M_{\rm vote}$ is correct and its error is $\frac12(1-J\delta)$. $\square$

**Corollary 6 (decomposition in the exact Gaussian model) [proved].** Gaussian model, $n=2$, per-pair cap $m$, $J\delta\le1$, the four values of §2.1 defined with ex-post $\delta$-IC, $\mathcal C$ as in Theorem 4:
$$e_{00}=\Phi(-\Delta\nu\sqrt J),\quad e_{10}=\Phi(-g\nu\sqrt J),\quad e_{01}=\tfrac{1-J\delta}2+J\delta\Phi(-\Delta\nu),\quad e_{11}=E(\mathcal C,\{c_0\})=\tfrac{1-J\delta}2+J\delta\Phi(-g\nu).$$
Hence $\mathrm{BT}=0$, $\mathrm{RT}=J\delta[\Phi(-g\nu)-\Phi(-\Delta\nu)]\ge0$ (strictly positive if and only if $\kappa>0$ and $J\delta>0$, given $m,\sigma>0$), and
$$e_{11}-e_{10}-e_{01}+e_{00}=J\delta\bigl[\Phi(-g\nu)-\Phi(-\Delta\nu)\bigr]-\bigl[\Phi(-g\nu\sqrt J)-\Phi(-\Delta\nu\sqrt J)\bigr].$$
It is $\le0$ for $J=1$; for fixed $J\delta=\lambda_0\in(0,1]$ and $\kappa>0$ it tends to $\lambda_0[\Phi(-g\nu)-\Phi(-\Delta\nu)]>0$ as $J\to\infty$; Table 3 shows both signs at moderate $J$.

*Proof.* $e_{01},e_{11}$: Theorem 4 at $\kappa=0$ and at $\kappa$. Unconstrained values: under truthful play the output is a randomised function of the profile of all $J$ tables, so the Bayes error for the swap pair is at least $\frac12(1-\mathrm{TV})$ for the joint tables, whose likelihood ratio depends on the pooled difference $N(\pm Jmg,2Jm\sigma^2)$; this gives $\Phi(-g\nu\sqrt J)$, attained by comparing pooled sums (bias argument of Theorem 4). Belief term: step (i) of Lemma 2 needs ex-post IC only at realisations producing the tables used; under $c_0$ the Gaussian tables have full support, so (I$_\delta$) under $c_0$ alone already gives the lower bound $\frac12(1-J\delta\tau_G(m,g))$ for every pair of constant-bias environments, and $M_{\rm vote}$ is IC under all of $\mathcal C$. So $E(\mathcal C,\{c_0\})=E(\mathcal C,\mathcal C)$, an equality of optimal values, not of feasible sets. Limits: for $J=1$ the expression is $(\delta-1)[\Phi(-g\nu)-\Phi(-\Delta\nu)]\le0$; the second bracket tends to 0 as $J\to\infty$. $\square$

In M4 ([013], Proposition 7) the overlap $e_{11}-e_{01}$ is entirely the belief term; here it is entirely the robustness term. The two models differ in more than the incentive notion (number of acts, signals, re-review), so this contrast does not isolate the effect of replacing interim by ex-post IC. [heuristic] One reading: the lower bound uses the ex-post constraint only through the Lipschitz property on table profiles, which involves no posterior, and under $c_0$ every table is possible.

**Corollary 7 (total budget) [proved].** Gaussian model, $n=2$, $J\delta\le1$, an even total budget $B$ and no per-pair cap. Then
$$\tfrac{1-J\delta}2+J\delta\,\Phi\bigl(-g\sqrt{B/2}/\sigma\bigr)\ \le\ \mathrm{err}^*\ \le\ \tfrac{1-J\delta}2+J\delta\,\Phi\bigl(-g\sqrt B/(2\sigma)\bigr).$$
*Proof.* Lower: in every run a reviewer reviews each act at most $B$ times, so Theorem 3 applies with $m=B$. Upper (*random dictator*): with probability $\delta$ for each $j$ (total $J\delta$), reviewer $j$ alone reviews each act $B/2$ times and the act with the larger sum of its sealed reports is selected; otherwise no review is made and a fair coin decides. Reviewer $j$'s reports matter only on its own branch, of unconditional probability $\delta$, so the mechanism is ex-post $\delta$-IC in the sense of §2.2. (It is not IC conditionally on a reviewer learning that it was chosen; that is a different requirement.) Its error follows from the argument of Theorem 4. $\square$

The arguments of $\Phi$ differ by the factor $\sqrt2$. Spreading the budget over the reviewers in $M_{\rm vote}$ with integer caps $m_j$ ($\sum_j2m_j=B$) gives $\frac{1-J\delta}2+\delta\sum_j\Phi(-g\sqrt{m_j/2}/\sigma)$; in the examples of Table 4 this is larger than the random-dictator value.

### 3.3 General $n$ and $K$

**Theorem 8 (general strategic bound) [proved].** Any $n$, $K$, $J$, a per-pair cap $m$, $\mathcal C\supseteq\mathcal C^{\rm const}_\kappa$, Gaussian or Bernoulli observations ($\tau=\tau_G(m,g)$, or $\tau_0(m,g)$ in the Bernoulli case with $\frac\Delta2+\kappa\le\frac12$). Every mechanism that is ex-post $\delta$-IC under $\mathcal C$ has worst-case error at least
$$\frac{\max(K,n-K)}{n}\bigl(1-J\delta\tau\bigr).$$
Without a cap ($\tau\le1$) this is $\frac{\max(K,n-K)}n(1-J\delta)$ for every budget, strictly larger than [013]'s $\frac12(1-J\delta)$ when $n\ne2K$ and $J\delta<1$ (for $n=10$, $K=3$: $0.7(1-J\delta)$); at $J\delta=1$ both are 0, and for $J\delta>1$ both are vacuous.

*Proof.* For each $K$-set $A$ let $w_A$ have qualities $+\Delta/2$ on $A$ and $-\Delta/2$ elsewhere, biases $-\kappa$ on $A$ and $+\kappa$ elsewhere. If $A'=A\setminus\{a\}\cup\{b\}$, the tables of $w_A$ and $w_{A'}$ differ in law only in the entries of $a$ and $b$, so Lemma 2 gives, for every act $x$,
$$|P_A(x\in S)-P_{A'}(x\in S)|\le J\delta\tau.\tag{3.1}$$
Let $N=\binom nK$ and $\Sigma=\sum_AE_A|S\cap A|$. Sum (3.1) for $x=a$ over all triples $(A,a,b)$ with $a\in A$, $b\notin A$: the left sides give $(n-K)\Sigma$; on the right, each pair $(A',a)$ with $a\notin A'$ arises from exactly $K$ triples, giving $K\sum_{A'}E_{A'}|S\setminus A'|=K(KN-\Sigma)$; there are $KN(n-K)$ triples. So $\Sigma/N\le K^2/n+K(n-K)J\delta\tau/n$. Since $K\mathbf 1\{S=A\}\le|S\cap A|$, the average probability of a correct output is at most $\frac Kn+\frac{n-K}nJ\delta\tau$. The same computation with the events $\{x\notin S\}$ and complements gives at most $\frac{n-K}n+\frac KnJ\delta\tau$. The worst case is at least the average. $\square$

**Mechanism $M_{\rm mix}$.** $J\delta\le1$. Each reviewer reviews each act exactly $m$ times on a fixed schedule; reports are sealed. $V_j$ is the top-$K$ set of reviewer $j$'s own sums and $S^\circ$ the top-$K$ set of the pooled sums (fixed tie rules). Output $S$ with probability
$$Q(S)=\delta\sum_j\mathbf 1\{S=V_j\}+(1-J\delta)\,U_{S^\circ}(S),$$
where $U_{S^\circ}$ is a distribution over $K$-sets whose marginals all equal $K/n$ and which gives $S^\circ$ probability $\min(K,n-K)/n$: for $K\le n/2$, output $S^\circ$ with probability $K/n$ and otherwise a uniformly random $K$-subset of its complement; for $K>n/2$, apply the same construction to the dropped sets.

**Proposition 9 ($M_{\rm mix}$) [proved].** (a) $M_{\rm mix}$ is ex-post $\delta$-IC for every $c\in\mathcal C^{\rm all}_\kappa$. (b) For every environment in $\Theta_\Delta\times\mathcal C^{\rm all}_\kappa$,
$$\mathrm{err}\le\frac{\max(K,n-K)}n(1-J\delta)+\delta\,E N_{\rm w}+(1-J\delta)\frac{\min(K,n-K)}n\,P(S^\circ\ne S^*),$$
with $N_{\rm w}$ the number of reviewers whose own top-$K$ set is wrong. (c) With perfectly informative tables this equals the bound of Theorem 8 with $\tau=1$, so the noiseless optimum is exactly $\frac{\max(K,n-K)}n(1-J\delta)$. (d) Gaussian model: $EN_{\rm w}\le JK(n-K)\Phi(-g\nu)$ and $P(S^\circ\ne S^*)\le K(n-K)\Phi(-g\nu\sqrt J)$; Bernoulli model: the same with $e^{-mg^2}$ and $e^{-Jmg^2}$.

*Proof.* (a) With 0/1 inclusion utilities a stake depends only on a marginal $P(x\in S)=\delta\#\{j:x\in V_j\}+(1-J\delta)\frac Kn$. A reviewer changes only its own vote (sealed, fixed schedule), so each marginal moves by at most $\delta$; its reports also move $S^\circ$, but $U_{S^\circ}$ has the same marginals for every $S^\circ$. (b) $Q(S^*)\ge\delta(J-N_{\rm w})+(1-J\delta)\frac{\min(K,n-K)}n\mathbf 1\{S^\circ=S^*\}$; take expectations. (c) Immediate. (d) An own top-$K$ set is wrong only if some $x\in S^*$, $y\notin S^*$ have $\sum_kX_{j,x,k}\le\sum_kX_{j,y,k}$; in the Gaussian model the difference is at least $mg+\sigma N(0,2m)$ pointwise, and in the Bernoulli model it is a martingale with increments of range 1 plus a drift at least $mg$ (Azuma–Hoeffding). Union bound over the $K(n-K)$ pairs; the pooled case is the same with $Jm$. $\square$

*Noisy gap.* The lower bound's excess over its noiseless value is $\frac{\max(K,n-K)}n2J\delta\Phi(-g\nu)$ (Gaussian). The upper bound's excess is at most $J\delta K(n-K)\Phi(-g\nu)$ **plus** the pooled term $(1-J\delta)\frac{\min(K,n-K)}nK(n-K)\Phi(-g\nu\sqrt J)$. Only the coefficients of $J\delta\Phi(-g\nu)$ are compared; their ratio is $n\min(K,n-K)/2$, which is 1 for $n=2$. The pooled term is not absorbed by any multiplicative factor: for $n=4$, $K=2$, $\delta=0$ both bounds equal $\frac12$ in the noiseless case, while with noisy tables the pooled set contains exactly one of the two better acts with positive probability, in which case neither of the two outputs is correct, so $M_{\rm mix}$ has error above $\frac12$.

*Comparison with [013], Corollary 6, item 2.* For a target error $\eta<\frac{\max(K,n-K)}n$, Theorem 8 requires $J\delta\tau\ge1-\frac{n\eta}{\max(K,n-K)}$, and $M_{\rm mix}$ reaches $\eta$ once $J\delta\ge1-\frac{n(\eta-\varepsilon_m)}{\max(K,n-K)}$, with $\varepsilon_m=JK(n-K)\Phi(-g\nu)\delta+K(n-K)\Phi(-g\nu\sqrt J)$; as $m\to\infty$ the two requirements coincide. [013], Theorem 5 requires $J\ln(1+\delta)\ge\frac{8Ln}g\log\frac{2\binom nK}\eta$, and since $g\le2L$ its strategic term cannot be small when $J\delta\le1$ (it needs $J\ln(1+\delta)>4n$). $M_{\rm mix}$ and $M_{\rm vote}$ use each reviewer's own reviews, while [013], Theorem 5 pools all reviews; these constructions improve the strategic requirement only in their regime $J\delta\le1$, they do not make the construction's statistical term exact, and no dominance between pooled exponential selection and per-reviewer voting is proved.

### 3.4 Bounded signals: the statistical term

**Theorem 10 (Bernoulli statistical bound) [proved].** Bernoulli model with total budget $B$, $\frac\Delta2+\kappa\le\frac12$, $g\in(0,1)$ and $\mathcal C\supseteq\mathcal C^{\rm const}_\kappa$. Every mechanism, with or without incentive constraints, has worst-case error at least
$$\tfrac14\exp\Bigl(-\frac{B\,n\,k(g)}{K(n-K)}\Bigr),\qquad k(g)=\mathrm{KL}\bigl(\mathrm{Ber}(\tfrac{1+g}2)\,\|\,\mathrm{Ber}(\tfrac{1-g}2)\bigr)=g\ln\frac{1+g}{1-g}\le\frac{2g^2}{1-g^2}.$$
*Proof.* The proof of [013], Theorem 3(b), with qualities $\pm\Delta/2$ (success probabilities $\frac{1\pm g}2$, exchanged between the worlds) and per-observation divergence $k(g)$ in place of $g^2/(2\sigma^2)$; the divergence decomposition for adaptive sampling and the Bretagnolle–Huber inequality hold for any observation laws [Lattimore and Szepesvári 2020]. The bound on $k$ uses $\operatorname{artanh}g=\int_0^g\frac{du}{1-u^2}\le g/(1-g^2)$. $\square$

*Same-experiment comparison with [013], Theorem 5.* In the Bernoulli model the centred signals lie in $[-\frac12,\frac12]$. The statistical part of the proof of [013], Theorem 5(iii) goes through with the Azuma–Hoeffding inequality (only the martingale bound is used, although the noise law here depends on the mean): with $B/n$ reviews of each act, every average is within $\kappa+g/4$ of $\frac12+\theta_a$ except with probability $2n\,e^{-Bg^2/(8n)}$. So in one bounded experiment the displayed statistical exponent coefficients differ by at most the factor
$$\frac{n\,k(g)/(K(n-K))}{g^2/(8n)}\le\frac{16n^2}{K(n-K)(1-g^2)}.$$
This turns [013], Corollary 6, item 1 (a comparison across two experiments) into a within-experiment comparison of exponent coefficients; it is not an exact error ratio.

**Proposition 11 (two acts: exact unconstrained statistical term) [proved].** For $n=2$ with a per-pair cap $m$, the unconstrained minimax error is exactly $\frac12(1-\tau_B(Jm,g;\Delta,\kappa))$ in the Bernoulli model and $\Phi(-g\nu\sqrt J)$ in the Gaussian model. With an **even** total budget $B$ in the Gaussian model it is exactly $\Phi(-g\sqrt B/(2\sigma))$. For odd $B$ the corresponding lower bound remains valid but equality can fail: for $B=1$ and $\kappa=0$ the minimax error is $\frac12$.

*Proof.* Per-pair cap: the lower bound is the Bayes error of the pooled tables of the swap pair at the worst level; comparing pooled counts attains it by the dominance argument of Theorem 4. Even total budget: with $\bar\theta$ the common level of the swap pair, put $Y_t=X_t-\bar\theta$ if act 1 is reviewed at step $t$ and $Y_t=\bar\theta-X_t$ if act 2 is; then $Y_1,Y_2,\dots$ are i.i.d. $N(\pm g/2,\sigma^2)$ in the two environments whatever the mechanism does, and the transcript is a randomised function of $Y_1,\dots,Y_B$, so the Bayes error is at least $\frac12(1-\mathrm{TV})=\Phi(-g\sqrt B/(2\sigma))$; reviewing each act $B/2$ times and comparing sums attains it. $B=1$: put equal prior mass on the two orderings of qualities $M\pm\Delta/2$ with an independent common level $M\sim N(0,T^2)$; whichever act is reviewed, the observation is $N(\pm\Delta/2,T^2+\sigma^2)$ under the two orderings, so the Bayes error $\Phi(-\Delta/(2\sqrt{T^2+\sigma^2}))$ tends to $\frac12$ as $T\to\infty$, and a fair coin attains $\frac12$. $\square$

Theorem 10 is not exact at $n=2$; Proposition 11 is a separate pooled-testing result.

### 3.5 For which reading of incentives do these results hold

The dominant-strategy reading matters. For $J=1$ in the binary model of §4, averaging the incentive requirement over the reviewer's own signal changes the optimum (Proposition 15). Theorem 3, Theorem 4 and Theorem 8 use the ex-post reading of §2.2.

### 3.6 Exact and numerical checks

Scripts in `scripts/theory/mech/bounds/`: `xlp.py` (exact rational simplex with exact primal and dual certificate checks), `binary_lp.py`, `bic_table.py`, `two_act.py`, `kset_lp.py`.

- **Lemma 2 and Theorem 4, Bernoulli** [computed] (`two_act.py`, part 1). For the swap pair at level $t$, the exact optimum over all direct ex-post $\delta$-IC mechanisms (any map from the profile of binary tables to $[0,1]$; Bayes error) equals $\frac12(1-J\delta\tau_t)$ in all 24 cases computed: $(J,m)\in\{(1,1),(2,1),(3,1),(1,2)\}$, $(t,g)\in\{(0,\frac12),(\frac1{10},\frac12),(0,\frac15)\}$, $\delta\in\{\frac1{10},\frac14\}$. This checks the direct-mechanism LP at fixed levels, not the adaptive problem. On a grid of 21 admissible levels, $\tau_t$ is smallest at $t=0$ for $m\in\{2,3,5\}$ and $g\in\{\frac15,\frac12\}$, and constant in $t$ for $m=1$ (where $\tau_t=g$); that the minimum is always at $t=0$ is a [conjecture].
- **Theorem 8 and Proposition 9, noiseless** (`kset_lp.py`). The optimum equals $\frac{\max(K,n-K)}n(1-J\delta)$ in 21 exact cases [computed] ($(n,K,J)\in\{(3,1,1),(4,1,1),(4,2,1),(5,1,1),(3,2,1),(3,1,2),(4,3,1)\}$, $\delta\in\{\frac1{10},\frac15,\frac3{10}\}$) and 21 floating-point cases [float] ($(5,2,1),(4,1,2),(4,2,2),(5,2,2),(3,1,3),(6,2,1),(6,3,1)$), all within $10^{-8}$.
- **$M_{\rm vote}$, Gaussian** [simulated] (`two_act.py`, part 3; 400,000 replicates per row, seed 20261220; $\sigma=1$, $\Delta=1$, $\kappa=\frac14$). Under the worst constant biases the error matches the exact value within 1 SE (for example $J=3$, $m=1$, $\delta=\frac14$: $0.39631\pm0.00033$ against $0.39638$; $J=7$, $m=2$, $\delta=\frac17$: $0.30866\pm0.00028$ against $0.30854$). Under a bias that depends on the reviewer's previous observation the error is below the exact value (0.28157, 0.15528, 0.29339), as Theorem 4 requires.

**Table 3.** Second difference in the exact Gaussian two-act model (Corollary 6; closed form evaluated in floating point [float]; $\sigma=\Delta=1$; `two_act.py`, part 4).

| $J$ | $m$ | $\delta$ | $\kappa$ | $\mathrm{RT}=e_{11}-e_{01}$ | $\mathrm{OC}=e_{10}-e_{00}$ | second difference |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.1 | 0.25 | 0.01221 | 0.12209 | −0.10988 |
| 3 | 1 | 1/3 | 0.25 | 0.12209 | 0.15981 | −0.03772 |
| 3 | 4 | 1/3 | 0.25 | 0.16110 | 0.10318 | +0.05792 |
| 7 | 1 | 1/7 | 0.1 | 0.04605 | 0.03656 | +0.00950 |
| 7 | 1 | 1/7 | 0.25 | 0.12209 | 0.14410 | −0.02202 |
| 7 | 4 | 0.1 | 0.25 | 0.11277 | 0.03059 | +0.08218 |
| 15 | 4 | 1/15 | 0.25 | 0.16110 | 0.00308 | +0.15802 |

The belief term is 0 in every row (Corollary 6).

**Table 4.** Total budget, Corollary 7 [float] (`two_act.py`, part 5; $\sigma=1$, $g=\frac12$). Spread: $M_{\rm vote}$ with integer, as equal as possible, caps $m_j$, $\sum_j2m_j=B$.

| $J$ | $\delta$ | $B$ | lower bound | random dictator (upper) | spread $M_{\rm vote}$, caps $(m_j)$ |
|---|---|---|---|---|---|
| 3 | 1/4 | 14 | 0.19470 | 0.25609 | 0.34681, $(3,2,2)$ |
| 3 | 1/4 | 70 | 0.12616 | 0.13868 | 0.21029, $(12,12,11)$ |
| 7 | 1/7 | 14 | 0.09294 | 0.17479 | 0.36184, $(1,\dots,1)$ |
| 7 | 1/7 | 70 | 0.00155 | 0.01823 | 0.21460, $(5,\dots,5)$ |

## 4 Interim against dominant-strategy incentives: a binary model

This section answers open item 4 of [013] in one model. Scripts: `scripts/theory/mech/bounds/` (`binary_lp.py`, `bic_table.py`).

**Model.** $n=2$, $K=1$, uniform prior on which act is better. Reviewer $j$ observes one bit $s_j$ that points to the better act with probability $q\in(\frac12,1]$, independently given the state. A mechanism is any $f:\{0,1\}^J\to[0,1]$, the probability of selecting act 1. The error is the Bayes error under truthful reports; for the symmetric optima below it equals the worst-case error over the two states.

- *Dominant (ex-post) $\delta$-IC:* $|f(r)-f(r')|\le\delta$ whenever $r,r'$ differ in one coordinate.
- *Interim $\delta$-BIC (fixed prior):* for each $j$, own signal $s$ and report $1-s$, $\bigl|E[f(1-s,S_{-j})-f(s,S_{-j})\mid S_j=s]\bigr|\le\delta$, the others truthful (both stake signs; mixed deviations are averages). The expectation uses the posterior given the own signal only; this assumes that the stake carries no information about the state. This is a different requirement from ex-post IC, from the signal-averaged requirement of Proposition 15, and from IC conditional on a realised branch of the mechanism.

Let $W\sim\mathrm{Bin}(J,1-q)$ be the number of wrong signals and $\mathrm{clip}(x)=\min(1,\max(0,x))$. *Symmetrisation [proved]:* permutations of the reviewers and the map "flip all bits and exchange the states" preserve the objective and both constraint sets, and both problems are linear programs, so there is an optimal $f$ that depends only on $k=\sum_jr_j$ and satisfies $f(k)+f(J-k)=1$.

**Proposition 12 (dominant strategies) [proved].** $\mathrm{err}^*_{\rm DS}=E\,\mathrm{clip}\bigl(\frac12+\delta(W-\frac J2)\bigr)$. For $J\delta\le1$ no clipping occurs and $\mathrm{err}^*_{\rm DS}=\frac12\bigl(1-J\delta(2q-1)\bigr)$, which is the form of Theorem 4 with $\tau=2q-1$.

*Proof.* With symmetric $f$ the error is $E_0f(W)$ when act 0 is better, which equals $\sum_{k<J/2}(p_0(k)-p_0(J-k))f(k)+\mathrm{const}$, where $p_0$ is the law of $W$ and $p_0(k)/p_0(J-k)=(\frac{1-q}q)^{2k-J}>1$ for $k<J/2$ and $q<1$. So each $f(k)$, $k<J/2$, should be as small as possible. Symmetry gives $f(J/2)=\frac12$ ($J$ even) or $f(\frac{J-1}2)\ge\frac{1-\delta}2$ ($J$ odd), and the Lipschitz chain gives $f(k)\ge\max(0,\frac12-\delta(\frac J2-k))$. The ramp $f(k)=\mathrm{clip}(\frac12+\delta(k-\frac J2))$ meets these bounds with equality and is feasible. For $q=1$ only $k=0$ has positive probability when act 0 is better, and the same chain gives $f(0)\ge\max(0,\frac12-\frac{J\delta}2)$, attained by the ramp. $\square$

**Proposition 13 (interim) [proved].** Let $w(i)=\binom{J-1}i\bigl[(1-q)^iq^{J-i}+q^i(1-q)^{J-i}\bigr]$, $i=0,\dots,J-1$, the law of the number of 1-reports among the others given $s_j=0$ (and $w(-1)=w(J)=0$). For symmetric $f$ both interim constraints reduce to
$$\Bigl|\sum_{i=0}^{J-1}w(i)\bigl(f(i+1)-f(i)\bigr)\Bigr|\le\delta .$$
Write $y_k=f(k)$ for $k<J/2$. Then $\mathrm{err}^*_{\rm BIC}=\mathrm{err}_{\rm maj}+\min\{\sum_{k<J/2}a_ky_k:\ \sum_{k<J/2}b_ky_k\ge\pi_J-\delta,\ 0\le y_k\le1\}$, where $\mathrm{err}_{\rm maj}$ is the error of majority (ties split), $a_k=p_0(k)-p_0(J-k)$, $b_k=(w(k)-w(k-1))+(w(J-k-1)-w(J-k))$, and the pivot probability is
$$\pi_J=w\bigl(\tfrac{J-1}2\bigr)=\binom{J-1}{\frac{J-1}2}\bigl(q(1-q)\bigr)^{\frac{J-1}2}\ (J\text{ odd}),\qquad\pi_J=\tfrac12\bigl(w(\tfrac J2-1)+w(\tfrac J2)\bigr)\ (J\text{ even}).$$
For $q<1$ the minimum is a fractional knapsack: fill the $y_k$ with $b_k>0$ in increasing order of $a_k/b_k$. For $q=1$, $\pi_1=1$, $\pi_2=\frac12$ and $\pi_J=0$ for $J\ge3$, and the optimum is $\max(0,\frac12(1-J\delta))$ for $J\le2$ and 0 for $J\ge3$. In particular (i) majority is $\delta$-BIC, and then optimal, if and only if $\delta\ge\pi_J$; (ii) for $J\le2$ the interim and dominant-strategy optima coincide.

*Proof.* For a reviewer with $s_j=0$ and the others truthful, the number of 1-reports among the others has law $w$, and the gain of reporting 1 for the stake "act 1 selected" is $\sum_iw(i)(f(i+1)-f(i))$; the other stake gives its negative. For $s_j=1$ the law is $w(J-1-i)$ and, by $f(k)+f(J-k)=1$, the gain is the same sum. Summation by parts and $f(J-k)=1-y_k$ give the value $\pi_J$ at $y=0$ and slope $-b_k$ in $y_k$. The objective is $\mathrm{err}_{\rm maj}+\sum a_ky_k$ as in Proposition 12. For $q<1$, $a_k>0$ and $y=0$ is optimal without the constraint, so only the side $\pi_J-\sum b_ky_k\le\delta$ can bind; a linear program with one constraint and box bounds is solved by the greedy rule, and it is feasible because $f\equiv\frac12$ gives value 0. For $q=1$ only $a_0=1$ is nonzero, with $b_0=2$ for $J=1$ and $b_0=1$ for $J=2$. (ii) For $J=1$ both constraints read $|f(1)-f(0)|\le\delta$; for $J=2$ symmetry forces $f(1)=\frac12$ and the interim sum is $\frac12-f(0)$, the dominant-strategy constraint. $\square$

**Proposition 14 (no information-free interim counterpart of [013], Theorem 4) [proved].** If $J\ge3$ and $q=1$, majority is 0-BIC and has error 0. For odd $J$, $\pi_J\le(4q(1-q))^{(J-1)/2}$, so for every fixed $\delta>0$ and $q>\frac12$ the interim optimum equals the unconstrained optimum for all large odd $J$. The dominant-strategy optimum is $\frac12(1-J\delta(2q-1))$ for $J\delta\le1$, and it equals the unconstrained optimum if and only if $\delta\ge\delta_{\rm DS}$, where $\delta_{\rm DS}=1$ for odd $J$ and $\frac12$ for even $J$ when $\frac12<q<1$, and $\delta_{\rm DS}=1/J$ when $q=1$.

*Proof.* The first two claims follow from Proposition 13 and $\binom{2h}h\le4^h$. For $\frac12<q<1$ every profile has positive probability and the unconstrained symmetric optimum is unique: $f(k)=0$ for $k<J/2$, $1$ for $k>J/2$, and $\frac12$ at $k=J/2$ for even $J$. By symmetrisation the dominant-strategy optimum equals the unconstrained one if and only if this rule is $\delta$-Lipschitz: its largest jump is 1 for odd $J$ and $\frac12$ for even $J$. For $q=1$, Proposition 12 gives $\max(0,\frac12(1-J\delta))$, which is 0 if and only if $\delta\ge1/J$. Exact LP checks [computed]: $J=2$ and $J=4$ at $q=\frac34$, $\delta=\frac12$ reach the unconstrained values $\frac14$ and $\frac5{32}$; $J=4$, $\delta=\frac{49}{100}$ and $J=3$, $\delta=\frac{99}{100}$ do not; at $q=1$, $J=3$, $\delta=\frac13$ and $J=4$, $\delta=\frac14$ give 0. $\square$

So in this model the interim cost of incentives is governed by $\pi_J$, which falls exponentially in $J$ and as signals become more informative, while for $J\delta\le1$ the dominant-strategy error is linear in $J\delta$ and in the per-reviewer total-variation distance, and the dominant-strategy cost vanishes only at $\delta_{\rm DS}$. This answers open item 4 of [013] for the binary model with a fixed prior only.

*Observation [computed].* For $J\le25$, $q\in\{\frac35,\frac34,\frac9{10}\}$ and $\delta\in\{\frac1{100},\frac1{20},\frac1{10},\frac14\}$, whenever the constraint binds the knapsack fills $y_0,y_1,\dots$ in this order: the optimal symmetric interim mechanism is majority except at the most lopsided report counts, where it selects the minority act with some probability or with probability 1. For $J\ge3$ and a binding constraint this rule is not monotone; for $J\le2$, or when the constraint does not bind, the optimum is monotone. Whether the order holds for all $J,q,\delta$ is not proved. For $J>6$ these values are exact evaluations of the closed form of Proposition 13, not re-solved linear programs.

**Proposition 15 (the ex-post reading matters) [proved].** For $J=1$, if the incentive requirement is averaged over the reviewer's own signal (expected gain at most $\delta$ given the state), the optimal error is $\frac12\bigl(1-(2q-1)\min(1,\delta/q)\bigr)$. For $0<\delta<q<1$ this is smaller than the ex-post value $\frac12(1-\delta(2q-1))$; at $q=\frac34$, $\delta=\frac1{10}$ the two values are $\frac7{15}$ and $\frac{19}{40}$. The hybrid argument of [013], Theorem 4 still goes through under this averaged dominant-strategy reading if its other quantifiers and its admissibility assumption are kept; this is not a statement about interim BIC.

*Proof.* With $f(0)=x\le y=f(1)$ and act 0 better, the deviations "always report 1", "flip" and "always report 0" have expected gains $q(y-x)$, $(2q-1)(y-x)$ and $-(1-q)(y-x)$ for the stake "act 1 selected"; the other state and stake are symmetric. The error is $\frac12(1-(2q-1)(y-x))$, minimised by $y-x=\min(1,\delta/q)$. $\square$

**Table 5.** Binary signals, $n=2$: exact optimum over all $f$ (not only symmetric) against the closed forms [computed] (`binary_lp.py`; exact simplex in rational arithmetic, each optimum certified by a feasible primal and a feasible dual with equal value). Grid: $J=1,\dots,6$; $q\in\{\frac23,\frac34,\frac9{10}\}$; $\delta\in\{\frac1{20},\frac1{10},\frac16,\frac14,\frac13,\frac12\}$; three modes; 234 linear programs, 0 mismatches. Selected rows:

| $J$ | $q$ | $\delta$ | unconstrained | interim (BIC) | dominant (DS) |
|---|---|---|---|---|---|
| 1 | 3/4 | 1/10 | 1/4 | 19/40 | 19/40 |
| 2 | 3/4 | 1/4 | 1/4 | 3/8 | 3/8 |
| 3 | 3/4 | 1/10 | 5/32 | 67/200 = 0.3350 | 17/40 = 0.4250 |
| 3 | 9/10 | 1/4 | 7/250 | 7/250 | 1/5 |
| 5 | 3/4 | 1/10 | 53/512 = 0.1035 | 38/205 = 0.1854 | 3/8 = 0.3750 |
| 6 | 3/4 | 1/10 | 53/512 = 0.1035 | 781/4880 = 0.1600 | 7/20 = 0.3500 |

**Table 6.** Interim against dominant strategies for larger $J$ ($q=\frac34$; `bic_table.py`) [computed: exact evaluation of the proved closed forms of Propositions 12 and 13; compared with full certified linear programs only for $J\le6$ (Table 5); four-decimal rounding].

| $J$ | $\pi_J$ | unconstrained | BIC, $\delta=\frac1{20}$ | DS, $\delta=\frac1{20}$ | BIC, $\delta=\frac1{10}$ | DS, $\delta=\frac1{10}$ |
|---|---|---|---|---|---|---|
| 3 | 0.3750 | 0.1563 | 0.3675 | 0.4625 | 0.3350 | 0.4250 |
| 5 | 0.2109 | 0.1035 | 0.2223 | 0.4375 | 0.1854 | 0.3750 |
| 7 | 0.1318 | 0.0706 | 0.1318 | 0.4125 | 0.0944 | 0.3250 |
| 9 | 0.0865 | 0.0489 | 0.0763 | 0.3875 | 0.0489 | 0.2750 |
| 15 | 0.0280 | 0.0173 | 0.0173 | 0.3125 | 0.0173 | 0.1462 |
| 25 | 0.0051 | 0.0034 | 0.0034 | 0.1887 | 0.0034 | 0.0402 |

## 5 The sign of the overlap in M4

Scripts: `scripts/theory/mech/` (`phase.py`, `phase_closed.py`, `phase_exact.py`, `phase_ri.py`, `phase_small.py`, `low_rect.py`; they import `mech4.py`, `exact.py` and `certify.py` of [013]). Model properties only.

### 5.1 Setting

Model M4 of [013], §3.1 (four acts, one weak act at a uniformly random position, one strategic judge who sees the acts in running order and reports four bits), with base probabilities $p$ (strong act) and $1-p$ (weak act), $p>\frac12$, $\varepsilon=1/10$, and three classes: R0 (no re-review), report-independent and general (one honest, context-free re-review whose target does not, or may, depend on the report). The error is the Bayes error under truthful reporting with a uniform prior on the weak act's position, in the worst case over the family; (F) and (I) are imposed under each model separately; (I) is interim $\delta$-BIC for the 8 stake types. Order families, each containing $c_0$:

- *contrast* $\{c_0,c_\kappa\}$: a strong act right after the weak one gets $+\kappa$, the weak act right after a strong one $-\kappa$ ([013]'s $c_1$ is $c_{1/4}$);
- *weak assimilation* $\{c_0,c_{-\kappa}\}$: the same with the signs reversed;
- *symmetric* $\{c_0,c_\kappa,c_{-\kappa}\}$;
- *low start* $\{c_0,\ell_\kappa\}$: the first position's probability is lowered by $\kappa$.

By (2.1) the sign of the second difference is a race between $\mathrm{BT}+\mathrm{RT}$ and $\mathrm{OC}$.

### 5.2 No re-review

**Proposition 16 (the incentive constraint is a box) [proved].** In class R0, with 0/1 stake types, interim $\delta$-BIC under an order model $c$ holds if and only if $|x(r',a)-x(s,a)|\le\delta$ for every act $a$, every report $r'$ and every $s$ with $P_c(s)>0$, where $x(r,a)$ is the probability of dropping $a$ after report $r$.

*Proof.* The drop probability after report $r$ is $x(r,a)$, whatever $\theta$. The gain of type "drop $a$" with signal $s$ from reporting $r'$, times $P_c(s)$, is $\sum_\theta P_c(\theta,s)(x(r',a)-x(s,a))=P_c(s)(x(r',a)-x(s,a))$; type "keep $a$" gives the negative. Divide by $P_c(s)>0$. $\square$

**Corollary 17 [proved].** In class R0, if every model in $\mathcal C$ gives positive probability to the same set of reports, the incentive constraints coincide under all models, so $\mathrm{BT}=0$ for every $p,\kappa,\varepsilon,\delta$, and the second difference equals $\mathrm{RT}-\mathrm{OC}$. This does not use the form of the order effect, although the posteriors differ.

**Proposition 18 (closed forms under $c_0$, class R0) [proved].** Let $p\in(\frac12,1)$. For a report with $i$ zeros, the likelihood of the weak act being at $a$ is $u_i=p^{5-i}(1-p)^{i-1}$ if $r_a=0$ and $v_i=p^{3-i}(1-p)^{i+1}$ if $r_a=1$. Let $h_j$ be the sum over the 16 reports of the $j$-th largest of the four likelihoods:
$$h_1=p(2p^2+p+1),\quad h_2=p(1-p)(6p+1),\quad h_3=p(1-p)(7-6p),\quad h_4=(1-p)(2p^2-5p+4),$$
with $h_1+h_2+h_3+h_4=4$. Then $e_{00}=1-\frac{h_1}4=\frac{(1-p)(2p^2+3p+4)}4$, and for $0<\delta\le\frac12$
$$e_{01}=\frac34-\frac\delta4\bigl[(h_1-1)+(h_2-1)^+\bigr],\qquad(h_2-1)^+>0\iff p<p^*=\tfrac{1+\sqrt{13}}6\approx0.767592.$$
In general, for $\delta>0$, $e_{01}=\frac34-\frac14\max_{0\le k\le\min(4,1/\delta)}\delta(H_k-k)$, where $H_k$ is the piecewise-linear interpolation of $H_j=h_1+\dots+h_j$ ($H_0=0$); at $\delta=0$, $e_{01}=\frac34$. Neither value depends on $\varepsilon$.

*Proof.* Under $c_0$ the problem is invariant under relabelling the positions (acting on reports and acts together), so averaging an optimal mechanism over the 24 relabellings gives an optimal symmetric one; a symmetric mechanism gives every position the same pass probabilities, so (F) does not bind. By Proposition 16 the feasible set is $\{x(r,\cdot)\text{ a distribution},\ \max_rx(r,a)-\min_rx(r,a)\le\delta\}$. For symmetric $x$, $x_{\min}=\min_rx(r,a)$ does not depend on $a$; write $x(r,a)=x_{\min}+\delta t(r,a)$ with $t\in[0,1]$ and row sums $k=(1-4x_{\min})/\delta$. Conversely every $x_{\min}\ge0$ and $t\in[0,1]$ with row sums $k$ satisfies (I). Since $\sum_rP_a(r)=1$, the success probability is $\frac{1-k\delta}4+\frac\delta4\sum_{r,a}P_a(r)t(r,a)$. For fixed $k$ the sum is largest when each row puts weight on its $k$ largest likelihoods (fractionally), which gives $H_k$; splitting the remaining weight equally among tied acts makes the maximiser commute with relabelling (because $P_{\pi a}(\pi r)=P_a(r)$ under $c_0$), so it is symmetric and satisfies (F). With $p>\frac12$, $u_i>v_i$, so the $j$-th largest likelihood of a report with $i$ zeros is $u_i$ if $j\le i$ and $v_i$ otherwise; summing with multiplicities $\binom4i$ gives the $h_j$. The objective $\frac14+\frac\delta4(H_k-k)$ is concave and piecewise linear in $k$ with slopes $\frac\delta4(h_j-1)$, and $k\le1/\delta$. Now $h_1-1=(2p-1)(p^2+p+1)>0$, $h_2-1=-(2p-1)(3p^2-p-1)$ is positive exactly for $p<p^*$, and $h_3<1$. So for $0<\delta\le\frac12$ the maximum is at $k=1+\mathbf 1\{p<p^*\}$. At $\delta=0$, (I) forces $x(\cdot,a)$ constant, so the success probability is $\frac14$. For $\delta\ge1$, (I) is vacuous; with $k\le1/\delta\le1$ and $H_k=kh_1$ on $[0,1]$ the maximum is at $k=1/\delta$, which gives $e_{00}=1-h_1/4$. $\square$

The formulas agree to the displayed digits with all nine floating-point grid values $p\in\{2/3,3/4,4/5\}$, $\delta\in\{1/10,1/4,1/2\}$. For $p=3/4$: $e_{00}=59/128$, and $e_{01}=173/256$ at $\delta=1/4$, the values of [013], Table 1.

**Proposition 19 (R0: nonpositive second difference for informative signals) [proved].** Let $p\ge p^*$, $\delta\ge0$, and let $\mathcal C\ni c_0$ be any finite family of order models. In class R0, $e_{11}-e_{10}-e_{01}+e_{00}\le0$.

*Proof.* For $\delta\ge1$ the second difference is 0. Let $0\le\delta<1$. For $p\ge p^*$, $h_2\le1$, so in Proposition 18 the maximum is at $k=\min(1,1/\delta)=1$ and $e_{01}=(1-\delta)\frac34+\delta e_{00}$ (also at $\delta=0$). Let $x^*$ attain $e_{10}$ and let $\bar u$ drop each act with probability $\frac14$ whatever the report. The mixture $z=\delta x^*+(1-\delta)\bar u$ varies by at most $\delta$ in each coordinate, so it satisfies (I) under every model by Proposition 16; its pass-probability differences are $\delta$ times those of $x^*$, so (F) holds; and its error under each model is at most $(1-\delta)\frac34+\delta e_{10}$. Hence $e_{11}\le(1-\delta)\frac34+\delta e_{10}$ and the second difference is at most $-(1-\delta)(e_{10}-e_{00})\le0$. $\square$

This argument was supplied in referee report ANS-300 and checked here. For $\frac12<p<p^*$ the $c_0$ optimum uses two likelihood ranks and lies below the mixture line, so the argument does not apply; the analogous two-rank construction needs a lower bound on second-choice likelihood mass under every model that we could not establish. On the grids, all 72 R0 cells with $p<p^*$ (four families, $p\in\{2/3,3/4\}$) have a nonpositive second difference [float].

### 5.3 Phase tables

Grid [float]: $p\in\{2/3,3/4,4/5\}$, $\kappa=t(1-p)$ with $t\in\{1/4,1/2,1\}$, $\delta\in\{1/10,1/4,1/2\}$; 27 cells per family and class, each with five linear programs (`out_phase_tables.md`). "0" means $|\cdot|<10^{-7}$.

**Table 7.** Second difference by family and class [float].

| family | class | $+$ / $0$ / $-$ (of 27) | range | $\mathrm{BT}$ | $\mathrm{OC}$ |
|---|---|---|---|---|---|
| contrast | R0 | 0 / 21 / 6 | $[-0.0086,0]$ | 0 | $[0,0.0086]$ |
| contrast | report-independent | 24 / 0 / 3 | $[-0.0036,+0.0062]$ | $[0.0001,0.0062]$ | $[0,0.0046]$ |
| contrast | general | 27 / 0 / 0 | $[+0.0029,+0.0258]$ | $[0.0029,0.0258]$ | $[0,0.0064]$ |
| symmetric | R0 | 0 / 0 / 27 | $[-0.129,-0.012]$ | 0 | $[0.020,0.135]$ |
| symmetric | report-independent | 0 / 0 / 27 | $[-0.077,-0.011]$ | $[0.0002,0.0078]$ | $[0.021,0.084]$ |
| symmetric | general | 0 / 0 / 27 | $[-0.091,-0.012]$ | $[0.0026,0.0223]$ | $[0.027,0.105]$ |
| low start | R0 | 0 / 0 / 27 | $[-0.0070,-0.0014]$ | 0 | $[0.0014,0.0070]$ |
| low start | report-independent | 18 / 9 / 0 | $[0,+0.0010]$ | $[0,0.0010]$ | 0 |
| low start | general | 27 / 0 / 0 | $[+0.0003,+0.0066]$ | $[0.0003,0.0071]$ | $[0,0.0011]$ |
| weak assimilation | R0 | 0 / 0 / 27 | $[-0.117,-0.010]$ | 0 | $[0.018,0.124]$ |
| weak assimilation | report-independent | 0 / 0 / 27 | $[-0.071,-0.013]$ | $[0,0.0026]$ | $[0.021,0.077]$ |
| weak assimilation | general | 0 / 0 / 27 | $[-0.097,-0.019]$ | $[0,0.0093]$ | $[0.027,0.099]$ |

Where the sign changes:

- *Contrast.* All negative cells have $\kappa=1-p$ (the largest $\kappa$, where some first-pass bits become deterministic): $p\in\{2/3,3/4\}$ in class R0 and $p=2/3$ in the report-independent class. In all cells with $\kappa<1-p$, $\mathrm{OC}=0$ in every class and the sign is that of $\mathrm{BT}\ge0$. In the cells with $\kappa=1-p$, $\mathrm{OC}>0$ in all classes at $p=2/3$ and in class R0 at $p=3/4$; the general class is still positive there (for example $p=2/3$, $\kappa=1/3$, $\delta=1/4$: $\mathrm{OC}\approx0.0064$, second difference $\approx+0.0071$).
- *Symmetric and weak assimilation.* Negative in every cell and class. The order cost is large and, with a re-review, $\mathrm{BT}$ is positive but smaller. In two weak-assimilation cells with a re-review ($p=4/5$, $\kappa=1/20$, $\delta=1/2$, report-independent and general) $\mathrm{BT}$ is 0 to solver precision although (I) binds; these are not certified.
- *Low start.* Class R0 is negative ($\mathrm{OC}>0$, $\mathrm{BT}=0$); with a re-review the order cost disappears or nearly so, and the sign follows $\mathrm{BT}\ge0$. [013], §3.3 reported values of either sign for this family at $R=1$; its negative values occur at $\kappa=1/4$ with $\varepsilon\in\{0,1/20\}$, outside this grid.
- In class R0 the second difference does not depend on $\delta$ for contrast and low start ($\mathrm{RT}=0$, so it equals $-\mathrm{OC}$).

**Table 8.** Representative cells [computed] (`phase_exact.py`).

| cell | second difference | $\mathrm{BT}$ | $\mathrm{RT}$ | $\mathrm{OC}$ |
|---|---|---|---|---|
| contrast, $p=2/3$, $\kappa=1/3$, $\delta=1/4$, report-independent | $-6812041/3320488080=-0.002052$ | $2671/1061424$ | 0 | $250019/54733320$ |
| low start, $p=4/5$, $\kappa=1/10$, $\delta=1/4$, report-independent | 0 | 0 | 0 | 0 |
| low start, $p=4/5$, $\kappa=1/10$, $\delta=1/4$, general | $+0.002095$ | $=$ second difference | 0 | 0 |
| symmetric, $p=3/4$, $\kappa=1/4$, $\delta=1/4$, general | $-0.081799$ | $+0.022246$ | $+0.000903$ | $330457/3148800=0.104947$ |
| low start, $p=3/4$, $\kappa=1/8$, $\delta=1/4$, R0 | $-9/2560$ | 0 | 0 | $9/2560$ |

With the certified main instance of [013] (contrast, $p=3/4$, $\kappa=1/4$, $\delta=1/4$: R0 $-1/240$, report-independent $+32893/12925440$, general $+0.018052$), these are certified examples of each sign listed above. They do not locate the phase boundaries.

**Small $\kappa$ [computed] (`phase_small.py`).** $p=3/4$, $\varepsilon=1/10$, $\delta=1/4$, $\kappa=2^{-j}$ for $j=2,\dots,8$; all values exact with primal = dual, except two points marked † (exact reconstruction failed at $\kappa=1/256$; floating point).

**Table 9.** Second difference as $\kappa\to0$.

| family | class | $\kappa=1/4$ | $1/16$ | $1/64$ | $1/256$ | as $\kappa\to0$ |
|---|---|---|---|---|---|---|
| contrast | R0 | $-1/240$ | 0 | 0 | 0 | exactly 0 for $\kappa\le1/8$ |
| contrast | report-independent | $+0.002545$ | $+0.000563$ | $+0.000137$ | $+0.000034$† | positive, $\approx0.0087\,\kappa$ |
| contrast | general | $+0.018052$ | $+0.006006$ | $+0.001649$ | $+0.000419$ | positive, $\approx0.107\,\kappa$ |
| weak assimilation | R0 | $-0.107028$ | $-0.016306$ | $-0.003854$ | $-0.000953$ | negative, $\approx-0.244\,\kappa$ |
| weak assimilation | report-independent | $-0.061865$ | $-0.021982$ | $-0.005377$ | $-0.001338$ | negative, $\approx-0.342\,\kappa$ |
| weak assimilation | general | $-0.088776$ | $-0.032126$ | $-0.007882$ | $-0.001852$ | negative, $\approx-0.47\,\kappa$ |
| symmetric | R0 | $-0.117060$ | $-0.019548$ | $-0.004048$ | $-0.000965$ | negative, $\approx-0.247\,\kappa$ |
| symmetric | report-independent | $-0.065738$ | $-0.021444$ | $-0.005199$ | $-0.001292$† | negative, $\approx-0.33\,\kappa$ |
| symmetric | general | $-0.081799$ | $-0.026934$ | $-0.006196$ | $-0.001390$ | negative, $\approx-0.36\,\kappa$ |

Halving $\kappa$ halves the second difference at the smallest steps in every nonzero series ($\log_2$ of successive ratios $0.99$–$1.09$ at the last two steps), so within this range it vanishes to first order in $\kappa$; the slopes are the last value divided by $\kappa$. This is read off seven points per series, not proved; the exact values are piecewise rational in $\kappa$.

Which term sets the sign as $\kappa\to0$ (same computations): for contrast, $\mathrm{OC}$ is exactly 0 for $\kappa\le1/8$ in all three classes, and the second difference equals $\mathrm{BT}$, first order in $\kappa$ and positive with a re-review (0 without). For weak assimilation and the symmetric family, $\mathrm{OC}$ is first order and dominates; $\mathrm{BT}$ is smaller (for weak assimilation of higher order: in the general class $\approx4.7\times10^{-10}$ at $\kappa=1/256$; for the symmetric family it stays first order, $\approx0.12\kappa$ in the general class, carried by the contrast member). The robustness term in the general class decreases more slowly than $\kappa$ over this range ($0.00025$ at $\kappa=1/256$); its order is not determined.

[heuristic] Contrast moves the first-pass evidence in the direction that already identifies the weak act, so a rule tuned to $c_0$ loses nothing under it; assimilation moves the evidence the other way, which costs the designer even without (I). Not proved.

### 5.4 When is the belief term zero?

**Proposition 20 (sufficient condition) [proved].** Let the re-review law not depend on the order model (as in M4). Suppose that for every $c\in\mathcal C$ the first-pass reports with positive probability are the same as under $c_0$, and $P_c(\theta\mid s)=P_{c_0}(\theta\mid s)$ for every such $s$. Then $\mathrm{BT}=0$ in every class.

*Proof.* For stake types the interim constraint at signal $s$ under $c$ is $\sum_\theta P_c(\theta,s)[\cdots]\le\delta P_c(s)$, where the bracket depends on $\theta$ only through the mechanism and the re-review law. Dividing by $P_c(s)$ gives the constraint under $c_0$, so the constraint sets coincide. $\square$

So $\mathrm{BT}>0$ requires that, for some report, the supports or the posteriors differ between some model and $c_0$, and (Corollary 17) that the decision use information beyond the report.

**Example 21 (the converse fails) [computed].** "$\mathrm{BT}>0$ if and only if the posteriors differ and (I) binds" is false; the implication from right to left fails in two certified instances.

1. M4 main instance, class R0: the posteriors differ for all 16 reports, (I) binds ($e_{01}=173/256>e_{00}=59/128$), and $\mathrm{BT}=0$ (Corollary 17; [013], Table 1).
2. Low start, $p=4/5$, $\kappa=1/10$, $\delta=1/4$, report-independent class: the posteriors differ for all 16 reports, (I) binds ($e_{01}=18423/36500>e_{00}=969/3125$), and $e_{11}=E(\mathcal C,\{c_0\})=e_{01}=18423/36500$. The report is not ignored: the best mechanism that ignores the report altogether has error $3/5$, larger than $e_{01}\approx0.5047$ (certificates `out_phase_cert_low_p4o5_k1o10_d1o4_ri_*.json`).

**Proposition 22 (low start, report-independent class, $p=4/5$) [proved, with exactly computed ingredients].** Let $p=4/5$, $\varepsilon=1/10$, $\mathcal C_\kappa=\{c_0,\ell_\kappa\}$, report-independent class. For $0\le\kappa\le1/5$ and $0\le\delta\le1/2$,
$$e_{01}=E(\mathcal C_\kappa,\{c_0\})=e_{11}=\frac35-\frac{3477}{9125}\,\delta .$$
*Proof.* *Lower bound.* The certified $c_0$ dual vector for $e_{01}$ at $\delta=1/4$ stays dual feasible for every $\delta$ ($\delta$ enters only the right-hand sides of the (I) rows), and its objective is $\frac35-\frac{3477}{9125}\delta$. *Upper bound at $\delta=1/2$.* The exact robust optimum for $\{c_0,\ell_{1/5}\}$ is $7473/18250$, and its mechanism, re-evaluated exactly under $c_0$ and under $\ell_{1/5}$, is feasible with this error under both. For a fixed mechanism every first-pass likelihood under $\ell_\kappa$ is affine in $\kappa$, so the error, the (F) differences and the unnormalised (I) inequalities are affine in $\kappa$, and the mechanism is feasible with error at most $7473/18250$ for every $\kappa\in[0,1/5]$. *Upper bound at $\delta=0$.* Re-review a uniformly chosen act; after bit 0 drop it, after bit 1 drop a uniformly chosen other act. This ignores the report, is symmetric, and has error $\frac35$ under every model. *Interpolation.* Mix the two with weight $2\delta$ on the $\delta=1/2$ mechanism. Since $e_{01}\le E(\mathcal C_\kappa,\{c_0\})\le e_{11}$, all three equal the bound. $\square$

The result and its construction were supplied in referee report ANS-300 and recomputed with our own linear programs (`low_rect.py`). The zeros come from a common optimal mechanism that also satisfies the extra constraints; equal posteriors are not needed. Nothing here says that $p=4/5$ is a threshold. In the original grid, $\mathrm{BT}>0$ in every cell with a re-review except the 9 low-start report-independent cells with $p=4/5$, which Proposition 22 covers.

## 6 A strategic re-reviewer: the finite model M4s

This section addresses open item 3 of [013] in a finite model. [computed] values come from `s_exact.py` with certificates `out_s_cert_*.json`; [float] values are floating-point linear-program values (HiGHS), not certified (`s_scan1.py`–`s_scan4.py`, `s_scan1b.py`). Scripts: `scripts/theory/mech/` (they import `mech4.py`, `mech4s.py`, `exact.py`, `certify.py`). Model properties only.

### 6.1 Model

M4s keeps the first pass of M4 at the main instance ($p=3/4$, contrast family $\{c_0,c_1\}$ with $\kappa=1/4$, $\varepsilon=1/10$, $\delta=1/4$): one strategic judge A reports $r\in\{0,1\}^4$; error, (F) and (I) as in §5.1. After the report the mechanism may stop or request a re-review of an act $u$ ($R=1$); with $R=2$ it may then request a re-review of an act $v$, judged against $u$ under $c_1$ (size $\kappa_2$, as in M4c). The re-reviewer observes a bit and **reports** a bit; the mechanism sees only reports. Each view draws fresh noise: given $\theta$, the order model and everything observed so far, the next bit's law is determined by the act viewed and its context. (The realised bits are not conditionally independent given $\theta$ alone, because later requests depend on earlier reports.)

**Who re-reviews.**

- *Honest* (baseline, as in M4 and M4c).
- *Separate:* a different strategic reviewer, B, who sees only the requests addressed to it and its own bits, not $r$ and not the first pass. Requests carry information about $r$, and hence about $\theta$.
- *Same judge* ($R=1$ only): A re-reviews, knowing its first-pass bits $s$ and its report. Under $c_1$ the re-review of $u$ is judged against the last act of the first pass: $+\kappa_1$ for a strong act after a weak one, $-\kappa_1$ for a weak act after a strong one, nothing if $u$ is that act. Since the mechanism chooses $u$ from the report, A's report changes the context of A's own later view; this is the closest of the three to the channel "misreport → which act is re-reviewed → context of that review".

**Utilities.** Every strategic agent has one of 8 types $(a,\pm)$, with utility over the dropped act $d$
$$U_{a,\pm}(d,\theta)=(1-\lambda)\,[\mathbf 1\{d=a\}\ \text{or}\ \mathbf 1\{d\ne a\}]+\lambda\,\mathbf 1\{d=\theta\},$$
plus, for each re-review report, a bonus $\mu$ if the reported bit equals the indicator that the re-reviewed act is strong; $0\le\lambda\le1$, $\mu\ge0$, the same $\lambda$ for both agents. With $\lambda=\mu=0$ these are the 0/1 stake types of M4. A type carries no information about $\theta$; the true quality and the bonus are revealed to nobody before all reports are made, and no reviewer observes the mechanism's randomisation or any message other than those listed. With $\lambda=\mu=0$ a re-reviewer's preferred report does not depend on its bit, so approximate IC can only limit how much the decision responds to that report ([013], §5.4).

**Incentive constraints** (interim $\delta$-BIC under each order model; gains multiplied by the probability of the information set). A's first report (honest and separate cases): every type, signal, misreport, with the re-reviewer truthful. Separate B: at every information set $(u,b_1)$, every type and every deviation consisting of a first report and, for $R=2$, a continuation map; and at every second-stage information set reached after a truthful first report, a one-report deviation. Same judge: at every first-pass signal, every type and every deviation consisting of a report and a continuation map; and at every on-path re-review information set, a one-report deviation.

**Proposition 23 (linear-programming form) [proved].** For each case the minimal error is the optimum of a finite linear program in joint weights indexed by reported bits, with the normalisation and consistency equations of M4c ([013], §5.1), and with each incentive constraint written with one epigraph variable per (information set, report) pair of the continuation.

*Proof.* Completeness of the joint weights is the proof of [013], §5.1 with reported bits in place of observed bits. The probability of an information set of B, for example $(u,b_1)$, is $\sum_{\theta,r}\pi(\theta)P(r\mid\theta)P(b_1\mid\theta,u)\,p_{ru}$ with $p_{ru}$ the linear request mass, so "gain $\le\delta\cdot$probability" is linear. For a fixed information set, the deviating agent's choices at distinct later information sets enter the gain additively, each through terms that depend only on the report chosen there; so the maximal gain over continuation maps is a sum of maxima of two linear forms, and "maximal gain $\le$ bound" holds if and only if there are variables $w\ge$ each of the two forms with $\sum w\le$ bound. Mixed deviations add nothing. $\square$

The honest case at $\lambda=0$ agrees numerically with the certified values of M4 ($R=1$) and of M4c class A ($R=2$) (`s_test.py`; a floating-point comparison). Same-judge programs have 33,349 variables and 71,746 inequality rows; separate-B programs with $R=2$ have 6,725 variables.

### 6.2 Is the overlap larger with a strategic re-reviewer?

**Table 10.** $R=1$, no re-review context. $e_{00}=e_{10}=179/512$ in every row (exact), so the second difference is $e_{11}-e_{01}$. $\mathrm{RT}=0$ in every row except the last, where the floating-point values give $E(\mathcal C,\{c_0\})\approx0.369038$, $\mathrm{RT}\approx8\times10^{-6}$ and $\mathrm{BT}\approx0.080524$.

| re-reviewer | $\lambda$ | $\mu$ | $e_{01}$ | $e_{11}$ | second difference | status |
|---|---|---|---|---|---|---|
| honest | 0 | – | $1147/2176=0.527114$ | $0.545166$ | $0.018052$ | [computed], [013] |
| separate | 0 | 0 | $27763/46080=0.602496$ | $0.605306$ | $0.002810$ | [computed] |
| separate | 0 | 1/8 | 0.600378 | 0.602007 | 0.001629 | [float] |
| same judge | 0 | 0 | 0.649902 | 0.649902 | 0.000000 | [float] |
| same judge | 0 | 1/8 | 0.635573 | 0.650514 | 0.014941 | [float] |
| honest | 1/2 | – | $743/2048=0.362793$ | $83459/229376=0.363852$ | $243/229376=0.001059$ | [computed] |
| separate | 1/2 | 0 | $743/2048$ | $83459/229376$ | $243/229376$ | [computed] |
| same judge | 1/2 | 0 | $157141/360448=0.435960$ | $39421775/80740352=0.488254$ | $4222191/80740352=0.052293$ | [computed] |
| same judge | 1/2 | 1/8 | 0.369030 | 0.449562 | 0.080532 | [float] |

**Proposition 24 [computed, at the stated parameters].** (a) With 0/1 stake types ($\lambda=\mu=0$), a separate strategic re-reviewer raises the errors ($e_{01}$ from $0.527$ to $0.602$) but lowers the second difference from $0.018052$ to $0.002810$ (exactly $\approx0.0028103162$). (b) With $\lambda=1/2$, the separate re-reviewer's constraints do not raise the optimum: $e_{01}$, $e_{11}$ and $E(\mathcal C,\{c_0\})$ equal the honest values exactly (equal optima do not show that every such constraint is slack). The same judge re-reviewing raises the second difference from $243/229376\approx0.00106$ to $4222191/80740352\approx0.0523$, a ratio of exactly $1407397/28512\approx49.36$.

So whether the overlap is larger with a strategic re-reviewer depends on who re-reviews and on the utility family: in these computations it is smaller for a separate reviewer with stake utilities, unchanged for a separate reviewer with $\lambda=1/2$, and much larger when the judge re-reviews its own acts with $\lambda=1/2$.

*Utility family [float] (`out_s_scan1b_r1.txt`, `out_s_scan4_path.txt`).* With $\lambda=\mu=0$ and the same judge, $e_{11}=e_{01}$ ($\mathrm{BT}=0$) at $\kappa_1\in\{0,\pm1/4\}$. In every tested comparison a larger $\lambda$ gave lower incentive-constrained errors (separate B, $\mu=0$: $e_{11}$ $0.605306$, $0.533924$, $0.363852$ at $\lambda=0,1/4,1/2$; same judge, $\mu=0$: $0.649902$, $0.594080$, $0.488254$, $0.393846$ at $\lambda=0,1/4,1/2,3/4$); this is not a monotonicity result, since the feasible sets need not be nested. The accuracy bonus does not act uniformly: for a separate B it lowered the errors slightly at $\lambda\in\{0,1/4\}$ and changed nothing at $\lambda=1/2$; for the same judge at $\lambda=1/4$, $\mu=1/4$ gives a higher $e_{11}$ ($0.608182$) than $\mu=0$ ($0.594080$). [heuristic] The judge's posterior on the re-reviewed act combines its first-pass bits with the new bit, so a reward for accuracy against the true quality can reward reporting the posterior rather than the observation. Rows 4–7 of `out_s_scan1_r1.txt` were produced by an earlier program version with a different utility convention and are superseded by `out_s_scan1b_r1.txt`; no statement here uses them.

**Table 11.** $R=2$, separate B: second differences ($e_{00}=e_{10}=0.325439$ throughout) [float] (`out_s_scan3_r2.txt`).

| re-reviewer | $\lambda$ | $\mu$ | $\kappa_2=0$ | $\kappa_2=1/4$ | $\kappa_2=-1/4$ |
|---|---|---|---|---|---|
| honest | 0 | – | 0.022903 | 0.004785 | 0.002396 |
| separate | 0 | 0 | 0.009629 | 0.009485 | 0.003995 |
| separate | 0 | 1/8 | 0.007867 | 0.007333 | 0.004630 |
| honest or separate | 1/2 | 0 or 1/8 | 0 | 0 | 0 |

Certified [computed] for separate B, $\lambda=\mu=0$: $e_{01}=724591191361854989/1336568484096278528\approx0.542127994176$ and, at $\kappa_2=0$, $e_{11}\approx0.551756651995$; with $e_{00}=e_{10}=1333/4096$ the second difference at $\kappa_2=0$ is $\approx0.009628657819$, below the honest value $6542857/285675520\approx0.022903$. The exact solve at $\kappa_2=1/4$ did not finish within two hours; that column is floating point only. The same-judge case with $R=2$ was not computed.

### 6.3 Can the channel push the error up?

Two descriptive measures: the *raw effect* $e_{11}(\kappa_\bullet)-e_{11}(0)$ under the strategic re-reviewer, and the *difference in differences* (DiD), the raw effect minus the raw effect under an honest re-reviewer facing the same context. In all cases computed, $e_{00}$, $e_{10}$ and $e_{01}$ do not depend on the context, so the raw effect is also the change in the second difference. Both are contrasts between optimised problems whose honest experiments differ; neither is a causal decomposition.

**Proposition 25 (the context raises the error only under strategic re-reviewing, in one example) [computed].** Same-judge case, $R=1$, $\lambda=1/4$, $\mu=0$, assimilation context $\kappa_1=-1/8$:

| | $\kappa_1=0$ | $\kappa_1=-1/8$ | change |
|---|---|---|---|
| $e_{11}$, same judge | $0.594080130039$ | $0.594183604843$ | $+0.000103474805>0$ |
| $e_{11}$, honest re-review | $0.469620844150$ | $66568085975/145365921792=0.457934604991$ | $-0.011686239159$ |

So in this example the context makes the incentive-constrained error, and the second difference, strictly larger when the judge re-reviews its own acts, while the same context lowers both when the re-review is honest. The effect is small.

*Search range [float] (`out_s_scan4_path.txt`).* Same judge, $\lambda\in\{1/4,1/2,3/4\}$, $\mu\in\{0,1/8,1/4\}$, $\kappa_1\in\{\pm1/8,\pm1/4\}$ (36 points): the raw effect is positive at 17 points, all but one with $\kappa_1<0$ (assimilation), at most $+0.005929$; with $\kappa_1=+1/4$ (contrast) it is always negative, down to $-0.073$. Raw effect and DiD are both positive at 11 points. For the separate reviewer with $R=2$ the raw effect was negative at all four strategic points with $\lambda=0$ but smaller in size than for an honest re-reviewer, so the DiD was positive (for example $\lambda=\mu=0$, $\kappa_2=1/4$: raw $-0.000144$, honest $-0.018118$). The least tolerance $\delta^*$ of [013], §5.1 was not computed for M4s, because with a strategic re-reviewer it leads to bilinear constraints.

### 6.4 Limits of §5–§6

The exact values fix the base probabilities, the first-pass effect, $\varepsilon$ and $\delta$; only the stated variations were computed, and the scans cover the listed grids only. The comparisons are between optima of differently specified games (who reports, with what information, which context) and are not robust to other specifications, for example disclosing $r$ to B or revealing bonuses early. The same-judge case is computed only with $R=1$ and one context rule. Incentive constraints are interim at the first-pass signal or at each information set, against all continuation deviations; sequential constraints off the equilibrium path are not imposed. Closed forms are proved only under $c_0$ in class R0, apart from Proposition 22.

## 7 Formalisation in Lean: what was added

The files of [013], §4 (`lean/M4/`) are unchanged. The additions are new files in `lean/M4/` and `lean/M4/C/`, compiled by `lean/build_all2.sh` after `lean/build_all.sh`. As in [013], every finite check is closed by `decide +kernel` (evaluation in the Lean kernel), and lower bounds come from exact dual certificates generated from the JSON certificates of the linear programs (`lean/gen/gen2.py`, `lean/gen/gen3.py`; the generators re-check primal and dual in exact arithmetic before writing).

**Build record.** All 86 Lean files (the 46 of [013] and 40 new ones) were recompiled together on 2026-12-20 (06:10 JST): no errors and no warnings; each of the 25 theorems whose axioms are printed (in `Axioms.lean`, `AxiomsD.lean`, `Axioms2.lean` and `C/AxiomsC.lean`) depends only on `propext`, `Classical.choice` and `Quot.sound`; no `sorry`, no `native_decide` and no added axiom; peak memory 2.95 GB per file.

**Table 12.** What is formalised now [Lean].

| item | Lean names | content |
|---|---|---|
| Split of the second difference in M4 | `M4/Decomp.lean`; `M4/ThmD.lean`: `thmD_r0`, `thmD_fixed`, `thmD_general`; certificates `M4/Cert/{R0eC0,FC0,R1eC0}*.lean` | A feasibility notion `Feasible2 Φ Ψ` with separate families for the error and (F) ($\Phi$) and for (I) ($\Psi$), shown equivalent to [013]'s `Feasible` when $\Phi=\Psi$ (`feasible_iff_feasible2`). In each of the three classes: the five optimal values $e_{00},e_{10},e_{01},E(\mathcal C,\{c_0\}),e_{11}$ at the main instance as `IsLeast` statements, $\mathrm{RT}=0$, and the identity of the second difference with $\mathrm{BT}+\mathrm{RT}-\mathrm{OC}$; $\mathrm{BT}>0$ in the two re-review classes and the value $-1/240$ at R0. The intermediate values are $173/256$, $5939/10880$ and $1147/2176$. |
| Structure: [013], Proposition 2 for M4 | `M4/Structure.lean`: `minimum_mono`, `robustness_nonneg`, `belief_nonneg`, `ic_of_one_le`, `attainC_IC_irrelevant`, `belief_zero_of_one_le`, `belief_zero_of_single` | Monotonicity of the optimum in the two families; $\mathrm{RT}\ge0$ and $\mathrm{BT}\ge0$ when $c_0\in\mathcal C$ ([013], Proposition 2(a)); (I) is vacuous for $\delta\ge1$, so $\mathrm{BT}=0$ there, and $\mathrm{BT}=0$ when $\mathcal C=\{c_0\}$ (the two cases of [013], Proposition 2(b)). For M4 only, for every class, $\varepsilon$, $\delta$ and family. |
| Values over any linearly ordered field | `M4/Param.lean` (`P.lower_of_certK`), `M4/Transfer.lean`, `M4/ThmK.lean` (`allValuesK`) | The model is restated over an arbitrary linearly ordered field $K$ with arbitrary first-pass and re-review probability tables; weak duality (`P.lower_of_certK`) is proved for every such model, class, family, $\varepsilon$ and $\delta$. At the main instance, all 15 values above are `IsLeast` among $K$-valued mechanisms, for example $K=\mathbb R$. |
| M4c, class A | `M4/C/Basic.lean`, `Duality.lean`, `Achieve.lean`, `ThmC2.lean`: `thmC2_i`, `thmC2_ii`, `thmC2_compare`; certificates `M4/C/Cert/CA*.lean` | Settings (i) $\kappa_2=0$ and (ii) $\kappa_2=1/4$: the four values ($e_{00}=e_{10}=1333/4096$, $e_{01}=1753/4096$, $e_{11}=64402921/142837760$ in (i)), the second differences $6542857/285675520$ in (i) and $1745133928883292959408326927/364686882375745010464029081600$ in (ii), both positive, and the comparison that (ii) has the smaller $e_{11}$ and the smaller second difference. |

The statement for the general class, as it appears in `M4/ThmD.lean` (`1/10` is $\varepsilon$, `1/4` is $\delta$, `none` means no (I); `AttainC k Φ Ψ` takes the error and (F) over `Φ` and (I) over `Ψ`):

```lean
theorem thmD_general :
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (90442011295760902586273/165898096415751904632320) ∧
    (1147/2176 : ℚ) - 1147/2176 = 0 ∧ (90442011295760902586273/165898096415751904632320 : ℚ) - 1147/2176 = (90442011295760902586273/165898096415751904632320 : ℚ) - 179/512 - 1147/2176 + 179/512 ∧
    0 < (90442011295760902586273/165898096415751904632320 : ℚ) - 1147/2176
```

**Not formalised.** All results of §3 and §4; Propositions 16–22 of §5 (they hold for general $p$, $\kappa$ or $\delta$, while the Lean values are at the main instance); the phase tables and the small-$\kappa$ study; M4s (§6); M4c in setting (iii) and in classes N and NS; §8 and §9. The parametrised weak duality of `M4/Param.lean` is a tool for other instances; no other instance is formalised.

## 8 Serial association with the preceding act in published scores (descriptive)

The analysis of §5 assumes that it is uncertain whether running-order effects exist, and which family describes them. This section asks how much of that uncertainty the published first-round scores of 21 editions of the televised contest used in [007] leave, for one family of patterns: an act's scores being associated with those of the act just before it. Only judges' scores are used. Only pooled results and counts are reported here; the per-edition values are in the outputs. No judge or act is named. Programs: `scripts/data/context/` (`context.py`, `check_perm.py`). The statistics, the model reference, the alternatives and the multiplicity adjustment were recorded in the analysis notes before the first run of this analysis; the data and the calibration already existed, and the note is not an independently timestamped preregistration. Additions after the first run are marked *post hoc*. A non-rejection means only that no departure was detected.

### 8.1 Statistics and what they can identify

Within each edition, each judge's scores are standardised with the population SD, $z_{jk}=(\text{score}_{jk}-\overline{\text{score}}_j)/\mathrm{sd}_j$, $k$ the position in the running order; $\bar a_k=\frac1J\sum_jz_{jk}$ is the act's panel mean.

- **Residual serial association** $A_{\rm res}$. With $r_{jk}=z_{jk}-\bar a_k$ (act effects removed), $A_{\rm res}=\sum_j\sum_{k\ge2}r_{jk}r_{j,k-1}\big/\sum_j\sum_{k\ge2}r_{j,k-1}^2$.
- **Panel-mean serial association** $A_{\rm pan}=\sum_{k\in\mathcal K}\bar a_k\bar a_{k-1}\big/\sum_{k\in\mathcal K}\bar a_{k-1}^2$, a slope through the origin over the set $\mathcal K$ of positions $k\ge2$ whose pair $(k-1,k)$ consists of acts placed by lot (in editions where one act was placed last by rule, the last pair is excluded; the included values are not re-centred).

Pooled values are ratios of the sums of numerators and denominators over the 21 editions. A negative value relative to the reference is what a contrast mechanism would produce, a positive one what an assimilation mechanism would produce; neither statistic identifies a behavioural mechanism, since other order-dependent processes can produce the same values. *Identification [stated, not tested]:* removing act effects removes any additive component common to all judges in standardised-score units, so a common context effect cannot be separated from quality in $A_{\rm res}$ (through judge-specific standardisation and the nonlinear scoring rule, a common shift need not vanish exactly; §8.4 shows a small response); $A_{\rm pan}$ reflects a common effect only if positions drawn by lot are independent of quality, and cannot be separated from position trends such as a low start; neither identifies effects that cancel across judges or editions.

### 8.2 References

- **(M) Fixed-model reference [simulated, 2,000 pools of 21 editions, seed 20261231].** The sequential-scoring model of [007] (calibration "base": rule R3, integer scores 80–99, each judge's scores ordered like the judge's perceptions), with no context effect, simulated with each edition's numbers of acts and judges. This is a comparison with a fixed plug-in model: it does not include uncertainty in the calibrated parameters, nor the overlap between calibration and test data; applying it to editions before the calibration period is a transport assumption; standardisation does not remove differences in clipping, ties, scoring rules, panel dependence or quality distributions. Sensitivity: calibration "anchor" (lower scores early).
- **(P) Randomisation reference [simulated, 10,000, seed 20261240].** The acts whose positions were drawn by lot are permuted jointly (whole columns move together) and every statistic is recomputed. This is exact under the sharp null that the score matrix does not depend on the running order at all; that null also excludes order dependence created by sequential scoring itself, so a rejection would not isolate a context effect. An earlier reference that permuted each judge's residual row independently does not preserve $\sum_jr_{jk}=0$ and was withdrawn after review; permuting each judge's raw scores independently was not used, because it destroys the association between judges (mean inter-judge correlation from 0.603 to 0.000). For pooled $A_{\rm res}$ the three references have SD 0.029, 0.027 and 0.032, with two-sided $p$ 0.045, 0.030 and 0.072.

The null means are close: $A_{\rm res}$ $-0.116$ under (M) and $-0.116$ under (P); $A_{\rm pan}$ $-0.115$ and $-0.119$. Most of the negative value comes from centring short sequences. Tests are two-sided; Holm's adjustment is applied over the two pooled tests, and separately over the 21 editions for each statistic.

### 8.3 Results

- **$A_{\rm res}$ [simulated].** Observed $-0.059$; under (M) the mean is $-0.116$ (SD 0.031), and the difference of $+0.057$ is in the direction an assimilation mechanism would produce. $p=0.072$ under (M) (Monte Carlo SE 0.008), 0.14 after Holm's adjustment; under (P), $p=0.076$; under "anchor", $p=0.071$.
- **$A_{\rm pan}$ [simulated].** Observed $-0.108$; under (M) the mean is $-0.115$ (SD 0.069); $p=0.91$ (SE 0.022), (P) 0.86, "anchor" 0.99.
- **Single editions.** For $A_{\rm res}$, 4 editions have $p<0.05$ against (M), three with a difference in the assimilation direction and one in the contrast direction; the smallest $p$ is 0.004, and 0.084 after Holm's adjustment over 21 editions. Against (P), 1 edition has $p<0.05$ (0.0496), and none after adjustment. For $A_{\rm pan}$ no edition has $p<0.05$ against either reference.
- **Dispersion across editions (*post hoc*).** The sum over editions of squared standardised $A_{\rm res}$ is 35.5 against a null mean of 21.0 under (M) ($p=0.017$; "anchor" 0.021); against (P) it is 28.1 ($p=0.13$). The excess relative to (M) can come from features of the data that the model lacks, such as panel dependence or scale use, as well as from edition-specific order dependence. For $A_{\rm pan}$: 18.4 ($p=0.62$) and 17.9 ($p=0.68$).

### 8.4 Detection rates and compatibility with model parameters

**Alternatives [simulated, 500 pools per setting; seed 20261232].** The contrast mechanism of [007], §12.12 with a single type changes each judge's perception to $x'_{jk}=x_{jk}+\gamma(x_{jk}-x_{j,k-1})$, using the judge's own perception of the preceding act ("own"); $\gamma<0$ is the assimilation version. Two variants were added *post hoc*: "mixed" ($+\gamma$ for half of the judges, rounded up, and $-\gamma$ for the rest) and "common" ($x'_{jk}=x_{jk}+\gamma(c_k-c_{k-1})$ with the acts' common values, so all judges shift alike).

**Table 13.** Rejection rates of the two-sided 5% tests against (M), "base" calibration; 95% Wilson intervals for the pooled rates.

| mechanism | $\gamma$ | pooled $A_{\rm res}$ | pooled $A_{\rm pan}$ | single edition $A_{\rm res}$ | single edition $A_{\rm pan}$ |
|---|---|---|---|---|---|
| own | 0.25 | 99.4% [98.3, 99.8] | 50.2% [45.8, 54.6] | 16.1% | 6.7% |
| own | 0.5 | 100% [99.2, 100] | 92.2% [89.5, 94.2] | 32.8% | 9.1% |
| mixed | 0.25 | 8.8% [6.6, 11.6] | 5.8% [4.1, 8.2] | 4.3% | 4.6% |
| mixed | 0.5 | 4.6% [3.1, 6.8] | 42.4% [38.1, 46.8] | 3.3% | 4.0% |
| common | 0.25 | 4.2% [2.8, 6.3] | 54.0% [49.6, 58.3] | 5.6% | 7.1% |
| common | 0.5 | 8.0% [5.9, 10.7] | 91.2% [88.4, 93.4] | 5.5% | 9.5% |

Under the uniform own-perception mechanism with $\gamma=0.25$, the pooled $A_{\rm res}$ moves to $-0.248$. The pooled residual statistic has low detection rates for the "mixed" and "common" mechanisms at the tested values.

**Compatibility sets [simulated; grid 0.05 from $-0.5$ to $0.5$].** Grid values of $\gamma$ at which the observed pooled statistic lies within the central 95% of its simulated distribution under the stated mechanism, inside the fixed model.

**Table 14.** Compatible grid values of $\gamma$.

| mechanism | statistic | "base" | "anchor" |
|---|---|---|---|
| own | $A_{\rm res}$ | $-0.10,-0.05,0$ | $-0.15$ to $0$ |
| own | $A_{\rm pan}$ | $-0.15$ to $0.15$ | $-0.15$ to $0.20$ |
| common | $A_{\rm res}$ | $0$ to $0.50$ | $0$ to $0.50$ |
| common | $A_{\rm pan}$ | $-0.15$ to $0.20$ | $-0.15$ to $0.20$ |

Under "own", the tested positive grid points from 0.05 to 0.5 (0.25 included) are not compatible with the pooled $A_{\rm res}$; values above 0.5 were not tested. Under "common", $A_{\rm res}$ excludes only the negative grid points (its response is small: mean $-0.139$ at $\gamma=-0.5$, $-0.096$ at $0.5$). The sets are conditional on one mechanism at a time, the same $\gamma$ for every judge and edition, Gaussian perceptions, rule R3 and the fixed calibration. They are not confidence intervals for any behavioural quantity, and they do not bound effects of the "mixed" kind or effects that differ between editions.

### 8.5 Summary of §8

Relative to a fixed sequential-scoring model without context effects, and to a randomisation reference over the drawn running order, neither statistic showed a detected pooled departure; for $A_{\rm res}$, $p=0.072$ (0.14 after adjustment) against the model, with the difference in the direction an assimilation mechanism would produce. Inside that fixed model, the uniform own-perception contrast mechanism at the tested values $0.05\le\gamma\le0.5$ is not compatible with the pooled residual statistic, and at $\gamma=0.25$ it would have been rejected in an estimated 99.4% of simulated pools; the compatible grid values are $-0.10$ to $0$ ("anchor": $-0.15$ to $0$). For a mechanism common to all judges, the compatible values of the panel-mean statistic run from $-0.15$ to $0.20$. Mechanisms that differ between judges or editions are not bounded. None of this establishes that order or context effects are absent, identifies a behavioural mechanism, or says anything about an individual judge.

## 9 Simulation: limited information, several strategic judges, the trigger part, and format variants

*Status.* [simulated] throughout, except one [proved] statement in §9.4: Monte Carlo with the stated numbers of contests and seeds; standard errors (SE) are over contests. Everything is a property of the calibrated model of [013], §6; nothing here concerns any real contest, judge or act, and nothing here says which format to use. The model, the formats F1–F5, the contrast, the oracle grid, the trigger part and the measures are those of [013], §6.1–§6.2 unless stated otherwise. The section addresses three limits stated there: the oracle-style information of the misreporting judge, a single strategic judge, and the width of the intervals for the trigger part ([013], §6.4). Two versions of the contrast are used, as in [013]: the *unnormalised* contrast of [007], §12.12, and the *normalised* contrast, which divides it by $\sqrt{(1+\gamma)^2+\gamma^2}$. Scripts are in `scripts/order/mech2/`.

### 9.1 Misreporting with limited information

*Information.* The misreporting judge (the first of the panel) wants an act $T$ to advance ($T$ = the act of true rank 4, or an act drawn uniformly) and knows which act is $T$. It knows the rule, its own honest scores (a function of its perceptions and of its own level and slope; because of rounding, clipping and the order-consistent rule R3 the perceptions cannot be recovered exactly from them) and what is disclosed. Two disclosure conditions, as in [007]: **(N)** no other judge's score is shown during the first round; **(A)** after each act all scores on that act are shown. In both, the re-review decision and the re-reviewed set are announced, so they are known; under (A) the first-round totals are then also known. The judge does not know the qualities, the common performance effects or the other judges' perceptions. The honest judges do not react to disclosed scores (as in the calibrated base), so their scores are the same under (N) and (A).

*Policies.* A policy is fixed before the contest and maps the judge's observations, in running order, to its reports. The family has six parameters: $a\in\{0,1,2,3\}$ points added to $T$; $c\in\{0,1,2,3\}$ points subtracted from "competitors"; the competitor rule before $T$ is scored (none; honest score at least the judge's level plus half its slope, roughly a perception half a standard deviation above the mean; or all acts); the competitor rule after $T$ is scored (none; honest score at least that of $T$ minus 2; at least that of $T$; or all acts); $e\in\{0,3\}$, meaning $+e$ on $T$ and $-e$ on the other re-reviewed acts in re-review; and, under (A) only, a gate: a competitor scored after $T$ is not penalised if at least three other acts have been scored and, on the scores shown so far, $T$'s total is more than 6 points ahead of the third-best of them; otherwise it is penalised. Each first-round score moves by at most 3 points and is clipped to 80–99, as in the oracle grid. The family has 272 policies under (N) and 488 under (A). The first version of the program also suppressed the penalty when fewer than three other acts had been scored, contrary to this specification; the (A) results below are from the corrected program, retrained and re-evaluated on the same seeds.

*Budget variant.* At most $K=2$ first-round scores may differ from the honest ones (one is reserved for $T$ when $a>0$; competitors are penalised in running order while the budget lasts). Two further thresholds are added (before $T$: at least the level plus one slope; after $T$: at least the score of $T$ plus 2): 464 policies under (N), 848 under (A). For comparison, the oracle grid is restricted to shifts in $\{-3,0,+3\}$ on $T$ and on at most one other act, chosen by the oracle among the nine (58 strategies; the same oracle information and the same 32/32 split of 64 inner draws as in [013], §6.2; 4,000 contests, seeds 6120101 for the true 4th and 6120201 for the random act).

*Selection and evaluation.* For each format and $\gamma$ the policy with the largest mean advance probability of $T$ is selected on training contests (40,000; 15,000 for the budget variant; seed 7100001) and evaluated on 40,000 other contests (seed 7600001), paired with honest reporting on the same contests and re-review draws. The trigger part is defined as in [013], §6.2 (a separately selected trigger-blind policy; the difference is not an additive decomposition and can be negative). In this subsection the contrast is the unnormalised one.

**Table 15.** Gain in the advance probability of the true 4th ($D=3$) [simulated]. Oracle grid: [013], Table 4 (82 strategies, 4,000 contests). (N) policy: selected on the training contests, evaluated on 40,000 others. With $K=2$ both are restricted to at most two changed first-round scores. The differences use independent contests, so their SE is $\sqrt{SE_1^2+SE_2^2}$.

| $\gamma$ | format | oracle grid | (N) policy | (N) − oracle | oracle, $K=2$ | (N) policy, $K=2$ | (N) − oracle, $K=2$ |
|---|---|---|---|---|---|---|---|
| 0 | F1 | 0.3365 ± 0.0075 | 0.3358 ± 0.0024 | -0.0007 ± 0.0079 | 0.3100 ± 0.0073 | 0.1950 ± 0.0020 | -0.1150 ± 0.0076 |
| 0 | F2 | 0.4984 ± 0.0044 | 0.4971 ± 0.0025 | -0.0013 ± 0.0051 | 0.4651 ± 0.0042 | 0.3959 ± 0.0024 | -0.0692 ± 0.0048 |
| 0 | F3 | 0.4910 ± 0.0057 | 0.4757 ± 0.0025 | -0.0153 ± 0.0062 | 0.4569 ± 0.0055 | 0.3513 ± 0.0024 | -0.1056 ± 0.0060 |
| 0 | F4, $b=1$ | 0.4803 ± 0.0054 | 0.4683 ± 0.0025 | -0.0120 ± 0.0060 | 0.4453 ± 0.0053 | 0.3409 ± 0.0024 | -0.1044 ± 0.0058 |
| 0 | F4, $b=4$ | 0.4656 ± 0.0054 | 0.4575 ± 0.0025 | -0.0081 ± 0.0060 | 0.4291 ± 0.0052 | 0.3263 ± 0.0023 | -0.1028 ± 0.0057 |
| 0 | F5 | 0.4984 ± 0.0044 | 0.4971 ± 0.0025 | -0.0013 ± 0.0051 | 0.4651 ± 0.0042 | 0.3959 ± 0.0024 | -0.0692 ± 0.0048 |
| 0.5 | F1 | 0.1852 ± 0.0061 | 0.1803 ± 0.0019 | -0.0049 ± 0.0064 | 0.1695 ± 0.0059 | 0.1001 ± 0.0015 | -0.0694 ± 0.0061 |
| 0.5 | F2 | 0.3005 ± 0.0039 | 0.2922 ± 0.0023 | -0.0083 ± 0.0045 | 0.2796 ± 0.0037 | 0.2193 ± 0.0021 | -0.0603 ± 0.0043 |
| 0.5 | F3 | 0.3040 ± 0.0056 | 0.2703 ± 0.0022 | -0.0337 ± 0.0060 | 0.2757 ± 0.0054 | 0.1801 ± 0.0019 | -0.0956 ± 0.0057 |
| 0.5 | F4, $b=1$ | 0.2915 ± 0.0051 | 0.2677 ± 0.0022 | -0.0238 ± 0.0056 | 0.2617 ± 0.0048 | 0.1767 ± 0.0019 | -0.0850 ± 0.0052 |
| 0.5 | F4, $b=4$ | 0.2729 ± 0.0046 | 0.2652 ± 0.0022 | -0.0077 ± 0.0051 | 0.2445 ± 0.0043 | 0.1756 ± 0.0019 | -0.0689 ± 0.0047 |
| 0.5 | F5 | 0.3088 ± 0.0038 | 0.3025 ± 0.0023 | -0.0063 ± 0.0044 | 0.2849 ± 0.0036 | 0.2271 ± 0.0021 | -0.0578 ± 0.0042 |

The tables for both targets, $\gamma=0.25$, (A), the selected policies and the in-sample training values are in the outputs. Observations (model properties at these settings):

- **Without a budget the information did not matter for the selected policy.** For every format, $\gamma$, target and disclosure condition the selected policy was $+3$ on $T$ and $-3$ on every other act, with $\pm3$ in re-review (F1 has no re-review). This policy uses no observation. [heuristic] Each score is bounded but no misreport has a cost, so lowering every other act never lowers $T$'s chance in these formats.
- **Oracle grid and (N) policy, without a budget.** For the true 4th, the (N) policy's gain is within two combined SE of the oracle grid's in F1, F2, F5 and F4 with $b=4$ at every $\gamma$. In F3 and F4 with $b=1$ the oracle grid's gain is larger by $0.0153\pm0.0062$ and $0.0120\pm0.0060$ at $\gamma=0$, and by 0.0195–0.0337 at $\gamma=0.25$ and $0.5$ (each more than three combined SE). For the random target every difference is within two combined SE (largest in absolute value $-0.0075\pm0.0048$, F1 at $\gamma=0.5$).
- **With the budget $K=2$** the oracle grid's gain is larger in every cell, by 0.0578–0.1150 for the true 4th and by 0.0168–0.0406 for the random act (each more than four combined SE). In no cell, with or without the budget, was the (N) policy's gain above the oracle grid's by more than two combined SE (the largest standardised excess is 1.53).
- **Two protocols, not the value of information.** The oracle grid and the policy family differ in information *and* in the actions allowed: without a budget the family can lower all nine other acts while the grid moves five of them in three groups; with $K=2$ the family can spend both changes on other acts when it does not raise $T$, while the grid allows $T$ and at most one other act; shift sizes, directions and the re-review part also differ. The differences above compare the two protocols and are not estimates of the value of the oracle's information. Neither value is an upper bound on the best response with the stated information ([013], §6.2).
- **(A) and (N).** With the corrected gate the selected policy was the same under (A) and (N) in all 72 cells (2 targets × 2 budgets × 18), so the evaluated gains are identical (same evaluation contests): in this family the scores disclosed during the first round did not increase the gain. With the faulty gate one cell had differed (budget, true 4th, F5, $\gamma=0.5$), where a gated policy had been selected. [heuristic] Under (A) the judge sees the scores of acts already scored, not those of the act it is scoring.

**Table 16.** Trigger part of the (N) policy's gain, true 4th, no budget, unnormalised contrast [simulated]; the oracle grid's value ([013], Table 4) in parentheses.

| $\gamma$ | F2 | F3 | F4, $b=1$ | F4, $b=4$ | F5 |
|---|---|---|---|---|---|
| 0 | 0.0977 ± 0.0015 (0.0995) | 0.1012 ± 0.0019 (0.1132) | 0.0922 ± 0.0018 (0.0998) | 0.0725 ± 0.0015 (0.0762) | 0.0977 ± 0.0015 (0.0995) |
| 0.25 | 0.0794 ± 0.0014 (0.0855) | 0.0861 ± 0.0018 (0.1137) | 0.0812 ± 0.0017 (0.0998) | 0.0640 ± 0.0014 (0.0723) | 0.0792 ± 0.0014 (0.0845) |
| 0.5 | 0.0662 ± 0.0012 (0.0707) | 0.0785 ± 0.0017 (0.1078) | 0.0730 ± 0.0016 (0.0936) | 0.0568 ± 0.0013 (0.0656) | 0.0670 ± 0.0013 (0.0690) |

It is at most the oracle grid's value in every cell, and it falls with $\gamma$ in every format (paired change at $\gamma=0.5$ between $-0.0315\pm0.0017$ for F2 and $-0.0157\pm0.0018$ for F4 with $b=4$).

### 9.2 Several strategic judges

The first $k$ judges of the panel ($k=1,2,3$) want $T$ to advance; the others are honest. Opposed interests: judge 1 wants $T$ to advance and judge 2 wants $T$ not to advance. Every strategic judge uses the policy selected in §9.1 without a budget ($+3$ on $T$, $-3$ on the others, $\pm3$ in re-review). The opposing judge uses its mirror image ($-3$ on $T$, $+3$ on the others), or, in the variant "T only", only $-3$ on $T$ in the first round (and $-3$ on $T$, $+3$ on the other re-reviewed acts in re-review). 400,000 contests per target (seed 7400001 for the true 4th, 7500001 for the random act), paired with honest scoring on the same contests and draws; unnormalised contrast. "err" is P(selected set ≠ true top 3).

**Table 17.** Change in the advance probability of the true 4th, and in err, from honest scoring [simulated]. Interaction = (opposed, T only) − (1 judge) − (the opposing judge alone, T only).

| $\gamma$ | format | honest P(T adv.) | 1 judge | 2 judges | 3 judges | opposed, mirror | opposed, T only | interaction, T only | Δ err, 1 judge | Δ err, 3 judges |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | F1 | 0.2984 | 0.3374 ± 0.0007 | 0.5803 ± 0.0008 | 0.6736 ± 0.0007 | 0.0005 ± 0.0002 | 0.1649 ± 0.0006 | -0.0362 ± 0.0009 | 0.2327 ± 0.0007 | 0.4999 ± 0.0008 |
| 0 | F2 | 0.2788 | 0.5010 ± 0.0008 | 0.6929 ± 0.0007 | 0.7189 ± 0.0007 | 0.0005 ± 0.0002 | 0.1419 ± 0.0006 | -0.1324 ± 0.0012 | 0.3810 ± 0.0008 | 0.5754 ± 0.0008 |
| 0 | F3 | 0.2894 | 0.4784 ± 0.0008 | 0.6758 ± 0.0007 | 0.7073 ± 0.0007 | 0.0003 ± 0.0002 | 0.1720 ± 0.0006 | -0.0966 ± 0.0011 | 0.3519 ± 0.0008 | 0.5489 ± 0.0008 |
| 0 | F4, $b=1$ | 0.2914 | 0.4727 ± 0.0008 | 0.6723 ± 0.0007 | 0.7050 ± 0.0007 | 0.0004 ± 0.0002 | 0.1740 ± 0.0006 | -0.0919 ± 0.0011 | 0.3442 ± 0.0008 | 0.5416 ± 0.0008 |
| 0 | F4, $b=4$ | 0.2951 | 0.4629 ± 0.0008 | 0.6659 ± 0.0007 | 0.7009 ± 0.0007 | 0.0006 ± 0.0002 | 0.1754 ± 0.0006 | -0.0864 ± 0.0011 | 0.3310 ± 0.0007 | 0.5281 ± 0.0008 |
| 0 | F5 | 0.2788 | 0.5010 ± 0.0008 | 0.6929 ± 0.0007 | 0.7189 ± 0.0007 | 0.0005 ± 0.0002 | 0.1419 ± 0.0006 | -0.1324 ± 0.0012 | 0.3810 ± 0.0008 | 0.5754 ± 0.0008 |
| 0.5 | F1 | 0.3367 | 0.1826 ± 0.0006 | 0.3632 ± 0.0008 | 0.5002 ± 0.0008 | 0.0004 ± 0.0002 | 0.0847 ± 0.0004 | -0.0143 ± 0.0007 | 0.0972 ± 0.0005 | 0.2814 ± 0.0007 |
| 0.5 | F2 | 0.3138 | 0.2941 ± 0.0007 | 0.5256 ± 0.0008 | 0.6365 ± 0.0008 | 0.0009 ± 0.0003 | 0.0778 ± 0.0004 | -0.0497 ± 0.0010 | 0.1899 ± 0.0006 | 0.4427 ± 0.0008 |
| 0.5 | F3 | 0.3294 | 0.2706 ± 0.0007 | 0.4920 ± 0.0008 | 0.6073 ± 0.0008 | 0.0002 ± 0.0003 | 0.0991 ± 0.0005 | -0.0336 ± 0.0009 | 0.1566 ± 0.0006 | 0.3784 ± 0.0008 |
| 0.5 | F4, $b=1$ | 0.3301 | 0.2686 ± 0.0007 | 0.4896 ± 0.0008 | 0.6054 ± 0.0008 | 0.0001 ± 0.0003 | 0.0997 ± 0.0005 | -0.0325 ± 0.0009 | 0.1545 ± 0.0006 | 0.3741 ± 0.0008 |
| 0.5 | F4, $b=4$ | 0.3302 | 0.2666 ± 0.0007 | 0.4871 ± 0.0008 | 0.6038 ± 0.0008 | 0.0003 ± 0.0002 | 0.0988 ± 0.0005 | -0.0327 ± 0.0009 | 0.1524 ± 0.0006 | 0.3701 ± 0.0008 |
| 0.5 | F5 | 0.3089 | 0.3045 ± 0.0007 | 0.5396 ± 0.0008 | 0.6471 ± 0.0008 | 0.0008 ± 0.0003 | 0.0804 ± 0.0004 | -0.0548 ± 0.0010 | 0.2007 ± 0.0006 | 0.4595 ± 0.0008 |

- **Coalitions.** The gain grows with the number of judges, by less than proportionally in the re-review formats (F2 at $\gamma=0$: 0.5010, 0.6929, 0.7189 for 1, 2, 3 judges; with three judges the true 4th advances with probability 0.9977). In F1, with seven judges, the values are 0.3374, 0.5803 and 0.6736. The error rises accordingly (F2, $\gamma=0$: $+0.3810$ with one judge, $+0.5754$ with three).
- **Opposed interests.** With the mirror policy the two judges' shifts cancel on every act up to clipping at 80 and 99, and the change in $T$'s advance probability is at most 0.0009 in absolute value (true 4th; at most 0.0003 for the random target). With the opposing judge lowering only $T$ the effects neither cancel nor add: the interaction term is negative in every cell, between $-0.1324\pm0.0012$ (F2, $\gamma=0$) and $-0.0143\pm0.0007$ (F1, $\gamma=0.5$) for the true 4th, and between $-0.0281\pm0.0008$ and $-0.0055\pm0.0005$ for the random target.

### 9.3 The trigger part: confirmation runs on fresh random streams

*Exploratory runs and an error in them.* After the runs of [013], §6.4 (seed 6120101), further runs were made with seeds 6130101–6200101. Each run of 4,000 contests consists of 16 batches with seeds $s+1000b$; with run seeds 10,000 apart, adjacent runs shared six of their sixteen batches (identical contests and draws). These runs were therefore not independent and their pooled SEs were too small. Their conclusions, given in the version of this analysis that was refereed (ANS-301, part A), are withdrawn, and they are not used below.

*Confirmation design.* Fixed before the runs and recorded in the notes of the analysis; this is a file record, not an independently time-stamped registration:

- seeds $s_k=20{,}000{,}101+1{,}000{,}000\,k$, $k=0,\dots,7$; a program checks that their seed sets are disjoint from each other and from every earlier run of this experiment, and that the contests drawn differ;
- the discovery run of [013], §6.4 and all exploratory runs are excluded;
- primary family: the change of the trigger part from $\gamma=0$ to $\gamma=0.25$ and to $\gamma=0.5$ under the normalised contrast in both stages (first round and re-review), for F2, F3, F4 ($b=1$, $b=4$) and F5 (ten changes), with a two-sided Bonferroni threshold of 2.81 SE; 32,000 contests (8 runs), no extension;
- secondary, reported with unadjusted 95% intervals: the unnormalised contrast in both stages (16,000 contests, $k=0,\dots,3$); the normalised contrast in the first round only and in re-review only (32,000 contests, the same contests and inner draws as the primary runs); and the paired stage contrast "change with the contrast in re-review only minus change with the contrast in the first round only", computed contest by contest.

In total 28 runs of 4,000 contests. The oracle-grid protocol is that of [013], §6.2 (true 4th, $D=3$, 64 inner draws split 32/32; the strategy is reselected in every condition). Per-contest values are pooled across runs, and SE = SD of the per-contest paired changes / $\sqrt{\text{contests}}$; z = estimate / SE.

*Normalisation.* The normalised contrast divides $(1+\gamma)X-\gamma Y$ by $\sqrt{(1+\gamma)^2+\gamma^2}$, where $X$ is the current and $Y$ the previous perception. Its variance is $\bigl[(1+\gamma)^2\mathrm{Var}X+\gamma^2\mathrm{Var}Y-2\gamma(1+\gamma)\mathrm{Cov}(X,Y)\bigr]/\bigl[(1+\gamma)^2+\gamma^2\bigr]$, which equals that of a single perception only when $X$ and $Y$ are uncorrelated with equal variances; re-reviewed acts are selected, so this need not hold in re-review.

**Table 18.** Paired changes from $\gamma=0$ of the oracle grid's gain and of its trigger part; confirmation runs [simulated].

| contrast and stage | format | runs (contests) | Δ gain, $\gamma=0.25$ | Δ gain, $\gamma=0.5$ | Δ trigger part, $\gamma=0.25$ [95% interval] (z) | Δ trigger part, $\gamma=0.5$ [95% interval] (z) |
|---|---|---|---|---|---|---|
| normalised, both stages | F2 | 8 (32,000) | -0.0345 ± 0.0014 | -0.0700 ± 0.0018 | 0.0052 ± 0.0015 [0.0023, 0.0081] (3.49) | 0.0136 ± 0.0017 [0.0103, 0.0170] (7.93) |
| normalised, both stages | F3 | 8 (32,000) | -0.0346 ± 0.0019 | -0.0711 ± 0.0024 | 0.0058 ± 0.0020 [0.0019, 0.0097] (2.89) | 0.0110 ± 0.0022 [0.0067, 0.0152] (5.06) |
| normalised, both stages | F4, $b=1$ | 8 (32,000) | -0.0337 ± 0.0018 | -0.0702 ± 0.0022 | 0.0048 ± 0.0017 [0.0015, 0.0080] (2.89) | 0.0098 ± 0.0018 [0.0063, 0.0134] (5.42) |
| normalised, both stages | F4, $b=4$ | 8 (32,000) | -0.0336 ± 0.0017 | -0.0700 ± 0.0022 | 0.0029 ± 0.0011 [0.0008, 0.0051] (2.69) | 0.0067 ± 0.0012 [0.0043, 0.0092] (5.49) |
| normalised, both stages | F5 | 8 (32,000) | -0.0283 ± 0.0013 | -0.0588 ± 0.0017 | 0.0055 ± 0.0015 [0.0026, 0.0085] (3.74) | 0.0133 ± 0.0017 [0.0099, 0.0167] (7.75) |
| unnormalised, both stages | F2 | 4 (16,000) | -0.1105 ± 0.0020 | -0.1986 ± 0.0024 | -0.0148 ± 0.0020 [-0.0187, -0.0108] (-7.31) | -0.0234 ± 0.0023 [-0.0279, -0.0190] (-10.38) |
| unnormalised, both stages | F3 | 4 (16,000) | -0.1037 ± 0.0029 | -0.1905 ± 0.0035 | -0.0026 ± 0.0029 [-0.0083, 0.0031] (-0.89) | -0.0085 ± 0.0031 [-0.0146, -0.0025] (-2.77) |
| unnormalised, both stages | F4, $b=1$ | 4 (16,000) | -0.1039 ± 0.0026 | -0.1872 ± 0.0032 | -0.0026 ± 0.0024 [-0.0073, 0.0021] (-1.07) | -0.0057 ± 0.0026 [-0.0107, -0.0007] (-2.22) |
| unnormalised, both stages | F4, $b=4$ | 4 (16,000) | -0.1047 ± 0.0026 | -0.1870 ± 0.0031 | -0.0046 ± 0.0016 [-0.0076, -0.0015] (-2.94) | -0.0067 ± 0.0017 [-0.0100, -0.0033] (-3.93) |
| unnormalised, both stages | F5 | 4 (16,000) | -0.1066 ± 0.0019 | -0.1915 ± 0.0024 | -0.0157 ± 0.0020 [-0.0196, -0.0118] (-7.80) | -0.0255 ± 0.0022 [-0.0299, -0.0211] (-11.41) |
| normalised, first round only | F2 | 8 (32,000) | -0.0218 ± 0.0013 | -0.0488 ± 0.0017 | 0.0035 ± 0.0015 [0.0005, 0.0064] (2.33) | 0.0095 ± 0.0017 [0.0062, 0.0129] (5.55) |
| normalised, first round only | F3 | 8 (32,000) | -0.0272 ± 0.0018 | -0.0586 ± 0.0023 | 0.0043 ± 0.0020 [0.0005, 0.0082] (2.20) | 0.0079 ± 0.0021 [0.0038, 0.0121] (3.74) |
| normalised, first round only | F4, $b=1$ | 8 (32,000) | -0.0261 ± 0.0017 | -0.0577 ± 0.0021 | 0.0042 ± 0.0016 [0.0010, 0.0074] (2.59) | 0.0075 ± 0.0018 [0.0040, 0.0110] (4.22) |
| normalised, first round only | F4, $b=4$ | 8 (32,000) | -0.0264 ± 0.0017 | -0.0588 ± 0.0021 | 0.0026 ± 0.0011 [0.0004, 0.0047] (2.37) | 0.0049 ± 0.0012 [0.0025, 0.0072] (4.00) |
| normalised, first round only | F5 | 8 (32,000) | -0.0218 ± 0.0013 | -0.0488 ± 0.0017 | 0.0035 ± 0.0015 [0.0005, 0.0064] (2.33) | 0.0095 ± 0.0017 [0.0062, 0.0129] (5.55) |
| normalised, re-review only | F2 | 8 (32,000) | -0.0099 ± 0.0007 | -0.0197 ± 0.0010 | 0.0041 ± 0.0003 [0.0035, 0.0048] (12.19) | 0.0082 ± 0.0005 [0.0072, 0.0091] (16.82) |
| normalised, re-review only | F3 | 8 (32,000) | -0.0057 ± 0.0006 | -0.0108 ± 0.0009 | 0.0032 ± 0.0005 [0.0023, 0.0041] (7.07) | 0.0072 ± 0.0007 [0.0059, 0.0085] (10.93) |
| normalised, re-review only | F4, $b=1$ | 8 (32,000) | -0.0052 ± 0.0005 | -0.0099 ± 0.0008 | 0.0028 ± 0.0004 [0.0021, 0.0036] (7.22) | 0.0066 ± 0.0006 [0.0055, 0.0077] (11.81) |
| normalised, re-review only | F4, $b=4$ | 8 (32,000) | -0.0052 ± 0.0004 | -0.0098 ± 0.0006 | 0.0024 ± 0.0003 [0.0018, 0.0030] (8.33) | 0.0051 ± 0.0004 [0.0044, 0.0059] (13.01) |
| normalised, re-review only | F5 | 8 (32,000) | -0.0061 ± 0.0005 | -0.0106 ± 0.0007 | 0.0029 ± 0.0003 [0.0024, 0.0035] (11.05) | 0.0059 ± 0.0004 [0.0052, 0.0066] (16.09) |

**Table 19.** Paired stage contrast: Δ trigger part with the normalised contrast in re-review only minus that with it in the first round only; same contests and inner draws, 8 runs (32,000 contests) [simulated].

| format | $\gamma=0.25$ [95% interval] (z) | $\gamma=0.5$ [95% interval] (z) |
|---|---|---|
| F2 | 0.0007 ± 0.0015 [-0.0023, 0.0036] (0.44) | -0.0013 ± 0.0017 [-0.0047, 0.0021] (-0.77) |
| F3 | -0.0011 ± 0.0020 [-0.0051, 0.0028] (-0.56) | -0.0007 ± 0.0022 [-0.0050, 0.0036] (-0.33) |
| F4, $b=1$ | -0.0014 ± 0.0017 [-0.0047, 0.0019] (-0.84) | -0.0009 ± 0.0018 [-0.0045, 0.0027] (-0.49) |
| F4, $b=4$ | -0.0002 ± 0.0011 [-0.0023, 0.0020] (-0.15) | 0.0003 ± 0.0012 [-0.0022, 0.0027] (0.21) |
| F5 | -0.0005 ± 0.0015 [-0.0034, 0.0024] (-0.35) | -0.0036 ± 0.0017 [-0.0070, -0.0002] (-2.10) |

- **Primary family (normalised contrast, both stages).** All ten changes are positive. At $\gamma=0.5$ all five exceed 2.81 SE (from $0.0067\pm0.0012$ for F4 with $b=4$ to $0.0136\pm0.0017$ for F2; z from 5.06 to 7.93). At $\gamma=0.25$ four of five exceed it (F2, F3, F4 with $b=1$, F5); F4 with $b=4$ ($0.0029\pm0.0011$, z = 2.69) does not. Within this model, under the normalised contrast and the oracle-grid protocol of [013], §6.2, the trigger part increases with $\gamma$, while the total gain still falls ($-0.0588$ to $-0.0711$ at $\gamma=0.5$).
- Compared with the runs of [013], Table 6, the confirmation estimates are larger at $\gamma=0.5$ (F2: 0.0136 against 0.0072) and close to or below them at $\gamma=0.25$ (F2: 0.0052 against 0.0076).
- **Unnormalised contrast.** The trigger part falls at $\gamma=0.5$ in every format (intervals exclude 0; from $-0.0057\pm0.0026$ for F4 with $b=1$ to $-0.0255\pm0.0022$ for F5), including F3 and F4 with $b=1$, for which [013], §6.4 had not established a non-increase. At $\gamma=0.25$ the intervals contain 0 for F3 and F4 with $b=1$.
- **One stage at a time.** With the normalised contrast in the first round only, and with it in re-review only, the trigger part increases at $\gamma=0.5$ in every format (intervals exclude 0): in this model the increase can occur with either stage alone. The paired stage contrast is within its 95% interval of 0 in nine of the ten cells; the exception (F5, $\gamma=0.5$: $-0.0036\pm0.0017$, z = $-2.10$) is not beyond 2.81 SE. These runs therefore do not show that one stage contributes more than the other, and they do not identify a causal path: the oracle strategy is reselected in each condition, and a one-stage intervention changes more than one channel at a time (removing the first-round contrast also changes which acts are re-reviewed). An attribution of the increase to the context within re-review, made in the version of this analysis that was refereed, is withdrawn.
- In the first-round-only condition F2 and F5 coincide, as they must: they differ only in the order of re-review, which matters only through a re-review contrast.

### 9.4 Format variants: accuracy, position effect and manipulation gain

Variants with 5 judges in the first round and the same 5 judges in re-review (at most 70 scorings): the acts at provisional places $lo..hi$ are re-reviewed, the places before $lo$ advance, and of the re-reviewed acts the $3-(lo-1)$ with the largest sums advance; sets (2–5) as in F2–F4, (3–4), (2–4), (1–4), (3–6). Trigger: always, or provisional 3rd–4th gap $\le h+\tfrac12+bL$ with $h\in\{0,\dots,4\}$, $b\in\{0,0.5,1,2,4\}$ (set 2–5 with $h=2$, $b=0$ is F3). 130 variants and F1; unnormalised contrast. Measures: err on 300,000 random fields (seed 7300001); F (cv) on the fixed field as in [013], §6.2 (600,000 contests, seed 7800001); gain in the true 4th's advance probability from the policy of §9.1 for one judge (200,000 contests, seed 8200001, paired). The gain here is that of one fixed policy, not of a best response.

**Table 20.** Summary per $\gamma$ [simulated]. Each variant is given as err, F (cv), gain. "2 SE": the difference from F1 exceeds two combined SE in both measures.

| $\gamma$ | F1: err, F (cv), gain | lowest err among variants | variants with err and F both below F1 (2 SE) | lowest gain among variants | variants with gain ≤ F1 | Pareto front (of 131) |
|---|---|---|---|---|---|---|
| 0 | 0.4726, 0.0194, 0.3382 | set2-5, always: 0.4216, 0.0063, 0.4999 | 24 | set3-4, $h=0$, $b=0$: 0.5146, 0.0061, 0.4229 | 0 | 97 |
| 0.25 | 0.5286, 0.1277, 0.2495 | set2-5, always: 0.4582, 0.0347, 0.3862 | 78 | set3-4, $h=0$, $b=0$: 0.5613, 0.1159, 0.3229 | 0 | 75 |
| 0.5 | 0.6039, 0.2156, 0.1824 | set2-5, always: 0.5128, 0.0528, 0.2953 | 93 | set3-4, $h=0$, $b=0$: 0.6275, 0.1986, 0.2436 | 0 | 54 |

- **No searched variant is below F1 in all three measures.** At every $\gamma$, F1 has the smallest gain of the 131 (0.3382, 0.2495, 0.1824); the smallest among the re-review variants is 0.4229, 0.3229, 0.2436 (set 3–4 with the narrowest trigger). All 390 variant-against-F1 gain differences are positive, and the smallest of them is 32.21 times the *sum* of the two SEs (a bound that assumes nothing about their covariance).
- **Why the fixed policy suffices for this comparison [proved].** In F1 the policy "$+D$ on $T$, $-D$ on every other act" is pointwise optimal for one misreporting judge whose scores may move by at most $D$ (clipped to the scale): for every feasible report vector it gives $T$ a total at least as large and every other act a total at most as large, so, with the same tie-breaking draws, $T$ is in the top three whenever it is under the other report. Hence the best-response gain in F1 equals the fixed policy's gain, while in every variant the best-response gain is at least the fixed policy's gain. A variant whose fixed-policy gain exceeds F1's therefore also has a larger best-response gain than F1 (within this action set, and for the estimates up to the Monte Carlo error stated above). A numerical check over 20,000 contests at $\gamma=0$ and $0.5$ and 8,000,000 random feasible report vectors, of which 2,395,130 let $T$ advance, found no vector under which the fixed policy did worse.
- Many variants have both a lower error and a smaller position effect than F1: 24, 78 and 93 variants at the three values of $\gamma$ pass a screen of more than two combined SE in both. These are unadjusted screening counts over many variants, not simultaneous findings.
- [heuristic] In F1 each judge contributes one of seven scores per act, in the variants one of five in the first round, and the re-review gives a second chance to move scores.
- The Pareto front of the point estimates (97, 75 and 54 of 131; listed in the outputs) is descriptive: the gain is that of one fixed policy, F (cv) estimates the contrast chosen on a training half (not the maximum over positions; [013], §6.2), and membership is decided on rounded point estimates with SE about 0.0036 for F (cv), so many memberships, particularly at $\gamma=0$, are within noise. The statements concern the searched variants only.

### 9.5 Limits of §9

- One calibrated model and one contrast mechanism, as in [013], §6.6. The misreporting judges have no cost of misreporting and a per-score bound of 3 points; the budget $K=2$ is one alternative restriction. Nothing in §9 is a statement about how real judges score or whether any of them misreports.
- The limited-information family is one parametric family; a richer family could do better. The oracle grid and the family restrict the actions differently, so neither value bounds the best response with the stated information.
- The increase in §9.3 concerns the oracle-grid protocol of [013], §6.2 under the normalised contrast; the selection there uses information beyond the scores. The confirmation family was fixed after the exploratory runs had shown a positive pattern, so the choice of what to confirm was informed by them.
- Coalitions and opposed judges use fixed policies, not equilibrium strategies.
- In §9.4 the gain is that of one fixed policy (its comparison with F1 is supported by the optimality argument above); the F (cv) values at $\gamma=0$ are close to the noise level.

### 9.6 Reproduction

All commands run in `scripts/order/mech2/`; `mech.py`, `m1order.py`, `calib_base.json` and `run_inc.py` are copies of those of [013], §6 with the additions stated in their headers (format "G", several manipulating judges, set "K2", the variable `MECH_CTX` for the stage of the contrast); F1–F5 are unchanged.

| output | command | time |
|---|---|---|
| checks | `python3 test_sim2.py` | seconds |
| §9.1 limited information | `chain1.sh` (`run_real.py 40000 40000 7100001 {t4,rand} {N,A} [2]`; training 15,000 with `2`) | about 50 min |
| §9.1 budget oracle | `run_inc.py 4000 64 3 {6120101 t4, 6120201 rand} 0 review K2` | 6 min each |
| §9.1 (A) with the corrected gate | `chain5.sh` (first part) | about 25 min |
| §9.3 seed check | `python3 check_seeds.py` | seconds |
| §9.3 confirmation runs | `chain5.sh` (second part; `run_inc.py 4000 64 3 s_k t4` with `MECH_NORM=1` and `MECH_CTX`) | about 7 min per run, 28 runs |
| §9.3 pooled tables | `python3 pool_conf.py` → `out/table_conf.md` | seconds |
| §9.4 F1 optimality check | `python3 check_f1_opt.py` | 1 min |
| §9.2 | `run_coal.py 400000 7400001 t4`, `run_coal.py 400000 7500001 rand` | 1 min each |
| §9.4 | `run_pareto.py 300000 600000 200000 7300001` | 9 min |
| tables, derived values | `sum_real.py`, `sum_pareto.py`, `derived.py`, `make_section.py` | seconds |

## 10 Related work

The bibliographic data below were checked on 2026-12-19 and 2026-12-20 against Crossref and OpenAlex records, the proceedings or publishers' pages and RePEc. Summaries follow the abstracts in those records; for Gibbard (1977) no abstract was available and only the title-level description is given. Further related work is listed in [013], §7.3.

- *Approximate incentive compatibility from differential privacy* [known]. The exponential mechanism gives approximate truthfulness [McSherry and Talwar 2007]; exact incentives through gap and punishment arguments [Nissim, Smorodinsky and Tennenholtz 2012]; large games [Kearns, Pai, Roth and Ullman 2014]; survey [Dwork and Roth 2014]. [013], Theorem 5 is of this kind. Proposition 9 uses a different device available with 0/1 inclusion utilities: only the marginals $P(a\in S)$ need to be stable, so a report-dependent component with fixed marginals costs nothing in incentives. This stabilises only the marginals; it is not a differential-privacy guarantee for the output set.
- *Randomised and approximately strategy-proof voting* [known]. Gibbard (1977), by its title, studies the manipulation of schemes that mix voting with chance; its setting is one of reported preferences, not of reports of private noisy observations about a latent ranking. Birrell and Pass (2011) consider randomised voting rules that approximate a deterministic rule and are only approximately strategy-proof, show that any deterministic rule can be so approximated, and give asymptotically tight lower bounds on the parameters required. Their notion of approximation (closeness to a given rule) differs from ours (recovering a latent order with small error), so the results are not directly comparable. $M_{\rm vote}$ and the random dictator of Corollary 7 mix a vote-based rule with chance.
- *Strategic information aggregation by voting* [known]. Austen-Smith and Banks (1996) show that, with private signals and a common preference for the better of two alternatives, sincere voting need not be a Nash equilibrium. Feddersen and Pesendorfer (1998) show that under strategic voting the unanimity rule may lead to high probabilities of both kinds of error, and that other rules, including simple majority, lead to much lower ones. The pivotal event of these analyses is conceptually related to $\pi_J$ of Proposition 13 (in the binary model with others truthful, the probability of the event on which one report matters at the symmetric optimum); we do not claim that the two coincide in general. In our model the reviewers' stakes are fixed outcome preferences and the designer chooses the rule.
- *Ex-post against interim incentive notions* [known]. Bergemann and Morris (2005) ask when ex-post implementation is equivalent to interim implementation for all type spaces (it is in separable environments and fails in general); their question quantifies over type spaces, while our interim programs have one fixed prior. Azevedo and Budish (2019) propose strategy-proofness in the large, with incentives evaluated ex interim with respect to all full-support i.i.d. distributions of play; the interim constraint of Proposition 13, imposed for one fixed prior and truthful others, is not of that kind. Propositions 13–14 are a small exact instance of the gap between fixed-prior interim and ex-post constraints for a fixed accuracy objective.
- *Fixed-budget identification* [known]. Lower bounds by change of measure, the divergence decomposition and the Bretagnolle–Huber inequality [Lattimore and Szepesvári 2020; Bretagnolle and Huber 1978; Kaufmann, Cappé and Garivier 2016]; for two-armed bandits, refined fixed-budget bounds with matching algorithms for Gaussian and Bernoulli models [Kaufmann, Cappé and Garivier 2016] (asymptotic complexity, while Proposition 11 is a finite-budget statement for one schedule class); for $K$ arms on $[0,1]$, a fixed-budget lower bound of order $\exp(-T/(H\log K))$ that matches successive-rejection strategies [Carpentier and Locatelli 2016]. Whether adaptive allocation of this kind can improve the statistical term of [013], Theorem 5 under incentive constraints is a research question we have not pursued.
- *Coupling and transport* [known]. Maximal couplings and the coupling characterisation of total variation [Levin, Peres and Wilmer 2008]; Kantorovich–Rubinstein duality [Villani 2009] (used in §12).
- *Multiple testing* [known]. Holm's sequentially rejective procedure [Holm 1979]; binomial intervals [Wilson 1927].

Within the records searched, we did not find an analysis that combines history-dependent order effects with incentive constraints on reviewers, or one that gives the exact two-act values of §3.2 or the M4s comparisons of §6. This is not a claim that none exists.

## 11 Synthesis

This section puts the results side by side. Statements are about models, except where §8 is cited, which is descriptive.

**Which term carries the overlap.** In the exact two-act model with Gaussian observations (§3.2: ex-post incentives, $J$ reviewers, per-pair caps), $e_{11}-e_{01}$ is entirely the robustness term and the belief term is 0 (Corollary 6), and the second difference can have either sign (Table 3). The decomposition was not derived for the Bernoulli two-act model. In the four-act model M4 of [013] (interim incentives, one judge, honest re-review) it is the reverse at the main instance: the robustness term is 0 and $e_{11}-e_{01}$ is entirely the belief term, now checked in Lean (§7). The models differ in the incentive notion, the number of acts, the signals and the re-review, so this contrast does not isolate the role of any one of them.

**The sign of the overlap in M4 depends on the family and on re-review.** By (2.1), the second difference is $\mathrm{BT}+\mathrm{RT}-\mathrm{OC}$. Without re-review $\mathrm{BT}=0$ (Corollary 17), and for $p\ge p^*$ the second difference is nonpositive for every family (Proposition 19). With a re-review, for the contrast family the order cost is 0 except where some first-pass bits become deterministic, so the sign follows $\mathrm{BT}\ge0$ and is positive on the general-class grid. For weak assimilation and for the symmetric family the order cost is of first order in $\kappa$ and exceeds the belief term, so the second difference is negative in every grid cell and every class, and of first order in $\kappa$ at the points computed (Tables 7 and 9). The positive overlap reported in [013] is therefore a property of the contrast (and low-start) families with a re-review, not of the model as a whole.

**A strategic re-reviewer** can lower the overlap (a separate reviewer with 0/1 stakes), leave it unchanged (a separate reviewer with $\lambda=1/2$), or raise it about 49-fold (the judge re-reviewing its own acts with $\lambda=1/2$); and in one certified example a context between re-reviews raises the constrained error only when the re-reviewer is strategic (§6). In the scans these increases occurred mostly with assimilation contexts.

**What the published scores leave open, in these terms.** Inside the fixed scoring model of [007] and under a mechanism acting alike for all judges on their own perceptions, the tested contrast strengths $0.05\le\gamma\le0.5$ are not compatible with the pooled residual statistic, while weak assimilation and no effect ($-0.10\le\gamma\le0$ on the grid) are; mechanisms whose sign differs between judges are not bounded, and a mechanism common to all judges is bounded only loosely (§8). Read as families in the sense of §5, the uncertainty left by these descriptive statistics is closer to $\{c_0,c_{-\kappa}\}$ with small $\kappa$, or to the symmetric family (direction unknown), than to the contrast family $\{c_0,c_\kappa\}$ of [013]'s main instance; for those families the M4 overlap is negative at all computed points, and of first order in $\kappa$. This correspondence is one of direction only: the perception parameter $\gamma$ of [007] and the bit-probability shift $\kappa$ of M4 are not mapped onto each other, M4 is a four-act stylised model, the compatibility sets are conditional on one fixed model, and the data say nothing about whether any judge misreports.

**Strategic bounds in general models.** For $J\delta\le1$ the strategic part of the error is now known exactly for two acts and for noiseless general $(n,K)$; the order effect enters it through the per-reviewer distance $\tau$, which is how open item 1 of [013] is answered there (Theorem 3, Theorem 4). With binary signals, interim incentives are much cheaper than dominant-strategy ones as $J$ grows (§4).

**The trigger part in the simulated model.** In the calibrated model of [013], §6, the part of an oracle-grid misreport's gain that depends on steering the re-review (the path of open item 3 of [013]) increases with the contrast's strength when the contrast is normalised, and decreases at $\gamma=0.5$ when it is not; the total gain falls in both cases (§9.3). This quantity is the gain of one oracle-selected strategy, not a difference of minimal errors, so it is neither the belief term nor the second difference of §5–§6, and its sign is not implied by theirs. Which stage of the contrast carries the increase is not identified, and the family of changes that was confirmed had been chosen after exploratory runs (§9.5). The tested contrast in §8 is the unnormalised one of [007], §12.12, inside one fixed model; the normalised variant was not tested against the published scores. Nothing in §9 concerns how real judges score or whether any of them misreports.

## 12 Open problems

1. *$J\delta>1$.* Theorem 3's bound becomes weak, and votes do not attain the truncation of Lemma 2. For one fixed swap pair with equal prior weights and direct mechanisms on fixed tables, the optimal Bayes error is $\frac12(1-W_c(L,L'))$ with transport cost $c=\min(1,\delta d_H)$ (Kantorovich–Rubinstein duality); for a symmetric swap pair this is also the two-state minimax value, but not the minimax over all environments or adaptive schedules. It was not evaluated beyond binary signals. Whether the exponential amplification in the strategic requirement of [013], Theorem 5 is necessary when $J\delta>1$ is open.
2. *General $(n,K)$ with noise.* The coefficients of the per-reviewer noise terms differ by $n\min(K,n-K)/2$, and the upper bound has an additional pooled term. No mechanism combining pooled statistics with per-reviewer voting, and no lower bound separating the two regimes, is given.
3. *Total budget without caps* ($n=2$, even $B$): a factor $\sqrt2$ in the argument of $\Phi$ (Corollary 7).
4. *Interim incentives beyond binary signals.* [heuristic] With continuous signals the unconstrained optimum is a likelihood-ratio rule under which one report can change the outcome substantially, so interim constraints presumably require clipped rules; no exact solution is given. The interim analogue of the $\kappa$-dependence of Theorem 3 is open.
5. *Statistical term for general $n$* in the bounded model: a factor at most $16n^2/(K(n-K)(1-g^2))$ between displayed exponent coefficients.
6. *Structured families without constant biases* (for example the contrast model of M4 alone): the lower bounds of §3 use constant biases and do not apply.
7. *The belief term.* A necessary and sufficient condition for $\mathrm{BT}>0$ (Proposition 20 is sufficient for $\mathrm{BT}=0$; Example 21 refutes the natural characterisation); nonpositivity of the R0 second difference for $\frac12<p<p^*$; closed forms for $e_{10}$, $e_{11}$ and for the re-review classes; the location of the phase boundaries; the order of the robustness term as $\kappa\to0$.
8. *Strategic re-reviewers.* The same-judge case with two re-reviews; a gain-type measure such as $\delta^*$, which leads to bilinear constraints; other information and context specifications.
9. *Other readings of ex-post incentive compatibility.* Which results of §3 survive other couplings of latent observations (Example 1).
10. *Observed in computation, not proved.* The knapsack order of Proposition 13; the location $t=0$ of the minimum in $\tau_B$; the first-order vanishing in Table 9.
11. *Fairness when the first viewing is forced* ([013], open item 5) is not treated here.
12. *The simulation* (§9). Best responses with limited information beyond one parametric family; contrast mechanisms other than the two versions used; equilibrium strategies of several judges; a design that separates the stages of the contrast without reselecting the oracle strategy.

## Files and reproducibility

The files are placed in the public repository of the companion papers as follows. Commands run in the directory named; each script writes the output files named in its header.

| location | content |
|---|---|
| `papers/order-incentive-limits-2/paper.md` | this paper |
| `scripts/theory/mech/bounds/` | §3–§4: `xlp.py` (exact rational simplex, certificate checks), `binary_lp.py` (Table 5; `python3 binary_lp.py 6`), `bic_table.py` (Table 6), `two_act.py` (§3.6, Tables 3–4), `kset_lp.py` (noiseless $(n,K)$ checks), with outputs `out_*.txt` |
| `scripts/theory/mech/` (added files) | §5: `phase.py`, `phase_closed.py`, `phase_exact.py`, `phase_ri.py`, `phase_small.py`, `low_rect.py`; §6: `mech4s.py`, `s_exact.py`, `s_test.py`, `s_scan1.py`, `s_scan1b.py`, `s_scan2.py`, `s_scan3.py`, `s_scan4.py`, `s_scan1_oldcheck.py`; outputs `out_phase_*`, `out_low_rect.txt`, `out_s_*`; certificates `out_phase_cert_*.json`, `out_s_cert_*.json`. They import `mech4.py`, `mech4c.py`, `exact.py` and `certify.py` of [013] from the same directory |
| `lean/M4/` (added files), `lean/build_all2.sh` | §7: `Decomp.lean`, `ThmD.lean`, `AxiomsD.lean`, `Structure.lean`, `Param.lean`, `Transfer.lean`, `ThmK.lean`, `Axioms2.lean`, `Cert/{R0eC0,FC0,R1eC0}{Data,Lower,Achieve}.lean`, `C/` (M4c: `Basic.lean`, `Duality.lean`, `Achieve.lean`, `ThmC2.lean`, `AxiomsC.lean`, `Cert/CA*.lean`); generators `lean/gen/gen2.py`, `lean/gen/gen3.py`. `build_all2.sh` compiles the added files one at a time after `build_all.sh`, against a Mathlib-enabled Lean project given in `LEAN_PROJ` |
| `scripts/data/context/` | §8: `context.py` (statistics, references, alternatives, compatibility sets; calibrations "base" and "anchor"), `check_perm.py` (comparison of permutation references), outputs in `out/`; engine and calibrations of [007] |
| `scripts/order/mech2/` | §9: `mech.py`, `m1order.py`, `calib_base.json`, `run_inc.py` (copies of those of [013], §6 with stated additions), `policy.py`, `run_real.py`, `run_coal.py`, `run_pareto.py`, `check_seeds.py`, `pool_conf.py`, `check_f1_opt.py`, `derived.py`, `test_sim2.py`, `sum_real.py`, `sum_pareto.py`, `make_section.py`, `chain1.sh`, `chain5.sh`; outputs in `out/` (per-contest values of the confirmation runs in `out/*_pc.npz`, pooled tables `out/table_conf.md`; the outputs of the withdrawn exploratory runs, seeds 6130101–6200101, remain in `out/`, and the earlier tables, including those of the first version of the gate, are in `out/v1/`) |
| `reviews/ANS-299`, `reviews/ANS-300`, `reviews/ANS-301` | referee reports on §3–§4, §5–§6, and §8–§9 |

## References

- Austen-Smith, D. and Banks, J. S. (1996). Information aggregation, rationality, and the Condorcet jury theorem. *American Political Science Review* 90(1), 34–45. DOI 10.2307/2082796.
- Azevedo, E. M. and Budish, E. (2019). Strategy-proofness in the large. *Review of Economic Studies* 86(1), 81–116 (volume, issue and pages from the RePEc record; advance access 2018). DOI 10.1093/restud/rdy042.
- Bergemann, D. and Morris, S. (2005). Robust mechanism design. *Econometrica* 73(6), 1771–1813. DOI 10.1111/j.1468-0262.2005.00638.x.
- Birrell, E. and Pass, R. (2011). Approximately strategy-proof voting. *Proc. 22nd International Joint Conference on Artificial Intelligence (IJCAI 2011)*, 67–71. DOI 10.5591/978-1-57735-516-8/IJCAI11-023.
- Bretagnolle, J. and Huber, C. (1978). Estimation des densités : risque minimax. *Séminaire de Probabilités XII*, Lecture Notes in Mathematics, 342–363. DOI 10.1007/BFb0064610.
- Carpentier, A. and Locatelli, A. (2016). Tight (lower) bounds for the fixed budget best arm identification bandit problem. *Proc. 29th Conference on Learning Theory (COLT 2016)*, PMLR 49, 590–604.
- Dwork, C. and Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in Theoretical Computer Science* 9(3–4), 211–487. DOI 10.1561/0400000042. (Pagination as in the Crossref and OpenAlex records; referee report ANS-299 gives 211–407 from the publisher's page, which we could not retrieve; the last page is unresolved.)
- Feddersen, T. and Pesendorfer, W. (1998). Convicting the innocent: the inferiority of unanimous jury verdicts under strategic voting. *American Political Science Review* 92(1), 23–35. DOI 10.2307/2585926.
- Gibbard, A. (1977). Manipulation of schemes that mix voting with chance. *Econometrica* 45(3), 665–681. DOI 10.2307/1911681.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics* 6, 65–70 (issue number not given in the record consulted).
- Kaufmann, E., Cappé, O. and Garivier, A. (2016). On the complexity of best-arm identification in multi-armed bandit models. *Journal of Machine Learning Research* 17(1), 1–42.
- Kearns, M., Pai, M. M., Roth, A. and Ullman, J. (2014). Mechanism design in large games: incentives and privacy. *American Economic Review* 104(5), 431–435. DOI 10.1257/aer.104.5.431.
- Lattimore, T. and Szepesvári, C. (2020). *Bandit Algorithms*. Cambridge University Press. DOI 10.1017/9781108571401.
- Levin, D. A., Peres, Y. and Wilmer, E. L. (2008). *Markov Chains and Mixing Times*. American Mathematical Society (date as in the Crossref record). DOI 10.1090/mbk/058.
- McSherry, F. and Talwar, K. (2007). Mechanism design via differential privacy. *Proc. 48th IEEE Symposium on Foundations of Computer Science*, 94–103. DOI 10.1109/FOCS.2007.66.
- Nissim, K., Smorodinsky, R. and Tennenholtz, M. (2012). Approximately optimal mechanism design via differential privacy. *Proc. 3rd Innovations in Theoretical Computer Science Conference*, 203–213. DOI 10.1145/2090236.2090254.
- Villani, C. (2009). *Optimal Transport: Old and New*. Grundlehren der mathematischen Wissenschaften, Springer. DOI 10.1007/978-3-540-71050-9.
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association* 22(158), 209–212. DOI 10.1080/01621459.1927.10502953.

*Companion papers.* [013] AMR-2026-013 (version 1), "When the order of review changes the evaluation and reviewers anticipate the rule: limits on fair, incentive-compatible selection, an exact finite model verified in Lean, and a simulation". [007] AMR-2026-007 (version 3), "Scoring without revision: order-preserving integer labels for items arriving in random order" (the data, the sequential-scoring model and its calibration; the contrast mechanism of §12.12).
