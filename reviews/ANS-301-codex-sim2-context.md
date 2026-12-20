# REQ-301 — Referee report

**Overall verdict: major revision required.**

The numerical transcription is largely correct: all 50 simulation-table rows match their source outputs, and an independent implementation reproduces the principal data statistics and model-based p-values. However, the simulation pooling treats overlapping batches as independent, the disclosure-A policy contains a gate error, and the residual permutation procedure does not preserve the dependence created by removing act effects. The data summary also describes a common-effect parameter range that was actually calculated under a different mechanism.

Evidence labels below distinguish **PROVED** arguments, **NUMERICAL** checks with stated scope, and **HEURISTIC** interpretations.

## 1. Verdict table

| Part | Verdict | Assessment |
|---|---|---|
| A1: limited-information restrictions | **CORRECT**, with wording corrections | The implemented reports use permitted information. No future-information leakage was found. The claimed equivalence between perceptions and honest scores is false. |
| A1: disclosure-A gate | **WRONG** | The implementation suppresses penalties when fewer than three other acts have been scored, contrary to its specification. |
| A1: training/evaluation separation | **CORRECT** | Training and evaluation streams are disjoint; oracle selection and evaluation use separate inner draws. |
| A1: oracle comparison | **CORRECT** as a numerical comparison; **GAP** as an information comparison | The “never more than two combined SE below” observation checks out. Different action restrictions prevent attributing the differences solely to information. |
| A2: several strategic judges | **CORRECT** within the stated fixed-policy model | Scenario construction, paired differences and interaction arithmetic are consistent with the specification. These are not equilibrium results. |
| A3: pooled trigger effects | **WRONG** uncertainty calculation; **GAP** in confirmatory claims | Adjacent runs share six of their sixteen batches. The stated independence and pooled SEs are incorrect. |
| A3: attribution to re-review context | **GAP** | The stage interventions provide useful evidence, but do not establish a stage difference or uniquely identify the proposed causal path. |
| A4: format comparison | **CORRECT** for the reported point-estimate comparison; **GAP** for the population Pareto front | The fixed-policy objection has a useful repair: that policy is pointwise optimal for F1. The position statistic and front-membership uncertainty still require qualification. |
| B1: statistics and identification | **CORRECT** descriptive statistics; **GAP** in mechanism-specific interpretation | The projection argument is correct in standardised-score units. Neither slope uniquely identifies a behavioural mechanism. |
| B2: pooled statistics and p-values | **CORRECT** computationally | Independently reproduced, including both calibrations. |
| B3: reference distributions and specification history | **WRONG** as a general residual randomisation test; otherwise **GAP** | The model procedure is a valid fixed-model simulation comparison, not a calibration-aware empirical test. The notes document an analysis plan but do not independently establish its chronology. |
| B4: gamma conversion | **CORRECT** as conditional grid compatibility; **WRONG** identification of the common-effect range | Both gamma grids use the own-perception mechanism. No corresponding gamma grid was calculated for the purely common mechanism. |
| B5: privacy and behavioural language | **CORRECT** privacy handling; wording revisions needed | No supplied judge or act names appear in either section. No individual motives or misconduct are alleged. Several mechanism labels and conclusions sound more identifying than the analysis supports. |

## 2. Findings by severity

### Critical — A3: the supposedly independent runs contain identical batches

**Location:** `sim2/section_sim2.md:86`, “Four further independent runs”; `sim2/run_inc.py:49,71–76`; `sim2/sum_power.py:1–3,35`.

**PROVED.** Each 4,000-contest run consists of sixteen batches of 250 contests, with batch seeds

\[
s+1000b,\qquad b=0,\ldots,15.
\]

Successive run seeds differ by 10,000. Consequently,

\[
6120101+1000(10+b)=6130101+1000b,\qquad b=0,\ldots,5.
\]

These are identical seeds for identical-sized calls. The re-review streams also coincide because their seed offsets and draw dimensions are identical. This repeats six complete batches between adjacent runs.

**NUMERICAL verification:** all generated input arrays were identical for the first overlapping pair tested.

