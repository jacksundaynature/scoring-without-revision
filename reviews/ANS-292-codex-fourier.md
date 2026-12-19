# Referee report: REQ-292

**Overall verdict: major revision.** The core projection identities and representation-theoretic arguments are sound with the qualifications below. The main defects are incorrect pooled standard errors, a far-swap statistic that cancels by construction, and conclusions that confuse a centered mathematical interaction with the simulated advancement probabilities.

Line references below refer to `section_fourier.md` unless another file is named. Computations use independently written decomposition and estimation code, reusing only the permitted scoring engines. The draft proofs were visible during review; this was not a blind proof audit.

## 1. Verdict table

| Claim and lines | Verdict | Conditions or correction |
|---|---|---|
| F.1, 24–29: spaces and ranks | **CORRECT** | For \(n\ge4\). The three ranks are exactly \(1+(n-1)^2\), then plus \([n(n-3)/2]^2\), then plus \([(n-1)(n-2)/2]^2\). All nine reported ranks follow. |
| Shares, 31–39 | **GAP** | Divide the displayed variance components by \(\operatorname{Var}f>0\). The four disjoint components sum to one; α is included in first order and must not be added again. |
| F.2, 41–45 | **CORRECT** | Uniform measure, \(n\ge2\), real \(f\). Row sums, column sums, conditional expectations, orthogonality, and both coefficients are correct. |
| F.3, 47–49 | **CORRECT**, minor proof typo | The indicators have **squared norm** \(1/n\), not norm \(1/n\). The conditional-mean projection and variance inequality follow. |
| F.4, 53–55 | **CORRECT for the specified model** | Requires the entire scoring and selection pipeline to use act identities only through quality/type. Position-attached randomness alone is insufficient as a general assumption. |
| F.5, 59–63 | **CORRECT with explicit scope** | \(0\le m\le n\); subgroup acts on positions on the left. For \(m=3\), the stated \((n-3,3)\) remainder applies for \(n\ge6\); otherwise that remainder is zero. The specified step/R1 configuration satisfies the hypothesis. |
| F.6, 65–69 | **CORRECT** | Fixed types, \(n\ge2\), constant value at position 1. The indicator expansion and boundary variance are correct. |
| F.7, 71–79 | **CORRECT with missing conditions** | Distinct \(k_1,k_2\in\{2,\ldots,n\}\). Both predecessor-type conditional expectations require \(0<m_o<n-1\). Otherwise one conditioning event is empty. |
| F.8, 109–111 | **CORRECT** | Independent unbiased vectors, fixed orthogonal projection, and exact fixed Gram matrix. |
| Variance estimator, 113 | **CORRECT with assumptions** | \(S>1\), independent uniform orders, independent simulation replicates conditional on each order, and independence across sampled rows. |
| Reported pooled SEs, 115–116, 135 | **WRONG implementation** | Act covariance and denominator uncertainty are omitted. Four replicates/five groups also give weak precision for estimating uncertainty. |
| Far-swap and marginal-table conclusions, 250–253 | **WRONG** | Far-swap cancellation is structural; C changes sign; Vpm need not disappear from either marginal table. |

## 2. Gaps, repairs, and counterexamples

**F.2–F.3 [proved].** With \(A=(n-1)C/n\), zero row and column sums give
\[
E\!\left[\sum_b A(b,\pi(b))\mid\pi(a)=k\right]
=\frac n{n-1}A(a,k)=C(a,k).
\]
Thus the residual is orthogonal to every first-order indicator. Furthermore,
\[
\|P_{U_1}f-\mu\|^2
=\frac1n\sum_{a,k}A(a,k)C(a,k)
=\frac{n-1}{n^2}\sum C(a,k)^2.
\]
Conditional expectation onto own position is a projection onto a subspace of \(U_1\), proving F.3.

**F.4 [proved for this model].** Couple two orders using the same position-indexed inputs. When all qualities and types coincide, their position-indexed scores and selected positions are identical. This covers history-dependent scoring, the random outcome tie-break, and earliest-position revision ties: all are label-blind. Therefore an act’s probability depends only on its position. Replace “randomness is attached to positions” with this complete coupling argument. Identity-dependent tie rules would invalidate the general argument.

