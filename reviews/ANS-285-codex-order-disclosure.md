# Referee report: REQ-285

## 1. Summary and verdicts

**The section needs substantive revision.** The principal exchangeability and linear-aggregation arguments survive with explicit assumptions. Most reported simulation results are numerically reproducible after recovering omitted implementation choices. However, several choices materially change the model, and the conclusions about validation and one-act revision are overstated.

References below are to `section_draft.md` unless another file is named. **[Proved]** denotes an argument given below; **[Numerical]** denotes an executed calculation; interpretive assessments are distinguished from mathematical results.

| Item | Verdict | Main finding |
|---|---|---|
| Theorem 11.1, lines 109–111 | **CORRECT** | Exchangeability proves position-independent conditional advancement probabilities. |
| Claimed BSIM coverage, line 113 | **GAP** | The written hypothesis uses one judge’s perceptions; BSIM uses other judges’ perceptions too. A vector-valued formulation repairs this. |
| Proposition 11.2, line 115 | **CORRECT** | The result applies to **weak** consistency, \(\theta=\infty\), not strict consistency. |
| Proposition 11.3, line 157 | **CORRECT for the stated idealization** | Sum preservation and the single-round rounding bound hold. |
| Applying that rounding bound to implemented BSIM | **WRONG** | The code mixes an unrounded own target with rounded other targets. An explicit counterexample exceeds \(J/2\). |
| Theorem 11.4, general statement, lines 159–161 | **GAP; literally false without restrictions** | Require a positive weight sum, common weights across acts, independent Gaussian errors, and a distributional—not pathwise—interpretation. |
| Theorem 11.4(a), lines 162 and 165 | **CORRECT** | Gamma formula, strict efficiency loss, and stated asymptotics hold for the intended parameter range. |
| Table 11.3, including \(3.341\) | **CORRECT** | Independently recomputed. |
| Theorem 11.4(b), lines 163–165 | **GAP, repairable** | The displayed approximation omits \(v^{-1/2}\). The limit \(1/2\) is correct for fixed \(v>0\). |
| Corollary 11.5, line 209 | **CORRECT conditionally** | V1 removes order effects when its final targets are permutation equivariant. |
| Main simulations and disclosure comparisons | **Numerically compatible after specification repairs** | Most comparisons agree within combined Monte Carlo error; some individual endpoints differ by approximately 2–3 combined SEs. |
| HEAP/MID described as rank-only | **WRONG for the implemented rules** | Their empty-gap tie choice uses distances between perceptions. The referenced paper uses a different tie rule. |
| V2 revision conclusions | **GAP with a large numerical consequence** | Undisclosed selection of the earliest maximizer drives much of the apparent repair. Uniform selection gives substantially different results. |
| Calibration/validation separation | **GAP** | Different statistics are not independent or held-out data; later model choices use the purported validation outcomes. |
| “Not rejected” low-start scenario, line 176 | **WRONG under the draft’s own criterion** | That scenario fails the between-judge-SD trace in Table 11.1a. |
| Data summaries | **CORRECT with definition clarifications** | Quoted numbers reproduce; the half split omits the middle position in odd-sized contests, and two different late-position weightings are used. |
| Literature | **Mostly CORRECT, with qualifications** | One page range is wrong; several connections are analogies rather than consequences of the cited results. |

The independent simulation engine was written before inspecting the author’s simulation implementation. Subsequent source inspection identified omitted conventions. Results requiring those conventions are explicitly described below as **conditional reconstructions**, rather than manuscript-only replications.

## 2. Gaps, repairs, and counterexamples

### 2.1 Theorem 11.1: exchangeability

**CORRECT [proved], lines 109–111.**

Condition on the judge-level variables and other order-independent randomness. The array of act inputs is exchangeable across positions. Applying the same score function to an act’s perception and the unordered multiset of perceptions commutes with a permutation of positions. Thus the joint distribution of qualities, scores, and exchangeably resolved outcomes is permutation invariant.

A permutation taking position \(k\) to position \(\ell\) takes the event “true rank \(r\) appears at \(k\) and advances” to its counterpart at \(\ell\). The conditioning events have equal probability. Consequently \(P_r(k)\) is constant in \(k\), as is \(W_1(k)\). Exactly three acts advance, so exchangeability also gives
\[
\Pi(k)=3/n.
\]

**GAP, line 113:** “Covered: … R1 with simultaneous disclosure.”

The displayed hypothesis
\[
f_j(x_{ij};\{x_{\cdot j}\},\xi_j)
\]
does not generally express dependence on other judges’ perceptions of the current act.

**Repair:** write \(X_i=(x_{i1},\ldots,x_{iJ})\) and allow
\[
s_{ij}=F_j(X_i;\{X_1,\ldots,X_n\},\xi).
\]
The same proof applies. This covers BSIM when its operations and auxiliary randomness are order independent.

### 2.2 Proposition 11.2: nonbinding weak consistency

**CORRECT [proved], line 115.**

For each judge, let \(t=h(x)\), where \(h\) is nondecreasing and independent of arrival position. Then
\[
r(x)=\operatorname{clip}(\operatorname{round}(h(x)))
\]
is nondecreasing.

