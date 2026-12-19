# Referee report: REQ-288

**Verdict: revision required.** The main numerical findings reproduce. The principal problems are a sign error in Theorem 12.7’s statement, two overclaims in Proposition 12.8, confusion between reversal probability and its change, and unsupported transitions from model results to interpretations of observed margins.

References below use **S** = `section_gap_style.md`, **D** = `data_section_gapstyle.md`. Numerical results are simulations or data recomputations, not proofs.

## 1. Verdict table

| Location | Claim | Verdict |
|---|---|---|
| S15–16 | Gaussian reversal formula for a shift “added” to targets | **WRONG as written.** The formula requires subtracting \(p_k\), as in §12.2. |
| S18; S23(a) | Evenness, maximum at zero, monotonicity, preservation under slope mixing | **CORRECT**, with positive slopes, positive penalty difference and nonzero noise. |
| S19; S23(b) | Gaussian tail bound | **CORRECT conditional on slopes.** Do not replace random parameters by their averages. |
| S20 | Half-width asymptotics | **CORRECT conditional on slopes.** |
| S23(c) | Step-function argument for the large-shift limit | **GAP.** The boundary limit is \(1/2\), not zero; a squeeze argument repairs the proof. |
| S21; S23(d) | Zero expected swap effects without position dependence under R0/R1 | **CORRECT**, with exchangeable noise and tie-breaking. Rounding and clipping are allowed here. |
| S23, Gaussian calculation | Cancellation of levels and variance calculation | **CORRECT** after repairing the sign convention and omitting continuous-score jitter. |
| S147, first two sentences; S150(a) | Order-free type preferences preserve exchangeability | **CORRECT** under §12.2’s exchangeable inputs and the same scoring function at every position. |
| S147, final sentence | “Only dependence on neighbours’ types can” create order effects | **WRONG.** Explicit position dependence or nonlocal history also suffices. |
| S148; S150(b) | Run-length probabilities, expectations, independent switch indicators | **CORRECT** for independent equiprobable types. |
| S149–150(c), pairwise inequalities | Fatigue favours the first act; novelty disadvantages it | **CORRECT** for nonnegative parameters, type-independent symmetric noise and the specified R0/N model. Strict fatigue advantage requires nondegeneracy. |
| S149–150(c), later positions | Positions \(2,\ldots,n\) exchangeable under novelty | **CORRECT** under those assumptions. |
| S149 | Novelty “acts exactly like a random low start on the first act alone” | **WRONG** if the original baseline score distribution is retained. |
| S149 | Fatigue expectations \(0,0.5,0.75,0.875\) | **CORRECT** as run lengths; multiply by \(-\delta_F\) for target shifts. They are not advancement effects. |
| S99–102, S120 | Generalizations from pairwise results and numerical curves | **GAP**, with the specific probability error at S102 **WRONG**. |
| D5–70 | Reported descriptive aggregates | **CORRECT numerically under the supplied ranking convention**; unresolved ties require disclosure. |
| S190–205; D72 | Power and compatibility conclusions | **GAP** between the synthetic design, permutation references and claims about real effect sizes. |

## 2. Gaps, repairs and counterexamples

**Theorem 12.7.** Write “a penalty \(p_k\) subtracted from every target.” For raw continuous totals,

\[
T_U-T_D=\frac K{s_0}\Delta-J(p_a-p_b)+E,\qquad
E\sim N\!\left(0,\frac{2\tau^2K^2+2\sigma^2Q}{s_0^2}\right).
\]

This proves the displayed reversal formula. Require \(K>0\), \(\nu>0\), independent Gaussian act errors, common judge slopes across acts, no learning, disclosure adjustment, revision, rounding, clipping or consistency projection. The \(0.5u_k\) perturbation in §12.2 must be omitted for R0; otherwise the difference is not Gaussian. The simulation correctly omits it.

For \(\Delta\ge0\),