| Experiment | Reported contests | Distinct contests | Repeated batch occurrences |
|---|---:|---:|---:|
| Original contrast, five runs | 20,000 | 14,000 | 24 |
| Normalised contrast, nine runs | 36,000 | 24,000 | 48 |
| Either stage-only experiment, four runs | 16,000 | 11,500 | 18 |

The averaging arithmetic in Table SIM2.3 is reproduced correctly, but its independence assumption is false.

For independent unique contest outcomes with common variance \(v\), and multiplicities \(m_i\),

\[
\operatorname{Var}\!\left(\frac{\sum_i m_iX_i}{\sum_i m_i}\right)
=v\frac{\sum_i m_i^2}{(\sum_i m_i)^2}.
\]

Relative to treating every occurrence as independent, the variance factors are respectively **1.6**, **5/3**, and **1.5625**. The corresponding SE factors are approximately **1.265**, **1.291**, and **1.250**. These are design-based population factors, not reconstructed finite-sample corrected SEs.

For the normalised, both-stage results at \(\gamma=0.5\), applying this SE sensitivity changes the five reported z-ratios to approximately **4.30, 2.48, 2.52, 2.41, 4.25**. Thus the claim at `section_sim2.md:113` that all five survive the stated 2.81-SE threshold is not supported.

**Required repair:** use disjoint random streams, or retain contest identifiers and account explicitly for repeated observations. Regenerate uncertainty estimates and dependent claims.

#### A sensitivity analysis using disjoint existing runs

**NUMERICAL.** I selected runs by a deterministic seed-spacing rule, excluding the original discovery run and all batches overlapping it:

- Normalised: seeds 6140101, 6160101, 6180101, 6200101; 16,000 contests.
- Original: seeds 6140101, 6160101; 8,000 contests.

The selected runs are mutually disjoint within each analysis.

| Format | Normalised: change in trigger part at \(\gamma=0.5\) | z | Original: change in trigger part at \(\gamma=0.5\) | z |
|---|---:|---:|---:|---:|
| F2 | 0.00950 ± 0.00243 | 3.92 | −0.02915 ± 0.00325 | −8.96 |
| F3 | 0.00680 ± 0.00305 | 2.23 | −0.01535 ± 0.00442 | −3.47 |
| F4, \(b=1\) | 0.00565 ± 0.00256 | 2.20 | −0.01300 ± 0.00368 | −3.54 |
| F4, \(b=4\) | 0.00375 ± 0.00171 | 2.19 | −0.01035 ± 0.00244 | −4.24 |
| F5 | 0.00940 ± 0.00243 | 3.88 | −0.03060 ± 0.00325 | −9.41 |

This supports a narrower conclusion:

- All five normalised estimates are positive and exclude zero using unadjusted 95% intervals.
- Only F2 and F5 exceed 2.81 SE.
- All five original-version decreases exceed 2.81 SE in magnitude.

This is a sensitivity analysis selected during review, not a preregistered confirmation.

### Major — A1: the disclosure-A gate contradicts its specification

**Location:** `sim2/policy.py:21–23,85–91`; `sim2/section_sim2.md:15`.

The specification says that with fewer than three other acts scored, competitors are always penalised. The code instead assigns the unavailable third-best total the value \(-\infty\). Once the target has appeared, this makes `PT - third > W_GATE` true and switches the penalty off.

**PROVED counterexample, numerically executed:** take five judges, all honest scores equal to 90, the target first, and policy `(3,3,2,3,3,1)` without a budget. The first four reports are:

| | Reports |
|---|---|
| Specified behaviour | 93, 87, 87, 87 |
| Implemented behaviour | 93, 90, 90, 90 |

This is not merely an unused candidate. The selected A policy for the budgeted true-fourth target, F5, \(\gamma=0.5\), has its gate enabled.

**Required repair:** allow the gate to suppress a penalty only after at least three *other* acts have been scored. Retrain and reevaluate the A families before retaining the A-versus-N conclusion. A corrected-family optimum cannot be inferred by editing the existing table.

### Major — B3: independently permuting residual rows is not a valid general null procedure

**Location:** `context/section_context.md:24`; `context/context.py:67–85`.

**PROVED.** Removing act effects imposes

\[
\sum_j r_{jk}=0
\]