**F.5 [proved].** Define \(L_\sigma f(\pi)=f(\sigma^{-1}\pi)\). The hypothesis is exactly left \(H\)-invariance for \(H=S_m\times S_{n-m}\). In
\[
W_\lambda\simeq S^\lambda\otimes(S^\lambda)^*,
\]
the fixed space is \((S^\lambda)^H\otimes(S^\lambda)^*\). Frobenius reciprocity and Young’s rule give precisely the two-row shapes stated. Repeated copies in a permutation module do not create additional copies of its matrix-coefficient space inside \(L^2(S_n)\).

The step application requires the actual anchor configuration: R1, no learning, disclosure N, \(\alpha=0\), no revision, and exchangeable noise/tie-breaking. Permuting positions within the early and late blocks then preserves the outcome law. **R1 alone**, with other mechanisms enabled, is insufficient.

**F.7 versus the interpretation [proved counterexample].** Line 103 overgeneralizes the centered result. The uncentered function \(h_{\rm int}=s(\pi(i))h_{\rm prev}\) also represents a positive/negative predecessor effect, yet its own-position share is \(4/9\) at \(n=10\). Zero marginals require the particular centering and cancellation in F.7. They do not follow merely from a sign reversal.

**F.8 and uncertainty.** The estimator in line 113 is the sample cross-covariance. For paired estimates \(A_s,B_s\),
\[
E[A_sB_s]=E[f^2],\qquad E[A_sB_t]=\mu^2\quad(s\ne t),
\]
which proves unbiasedness. Component cross-products are likewise unbiased; **ratios of estimated sums are generally biased**.

`fourier.py:179–193`, also used by `sampled.py`, computes
\[
\operatorname{SE}\Big(\sum_i\widehat V_i\Big)
\quad\text{as}\quad
\sqrt{\sum_i\operatorname{SE}(\widehat V_i)^2},
\]
discarding covariance. It then divides numerator SEs by the estimated total, ignoring denominator variation and covariance with the numerator.

Repair: recompute the **pooled sum and complete ratio** in every jackknife deletion. Four replicates or five groups can provide rough diagnostics, but offer only three or four degrees of freedom for uncertainty estimation; near-zero quadratic components are particularly problematic.

**Far swaps [proved].** In `swap.py:50–61`, choosing either member of an eligible twin pair produces the same swapped order. However, `becomes_same` reverses, so the two signed differences are opposites. Both candidates are equally likely and satisfy the same eligibility condition. Consequently,
\[
E[D_{\rm far}\mid\text{order, simulation randomness}]=0
\]
for **any response function**, including one sensitive to a particular far position.

Thus line 250, “a far position’s type does not,” is unsupported. Prespecify the far position, use the same other-minus-same convention as the adjacent contrast, and report positions separately.

## 3. Independent recomputation