\[
S'_{\rm rev}(\Delta)=
\frac{\varphi((\varepsilon+\Delta)/\nu)
-\varphi((\varepsilon-\Delta)/\nu)}{\nu}\le0.
\]

Integrating the Gaussian density over the defining interval gives the tail bound. For the large-shift half-width proof, evaluate at \((1-\alpha)\varepsilon\) and \((1+\alpha)\varepsilon\), then let \(\alpha\downarrow0\).

S99’s “between \(1.18\nu\) … and about \(\varepsilon\)” should be replaced by **two asymptotic regimes**, not a universal interval. Indeed, for finite positive \(\varepsilon/\nu\), \(S_{\rm rev}(\varepsilon)>S_{\rm rev}(0)/2\), so the half-width exceeds \(\varepsilon\). Neither the Gaussian formula nor its monotonicity theorem covers R3, HEAP, or top-three advancement.

**Proposition 12.8.** Replace “only neighbours” by “some violation of permutation-equivariance is necessary.” A position-specific bonus creates an order effect without consulting neighbours; dependence on the first act’s type can do so through nonlocal history.

For novelty, put \(p=1-1/m\). The later bonuses are independent \(J\delta_V B_k\), with \(B_k\sim\mathrm{Bernoulli}(p)\). For \(m\ge2\), novelty increases

\[
\operatorname{Var}(T_2-T_3)
\quad\text{by}\quad
2J^2\delta_V^2p(1-p).
\]

Changing only the first act’s score cannot change \(T_2-T_3\). Thus the claimed exact equivalence fails. The valid statement is that novelty singles out the first position while leaving later positions exchangeable.

**Other necessary corrections.**

- **S102:** “in the base model 0.003” is a swap difference, not reversal probability. Independently, at \(\Delta=1\), reversal probabilities were **0.017625 (SE 0.000281)** and **0.013935 (0.000249)**; their difference was 0.003690.
- **S100:** equality between pairs \((1,10)\) and \((3,4)\) applies to R0/R1 with the step penalty. Under R3 it fails substantially: at zero gap, advancement effects were −0.4942 versus −0.3853.
- **S120 and D3/D32:** a theorem about latent quality gaps does not imply a monotone pattern conditional on observed score margins. Those margins already contain order effects and noise. A small *mean signed* quality difference also does not place individual contests inside a half-width.
- **S185:** rounding matters independently of clipping. Subtracting 0.25 from targets 90.49 and 90.51 changes rounded scores by 0 and −1 respectively. Near-proportional average changes here are numerical findings.

## 3. Independent re-simulation

I implemented the scoring rules independently in `independent.py`, using the published three-decimal parameters. The calibration JSON files were absent, preventing exact full-precision reproduction.

Commands used included:

```text
python3 independent.py swap 200000 288101
python3 independent.py boundary 200000 288102
python3 independent.py style 200000 288103
python3 independent.py power 4000 288104
python3 independent_extra.py
python3 matched_checks.py boundary
python3 matched_checks.py power
python3 checks.py
python3 details.py
```

Runs were sequential, with BLAS/OpenMP threads set to one. Results are retained in the corresponding `independent_*.txt` and `matched_*.txt` files. `independent_extra.py` uses seed 288105. Matched checks independently generate the published random arrays with seeds 2851102/2851103.

A subsequent cross-engine check on 10,000 contests, seed 288301, found identical integer scores in all tested configurations; maximum continuous-score discrepancy was \(4.3\times10^{-14}\).

**Swap curves, positions (1,10), 200,000 contests.** Parentheses contain paired SEs. “Weak” means R3, \(\theta=0.5\), step penalty 2; other step rows use penalty 1.5.