at every position. Independent row permutations generally destroy this constraint and the associated cross-judge dependence. The resulting matrices need not be possible residual matrices under the claimed construction.

A simple counterexample uses two rows \(r\) and \(-r\). A common permutation preserves their exact opposition, and their combined slope equals the slope of one row. Independent permutations generate a different distribution.

**NUMERICAL exact enumeration:** for \(r=(-1.5,-0.5,0.5,1.5)\), the slope variance over the 24 common permutations is **0.210882**; over the \(24^2\) independent row permutations it is **0.095190**.

For the supplied dataset, the implemented permutation p-value is reproducible, but reproducibility does not validate the reference distribution. As a diagnostic, 20,000 common-column permutations produced:

| Pooled residual slope reference | SD | Two-sided p |
|---|---:|---:|
| Implemented independent-row permutations, 2,000 draws | 0.03002 | 0.05297 |
| Common-column diagnostic, 20,000 draws | 0.03246 | 0.07240 |

The diagnostic used seed 98000001. It is **not** proposed as an automatically valid replacement: sequential scoring itself can violate positional exchangeability.

For \(\beta_C\), permuting eligible act positions requires an explicit exchangeability or sharp randomisation null. “No context effect” alone does not make scores from an order-dependent scoring rule exchangeable.

**Required repair:** state the permutation null precisely. Either justify the required exchangeability, replace the procedure with a valid design-specific test, or label P solely as an artificial reference distribution. Similar null means under P and M do not validate P’s variance or p-values.

### Major — B4: the summary assigns the gamma range to the wrong mechanism

**Location:** `context/section_context.md:102`, “A context effect common to all judges is bounded only loosely”; `context/context.py:88–105,147–158,242–256`.

The gamma-grid loop calls `simulate` without a `kind` argument. Its default is `"own"`. Therefore **both** the \(\beta_J\) and \(\beta_C\) compatibility sets were calculated under

\[
x'_{jk}=x_{jk}+\gamma(x_{jk}-x_{j,k-1}).
\]

The purely common mechanism is simulated only at \(\gamma=0.25\) and \(0.5\) in the alternative-power calculation.

**Verdict: WRONG as written.** The \(\beta_C\) range cannot be presented as an inverted range for the separately defined purely common mechanism.

**Required replacement:**

> Under the same uniform own-perception mechanism, the panel-mean statistic accepts the stated gamma grid points. No gamma compatibility set was calculated for the purely common mechanism.

Alternatively, calculate and clearly distinguish a separate common-mechanism grid.

### Major — B1–B4: the model reference is conditional on fitted parameters and structural assumptions

**Location:** `context/section_context.md:18–20,25–27,89–102`; `context/context.py:130–158`.

The simulation correctly repeats score generation, standardisation, residual construction and pooling for complete pools of 21 contests. That is substantially better than treating score pairs as independent observations.

However, “whole procedure” does not include recalibration. The supplied fitted parameters remain fixed, including for years contributing to calibration. The reported tests therefore compare observations with a **fixed plug-in model**, without incorporating parameter-estimation uncertainty or the dependence between calibration and evaluation data.

Additional qualifications are needed:

- Standardisation removes location and scale differences; it does not remove differences in clipping, ties, nonlinear scoring rules, panel dependence or quality distributions.
- Applying the calibration to earlier years is a transport assumption, not something established by standardisation.
- Act-effect removal eliminates an additive common column component **in standardised-score units**. Judge-specific standardisation and nonlinear scoring mean that a common latent-perception shift need not vanish exactly from \(\beta_J\).
- Neither residual serial association nor panel-mean serial association uniquely identifies contrast or assimilation.
- The inversion gives compatibility sets for a particular fixed model and tested grid. It is meaningful conditionally, but is not an identified interval for actual behaviour.

The existing caveats are useful, especially `section_context.md:96–98`, but the summary partially undoes them.

At `section_context.md:94`, “\(\gamma\ge0.05\)” also extends beyond the calculated grid. The calculation excludes the tested positive grid points through 0.5; it does not prove exclusion for every larger value.

**Required repair:** keep the fixed-model qualification beside every p-value interpretation and gamma conclusion. State that nuisance uncertainty and historical transport are not covered.

### Major — A3: selection, multiplicity and stage attribution need separate treatment