Inductively, earlier R3 scores equal their R1 values. Therefore the current R1 score lies between every required weak lower and upper bound. Projection leaves it unchanged.

The restriction to weak consistency is essential. For increasing perceptions and targets \(90.1,90.2\), R1 gives \(90,90\), whereas strict R3 gives \(90,91\). This example is also printed by `independent_check.py theory`.

**Numerical check:** 100,000 contests, seed `2850285`, produced **zero score disagreements** between R1 and R3 with \(\theta=\infty\).

### 2.3 Proposition 11.3: totals and rounding

**CORRECT [proved] for one-stage linear pooling, line 157.**

For \(J\ge2\),
\[
\sum_j\left[(1-\lambda)t_j+
 \frac{\lambda}{J-1}\sum_{i\ne j}t_i\right]
=\sum_jt_j.
\]
Each target occurs \(J-1\) times in the double sum.

If the only subsequent operation is nearest-integer rounding, each total differs from this common unrounded total by at most \(J/2\). Therefore an unrounded difference exceeding \(J\) cannot change sign after rounding. This is a **score-margin bound**, not a prediction that advancement accuracy changes by at most a particular small probability.

For level-only correction, at position \(k>1\),
\[
\sum_j o_{jk}
=-\frac{\lambda}{k-1}
 \sum_{l<k}\left(\sum_j s_{jl}-J\bar s_l\right)=0.
\]
With \(o_{j1}=0\), this proves part (b), provided all other target terms are unchanged and there is no clipping or consistency projection.

**Implementation mismatch:** `author_scripts/m1order.py:156–159` implements
\[
u_j=(1-\lambda)t_j+
\frac{\lambda}{J-1}\sum_{i\ne j}R(t_i),
\]
where \(R\) first rounds and clips the private targets. This differs from both pooling entirely unrounded targets and pooling entirely integer targets.

**Counterexample [numerical, directly checkable].** Let \(J=7,\lambda=0.6\), with clipping inactive, and
\[
t=(93.44,92.40,89.97,86.97,93.46,89.44,90.04).
\]
The first rounded targets are
\[
(93,92,90,87,93,89,90).
\]
The implemented hybrid pooling gives
\[
u=(91.476,91.160,90.388,89.488,91.484,90.276,90.416),
\]
which rounds to
\[
(91,91,90,89,91,90,90).
\]
The original total is \(635.72\); the final total is \(632\). The difference is \(-3.72\), exceeding \(J/2=3.5\) in magnitude.

This example was found and checked by `independent_diagnostics.py`, search seed `285002`. For the hybrid operation without clipping, a valid general bound relative to the original unrounded total is
\[
\frac{(1+\lambda)J}{2}.
\]

**Repair:** separate the ideal proposition from the implemented disclosure rule and state the rounding stages explicitly.

### 2.4 Theorem 11.4: effective panel size

#### General statement

**GAP, lines 159–161:** “Any regime … with weights independent of the data ranks acts exactly as an independent panel…”

For the intended result, assume fixed weights common to the acts being compared, \(W=\sum_jw_j>0\), and independent standard-normal errors across judges and acts. Conditional on qualities,
\[
\frac{T}{W}
=q+\sigma Z\frac{\sqrt{\sum_jw_j^2}}{W}.
\]
Thus its conditional ranking distribution equals that of Gaussian measurements with noise variance \(\sigma^2/J_{\rm eff}\), where
\[
J_{\rm eff}=\frac{W^2}{\sum_jw_j^2}\le J.
\]
Cauchy–Schwarz gives equality exactly when all weights are equal. The statement is about distributions; a noninteger \(J_{\rm eff}\) is a variance-equivalent panel size.

Without \(W>0\), the stated ranking conclusion is false. For example, \(w_1=w_2=-1\) gives \(J_{\rm eff}=2\), but reverses the quality signal. With \(\Delta=\sigma=1\), the actual correct-order probability is \(0.158655\), whereas the displayed formula gives \(0.841345\).

If weights are random, the statement can be made conditionally on a common realized weight vector. Data independence alone does not justify a single unconditional Gaussian effective size.

#### Sequential weights and asymptotics

**CORRECT [proved], lines 162 and 165**, for \(J\ge2\), with \(\lambda=1\) handled separately.

Writing \(M_j=j^{-1}\sum_{l\le j}r_l\),
\[
M_j=\frac{j-1+\lambda}{j}M_{j-1}
+\frac{1-\lambda}{j}x_j.
\]
Consequently the weights in \(T=JM_J\) are
\[
w_1=\frac{\Gamma(J+\lambda)}
          {\Gamma(J)\Gamma(1+\lambda)},
\qquad
w_i=(1-\lambda)
 \frac{\Gamma(i)}{\Gamma(i+\lambda)}
 \frac{\Gamma(J+\lambda)}{\Gamma(J)}
 \quad(i\ge2).
\]
Their sum is \(J\). For \(0<\lambda<1\), the relative weight profile is asymptotic to a positive constant times \(i^{-\lambda}\). Applying the standard asymptotics of the two power sums gives exactly the three regimes stated in line 162. In particular,
\[
J_{\rm eff}/J\longrightarrow0
\quad\text{for }1/2<\lambda\le1.
\]
For \(\lambda<1\), this does not imply that \(J_{\rm eff}\) remains bounded.

