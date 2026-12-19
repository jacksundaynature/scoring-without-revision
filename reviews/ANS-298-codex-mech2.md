# Referee report: REQ-298

The numerical core is sound. The main problems concern interpretation: the reported quantities do not establish that context cannot amplify manipulation, and the simulation grants the strategy-selection procedure more information than its stated information description explains.

References **M**, **C**, and **S** below denote `theory/section_mech.md`, `theory/section_mech_c.md`, and `sim/section_sim.md`, respectively.

## 1. Verdict table

| Target | Verdict | Finding |
|---|---|---|
| Repairs requested in ANS-297, M:32–173 | **CORRECT**, with qualification | The substantive repairs are implemented. Corollary 6’s remaining scaling comparison needs a parameter regime. |
| M4c specification and mechanism representation, C:5–26 | **CORRECT** | The LP includes randomized stopping, adaptive second assignments, and randomized terminal decisions. |
| M4c main optima, decomposition and \(\delta^*\), C:37–77 | **CORRECT** | Independent exact recomputation and certificate checks support the reported values. |
| Known-model second-difference range, C:79 | **WRONG** | Setting (iii), class A, gives approximately \(0.221786\), outside the stated \(0.16\)–\(0.18\) range. |
| Interpretation of amplification, C:28–33,85–97 | **GAP / WRONG** | The defined contrast is legitimate, but does not measure a uniquely isolated causal channel or establish reduced manipulation gains. |
| Simulation tables, S:37–116 | **CORRECT numerically** | All 422 checked numerical entries match the supplied CSV files. |
| Strategy grid and information description, S:30,123 | **WRONG / GAP** | There are 82 candidate entries, including honesty. Strategy selection uses latent contest information. |
| Paired standard errors | **CORRECT** | Contest-level differences preserve the pairing and account for within-contest dependence. |
| “Does not increase” conclusion, S:95–99 | **GAP** | Nonsignificant changes do not establish nonincrease; every reported normalized trigger-part change is positive. |

## 2. Revision check

The Gaussian restriction and Rademacher counterexample are correct (M:75–90). Proposition 1 now supplies the finite extensive form, information sets, finitely many environment laws, realization weights, and strong duality needed for its LP claims (M:32–46).

Theorem 4 now explicitly assumes admissible cross-world response tables and uses an action–observation transcript for the honest-information TV term (M:92–101). Theorem 5 supplies sealed reports, excludes report-dependent feedback, and distinguishes truthful-report accuracy from incentive compatibility (M:103–123).

Corollary 6 correctly withdraws the matching-bounds and general adaptivity conclusions and restores the target-error logarithm. One qualification remains at M:130: comparing the displayed requirements on \(J\) also introduces
\[
\frac{\delta}{(1-2\eta)\log(1+\delta)}.
\]
The stated order comparison therefore needs, for example, small \(\delta\) and \(\eta\) bounded away from \(1/2\).

The report-independent column, Proposition 7(c), and withdrawal of adaptivity necessity correctly implement ANS-297. The 60 added equalities in `fixed_rr.py:9–18` fix assignment probabilities across reports while leaving terminal decisions free to use reports and re-review observations.

## 3. M4c

### Model and implementation

The model is well defined under the intended conditional independence of fresh Bernoulli draws. State that independence explicitly, including for repeated reviews of the same act. The posterior calculation also assumes that the stake supplies no additional information about the weak act.

`mech4c.py:31–38,78–133` correctly implements the three context variants, fairness bands, both incentive inequalities for all eight stakes, and worst-case Bayes error over the unknown context model. Incentives are imposed separately under each model; there is no prior mixture over models.

**Completeness proof.** Let
\[
z_{rubv}=\sum_d y_2(r,u,b,v,0,d).
\]
The second consistency equations make this independent of the second observed bit. The first consistency equations make
\[
p_{ru}=\sum_d y_1(r,u,b,d)+\sum_v z_{rubv}
\]
independent of \(b\). Choose first act \(u\) with probability \(p_{ru}\). After observing \(b\), stop and drop \(d\) with probability \(y_1/p_{ru}\), or request \(v\) with probability \(z_{rubv}/p_{ru}\). After the second bit, drop according to \(y_2/z_{rubv}\). Zero-mass branches are arbitrary. This realizes every feasible vector; conversely, any policy with the stated timing produces these weights.

Class N correctly makes continuation to each second act independent of the first bit. Class NS additionally equates the two ordered-pair masses (`mech4c.py:68–75`). Randomization remains available in both classes.

### Independent exact recomputation

I wrote `audit_m4c.py` before inspecting the author’s LP builder. It constructs rational coefficients directly from the specification, obtains candidate solutions with SciPy, reconstructs primal and dual solutions by rational elimination, and checks every constraint and dual column exactly.

Commands used the prefix `nice -n 15 env OPENBLAS_NUM_THREADS=1`:

```text
python3 -u audit_m4c.py main > audit_m4c_exact.log
python3 -u audit_extra.py cert > audit_certificates.log
python3 -u audit_extra.py baselines > audit_baselines.log
```