**Locations:** `sim2/section_sim2.md:113–116`; `sim2/sum_power.py:12–15`; `sim2/notes.md:27–34`.

The original run is explicitly reused in the pooled estimate. Moreover, the immediately following run partly repeats its actual contests. The combined estimate is not an independent replication.

The 2.81-SE cutoff is appropriate for a conventional two-sided Bonferroni adjustment over ten **fixed, valid** comparisons. It does not resolve:

- the incorrect SEs;
- reuse of the discovery run;
- selection of a positive pattern for follow-up;
- the undocumented stopping/sample-extension rule;
- whether other contrast and stage families belong to the same inferential family.

The notes acknowledge exploratory follow-up, but do not establish a fixed confirmatory design.

The stage experiments support the statement that an increase **can occur when contrast acts only during re-review**. They do not establish that:

1. the re-review-only effect differs significantly from the first-round-only effect;
2. the first-round effect is zero; or
3. the full effect is uniquely mediated by the proposed path.

A significant estimate in one condition and a nonsignificant estimate in another is not a test of their difference. The oracle strategy is also reselected in each condition.

Finally, the claim at line 116 that normalisation means “the scale is not spread in either stage” is too strong. For re-review perceptions \(X,Y\),

\[
\operatorname{Var}\!\left(
\frac{(1+\gamma)X-\gamma Y}
{\sqrt{(1+\gamma)^2+\gamma^2}}
\right)
=
\frac{(1+\gamma)^2\operatorname{Var}(X)+\gamma^2\operatorname{Var}(Y)
-2\gamma(1+\gamma)\operatorname{Cov}(X,Y)}
{(1+\gamma)^2+\gamma^2}.
\]

Variance preservation requires the stated independence and equal-variance conditions. Selection of re-reviewed acts does not ensure them.

**Required repair:** report direct paired stage contrasts if making a stage-comparison claim; otherwise use the narrower “can occur with re-review contrast alone” wording. Describe normalisation by its formula and assumptions.

### Moderate — A1: information restrictions pass, but the oracle comparison is not like-for-like

**Locations:** `sim2/section_sim2.md:7,44–48,137`; `sim2/policy.py:52–96`; `sim2/run_real.py:34–85`; `sim2/run_inc.py:50–54,93–119`.

**NUMERICAL:** 8,288 prefix comparisons passed, covering every policy in both disclosure families and both budget settings, on 30 generated contests at four cut points. Changing inaccessible future scores and undisclosed other-judge scores did not change earlier reports.

Code inspection supports the same conclusion: although future values are calculated vectorially, the report decisions use them only where the target has already appeared.

The training/evaluation split is clean. The oracle’s 32/32 inner split is also clean. Its access to actual latent contest quantities is correctly disclosed.

Nevertheless, action sets differ:

- Without a budget, the limited-information policy can lower all nine competitors; the oracle grid groups only five.
- Under \(K=2\), the limited-information family can spend both changes on competitors when its target shift is zero. The oracle grid allows the target and at most one other act.
- Shift sizes, directions and re-review choices differ between families.

Thus the budgeted gap cannot be attributed solely to “choosing which act to lower” using superior information.

The upper-bound caveat at line 48 is adequate. The checked numerical observation is also correct: no limited-information gain exceeds its oracle counterpart by more than two combined SE. The largest positive N-minus-oracle standardized difference is approximately **1.53**.

Two wording corrections remain:

- Honest scores are not equivalent to perceptions under rounding, clipping and R3.
- The score threshold “level plus half the slope” is not exactly a half-standard-deviation perception threshold under R3.

### Moderate — A4: the fixed-policy comparison has a valid strengthening, but the Pareto front remains descriptive

**Locations:** `sim2/section_sim2.md:120–132`; `sim2/run_pareto.py:108–119`; `sim2/make_section.py:76–86`.

The reported counts—24, 78 and 93 variants passing the two-SE screen, and front sizes 97, 75 and 54—are correctly calculated from the CSV.

There is an important repair to the fixed-policy concern.

**PROVED:** in F1, the policy “raise the target by the maximum allowed amount and lower every competitor by the maximum allowed amount” is pointwise optimal for a single manipulating judge. For every feasible report vector, it weakly increases the target’s total and weakly decreases every competing total. With the same tie-breaking variables, it therefore weakly increases the target’s top-three indicator.