**Numerical verification:** all entries of both rows of Table 11.3 round as printed. For the specifically requested case,
\[
J=7,\quad\lambda=\frac35:
\qquad
J_{\rm eff}
=\frac{299072265625}{89522480587}
=3.340750431\ldots.
\]
The exact weights are
\[
\left(
\frac{276276}{78125},
\frac{69069}{78125},
\frac{10626}{15625},
\frac{1771}{3125},
\frac{308}{625},
\frac{11}{25},
\frac25
\right).
\]

#### Bayesian limit

**GAP, line 163:** the approximation omits a scale factor. For fixed \(v>0\),
\[
w_i=\frac1{\sqrt v}\log(J/i)+O(i^{-1}).
\]
The version printed in the draft holds when \(v=1\), as the proof subsequently assumes.

**Repair and proof of the limit.** Put
\[
b_j=(j^2v+j\sigma^2)^{-1/2}
=\frac1{\sqrt v\,j}+O(j^{-2}),
\qquad w_i=\sum_{j=i}^Jb_j.
\]
Then
\[
\sum_iw_i=\sum_jjb_j=\frac{J}{\sqrt v}+O(\log J).
\]
For \(h_i=\sum_{j=i}^Jj^{-1}\), direct summation gives
\[
\sum_{i=1}^J h_i^2=2J-H_J.
\]
Since \(w_i=h_i/\sqrt v+O(i^{-1})\),
\[
\sum_iw_i^2=\frac{2J}{v}+O((\log J)^2).
\]
Therefore \(J_{\rm eff}/J\to1/2\).

For unstandardized posterior means with prior \(q\sim N(0,v)\), the corresponding coefficients are
\[
b_j=\frac{v}{jv+\sigma^2}
=\frac1j+O(j^{-2}),
\]
so the same argument applies.

At \(v=1,\sigma^2=0.6938\), the independently calculated standardized values are **4.475668080** for \(J=7\) and **5.565520961** for \(J=9\).

### 2.5 BBAYES in the integer simulation is not exact Bayesian inference

**GAP/incorrect interpretation, lines 155 and 174.**

An integer score cannot generally be inverted to recover an exact continuous signal sum. Even before clipping and projection, targets \(90.1\) and \(90.2\) both round to \(90\). Clipping and R3 projection introduce further many-to-one mappings.

The implementation at `author_scripts/m1order.py:175–182` applies an affine inverse to the previous **rounded and possibly projected** score. It does not condition a posterior on the quantized observation and its history.

**Repair:** call this an **affine-inversion heuristic**. Reserve “Bayesian sequential reports” and Theorem 11.4(b) for the unrounded model with exact signal recovery. A genuinely Bayesian integer-observation model requires a specified likelihood and updating rule.

Theorem 11.4 also does not establish the BSIM loss quoted in line 196: its sequential argument does not apply to BSIM, and ideal BSIM preserves totals.

### 2.6 Corollary 11.5 and revision claims

**CORRECT [proved], line 209**, subject to its stated condition. If V1 discards the online scores and constructs final scores by a permutation-equivariant function of retained perceptions and order-free parameters, Theorem 11.1 applies.

The warning about final corrections estimated from online scores is appropriate. In particular, the theorem should not be invoked automatically for the low-start A-regime V1 row.

**Important omitted convention, line 207:** “changes the single act farthest from it.”

The code measures distance from the **rounded, clipped final target**, and chooses the **earliest position** among maximizers (`author_scripts/m1order.py:203–208`). Integer discrepancies create many maximizers. This convention has a large effect; see §3.4.

Further corrections:

- Line 234: \(D_{\rm adv}\approx0\) does not establish equal treatment of every position or rank.
- Line 236: removal of approximately 40% and 80% describes the **full \(1/k\) scenario**, not low-start scenarios generally. The displayed step-A numbers imply approximately **15.5%** and **45.4%** removal.
- Line 259: limited revisions do not universally reduce the measured order effect. The draft’s own step-A V3 row increases \(D_{\rm adv}\).

### 2.7 Specification needed for reproducibility

The manuscript needs the following additions:

| Location | Missing or inconsistent specification |
|---|---|
| Lines 17–22 | The draft makes \(d\) standard normal, but the code uses \(d\sim N(0,\delta^2)\). Define \(\nu_j\sim N(0,1)\) and independence of the primitive draws explicitly. |
| Lines 37–51, simulation tables | Provide full parameter sets and a row-to-parameter mapping. R1 low-start uses the **anchor** parameter set; R1 learning uses **learn**. These are not simply additions to base parameters. |
| Line 27 | The referenced paper’s empty-gap rule joins the smaller neighboring score block. The code chooses the neighbor closer in perception. The latter is not rank-only. |
| Line 155, A spread | Define initial behavior and zero SDs. The code applies spread correction from the third act and floors each population SD at \(0.5\), before averaging. |
| Line 155, BSIM | Specify the hybrid rounding operation identified above and the nearest-integer half-tie convention. |
| Line 155, BSEQ | Define the first seat separately. |
| Line 155, BBAYES | Exact inversion is unavailable after quantization. A Bayesian observation model is missing. |
| Line 207, revision | Specify rounding/clipping before discrepancy measurement, earliest-maximizer selection for V2, and simultaneous use of the original tie indicators for V3. |