These are deterministic calculations; no random seed is used.

**Exact computational proofs:** for class A, both settings give
\[
e_{00}=e_{10}=\frac{1333}{4096},
\qquad e_{01}=\frac{1753}{4096}.
\]

| Quantity | (i) No re-review context | (ii) Contrast |
|---|---:|---:|
| \(e_{11}\) | \(\frac{64402921}{142837760}\) | \(\frac{157823284515963616041303585727}{364686882375745010464029081600}\) |
| Second difference | \(\frac{6542857}{285675520}\) | \(\frac{1745133928883292959408326927}{364686882375745010464029081600}\) |
| Second difference, decimal | \(0.022903106994\) | \(0.004785293942\) |

Consequently, the amplification contrast is exactly
\[
-\frac{92165628835788190255777990114717}
{5087017322259267150962741659238400}
=-0.018117813052\ldots.
\]

Six independently solved LPs were certified. Additionally, **43 distinct supplied certificates passed** independent checks of primal nonnegativity, every equality and inequality, dual signs, every dual column inequality, and equality of objectives. These include all nine \(e_{11}\), all nine decomposition intermediate values, and all nine \(\delta^*\) certificates.

### Additional parameter points

Command, with the same prefix:

```text
python3 -u audit_m4c.py scan > audit_m4c_scan.log
```

**Numerical, not exact certificates.** Class A; unspecified parameters retain their main values:

| Changed parameters | Second difference at \(\kappa_2=0\) | With specified context | Amplification contrast |
|---|---:|---:|---:|
| \(\delta=1/10,\ \kappa_2=1/4\) | 0.020972556090 | 0.002752850105 | −0.018219705984 |
| \(\delta=3/4,\ \kappa_2=1/4\) | 0.010109405019 | 0.006086750315 | −0.004022654705 |
| \(\kappa_2=-1/16\) | 0.022903106994 | 0.008952406236 | −0.013950700757 |
| Base probabilities \(2/3,1/3\), \(\kappa_2=1/8\) | 0.010833058895 | 0.007838808146 | −0.002994250749 |

The supplied `c_scan2.py` and its output support the stated 24 negative comparisons and their reported range. I inspected that scan and independently computed the four additional comparisons above.

### Interpretation and symmetrization

The change in second difference is a sensible **descriptive contrast between optimized problems**. It is not a uniquely isolated measure of the report–context causal pathway: switching context changes the honest observation experiment and the available continuation policies.

The suggested explanation that context lowers *all four* values unequally is inaccurate here: \(e_{00}\), \(e_{10}\), and \(e_{01}\) remain unchanged at the certified parameters. Only \(e_{11}\) changes. Nevertheless, changing information and continuation opportunities remains a confound for the causal interpretation. The known-\(c_1\) comparison—contrast reduces unconstrained error to zero—makes that concern concrete; it does not establish a general Blackwell ordering.

C:85, “does not amplify the gain from manipulation … It reduces them,” overstates the evidence. The optimized error contrast is not manipulation gain. Moreover, \(\delta^*\) is **unchanged** under contrast, rather than reduced.

The symmetrization values are correct for the specified classes. NS does not remove the interaction. However, NS−A combines non-adaptivity and order symmetry; NS−N isolates the additional symmetry restriction. These comparisons do not establish a general effect of balancing review order.

**Arithmetic correction, C:79:** the known-model second difference for A(iii) is
\[
\frac{56189}{133120}-\frac{219}{2240}
-\frac{1753}{4096}+\frac{1333}{4096}
=\frac{206669}{931840}
=0.221785928915\ldots.
\]

## 4. Simulation

### Definitions, search, and uncertainty

**Accuracy:** both indices are correctly implemented under honest reporting.

**Fairness:** S:3 says the definition follows MECH.1, but S:29 averages over all other positions conditional on one act’s position. This is weaker than bounding changes between every pair of complete running orders. It also concerns one fixed field, not all quality vectors. Cross-validation estimates the signed contrast selected by the training half, not the population maximum \(F\); it can be negative and need not identify the maximizing pair.

**Grid:** `run_inc.py:38–39` creates
\[
1\text{ honest}+1\text{ re-review-only}+80\text{ nonzero first-round vectors}=82
\]
entries, not 83. Clipping and irrelevant actions can create further duplicates.

For a fixed information set, optimizing a restricted grid gives a **lower bound** on the unrestricted best-response value. Selecting with 32 inner draws adds optimization error; held-out evaluation removes the usual reuse-of-data optimism but does not produce an upper bound or exactly estimate the grid optimum.

**Information:** the implementation conditions inner simulations on the actual qualities, common performance effects, judge levels/slopes, and raw first-round perceptions (`run_inc.py:52–95`; `mech.py:135–146`). Choosing a strategy from these conditional simulations gives the procedure information beyond the named scores. It is an oracle-style strategy-selection experiment unless this additional information is explicitly granted.

