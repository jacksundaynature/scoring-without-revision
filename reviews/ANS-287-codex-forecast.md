# Referee report: REQ-287

## 1. Verdict table

**Needs revision before publication.** The principal numerical results reproduce, but the validation has an additional leakage mechanism, Proposition 2 is false under its stated regularity assumption, and the scoring contract needs explicit exception handling.

Line references below refer to `paper_draft.md` unless another file is named.

| Target | Verdict | Finding |
|---|---|---|
| Model and principal numerical results, L60–120, L215–256 | **CORRECT — numerical** | Independent fits, cross-validation, and all ten pre-draw probabilities agree at the published precision. |
| Historical uniform baseline, L102–106 | **CORRECT — numerical** | Correctly accommodates nine/ten entrants and two finalists in 2001. |
| Held-out features, L30–37 | **CORRECT** | Each appearance’s history uses earlier editions only. |
| Interpretation as out-of-sample forecasting, L95, L127–147 | **GAP** | Future training records retain information about held-out outcomes through historical features. |
| Selection disclosure, L72–76, L297 | **GAP** | Important disclosure exists, but its completeness cannot be established; endpoint-selection timing is missing. |
| Proposition 1, L171–175 | **CORRECT — proved and numerical** | Equal-sized classes and averaging identity hold. |
| Proposition 2, L181–203 | **WRONG as stated; repairable** | \(C^2\) does not imply an \(O(\gamma^3)\) remainder. The coefficient is correct. |
| Primary scoring definition, L273–285 | **CORRECT for the intended format** | Main posterior-mode pre-draw forecast, binary per-act loss, and uniform threshold are identifiable. |
| Scoring implementation and exceptions | **WRONG / GAP** | Duplicate finalists are accepted; withdrawal, format-change, and unresolved-tie policies are absent. |
| Success-frequency expectation, L289 | **GAP** | Order-conditioned historical validation does not estimate pre-draw success frequency. |
| Wording and citations | **Mostly CORRECT; revisions needed** | No personal evaluation found; several statistical statements overreach. |

The numerical implementation preceded inspection of author code. The mathematical review was not blind to the draft’s proofs. No 2026 outcome information was sought or used.

## 2. Independent recomputation

The point-estimation description is sufficient to reimplement the model. I reconstructed historical features from `data/`, fitted the summed likelihoods with Gaussian penalties, and enumerated ordered top-\(k\) outcomes.