| \(S_{\rm rev}\) | \(\Delta=0\) | 0.25 | 0.5 | 1 |
|---|---:|---:|---:|---:|
| R1 | −.0034 (.0022) | −.0017 (.0017) | .0001 (.0012) | .0001 (.0004) |
| R3 base | .0312 (.0022) | .0277 (.0017) | .0188 (.0012) | .0037 (.0004) |
| R0 step | .8991 (.0010) | .8490 (.0009) | .7042 (.0010) | .2918 (.0010) |
| R1 step | .8945 (.0010) | .8452 (.0009) | .7022 (.0010) | .2960 (.0010) |
| R3 step | .5816 (.0017) | .5186 (.0014) | .3691 (.0012) | .0925 (.0006) |
| Weak | .7198 (.0015) | .6518 (.0013) | .4862 (.0012) | .1457 (.0008) |
| HEAP-b | .4000 (.0020) | .3641 (.0016) | .2768 (.0013) | .0940 (.0007) |

| \(S_{\rm adv}\) | \(\Delta=0\) | 0.25 | 0.5 | 1 |
|---|---:|---:|---:|---:|
| R1 | .0017 (.0020) | .0007 (.0016) | −.0006 (.0013) | .0003 (.0007) |
| R3 base | −.0297 (.0019) | −.0261 (.0016) | −.0196 (.0013) | −.0054 (.0007) |
| R0 step | −.7325 (.0011) | −.7515 (.0010) | −.6996 (.0011) | −.4506 (.0011) |
| R1 step | −.7276 (.0011) | −.7463 (.0011) | −.6962 (.0011) | −.4536 (.0011) |
| R3 step | −.4942 (.0016) | −.4723 (.0015) | −.3813 (.0013) | −.1667 (.0009) |
| Weak | −.5959 (.0014) | −.5880 (.0013) | −.5051 (.0013) | −.2605 (.0010) |
| HEAP-b | −.3392 (.0017) | −.3403 (.0016) | −.3021 (.0014) | −.1836 (.0011) |

These agree with the reported curves within Monte Carlo variation. Additional \((3,4)\) and \((5,6)\) checks reproduce the principal position comparisons.

At zero gap, the paired contribution of **rounding/clipping** was **−0.004285 (0.000480)**; adding **order consistency** contributed **−0.312167 (0.001504)**. Thus the decomposition is reproduced, although “negligible” should mean practically small, not statistically indistinguishable from zero.

Slope integration with 20,000 draws, seed 288302, gave half-widths **0.535900, 0.557683, 0.649232, 0.807592** for penalties 0.25, 0.5, 1, 1.5. These reproduce Table 12.11e.

**Boundaries with total gap \(g\le1\).** These include ties, not just exactly one-point margins. The following matched-seed independent results closely reproduce Tables 12.11f–g.

| Rule/regime | \(P(g\le1)\) | \(P(q_3<q_4\mid g\le1)\) | Former fourth advances | Selected set changes |
|---|---:|---:|---:|---:|
| R1/N | .2730 (.0010) | .4624 (.0021) | .0000 | .0000 |
| R3/N | .2665 (.0010) | .4639 (.0022) | .2310 (.0018) | .2495 (.0019) |
| R1/A | .2733 (.0010) | .4653 (.0021) | .2552 (.0019) | .2683 (.0019) |
| R3/A | .2612 (.0010) | .4610 (.0022) | .2878 (.0020) | .3129 (.0020) |
| Weak/A | .2499 (.0010) | .4767 (.0022) | .3215 (.0021) | .3306 (.0021) |
| R1 step/A | .2745 (.0010) | .4720 (.0021) | .3186 (.0020) | .3239 (.0020) |
| HEAP-b/A | .1766 (.0009) | .4733 (.0027) | .3772 (.0026) | .4332 (.0026) |

The last two columns are **different estimands**. Table 12.11g measures the former fourth act’s advancement, not every change in outcome. R1/N’s zero is an exact act-attached invariance, not merely an observed zero.

**First-position advancement, effect 0.5, seed 288103:**

| Mechanism | R0 | R1 | R3 |
|---|---:|---:|---:|
| Fatigue/satiation | .36145 (.00107) | .36122 (.00107) | .33303 (.00105) |
| Novelty/freshness | .26291 (.00098) | .26310 (.00099) | .27019 (.00099) |

These reproduce the reported first-position effects.