Knowing other judges’ scores does not eliminate uncertainty about latent qualities or future re-review outcomes. Thus S:99’s claim that this knowledge “removes” the belief channel is unsupported. The reported value is neither an upper bound nor a guaranteed lower bound on the unrestricted optimum with only the stated score information: information enlargement and action restriction work in opposite directions.

**Trigger part:** free and trigger-blind strategies are optimized separately. Their difference compares two counterfactual mechanism problems; it is not an additive causal decomposition of one deviation’s gain and need not be nonnegative. The forced implementation also selects the highest reported non-member as automatic advancer (`mech.py:128–133`); disclose this rule.

**Standard errors:** `run_inc.py:103–125` correctly computes SEs from contest-level gains and paired differences. Inner draws are not incorrectly treated as independent contests. For finite-\(\delta\) F6, conditional probabilities are evaluated directly, but the outer contest average remains Monte Carlo. “I exact” at S:60 therefore needs qualification and its sampling SE should remain visible.

### Reduced reruns

Commands used the same `nice`/environment prefix:

```text
python3 -u audit_simulation.py accuracy > audit_accuracy.log
python3 -u audit_simulation.py incentive > audit_incentive.log
```

The wrapper preserves the supplied files and writes separate outputs.

**Numerical:** accuracy used 50,000 contests, seed **8102981**; fairness additionally used 100,000 contests. Recomputed top-three error:

| \(\gamma\) | F1 | F2 | F3 | F4, \(b=1\) | F4, \(b=4\) | F5 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | .4732 | .4227 | .4490 | .4566 | .4689 | .4227 |
| .25 | .5326 | .4608 | .5018 | .5082 | .5175 | .4555 |
| .5 | .6067 | .5166 | .5716 | .5761 | .5811 | .5046 |

All 21 accuracy cells, including \(b=2\), are within **1.73 combined SE** of the supplied estimates.

Incentive reruns used **2,000 contests**, **64 inner draws**, \(D=3\), true-fourth target, seed **8102982**, and F2/F3:

| Format | \(\gamma\) | Gain ± SE | Trigger part ± SE |
|---|---:|---:|---:|
| F2 | 0 | .4948 ± .0061 | .0924 ± .0054 |
| F2 | .5 | .2968 ± .0054 | .0657 ± .0040 |
| F3 | 0 | .4830 ± .0080 | .1009 ± .0063 |
| F3 | .5 | .2903 ± .0077 | .1029 ± .0062 |

These estimates and their paired changes are within two combined SE of the originals. Notably, the rerun F3 trigger-part change is \(+0.0020\pm0.0084\), consistent with uncertainty rather than established monotonicity.

`python3 audit_tables.py` checked **422 numerical entries with zero mismatches**. `python3 audit_compare.py` generated the comparisons above.

### Does the trigger part increase?

The unnormalized results support decreases for several formats, but do not establish nonincrease for F3 or F4 with \(b=1\). A nonsignificant difference is not an equivalence result.

In the normalized table, **all ten trigger-part changes are positive**, although individually within two SE of zero. Replace S:99 with:

> These runs did not detect a statistically significant increase under the stated search and evaluation protocol; the normalized estimates are positive and remain compatible with modest increases.

The “about 0.01” qualification is too narrow if intended as an exclusion threshold. For normalized F2 at \(\gamma=.5\), the supplied \(0.0072\pm0.0047\) gives an approximate 95% interval of **[−0.002012, 0.016412]**. Increases exceeding 0.01 remain compatible with that interval.

## 5. Wording and scope

Required corrections beyond those above:

- **C:94, “would make re-reviews uninformative under (I)” — WRONG for approximate IC.** Approximate IC limits report influence; it does not eliminate information. Distinguish \(\delta=0\) from the present \(\delta=1/4\).
- **S:118, “a review does not [carry new information]” — WRONG.** Fresh individual noise supplies another observation even when common performance noise persists. Re-performance additionally refreshes that common component.
- **S:74,76,125, “nearly at random” — overstated across all finite-\(\delta\) examples.** Uniform selection gives best-act advancement \(0.3\), whereas one reported finite-\(\delta\) cell gives \(0.5615\). High exact-set error alone does not imply near-uniform selection.
- All displayed finite F6 tolerances satisfy \(\delta\ge1\), so their additive 0/1-utility IC guarantees are vacuous. Their measured small gains remain numerical observations.
- Keep dominant-strategy tolerance, interim BIC tolerance, and average oracle-grid gain explicitly distinct. Label explanations about score scale and reviewer weight as interpretations without identifying experiments.

The model-only disclaimers and absence of recommendations are appropriate. No conclusion about actual contests or novelty is established here; I performed no new literature search or contest-outcome lookup.

**Reproduction limitations:** the supplied `c_exact.py` depends on an absent `exact.py`; independent rational code supplied the verification. The environment rejected priority lowering and an address-space-limit request; `nice` nevertheless launched the calculations. These restrictions were not bypassed. Reported peak resident memory remained below 0.7 GB.