These are substantive reproducibility findings, not merely missing implementation documentation.

## 3. Independent re-simulation

### 3.1 Commands, assumptions, and standard errors

The programs are `independent_check.py`, `independent_diagnostics.py`, and `format_results.py`. They do not import or call author routines.

The main reported run uses **1,000,000 contests**, \(n=10,J=7\), seed **2852027**, in batches of 10,000. Full-precision calibration parameters are read as numerical inputs from the supplied calibration output files. Common random inputs couple configurations.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
python3 independent_check.py simulation --resolved \
  --n 1000000 --seed 2852027 > resolved_simulation.txt

python3 format_results.py > formatted_results.txt
```

An initial manuscript-based run used:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
python3 independent_check.py simulation \
  --n 400000 --seed 2852026 > independent_simulation.txt
```

The `--resolved` run adds explicitly identified implementation conventions. It is a conditional reconstruction for the affected rules, not evidence that the manuscript alone specifies them.

Numbers in parentheses below are **one Monte Carlo SE**. Conditional probabilities use their actual conditioning counts. \(D_{\rm adv}\) uses contest-level influence functions, including covariance between its components. Paired exact-top-three differences use per-contest differences.

The final main run completed without warnings in **158.937 seconds**. A numerical-library warning in preliminary matrix-product accumulation was investigated against explicit products; results agreed. Final covariance accumulation uses explicit products.

### 3.2 True third-ranked act: positions 1 and 10

**[Numerical]**

“Distance tie” means the author’s implemented empty-gap convention; “block tie” means the referenced paper’s smaller-block rule, choosing the lower block when block sizes are equal.

| Configuration | Draft \(P_3(1),P_3(10)\) | Recomputed \(P_3(1)\) | Recomputed \(P_3(10)\) |
|---|---:|---:|---:|
| R1, base parameters | 0.651, 0.652 | 0.65242 (0.00151) | 0.65036 (0.00151) |
| R3, fitted \(\theta\) | 0.640, 0.659 | 0.64228 (0.00152) | 0.65673 (0.00150) |
| R3, \(\theta=0\) | 0.633, 0.662 | 0.63627 (0.00152) | 0.65924 (0.00150) |
| R1 low start, anchor parameters | 0.188, 0.759 | 0.18900 (0.00124) | 0.75737 (0.00135) |
| R3 anchor | 0.332, 0.732 | 0.33218 (0.00149) | 0.72728 (0.00141) |
| R1 learning, learn parameters | 0.622, 0.598 | 0.62532 (0.00153) | 0.59744 (0.00155) |
| R3 learn | 0.634, 0.645 | 0.63837 (0.00152) | 0.64267 (0.00151) |
| R3 full | 0.376, 0.703 | 0.37911 (0.00154) | 0.69902 (0.00145) |
| HEAP, distance tie | 0.381, 0.677 | 0.38287 (0.00154) | 0.67113 (0.00148) |
| MID, distance tie | 0.552, 0.644 | 0.55738 (0.00157) | 0.63778 (0.00152) |
| HEAP, block tie | — | 0.40186 (0.00155) | 0.65163 (0.00151) |
| MID, block tie | — | 0.57149 (0.00157) | 0.61877 (0.00153) |

**Agreement assessment.** Most reconstructed endpoints are within two combined SEs of the author’s estimates. Exceptions include anchor at position 10, learn at position 1, and several HEAP/MID endpoints; the largest nominal discrepancy is approximately **2.90 combined SEs**, before allowing for rounding of the published values. Thus “every cell agrees within two SEs” would be false. The comparisons share random inputs within each run and are strongly dependent.

The block-tie HEAP/MID results differ much more substantially from the draft. They demonstrate a change of rule, not a Monte Carlo discrepancy.

### 3.3 Disclosure regimes

All differences below are paired against **A, \(\lambda=0.25\), base**, including the low-start rows.

**[Numerical]**

| Regime | Exact top-three agreement | Paired difference from A/base |
|---|---:|---:|
| A, level, \(\lambda=0.25\), base | 0.52563 (0.00050) | Reference |
| N, base | 0.52641 (0.00050) | +0.00078 (0.00023) |
| A, level+spread, \(\lambda=1\), SD floor \(0.5\) | 0.51426 (0.00050) | −0.01137 (0.00031) |
| BSIM, implemented hybrid, \(\lambda=0.6\) | 0.51371 (0.00050) | −0.01193 (0.00033) |
| BSEQ, \(\lambda=0.6\) | 0.49548 (0.00050) | −0.03016 (0.00038) |
| BBAYES affine-inversion heuristic | 0.49238 (0.00050) | −0.03326 (0.00038) |
| A, low start 3 for first three acts | 0.42788 (0.00049) | −0.09775 (0.00048) |
| N, same low start | 0.42780 (0.00049) | −0.09784 (0.00048) |
| BSEQ, same low start | 0.45877 (0.00050) | −0.06686 (0.00045) |
| Affine-inversion heuristic, same low start | 0.47592 (0.00050) | −0.04971 (0.00042) |