Consequently,

\[
G^*_{\mathrm{F1}}=G^{\mathrm{simple}}_{\mathrm{F1}},
\qquad
G^*_v\ge G^{\mathrm{simple}}_v.
\]

If a variant’s population simple-policy gain exceeds F1’s, its best-response gain also exceeds F1’s.

**NUMERICAL:** all 390 variant-versus-F1 gain comparisons have positive differences. The smallest difference divided by the **sum** of the reported SEs is **32.21**. Using the sum avoids assuming a favourable covariance. The gain separation is therefore much larger than the reported Monte Carlo uncertainty.

Thus the “no searched variant improves all three criteria” conclusion is well supported within this model and constraint set. It need not be rejected merely because variant policies were not optimised.

The limitations are different:

- The complete front among variants is a front for one fixed-policy gain, not best-response gains.
- F(cv) estimates a training-selected signed contrast, not the population maximum over positions.
- Front membership uses noisy, rounded point estimates.
- The two-SE counts are unadjusted screening counts over many variants, not simultaneous discoveries.
- The result concerns the searched formats, not all possible formats.

### Moderate — B3: the notes support an analysis record, not independently verified preregistration

**Locations:** `context/section_context.md:5`; `context/notes.md:3–25`.

The notes specify the primary statistics, reference procedures, pooled tests, adjustment and gamma grid. They explicitly identify dispersion and the mixed/common alternatives as additions after the first run. The section labels those additions accordingly.

That is internally consistent documentation. A mutable local note, however, does not independently establish that the plan preceded data inspection or execution. The stronger claim “before seeing the data” is especially difficult to support when the data and calibration already existed.

**Required wording:** describe this as the recorded plan before the first run of this analysis, according to the notes. Do not imply independently timestamped preregistration.

The Holm calculations are correct for the stated families. They do not turn the post hoc dispersion comparisons into confirmatory tests.

### Minor corrections

1. **The pooled estimates are not uniformly smaller than the first run’s.**  
   `sim2/section_sim2.md:114` is false without restricting it to \(\gamma=0.25\). At \(\gamma=0.5\), F2 rises from **0.0072** to **0.008956**, and F5 from **0.0062** to **0.008856**.

2. **State the exact definition of \(\beta_C\).**  
   At `context/section_context.md:12–14`, specify the through-origin numerator/denominator formula and population-SD standardisation. After dropping the fixed-last pair, the included predictor and response subsets need not be centred.

3. **Avoid categorical non-detection language for mixed alternatives.**  
   `context/section_context.md:87` says they “are not detected.” The simulated rejection rates are **8.8%** and **4.6%**. Say “the pooled residual statistic has low detection rates at the tested values.”

4. **The gamma grid uses 2,000 pools at zero.**  
   `context/section_context.md:89` says 500 per value, but `context/context.py:148` uses 2,000 at \(\gamma=0\).

5. **Report Monte Carlo precision.**  
   The model p-value 0.07196 has approximate Monte Carlo SE **0.0083** under the doubled-tail estimator. The 99.4% detection estimate is 497/500; a binomial 95% interval is approximately **98.25%–99.80%**, conditional on the estimated rejection region. “Above 0.99” should describe the estimate, not an established lower bound.

6. **Avoid double rounding in the data table.**

   | Year | Quantity | Printed | Direct rounding to three decimals |
   |---|---|---:|---:|
   | 2002 | \(\beta_J\) | 0.106 | 0.107 |
   | 2008 | \(p_J\) | 0.919 | 0.920 |
   | 2017 | \(\beta_C\) | 0.116 | 0.115 |
   | 2025 | \(p_C\) | 0.900 | 0.901 |

   These are small display discrepancies caused by rounding already-rounded output; they change no conclusion.

7. **Complete the reproduction package.**  
   The supplied `sim/` snapshot lacks `out/` and `calib_base.json`, although the table scripts depend on them. I recovered the required earlier CSVs from the local published repository copy. A standalone package should include these dependencies.

## 3. Reproduction results

### 3.1 Simulation: fresh seeds across all four parts