All commands ran sequentially with prefix `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```text
python3 review.py exact > review_exact.txt
python3 review.py ex 6 12 600 492610 > review_ex.txt
python3 review.py sample 16 100000 500 100 492620 > review_sample.txt
python3 review.py subsets 16 2000 492650 > review_subsets.txt
python3 review.py swap 400000 492630 > review_swap.txt
python3 verify_review.py > review_verify.txt
```

The verification seed is 492640. The longest computation took 72.11 seconds.

The decomposition uses indicator moments and permutation-character frame identities, independently of the author’s Gram/SVD implementation. Direct SVD verification at \(n=6\) produced ranks 26/107/207 and component discrepancies below \(1.5\times10^{-13}\). Matrix-product warnings occurred despite finite inputs/results; explicit summation agreed with those products.

### Exact functions [exact rational computation]

Every entry agrees with lines 87–94. Here \(V_1,V_{22},V_{211}\) denote the three isotypic shares.

| \(n\) | Function | Variance | α | \(V_1\) | \(V_{22}\) | \(V_{211}\) | Rest |
|---:|---|---:|---:|---:|---:|---:|---:|
| 7 | prev | \(12/49\) | \(2/9\) | \(11/45\) | \(14/45\) | \(4/9\) | 0 |
| 7 | rev | \(4/63\) | 0 | \(37/175\) | \(9/25\) | \(3/7\) | 0 |
| 7 | int | \(4/21\) | \(2/3\) | \(129/175\) | \(3/25\) | \(1/7\) | 0 |
| 7 | pos | \(2/7\) | 1 | 1 | 0 | 0 | 0 |
| 10 | prev | \(6/25\) | \(2/27\) | \(37/432\) | \(175/432\) | \(55/108\) | 0 |
| 10 | rev | \(4/81\) | 0 | \(41/320\) | \(27/64\) | \(9/20\) | 0 |
| 10 | int | \(4/45\) | \(4/9\) | \(33/64\) | \(15/64\) | \(1/4\) | 0 |
| 10 | pos | \(1/5\) | 1 | 1 | 0 | 0 | 0 |

The \(n=7\) results were additionally checked by enumerating all 5,040 permutations.

### Scoring model, all 720 orders at \(n=6\) [numerical]

Twelve independent replicates, 600 contests per order per replicate. Parentheses contain correctly pooled jackknife SEs.

| Mechanism/field | Total variance | α | \(V_1\) | \(V_{22}\) | \(V_{211}\) | Rest |
|---|---:|---:|---:|---:|---:|---:|
| step/E | .215995 (.000178) | .75024 (.00024) | .90888 (.00024) | .08335 (.00020) | 0, proved | .00777 (.00007) |
| HEAP-b/E | .0114166 (.0000483) | .19774 (.00085) | .28504 (.00142) | .22627 (.00143) | .45357 (.00209) | .03512 (.00140) |
| C/Talt | .0549236 (.0000992) | .02494 (.00019) | .18835 (.00059) | .07566 (.00048) | .68173 (.00075) | .05426 (.00046) |
| V/Talt | .0212965 (.0000502) | .29129 (.00073) | .44436 (.00117) | .10810 (.00125) | .42525 (.00177) | .02229 (.00061) |

The raw step \(V_{211}\) estimate was \(0.00000119\), SE \(0.00000567\), consistent with its proved zero.

### \(n=10\) [numerical]

The sampled calculation uses 1.6 million orders per independent half, plus 8,000 paired orders with 100 contests per replicate, and 16 jackknife groups. Step was additionally evaluated over all 120 early-three subsets, using F.5, with 16 replicates of 2,000 contests per subset.

| Mechanism/method | Total variance | α | \(V_1\) |
|---|---:|---:|---:|
| step/E, sampled | .2423185 (.0011852) | .8090475 (.0038361) | .9476045 (.0041809) |
| step/E, 120 subsets | .2426199 (.0002417) | .8089986 (.0001410) | .9465791 (.0001438) |
| C/Talt, sampled | .0818837 (.0007803) | .0631439 (.0006435) | .1200242 (.0013965) |

**The draft’s step shares .802 and .938 do not reproduce at their stated SEs.** The sampled and subset calculations agree with each other. The draft’s noisy total-variance denominator, whose uncertainty was omitted from share SEs, is a material issue.

### Controlled swaps [numerical]

Two complete mechanism rows, 400,000 initial orders per position. Entries are estimate (paired SE).

| Mechanism | \(k\) | Adjacent | Far |
|---|---:|---:|---:|
| C | 2 | −.16003 (.00082) | −.00065 (.00062) |
| C | 3 | −.07777 (.00085) | +.00004 (.00071) |
| C | 5 | −.00734 (.00087) | +.00089 (.00079) |
| C | 8 | +.00430 (.00086) | +.00116 (.00082) |
| C | 10 | +.00521 (.00077) | +.00044 (.00071) |
| Vpm | 2 | +.24276 (.00077) | −.00069 (.00046) |
| Vpm | 3 | +.21119 (.00074) | +.00076 (.00048) |
| Vpm | 5 | +.15870 (.00068) | −.00076 (.00060) |
| Vpm | 8 | −.09201 (.00057) | −.00040 (.00066) |
| Vpm | 10 | −.08449 (.00052) | −.00033 (.00057) |

These reproduce the large Vpm reversal and confirm the smaller but resolved C sign reversal. Far values fluctuate around their structurally forced zero.

## 4. Citations and wording

The 1989 attribution is appropriate: §§2B and 3 explicitly distinguish first-order, unordered second-order, and ordered second-order residual spaces, and give the required permutation-module decompositions. Cite especially pp. 953–954 and 962–963. [1989 article](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/DiaconisSpectralRanked.pdf)

The 1988 chapter attribution is also appropriate; §8B, especially pp. 147–149, treats homogeneous spaces and ordered-pair decomposition. I verified indexed chapter text; direct PDF retrieval was unavailable. [Indexed monograph text](https://www.scribd.com/document/378566736/DIACONIS-P-Group-representations-in-probability-and-statistics-1988-pdf)

Searches on **2026-12-19 JST** combined “running order,” “ballot order,” “presentation order,” and “order effects” with Fourier/spectral/symmetric-group/representation-theory terms. No direct running-order or printed-ballot-order application was verified. A relevant earlier adjacent application is the November 2026 preprint *Rotation Is Not Enough*, which studies permutation decompositions and order effects in language-model selection and judging. It warrants consideration as related work, without implying identical scope or verified correctness. [Preprint](https://arxiv.org/html/2611.40896v2)

Required wording changes:

- **Lines 15, 35, 103, 213:** “ordered pair” means additional ordered-position information after removing lower components. It does not isolate all temporal precedence: \(1[\pi(a)<\pi(b)]\) itself has a nonzero first-order part.
- **Lines 118, 151, 154, 196, 201, 204:** distinguish measurable total variance from individually unresolved components. Negative or sub-SE estimates are not substantive shares. The one-SE rule is an operational convention, not a calibrated detection threshold.
- **Lines 223–234:** “2.3–3.1 times baseline” is arithmetically reasonable as descriptive **conditional-cell energy enrichment**, not a Plancherel variance allocation or significance statement. `cells_pool.py` additionally drops nonpositive mass estimates and pools rounded output; remove that selection and calculate uncertainty from unrounded replicates.
- **Lines 251–252:** replace “only” and “keep one sign”: C also reverses, although much less strongly.
- **Line 253:** delete the claimed marginal-table invisibility for simulated mechanisms. Vpm has substantial own-position variance; sign reversal does not guarantee cancellation.
- The model-only framing in lines 3 and 257 is appropriate. Explanations identifying a particular mechanism from spectral shares alone should be labeled **heuristic**, not proved causal attribution.

## 5. Optional sharper predecessor statement [proved]

Let \(r=h-E[h\mid\pi(i)]\) for any predecessor effect of F.6. For \(n\ge4\),
\[
\boxed{\ \|P_{U_1}r\|^2\le
\frac{n}{(n-2)^2}\|r\|^2.\ }
\]
Thus, after removing own-position variation, at most \(15.625\%\) can be first order at \(n=10\).

Write \(r=u_b(k)\) when \(i\) is at \(k\ge2\) and its predecessor is \(b\), with \(\sum_{b\ne i}u_b(k)=0\). Set endpoint values \(u_b(1)=u_b(n+1)=0\), and \(T_b=\sum_{k=2}^n u_b(k)\). Conditioning gives
\[
C(b,l)=
\frac{(n-1)u_b(l+1)+u_b(l)-T_b}{(n-1)(n-2)},\qquad C(i,l)=0.
\]
The numerator vector is the orthogonal projection onto constants’ orthogonal complement of \(D_l=(n-1)u_b(l+1)+u_b(l)\). Hence its norm is at most \(n\|u_b\|\). Apply F.2 and
\[
\|r\|^2=\frac1{n(n-1)}\sum_{b,k}u_b(k)^2
\]
to obtain the bound. Without removing the own-position part, no comparable small universal bound holds.