Commands, run from the working folder:

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 independent_review.py > independent_output.txt
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 diagnostics.py > diagnostics_output.txt
```

Both final runs exited successfully. The environment denied the priority adjustment; the launcher nevertheless executed Python. No permission workaround was used.

**Numerical coverage:** 21 editions, 199 appearances, 62 final-round places. All supplied first-round score sums and final-round vote totals reconcile with `m1_acts.csv`. This establishes internal consistency, not independent authentication against the original public sources.

### Cross-validation

Each cell gives **paper → independent**, with metrics averaged equally over editions.

| Method | Winner log loss | Winner Brier | Final-round log loss | Final-round Brier |
|---|---:|---:|---:|---:|
| Uniform | 2.2474 → 2.247396 | 0.8942 → 0.894180 | 0.6190 → 0.619040 | 0.2140 → 0.214021 |
| Simple rule | 2.2867 → 2.286654 | 0.9074 → 0.907378 | 0.6190 → 0.619040 | 0.2140 → 0.214021 |
| Main, \(\sigma=1\) | 2.3053 → 2.305291 | 0.9059 → 0.905859 | 0.5647 → 0.564716 | 0.1904 → 0.190392 |
| `fr1` | 2.3055 → 2.305507 | 0.9074 → 0.907359 | 0.5647 → 0.564716 | 0.1904 → 0.190392 |
| `none` | 2.2989 → 2.298898 | 0.9054 → 0.905392 | 0.5647 → 0.564716 | 0.1904 → 0.190392 |
| Main, \(\sigma=0.25\) | 2.2664 → 2.266353 | 0.8976 → 0.897585 | 0.5858 → 0.585772 | 0.1995 → 0.199470 |
| Main, \(\sigma=0.5\) | 2.2879 → 2.287902 | 0.9021 → 0.902086 | 0.5743 → 0.574262 | 0.1945 → 0.194515 |
| Main, \(\sigma=2\) | 2.3132 → 2.313225 | 0.9091 → 0.909081 | 0.5587 → 0.558684 | 0.1884 → 0.188368 |

Main-model differences from uniform reproduce:

- Winner log loss: \(+0.057895\), reported SE \(0.089978\); better in 8/21.
- Final-round log loss: \(-0.054324\), reported SE \(0.023469\); better in 13/21.
- Final-round Brier: \(-0.023629\), reported SE \(0.010178\); better in 14/21.

All eight ablations and both calibration tables reproduce at their printed precision. Agreement with the reported standard-error calculation does **not** establish its inferential validity.

### Main pre-draw forecast

| Entry | Win: paper → independent | Final three: paper → independent |
|---|---:|---:|
| ヤーレンズ | 0.1441 → 0.144137 | 0.5307 → 0.530679 |
| 豪快キャプテン | 0.1301 → 0.130110 | 0.3533 → 0.353317 |
| 真空ジェシカ | 0.1222 → 0.122188 | 0.5550 → 0.555006 |
| ミキ | 0.1071 → 0.107102 | 0.3468 → 0.346837 |
| 空前メテオ | 0.0941 → 0.094061 | 0.2020 → 0.201977 |
| しんみ | 0.0941 → 0.094061 | 0.2020 → 0.201977 |
| アインシュタイン | 0.0941 → 0.094061 | 0.2020 → 0.201977 |
| ジョックロック | 0.0817 → 0.081728 | 0.2252 → 0.225212 |
| ダンビラムーチョ | 0.0817 → 0.081728 | 0.2252 → 0.225212 |
| Repechage slot | 0.0508 → 0.050823 | 0.1578 → 0.157806 |

The coefficients, variant point forecasts, and own-position conditional forecasts also agree. Across all 120 classes, comparison with the author implementation gave maximum differences of \(6.38\times10^{-16}\) for winning and \(3.00\times10^{-15}\) for qualification probabilities.

**Reproducibility qualifications:**

- `exact.py:23` and `predict.py:18` contain machine-specific data paths. Replace these with paths to the committed dataset. The comparison harness redirected the author loader in memory to the supplied data.
- Specify that “median” means the lower empirical quantile, as implemented in `exact.py:231`. Conventional midpoint medians differ slightly.
- The 200-bootstrap means and simulation-based intervals were not independently regenerated.
- For the simple rule, explicitly state \(q=(h+1/2)/(r+1)\), where \(r\) counts eligible training editions; use uniform when no act qualifies.

## 3. Leakage and validation assessment

**CORRECT:** `exact.py:41–53` builds each edition’s features before adding that edition to history. Thus held-out \(x_1,x_2,x_3\) do not directly use its own outcomes. The previous-edition handling across the hiatus is correct.

**GAP:** `cv_exact.py:32–37` excludes an edition only *after* all historical features have been constructed. Later training observations can therefore encode the excluded edition’s result.

**Numerical demonstration:** suppressing the held-out edition’s contribution to later “ever reached the final round” indicators changes 26 later feature values across 15 folds. For example, when 2024 is held out, 真空ジェシカ’s 2025 training feature records its 2024 qualification. The held-out label has not been fully withheld.

Training on later outcomes also makes this retrospective leave-one-edition-out analysis, not a recreation of forecasts available before each historical contest. The magnitude and direction of the resulting bias have not been quantified.

**Repair:** retain these numbers as exploratory retrospective results. For prospective-performance claims, use expanding-window validation with training editions strictly earlier than the test edition. Any data-driven feature selection must occur within the available training history.

**Selection disclosure:** L75–76 and L297 appropriately disclose the two selected features, variants, ablations, and prior-scale scan. However, the supplied snapshot cannot verify the claimed chronology or completeness. Explicitly disclose when the primary endpoint, pre-draw criterion, repechage mixture/window, and other feature definitions were selected. “Before fitting” is not equivalent to “before examining outcomes.”

Place these qualifications in the abstract beside the reported improvement. Overlapping training sets, repeated acts, temporal dependence, and feature selection prevent treating SD/\(\sqrt{21}\) as an established prospective uncertainty estimate.

**WRONG inference at L289:** “the primary criterion should hold in roughly 13–14 of 21 contests” transfers a result obtained with actual running order to a pre-draw criterion. Moreover, 14/21 concerns Brier, not the primary log loss. Replace it with:

> Historical order-conditioned log loss improved in 13 of 21 editions. This exploratory count does not estimate the success probability of the registered pre-draw criterion.

The uniform baseline itself is correct: one edition has \((n,k)=(10,2)\), eleven have \((9,3)\), and nine have \((10,3)\).

## 4. Propositions

### Proposition 1

| Lines | Verdict | Reason |
|---|---|---|
| L171: dependence only on \(S\) | **CORRECT** | Utilities depend on running order only through early-slot membership; stage 2 adds no running-position dependence. |
| L173: class size | **CORRECT** | The early acts have \(3!\) internal orders and the remainder \(7!\). |
| L173: averaging identity | **CORRECT** | The 120 disjoint classes have equal size under a uniform draw. |
| L175: enumeration | **CORRECT — numerical** | Independent enumeration counted all 3,628,800 orders, exactly 30,240 in every class. |
| L177: partial draw | **CORRECT** | Compatible early-slot subsets have equal numbers of completions. |

**Proof:** for fixed \(S\), both stages give the same forecast for every ordering in that class. Summing this constant over \(3!7!\) orderings and dividing by \(10!\) gives weight \(1/120\).

Independent full-order weighting and class averaging agree to below \(6\times10^{-16}\). Sample winning probabilities from both calculations are:

| Entry | Full-order weighting | Class average |
|---|---:|---:|
| 真空ジェシカ | 0.122187761254 | 0.122187761254 |
| ヤーレンズ | 0.144137016989 | 0.144137016989 |
| Repechage | 0.050823446311 | 0.050823446311 |

### Proposition 2

| Lines | Verdict |
|---|---|
| L181–184: \(C^2\) assumption with cubic remainder | **WRONG** |
| L189–192: claimed Taylor remainder | **GAP:** requires stronger regularity |
| L195: derivative identities and inclusion probabilities | **CORRECT** |
| L198–201: contraction and coefficient | **CORRECT** |
| L187: \(7/60\) | **CORRECT** |
| L203: application to the fitted model | **CORRECT after repair:** these probabilities are analytic |

**Proved counterexample:** take \(n=2,m=1,a=0\), and
\[
g(u)=|u_1-u_2|^{5/2}.
\]
This is \(C^2\) and shift-invariant, with \(g(0)=\Delta g(0)=0\), but
\[
f(\gamma)=|\gamma|^{5/2}\ne O(\gamma^3).
\]

**Exact repair:** require \(g\in C^3\) near \(a\), \(n\ge2\), and integer \(0\le m\le n\). Alternatively retain \(C^2\) and replace the remainder by \(o(\gamma^2)\).

Writing \(H=\nabla^2g(a)\), shift invariance gives \(H\mathbf1=0\). Therefore
\[
E[\mathbf1_S^\top H\mathbf1_S]
=\left(\frac mn-\frac{m(m-1)}{n(n-1)}\right)\operatorname{tr}H,
\]
which proves the stated quadratic coefficient.

**Numerical:** independent winning-probability shifts at \(\gamma=-0.1,-0.2\) are \(4.7872\times10^{-5}\) and \(1.8622\times10^{-4}\). Remainder/shift ratios at the four stated values reproduce as 0.0262, 0.0553, 0.1225, 0.3047. These support the analytic application, not the false general regularity claim.

## 5. Scoring-rule wording

L280 correctly defines binary log loss over **all ten slots**, including seven nonqualifiers. L285 correctly gives the rounded baseline:
\[
H(0.3)=0.6108643020548935.
\]

The main posterior-mode F1 forecast is identifiable; the bootstrap mean and variants are not primary. The frozen repechage mixture is also stated correctly.

**Implementation defect:** `score_2026.py:25` checks list length but not distinctness. A synthetic input repeating one finalist three times was accepted, producing a uniform qualification log loss of **0.4414**. Require `len(set(f3)) == 3` and explicit validation errors.

Recommended replacement/addition:

> **Frozen forecast.** F1 is the main model with \(\sigma=1\), both stage-2 features, posterior-mode coefficients, uniform averaging over 120 early-slot sets, and the equally weighted nine-case repechage mixture. Freeze full-precision F1 probabilities and all 120 conditional probability vectors with version 1. Rounded tables and bootstrap means are not scoring inputs.
>
> **Outcomes.** Use the organizer’s first complete official results after the broadcast, recording the source. Qualification means actual advancement after official tie-breaking. Require ten distinct slots, exactly three distinct qualifiers, and one official winner belonging to those qualifiers. Map the repechage winner to the registered slot without replacing its features.
>
> **Metrics.** Use natural logarithms. Set \(y_i=1\) for qualification and \(z_i=1\) for winning. Define \(M_2=10^{-1}\sum_i(p_i-y_i)^2\) and \(M_4=\sum_i(w_i-z_i)^2\); retain the stated M1 and M3 definitions.
>
> **Verdict.** Success means unrounded F1 M1 is strictly below \(-0.3\log(0.3)-0.7\log(0.7)\). Equality is failure. F2 and all variants are secondary. F2 uses only the realized order, not observed scores or performances.
>
> **Exceptions.** Cancellation, withdrawal, substitution outside the designated repechage slot, changes to the registered field/stage/draw rules, or unresolved official ties make the registered test **not evaluable**. Do not renormalize or substitute forecasts. Report any adapted analysis separately as exploratory.
>
> **Top-two diagnostic.** Include every act tied at the second-highest winning probability. This diagnostic never changes the primary verdict.

**Numerical:** rounding the probabilities and threshold as displayed changes no verdict among the 120 possible three-qualifier sets; the smallest unrounded margin is 0.0026497651. Precision should nevertheless be specified.

## 6. Wording and prior work

No evaluative statement about a named performer or judge was found. Necessary entrant names and model probabilities can remain.

Revise these claims:

- **L9, L19, L127, L147:** replace “well calibrated” and unqualified superiority with descriptions of the exploratory retrospective results.
- **L230:** “Acts with fewer earlier finals receive lower model probabilities” is too general, particularly for winning. State that predictions depend jointly on all features and both stages.
- **L258:** say “the fitted conditional probability is higher,” avoiding a causal interpretation of position.
- **L207:** describe bootstrap averaging as sensitivity to resampled contests, not posterior integration.
- **L41, L56, L301:** the field and official-format claims remain externally unverified in this review. Archive dated full-source announcements and direct citations before publication; agreeing search summaries are insufficient authentication.

**Prior-work search, 2026-12-19 JST:** targeted title/author searches covered the seven named external references; this was not a systematic novelty search. Standard attribution is appropriate for [Plackett](https://academic.oup.com/jrsssc/article/24/2/193/6953554), [Luce](https://books.google.com/books/about/Individual_Choice_Behavior.html?id=c519AAAAMAAJ), and [McFadden](https://eml.berkeley.edu/~mcfadden/dlmcv10.html). Complete the [Brier](https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml) citation with 78(1), 1–3, and McFadden with pp. 105–142.

L307 should clarify that binary log/Brier losses are strictly proper for qualification **marginals**, not the entire joint distribution of qualifying sets; the success/failure indicator is not itself a proper scoring rule. The general scoring reference is appropriate. [Gneiting–Raftery](https://www.tandfonline.com/doi/abs/10.1198/016214506000001437)

The Bruine de Bruin summary is supported. Describe Antipov–Pokryshevskaya’s Eurovision evidence as weaker/mixed. [Bruine de Bruin](https://pubmed.ncbi.nlm.nih.gov/15698823/), [Antipov–Pokryshevskaya](https://www.cambridge.org/core/journals/judgment-and-decision-making/article/order-effects-in-the-results-of-song-contests-evidence-from-the-eurovision-and-the-new-wave/C03D0D5AA384362736FE1EB59A75516C)

No explicit novelty claim requires removal; retain the disclaimers at L5 and L313.