**NUMERICAL.** The reruns restricted the supplied programs to selected configurations while retaining their algorithms and sample sizes.

| Part | Fresh seed | Sample sizes |
|---|---:|---|
| Limited information | 91000001 | 40,000 training; 40,000 evaluation, evaluation seed offset unchanged |
| Several strategic judges | 92000001 | 400,000 contests |
| Normalised oracle experiment | 93000001 | 4,000 contests; 64 inner draws, split 32/32 |
| Format variants | 94000001 | 300,000 accuracy; 600,000 position; 200,000 gain contests |

Selected results follow. \(z_{\rm diff}\) uses the difference divided by the two reported SEs combined in quadrature.

| Part and quantity | Original ± SE | Fresh ± SE | \(z_{\rm diff}\) |
|---|---:|---:|---:|
| Limited information: F1, \(\gamma=0\), gain | 0.3358 ± 0.0024 | 0.3321 ± 0.0024 | −1.09 |
| Limited information: F3, \(\gamma=0.5\), gain | 0.2703 ± 0.0022 | 0.2707 ± 0.0022 | 0.13 |
| Limited information: F3, \(\gamma=0.5\), trigger part | 0.0785 ± 0.0017 | 0.0765 ± 0.0017 | −0.83 |
| Coalition: F2, \(\gamma=0\), one-judge gain | 0.5010 ± 0.0008 | 0.5011 ± 0.0008 | 0.09 |
| Coalition: F2, \(\gamma=0.5\), three-judge gain | 0.6365 ± 0.0008 | 0.6391 ± 0.0008 | **2.30** |
| Coalition: F2, \(\gamma=0\), opposed interaction | −0.1324 ± 0.0012 | −0.1319 ± 0.0012 | 0.29 |
| Normalised F2: trigger-part change, \(0.5-0\) | 0.008956 ± 0.001615 | 0.0225 ± 0.0049 | **2.63** |
| Normalised F4, \(b=4\): same change | 0.003567 ± 0.001148 | 0.0111 ± 0.0034 | **2.10** |
| Variants: F1, \(\gamma=0.5\), error | 0.6039 ± 0.0009 | 0.6036 ± 0.0009 | −0.24 |
| Variants: F1, \(\gamma=0.5\), F(cv) | 0.2156 ± 0.0040 | 0.2199 ± 0.0040 | 0.76 |
| Variants: set 2–5 always, \(\gamma=0.5\), gain | 0.2953 ± 0.0010 | 0.2959 ± 0.0010 | 0.42 |
| Variants: set 3–4, narrowest trigger, \(\gamma=0.5\), gain | 0.2436 ± 0.0010 | 0.2429 ± 0.0010 | −0.49 |

The original pooled SEs in the two normalised rows are invalid for the independence reason above; those z-values are included specifically to answer comparison with the **stated** SEs. Applying the overlap sensitivity gives approximately 2.54 and 2.03 instead.

Across 48 recorded scalar comparisons, 46 had nonzero SEs and three exceeded two combined SE. It would therefore be incorrect to report universal agreement within two SE. These discrepancies alone do not establish an additional implementation error, especially across correlated multiple comparisons.

F(cv) comparisons need a further qualification: fresh training samples can select different act-position contrasts, so their conditional SEs do not describe uncertainty about a common population maximum.

The supplied `test_sim2.py` checks also passed. Their scope is format equivalence and implementation consistency; they do not test seed independence or the gate specification.

### 3.2 Simulation-number reconciliation

All **50 simulation-table rows** match their mapped output values, including differences, combined SE calculations, pooled arithmetic, confidence endpoints, screening counts and front sizes.

The main prose ranges and policy-count claims also reconcile with the outputs, except for the generalized first-run comparison identified above. Matching an output does not validate its inferential assumptions.

### 3.3 Data: independent implementation

The independent program imports neither `context/context.py` nor its scoring engine. It reconstructs the score matrices, implements R3 separately, calculates the statistics and p-values, and reproduces both calibrations.

**NUMERICAL data checks:** 21 contests, **1,433 included scores**, 30 excluded audience entries, no duplicated included year–judge–position keys, complete included score matrices, and no zero-variance included judge rows.