Every paired difference in this table is within **two combined SEs** of the corresponding published difference; the largest nominal standardized difference is approximately **1.94**.

The omitted conventions are consequential:

- Pooling the private **integer** targets on both sides of the BSIM formula gives exact agreement **0.51269 (0.00050)**.
- Giving the sequential standardized-report calculation access to the actual unrounded cumulative signals gives **0.49903 (0.00050)**, rather than the affine-inversion heuristic’s **0.49238 (0.00050)**.
- The spread correction is undefined when an earlier SD is zero unless a convention is supplied.

**Arithmetic correction, line 202:** the author’s own exact-agreement outputs are \(0.5293\) for R1/N and \(0.4023\) for R1/BSEQ, a difference of **−0.1270**, not −0.125. The latter uses the R3/N reference. My corresponding R1 difference is **−0.127032**.

The explanation in line 197 also needs qualification. In a linear, unrounded model, a penalty common to every seat is preserved by both simultaneous and sequential pooling: subtracting \(p\) from all private targets subtracts \(p\) from every report. Attenuation in the displayed low-start simulations therefore depends on nonlinear interactions, not simply on replacing one penalized target by other equally penalized targets.

### 3.4 Revision table

The following uses the author’s earliest-maximizer convention for V2.

**[Numerical]**

| Scenario | Revision | \(\Pi(1)\) | \(D_{\rm adv}\) | Exact top-three agreement |
|---|---|---:|---:|---:|
| Base | V0 | 0.29569 (0.00046) | +0.01554 (0.00152) | 0.52641 (0.00050) |
| Base | V1 | 0.29925 (0.00046) | −0.00152 (0.00152) | 0.52824 (0.00050) |
| Base | VK1 | 0.29903 (0.00046) | +0.00004 (0.00152) | 0.52831 (0.00050) |
| Base | VK2 | 0.29925 (0.00046) | −0.00146 (0.00152) | 0.52824 (0.00050) |
| Base | V2 | 0.29711 (0.00046) | +0.01095 (0.00152) | 0.52711 (0.00050) |
| Base | V3 | 0.29563 (0.00046) | +0.01502 (0.00152) | 0.52735 (0.00050) |
| Full | V0 | 0.21013 (0.00041) | +0.28192 (0.00144) | 0.49878 (0.00050) |
| Full | V1 | 0.29910 (0.00046) | −0.00173 (0.00152) | 0.53613 (0.00050) |
| Full | VK1 | 0.24875 (0.00043) | +0.16373 (0.00149) | 0.51935 (0.00050) |
| Full | VK2 | 0.28473 (0.00045) | +0.04735 (0.00152) | 0.53167 (0.00050) |
| Full | V2 | 0.31266 (0.00046) | −0.02025 (0.00153) | 0.51383 (0.00050) |
| Full | V3 | 0.22220 (0.00042) | +0.26108 (0.00146) | 0.50093 (0.00050) |
| Step low start, A | V0 | 0.18013 (0.00038) | +0.43550 (0.00135) | 0.42788 (0.00049) |
| Step low start, A | V1 | 0.29925 (0.00046) | −0.00121 (0.00152) | 0.53328 (0.00050) |
| Step low start, A | VK1 | 0.20489 (0.00040) | +0.36589 (0.00140) | 0.46425 (0.00050) |
| Step low start, A | VK2 | 0.24208 (0.00043) | +0.23746 (0.00147) | 0.50506 (0.00050) |
| Step low start, A | V2 | 0.32590 (0.00047) | −0.00069 (0.00154) | 0.45849 (0.00050) |
| Step low start, A | V3 | 0.17927 (0.00038) | +0.46593 (0.00134) | 0.42796 (0.00049) |

HEAP V1 also gives **0.52824 (0.00050)** exact agreement and \(D_{\rm adv}=-0.00152\) **(0.00152)**, because the revision replaces its online rule by the same absolute final target.

The main qualitative patterns reproduce under the recovered conventions. Most base/full exact-agreement values are within two combined SEs of the author’s outputs; full V2 differs by approximately **2.64 combined SEs**. It would again be inaccurate to claim universal two-SE agreement.