**Power.** The independent matched-seed implementation reproduces all seven effect sizes. Parentheses below are approximate SEs from 500 paired bootstrap resamples, seed 288401, including uncertainty in the estimated null thresholds.

| Scheme/rule/mechanism | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Broad/R1/F | .361 (.027) | .874 (.018) | .990 (.003) | 1.000 (.000) | 1.000 (.000) | 1.000 (.000) | 1.000 (.000) |
| Broad/R1/V | .199 (.020) | .608 (.030) | .907 (.014) | .993 (.003) | 1.000 (.000) | 1.000 (.000) | 1.000 (.000) |
| Broad/R3/F | .084 (.010) | .157 (.018) | .228 (.020) | .290 (.024) | .393 (.030) | .459 (.027) | .519 (.030) |
| Broad/R3/V | .071 (.007) | .122 (.014) | .197 (.019) | .258 (.021) | .359 (.027) | .423 (.030) | .496 (.032) |
| Strict/R1/F | .073 (.005) | .129 (.011) | .206 (.016) | .296 (.020) | .461 (.025) | .599 (.028) | .783 (.022) |
| Strict/R3/F | .052 (.003) | .059 (.004) | .059 (.004) | .062 (.005) | .067 (.005) | .070 (.005) | .069 (.005) |

Displayed zero SEs reflect finite empirical samples, not certainty. A separate 4,000-dataset run with 8,000 independently generated null datasets supports the same conclusions.

Necessary qualifications: this is power for a **synthetic design**, not the actual dataset. Contest sizes, panels, type–quality associations and missingness differ. In the matched strict scheme, **42/2,000 statistics were undefined**; the code drops them for threshold estimation but counts them as non-rejections for power. State that policy explicitly.

## 4. Data recomputation

Command: `python3 independent_data.py`, seed **288201**; 10,000 order permutations and 2,000 permutations per style reference. Output: `independent_data.txt`.

The supplied data contain **1,463 cells, 199 appearances and 21 contests**. Joins to labels succeeded.

The sorted third–fourth gaps are:

```text
1, 1, 1, 2, 2, 3, 3, 5, 5, 6, 6, 7, 7, 8, 9, 10, 11, 15, 19, 26, 38
```

The median is **6**. The other reported medians/ranges reproduce: \(g_{23}=8\), range 0–45; \(g_{45}=3\), range 0–29.

Excluding the first contest gives **13 close and 7 other contests**. Higher-ranked acts performed later in **5/13 and 3/7**, or **4/12 and 1/5** after excluding fixed-last pairs. Judge comparisons reproduce **50/12/35** and **33/4/10** for higher/equal/lower.

| Margin per column | Higher act later | Share | Permutation mean | 95% reference range |
|---|---:|---:|---:|---:|
| 0 | 3/11 | .273 | .546 | .273–.818 |
| (0,1] | 47/97 | .485 | .500 | .423–.577 |
| (1,2] | 25/43 | .581 | .525 | .395–.651 |
| (2,4] | 12/19 | .632 | .500 | .316–.684 |
| >4 | 5/8 | .625 | .500 | .250–.750 |

Fixed-last exclusions reproduce **2/10, 42/87, 22/39, 11/17, 4/6**.

**Ranking caveat:** two pairs remain tied after both total scores and judge-majority comparisons. The supplied sorting code resolves them by stable input order. Consequently, “official adjacent places” is not fully established by these CSVs. Document the convention or exclude unresolved ties; one member cannot simply be called higher-ranked.

**Style results reproduce:**

- Strict coverage: **44/199 = 22.1%**, comprising A=21 and B=23.
- Broad coverage: **156/199**, additionally mixed=37 and C=75; unknown=43.
- Strict eligible pairs: **14**, comprising 4 same and 10 different; contrast **−0.646846**.
- Broad eligible pairs: **116**, comprising 44 same and 72 different; contrast **−0.236163**.
- Position-band/current-type adjusted contrast: **−0.145217**, using **96** observations in strata containing both groups.
- Recent-period broad contrast: **−0.151078**, from 91 eligible pairs.
- Between-judge SD contrasts: **0.523144** overall and **0.109077** recently.