The pooled components are

\[
(N_J,D_J)=(-25.6471796806,\ 436.8859752136),
\]
\[
(N_C,D_C)=(-12.2169980852,\ 112.6841283946).
\]

Hence

\[
\beta_J=-0.0587045159,\qquad
\beta_C=-0.1084180910.
\]

| Calibration | Statistic | Model mean | Model SD | Model p | Holm-adjusted pooled p |
|---|---|---:|---:|---:|---:|
| Base | \(\beta_J\) | −0.115893 | 0.031298 | 0.071964 | 0.143928 |
| Base | \(\beta_C\) | −0.114887 | 0.068757 | 0.911544 | 0.911544 |
| Anchor | \(\beta_J\) | −0.115815 | 0.031099 | 0.070965 | 0.141929 |
| Anchor | \(\beta_C\) | −0.107428 | 0.068994 | 0.986507 | 0.986507 |

The implemented permutation p-values reproduce as **0.052974** and **0.921539**, subject to the validity objection above.

Other reproduced results:

- Four unadjusted year-level \(\beta_J\) p-values below 0.05; none for \(\beta_C\).
- Minimum base-model year-level \(\beta_J\) p: **0.003998**; adjusted minimum: **0.083958**.
- Residual-slope dispersion: **35.4695**, p **0.016992**.
- Count-of-extremes p: **0.015992**.
- Panel-mean dispersion: **18.4357**, p **0.624188**.
- Anchor residual-dispersion p: **0.020990**.
- All **162 checked year-statistic and alternative-output entries per calibration** agree at the CSV’s four-decimal precision.

The gamma compatibility sets also reproduce:

| Statistic | Base grid points accepted | Anchor grid points accepted |
|---|---|---|
| \(\beta_J\) | −0.10, −0.05, 0 | −0.15, −0.10, −0.05, 0 |
| \(\beta_C\) | −0.15 through 0.15, step 0.05 | −0.15 through 0.20, step 0.05 |

Both rows concern the **own-perception mechanism**.

## 4. Privacy, evidence and execution limits

Neither reviewed section contains any supplied judge or act name; this was checked by reading and by matching the CSV identity strings against both texts. The reported data findings are year-level or pooled. No individual behavioural inference is warranted or needed.

The names “judge-specific carry-over” and “common context” should be presented as shorthand for statistics, not as established identification of those mechanisms. “Residual serial association” and “panel-mean serial association” would be less misleading.

The review used local materials. No competition results were looked up, no external posts or git operations were performed, and the reviewed source files were not changed.

The requested process-priority adjustment was refused by the environment. The launched commands nevertheless ran to completion; no privilege escalation or alternative priority-setting method was attempted.

Scratch programs and numerical evidence are retained under:

- `audit/run_sample.py`
- `audit/context_independent.py`
- `audit/check_numbers.py`
- `audit/diagnostics.py`
- `audit/results/`

The review does not supply an exact covariance-corrected full pooled estimator, a retrained corrected-A policy family, or an independently verified specification timestamp. Those remain explicit revision requirements.

## 5. Required changes

1. **Replace overlapping random streams or account for duplicate contests**, then regenerate Table SIM2.3 and its inferential claims.
2. **Correct the disclosure-A gate and retrain/re-evaluate the affected policy families.**
3. **Withdraw the claim that all five normalised increases survive the stated multiplicity adjustment.** Retain the weaker numerical evidence with correct uncertainty.
4. **Separate discovery, follow-up and pooled analyses**, and document the comparison families and sample-extension rule.
5. **Narrow the stage interpretation** unless direct paired stage contrasts and a suitable mechanism-isolation analysis are added.
6. **Retain the oracle comparison as a comparison of two protocols**, not an estimate of the value of information.
7. **Add the F1 pointwise-optimality argument** to support its gain comparison; label the complete Pareto front as descriptive and policy-specific.
8. **Replace or relabel the independent-row permutation reference.**
9. **Correct the common-effect gamma statement** and keep all compatibility sets explicitly conditional on the mechanism actually simulated.
10. **Strengthen the fitted-model and transport qualifications**, report Monte Carlo precision, correct the minor numerical wording and rounding issues, and include the missing reproduction dependencies.