**V2 sensitivity [numerical].** A separate paired experiment used 100,000 contests and seed `2850285`:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
python3 independent_diagnostics.py > independent_diagnostics.txt
```

| Scenario | Choice among maximum discrepancies | \(D_{\rm adv}\) | Exact agreement |
|---|---|---:|---:|
| Full | Earliest position | −0.02088 (0.00483) | 0.51540 (0.00158) |
| Full | Uniform among maximizers | +0.18398 (0.00469) | 0.50658 (0.00158) |
| Step low start, A | Earliest position | −0.00671 (0.00488) | 0.45959 (0.00158) |
| Step low start, A | Uniform among maximizers | +0.32848 (0.00451) | 0.44551 (0.00157) |

Uniform selection changes exact agreement by **−0.00882 (0.00097)** and **−0.01408 (0.00116)**, respectively, relative to earliest selection.

Thus the apparent near-elimination of endpoint order effects by “one free change” is not robust to the unspecified tie choice. This belongs beside the V2 result, not only in reproduction documentation.

## 4. Calibration and validation assessment

### 4.1 The quantities are different, but not independent or held out

Lines 35, 53, and 58 need more precise language.

The original seven calibration summaries and the position-specific summaries are different functions. Nevertheless:

- They use the same underlying observations.
- The average of the ten position means is the calibration mean.
- First-position headroom is exactly \(99\) minus the first-position score.
- The longer 2002–2025 series includes the 2017–2025 calibration years.
- The step penalty was chosen after observing the early-position pattern.
- The reaction trace is used to select or justify \(\lambda=0.25\).

“Not included in the original fixed-point objective” is supported. “Independent validation” is not.

Line 53 also counts the displayed checks incorrectly: there are
\[
10+9+9+10+10=48
\]
available cells, not 46. These cells are dependent; counting pointwise interval failures is not a calibrated joint goodness-of-fit test.

### 4.2 Non-identification of the cautious-start parameter is not proved

The available comparisons support the limited conclusion that the selected summaries do not uniquely select a mechanism or reliably determine its magnitude.

They do not prove structural non-identification. For example, in the unrounded R1 submodel with no learning or feedback,
\[
E[t_1-t_n]=-\eta(1-1/n).
\]
Thus \(\eta\) is identifiable from the position-mean contrast within that specified submodel.

**Suggested replacement:**

> These exploratory checks do not uniquely support a low-start mechanism or provide a reliable estimate of its magnitude across the alternative model specifications considered.

Similarly, line 51’s “R1 cannot reproduce the tie count” is stronger than demonstrated. A particular fixed-point fit misses the target; no impossibility argument or exhaustive fitting assessment is supplied.

### 4.3 The mechanism comparison has forking paths

The caveat at line 103 is appropriate, and the tie-calibration failure is visibly reported. But the caveats do not fully qualify the later conclusions.

The choices of penalty shape, duration, magnitude, consistency threshold, and reaction strength are informed by the observed summaries. Reusing those summaries to describe a variant as compatible is exploratory model development, not independent confirmation.

Specific corrections:

1. **Line 176 is wrong under the draft’s own checks.** The step-\(3\), R3 scenario has between-judge-SD trace **0.230**, with interval **[0.059, 0.428]**, whereas the data value is **0.039**. Table 11.1a already marks it with an asterisk.
2. The HEAP persistence trace also needs its asterisk: the supplied output gives **[0.190, 0.434]**, excluding **0.188**.
3. Reaction-trace intervals use only **200 blocks**, not all 2,000 replicated datasets (`author_scripts/validate_order.py:215`).
4. A reported simulated tail frequency of zero is not a zero tail probability. For zero exceedances in 2,000 independent replications, the one-sided 95% binomial upper bound is **0.0014967**.
5. “Only a low start can reproduce the pattern” must mean **only among the particular specifications examined**.

The “same design” description also needs qualification. The simulations use seven judges throughout; the data include nine-judge panels in 2024–2025, and other panel sizes in the older period. Moreover, the excluded historical last act is simulated as an ordinary i.i.d. act, despite its special selection mechanism. Excluding it from summaries does not remove its effect on the ranks of retained acts.

### 4.4 Flat mean ranks do not imply absence of order effects

Line 96 says that learning and conformity “act symmetrically on early and late acts.” Their history lengths and corrections explicitly depend on position, so this is not permutation symmetry.

A different elementary fact can explain flat mean ranks. **[Proved]** If every pairwise total difference \(T_i-T_l\) has a distribution symmetric about zero, then the expected midrank of every position is \((n+1)/2\). This follows by giving equal expected contributions to either direction of each pairwise comparison. It does not require exchangeable totals.

Consequently, different positions can have equal expected ranks but different advancement probabilities. Table 11.1a’s flat rank profile does not establish that an order mechanism is absent.

### 4.5 Model results versus claims about the real contest

The opening disclaimer is useful, but several local formulations need correction:

- **Lines 11, 176, and 182:** reported disclosure timing does not establish the numerical reaction parameter. Label the reference “A timing, illustrative \(\lambda=0.25\),” not simply “actual.”
- **Lines 96–104:** matching or failing a simulated pattern does not identify an empirical cause.
- **Line 104:** the quoted within-act estimate is not reproducible from a stated regression specification.
- **Line 105:** the supplied material does not specify the quoted permutation test sufficiently to independently verify its \(p\)-value.
- **Lines 195–203:** changes in model agreement rates are not estimates of what a real disclosure-policy change would cause.
- **Line 203:** independent current private errors do not imply independence of history-dependent adjustments. The categorical exclusion of an aggregation loss is too strong.
- **Line 264:** “does not estimate a causal order effect” would be clearer, because the section does report descriptive position associations.

## 5. Data recomputation

Commands:

```sh
python3 independent_check.py data > independent_data.txt
python3 independent_check.py theory > independent_theory.txt
```

Both are deterministic; **seed: none**.

The supplied CSV contains **1,463 rows and 1,463 distinct year–position–judge keys**. For 2002–2025, no total-score tie straddles the third/fourth advancement boundary. Midranks were used for tied totals.

The historical fixed-last exclusion follows the draft’s stated rule. The supplied CSV itself does not contain the repechage flag.

### 5.1 Advancement and normalized rank

**[Numerical]**

| Position | Advances, before fixed-last exclusion | Advances, after exclusion | Mean normalized rank after exclusion |
|---:|---:|---:|---:|
| 1 | 3/20 | 3/20 | 0.661458333 |
| 2 | 3/20 | 3/20 | 0.687500000 |
| 3 | 4/20 | 4/20 | 0.577083333 |
| 4 | 8/20 | 8/20 | 0.469444444 |
| 5 | 8/20 | 8/20 | 0.345486111 |
| 6 | 8/20 | 8/20 | 0.458333333 |
| 7 | 6/20 | 6/20 | 0.453819444 |
| 8 | 6/20 | 6/20 | 0.485416667 |
| 9 | 11/20 | 3/9 | 0.462962963 |
| 10 | 3/9 | 3/9 | 0.500000000 |

The excluded historical last acts account for **8 advances out of 11**. All quoted position counts and normalized ranks reproduce.

Additional results:

| Quantity | Recomputed value | Assessment |
|---|---:|---|
| Early mean normalized rank, positions 1–3 | 0.642013889 | Reproduced |
| Pooled late mean normalized rank | 0.448446328 | Definition needed beside table |
| Early-minus-late difference | **0.193567561** | Rounds to +0.194 |
| Mean within-contest position–rank correlation | **−0.225784424** | Rounds to −0.226 |
| First-half advancement | **20/89** | Reproduced |
| Second-half advancement, omitting odd middle position | **26/78** | Reproduced |
| Standardized score gap | **−0.462589491** | Rounds to −0.463 |
| Reaction R1 slope | **−0.177525459** | Rounds to −0.178 |
| Reaction R2 slope | **+0.187514526** | Rounds to +0.188 |
| Reaction R3 correlation | **+0.039047365** | Rounds to +0.039 |

Two definitions must be added:

- The half comparison uses \(k\le\lfloor n/2\rfloor\) versus \(k>\lceil n/2\rceil\), omitting the middle act when \(n\) is odd. Assigning that middle act to the second half instead gives **32/89**.
- The table’s late value **0.454** is the unweighted average of the seven position means, **0.453637566**. The gap uses the pooled late mean **0.448446328**. These are different weightings.

The standardized score gap reproduces when standardization is performed on each judge’s **retained acts**, followed by averaging the contest-specific gaps.

### 5.2 Calibration summaries

**[Numerical]** The 2017–2025 subset contains **670 cells and 67 judge-years**.

| Quantity | Recomputed |
|---|---:|
| Mean score | 91.764179104 |
| Mean within-judge SD | 2.573185328 |
| Mean within-contest SD of judge means | 1.048925302 |
| Mean pairwise inter-judge correlation | 0.554166446 |
| Tied pairs per judge-year | 3.477611940 |
| SD of contest means | 0.968199033 |
| SD of log within-judge SD | 0.320847475 |

All round to the quoted calibration targets. The position-specific validation summaries also reproduce, including headroom **8.179104478** at position 1 and **3.074626866** at position 10, and the position-2 earlier-tie rate **0.059701493**.

## 6. Prior-work remarks

Sources were checked on **19 December 2026, JST**. Verification concerns the cited descriptions and bibliographic information, not independent reanalysis of the studies.

| Reference | Assessment and accessible evidence |
|---|---|
| Bruine de Bruin (2005) | **CORRECT.** The abstract supports increasing scores with serial position in the two cited settings. [University record and abstract](https://research.tue.nl/nl/publications/save-the-last-dance-for-me-unwanted-serial-position-effects-in-ju/). |
| Bruine de Bruin (2006) | **CORRECT, with qualification.** The larger figure-skating study also addresses problems with randomization assumptions in the earlier analysis. Publisher abstract/introduction were accessible through indexing; direct opening failed. [Publisher record](https://www.sciencedirect.com/science/article/pii/S0001691806000187). |
| Glejser–Heyndels (2001) | **CORRECT.** The abstract reports higher classifications later in the final week and later within a day. [RePEc abstract](https://ideas.repec.org/a/kap/jculte/v25y2001i2p109-129.html). |
| Flôres–Ginsburgh (1996) | **Broadly CORRECT.** The summary supports an early-position disadvantage and a fifth-day advantage, not necessarily a monotone position effect. [Publisher summary](https://oup.silverchair-cdn.com/article-minimal/7123242); [institutional/index record](https://econpapers.repec.org/paper/ulbulbeco/2013_2f1713.htm). |
| Page–Page (2010) | **Bibliography correct; description needs nuance.** The accessible abstract and indexed manuscript excerpts support serial-position effects, including primacy as well as recency. Full-text access was unavailable. [RePEc record](https://ideas.repec.org/a/eee/jeborg/v73y2010i2p186-198.html). |
| Arai–Okazawa (2025) | **CORRECT as neutrally cited.** Its abstract reports a **first-position advantage**; it is not support for a universal late-position advantage. [RePEc abstract](https://ideas.repec.org/a/eee/jeborg/v234y2025ics0167268125001283.html). |
| Damisch–Mussweiler–Plessner (2006) | **CORRECT.** The abstract studies assimilation and contrast, conditional on perceived similarity of consecutive performances. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/16953743/). |
| Unkelbach et al. (2012) | **CORRECT with a substantive distinction.** Calibration concerns avoidance of **both** extremes early in a sequence. A uniform downward additive penalty does not implement that prediction. [Institutional abstract](https://fis.dshs-koeln.de/en/publications/a-calibration-explanation-of-serial-position-effects-in-evaluativ/). |
| Unkelbach–Memmert (2014) | **WRONG page range:** it is **195–200**, not 195–201. The accessible paper supports the calibration summary, with the same two-sided-compression qualification. [Institutional paper](https://www.dshs-koeln.de/fileadmin/redaktion/Institute/Kognitions-_und_Sportspielforschung/Publikationen/Paper/Unkelbach_2014_Serial-Position-Effects-in-Evaluative-Judgments.pdf). |
| Lee (2008) | **CORRECT as an attributed empirical finding.** The abstract concerns adjustment toward a targeted level of agreement. It does not validate this draft’s feedback equation or \(\lambda\). [RePEc abstract](https://ideas.repec.org/a/sae/jospec/v9y2008i2p141-159.html). |
| Bikhchandani–Hirshleifer–Welch (1992) | **CORRECT as related literature.** Information cascades concern actions becoming insensitive to private information. The draft’s invertible continuous-report theorem does not itself establish a cascade. [University-hosted paper](https://snap.stanford.edu/class/cs224w-2010/readings/bikhchandani92fads.pdf). |
| Banerjee (1992) | **CORRECT as related literature.** The abstract describes rational sequential decisions producing herding and inefficiency. This supplies context, not a proof of the present simulation claims. [Publisher abstract](https://academic.oup.com/qje/article-abstract/107/3/797/1873520). |
| Ladha (1992) | **Bibliography and subject correct.** The work studies correlated votes and the jury theorem. It should not be summarized as showing that every form of correlation worsens aggregation. Full mathematical results were not verified from primary full text. [JSTOR issue record](https://www.jstor.org/stable/i310488); [abstract record](https://openurl.ebsco.com/contentitem/gcd%3A9209210926?crl=c&id=ebsco%3Agcd%3A9209210926&jrnl=00925853&sid=ebsco%3Aplink%3Acrawler-gcd). |
| Lorenz et al. (2011) | **CORRECT with qualification.** The accessible paper reports reduced diversity without improvement in collective error, alongside other effects. It is not a theorem that all pooling lowers aggregate accuracy. [Open paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/). |

The effective-sample-size formula is appropriately called **standard** in line 273. It is commonly attributed to Kish; its exact variance interpretation here requires independent, equal-variance conditional errors. Generic exchangeable Gaussian errors are insufficient. [Formula and reference to Kish (1965)](https://search.r-project.org/CRAN/refmans/svyweight/html/eff_n.html).

Add an explicit reference to **DeGroot (1974), “Reaching a Consensus,” JASA 69, 118–121**, for linear opinion pooling. BSIM’s ideal sum preservation follows from a doubly stochastic matrix; arbitrary row-stochastic averaging need not preserve the unweighted sum. [Paper](https://www.cse.cuhk.edu.hk/~cslui/CMSC5734/DeGroot-Reaching_a_concensus.pdf).

Line 174 should replace “This is the mechanism by which…” with wording identifying a **model-specific example related to** those literatures. No novelty claim is warranted or made here.

## 7. Optional theorem: exact residual after a bounded revision

**Proposition [proved].** Let \(s_{ij}\) be the online integer score and \(r_{ij}\) the rounded, clipped full-information target. For an integer \(K\ge0\), define
\[
s^{(K)}_{ij}
=s_{ij}+\operatorname{clip}(r_{ij}-s_{ij},-K,K).
\]
Then
\[
s^{(K)}_{ij}-r_{ij}
=\operatorname{sgn}(s_{ij}-r_{ij})
 \bigl(|s_{ij}-r_{ij}|-K\bigr)_+.
\]

Let
\[
R_i=\sum_jr_{ij},\qquad
E_i(K)=\sum_j\bigl(|s_{ij}-r_{ij}|-K\bigr)_+.
\]
The revised total \(S_i^{(K)}=\sum_js_{ij}^{(K)}\) satisfies
\[
|S_i^{(K)}-R_i|\le E_i(K).
\]
Consequently, if
\[
R_i-R_l>E_i(K)+E_l(K),
\]
act \(i\) remains above act \(l\) after bounded revision. If this inequality holds for every pair crossing the full-information top-three boundary, bounded revision selects exactly that full-information top three.

**Proof.** For a single score, distinguish discrepancies within \([-K,K]\), above \(K\), and below \(-K\). These three cases give the residual identity. Summing absolute residuals gives the total bound. Finally,
\[
S_i^{(K)}-S_l^{(K)}
\ge R_i-R_l-E_i(K)-E_l(K)>0.
\]
Applying this to every boundary-crossing pair proves the selection claim. \(\square\)

In particular, if \(K\) reaches every cell’s discrepancy, VK equals V1 exactly. When the full-information target is permutation equivariant, exchangeability then removes the order effect.

This proposition establishes what a bounded revision removes **score by score** and supplies a verifiable margin certificate. It does not assert that advancement accuracy or \(D_{\rm adv}\) improves monotonically for every intermediate \(K\), nor that one-act revision has the same effect under different maximizer-selection rules.