Independent broad-scheme references were:

| Reference | Mean | 95% range |
|---|---:|---:|
| Types attached to acts; positions permuted | −.1209 | [−.3839, .1436] |
| Positions fixed; types permuted | .0057 | [−.3096, .3355] |

These agree with the draft’s finite-permutation results.

The classification description honestly discloses sparse coverage, current rather than historical labels, and residual category C. The classifier contains no score-reading operation. However, the original article cache and assignment chronology were unavailable, so complete label reconstruction and the claimed pre-join timing remain **unverified**. Current encyclopedia descriptions may also reflect historical success; absence of direct score input does not establish statistical independence.

## 5. Wording and prior work

Replace the conclusion by:

> These descriptive comparisons show no clear sequence pattern relative to the chosen references. They do not establish absence of an effect. The simulations illustrate limited sensitivity under specified scoring and label models; they do not provide confidence bounds for real sequence effects.

Permutation reference intervals are **not effect-size confidence intervals**. Reference (b) also destroys type–score associations, unlike reference (a). Comparing the raw −0.236 directly with a model having zero type-level differences overlooks the negative baseline in reference (a).

At S134, replace “neither position is favoured” with “the systematic difference is small.” At S203, replace “any realistic effect” with the actual parameter range studied. No specific-year counterfactual appears in these drafts; retain S122’s explicit generic-model qualification.

Bibliographic records and accessible abstracts were checked on **19 December 2026, JST**:

- The [2006 sequential-performance study](https://doi.org/10.1037/1076-898X.12.3.166) supports both assimilation and contrast, depending on similarity versus difference focus. Same-type contrast is therefore an analogy, not its direct prediction.
- The [2003 comparison-process review](https://cir.nii.ac.jp/crid/1360855569772873216?lang=en), [2014 speed-dating paper](https://ideas.repec.org/a/tpr/restat/v96y2014i3p444-457.html), and [2018 financial-market paper](https://www.nber.org/papers/w23883) have the cited bibliographic details.
- [Daily Horizons](https://www.psychologicalscience.org/journals/psychological-science/0956797612459762/) concerns narrow bracketing; its abstract explicitly distinguishes contrast as an alternative explanation.
- The [2012 calibration paper](https://www.sciencedirect.com/science/article/pii/S0749597812000763) predicts avoidance of both extremes initially, not specifically a low start.
- Add the [2016 gambler’s-fallacy study](https://academic.oup.com/qje/article/131/3/1181/2590011): it reports negatively autocorrelated decisions, strengthened by similarity and streaks. Outcome streaks are distinct from repeated style labels.

S209 appropriately calls the mechanisms stand-ins rather than tests. Preserve that distinction.

## 6. Optional exact top-three theorem

**[Proved.]** Under the repaired continuous model, condition on all qualities and slopes. Remove the common additive total and rescale by \(s_0/K\). Then

\[
Y_i\sim N(\mu_i,v)\quad\text{independently},\qquad
\mu_i=q_i-\frac{s_0Jp_i}{K},\qquad
v=\tau^2+\sigma^2Q/K^2>0.
\]

Let \(F_i,f_i\) be their CDFs and densities. The exact advancement probability is

\[
P(i\text{ advances}\mid q,\kappa)
=
\int_{\mathbb R} f_i(t)
\sum_{r=0}^{2}[z^r]
\prod_{\ell\ne i}
\left(F_\ell(t)+(1-F_\ell(t))z\right)\,dt.
\]

**Proof.** Conditional on \(Y_i=t\), the events \(Y_\ell>t\) are independent Bernoulli events. The product is their count-generating polynomial. Summing coefficients of degrees zero through two gives the probability that at most two opponents exceed \(i\); integration removes the conditioning. Continuous scores have no ties. Averaging over qualities and slopes gives the unconditional probability. ∎