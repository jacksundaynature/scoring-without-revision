## 1. Verdict

**Publishable as a pre-registration after the fixes below; not as is.**

The historical quantities, empirical forecasts, uniform-voting probabilities, and fresh simulations largely reproduce correctly. The publication blockers concern exceptional outcomes, incomplete tie rules, and incorrect empirical coverage accounting.

Here, **P** denotes `prereg/paper_draft.md`. **Numerical** findings refer to the stated computations; **proved** findings have their argument given below. No information about the 2026 contest was sought or used.

## 2. Required fixes

1. **GAP / WRONG: multiway ties and unresolved advancement.**  
   **Places:** P:19,54,129(b); `qty.py:18–37`; `score_prereg.py:85–98`.

   “Between two acts with equal totals” does not define an order for three or more tied acts. The implementation introduces a Copeland count, then uses running order when no random key is supplied. Neither is fully specified for observed results. The adjacent-pair check can also miss ambiguity.

   **Numerical counterexample:** use nine rows consisting of three repetitions of
   ```
   95 94 92 91 90 85 84 83 82 81
   95 94 90 92 91 85 84 83 82 81
   95 94 91 90 92 85 84 83 82 81
   ```
   Positions 3–5 have equal totals and cyclic majority margins `(3,3,3)`. Nevertheless, the script reports `unresolved_cut=False`, supplies finalists, and voids nothing.

   Specify the complete multiway rule, residual ties, and authoritative published places. Without sufficient published information, void every quantity whose value depends on an unresolved choice. Apply the same declared interpretation to Q18.

2. **WRONG / GAP: Q17 excludes a possible value; degenerate \(W\) is untreated.**  
   **Places:** P:38–41,98,125; `freeze.py:29,45–47`; `qty.py:97–98`; `score_prereg.py:65–79`.

   **Proved:** Q17 can equal zero. If every judge supplies
   ```
   99 98 97 97 96 95 94 93 92 91
   ```
   the identical third and fourth score vectors prevent any three-set from being strictly above its complement. Both implementations return zero. The scorer silently converts zero to category 1.

   Register zero explicitly, or label the existing lowest bucket “0–1” and state that coarsening.

   When every judge ties every relevant act, the tie-corrected \(W\) denominator is zero. The implementation returns NaN, and scoring produces NaN totals. Pre-register a VOID rule or explicit convention for Q14/Q15; never count NaN as an ordinary miss.

3. **GAP / WRONG: weight constraints and exceptional finalists.**  
   **Places:** P:40–41,129(b,e); `qty.py:117–138,165–166`; `freeze.py:33–37`.

   State \(w_j\ge0\) explicitly for Q16 and \(\sum_jw_j=1\) explicitly for Q17. Without normalization, the upper weight bound can be met merely by rescaling and does not impose the intended restriction.

   Q16’s code treats an outsider already exceeding a finalist at equal weights as radius zero, although its definition requires a **tie**.

   **Proved and numerically confirmed:** with nine identical rows `(99,98,…,90)` and published finalists at positions 4,5,6, every inside–outside difference is a nonzero constant under all normalized weights. No tie exists: exception (e) requires 99, but the code returns 0.

   Repair equality feasibility for arbitrary published \(F\), or explicitly void this case. Also distinguish model clipping bounds from universally possible ranges; the encoded radius includes 99. Document Q17’s floating-point tolerance and solver version.

4. **GAP / WRONG: final-vote exceptions are not implemented completely.**  
   **Places:** P:67,129(a,d); `load_data.py:25–35`; `score_prereg.py:99–104,148–151,194–205`.

   Exception (d) says an announced winner differing from the tie rule “is used.” There is no override input; `final_order` is ignored. An artificial `(3,3,3)` vote with place 3 announced first still produces winner place 1 without a note.

   Add an explicit, recorded winner override and define all four final quantities under it. Preserve actual first-round places if the published finalists differ from the inferred top three: currently finalists are renumbered by their relative order.

   Restrict U to nine valid votes among three finalists, and define VOID treatment otherwise. Validate complete score cells, duplicate records, finalist count, and one vote per voter.

5. **CORRECT structural zero; WRONG handling and metadata.**  
   **Places:** `freeze.py:75–77,165`; `score_prereg.py:76–79`; P:108,125,129(a).

   U assigns zero probability to margin 8. **Proved:** eight votes for the winner leave one opposing vote, giving margin 7; nine winning votes give margin 9. Thus margin 8 is impossible with nine valid votes.

   Do **not** smooth this structural zero merely to make probabilities positive. Correct the frozen claim that all support probabilities are positive, and handle zero probability explicitly.

   The current scorer raises `ValueError: math domain error`. This is reachable under exception (a): an eight-voter unanimous final has margin 8. The full command-line failure was reproduced. Invalid U formats should be VOID; any otherwise permitted zero-probability outcome should receive an explicitly defined infinite log score.

6. **WRONG: E’s expected coverage.**  
   **Places:** P:110–116,127; `freeze.py:123–126`.

   “Each frozen set has its own coverage” is not implemented correctly for clipped E distributions. Q6, Q7, Q14 and Q16 each have **95%**, rather than 90%, coverage: their lower endpoint is the clipping boundary, and the interval includes the probability mass accumulated there.

   Correct E’s expected hits from **16.666212 to 16.866212**, and regenerate its reference distribution. The “fewer than 15” threshold remains unchanged.

   The dependence caveat is adequate: it expressly denies a known-level test. Dependence does not invalidate the expectation obtained by summing correct marginal coverages.

7. **GAP / WRONG: score terminology and displayed comparison sign.**  
   **Places:** P:124–126; `score_prereg.py:55–62,191–193`.

   The interval score is correct. The quantity called “CRPS” is a **finite-grid average quantile score**, approximating CRPS, rather than exact CRPS:
   \[
   \mathrm{CRPS}(F,y)=2\int_0^1\rho_a(y-Q_F(a))\,da.
   \]
   A finite positive average of proper quantile losses remains proper for the elicited quantiles, but does not strictly identify the entire distribution. Retain the frozen formula and name it accurately. These distinctions agree with the [scoring-rule documentation](https://cran.r-project.org/web/packages/scoringutils/refman/scoringutils.html#quantile_score).

   The printed heading says `(M) − (E)`, while the calculation correctly implements the registered **E − M**. Fix the heading. Also print the registered final-vote hit indicators, currently omitted.

8. **GAP: the complete registration is not protected by the stated digest.**  
   **Places:** P:13,129(c,f),145–147; frozen JSON `definitions`.

   The JSON SHA-256 matches:
   ```
   aef1c6904a68ba3ff0f8bb243a3209c983dcf395608e3c0e70226d47bca8910c
   ```
   However, its definitions field references mutable filenames. The digest does not bind the paper, quantity implementation, loader, or scorer, and cannot itself establish publication time.

   Before publication, archive a versioned package and manifest covering the definitions, code, calibrations and environment, with independently recorded publication time. Designate the score source and correction cutoff; preserve every scored input version. Any pre-event repairs should receive a new version and digest while retaining the original. Public timestamping was not verified in this review.

## 3. Recomputation

All commands ran from the working folder. Results and anonymous counterexamples are retained in `audit_*.py`, `.json`, `.log`, and `.npz`; the supplied registration was not modified.

**Numerical — independent quantities.**

Command:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -u audit_compare.py
```

The independent definitions were written before reading `qty.py`.

- All Q1–Q18 and F1–F4 agreed for the twenty three-finalist contests in 2002–2010 and 2015–2025.
- For 2001, the compatible quantities agreed. Its two-finalist format does not instantiate the registered three-finalist Q8, Q9, Q14, Q16 and Q18; artificial top-three checks were kept separate.
- All quantities agreed on **200 simulated nine-judge, ten-act tables**, using score-generation seeds **296018, 296019** and vote seed **296017**.
- Independent radius calculations also agreed with direct equality-constrained LP checks on the historical cases and ten simulated cases.
- All **117** comparisons against the supplied earlier outputs agreed.

The boundary-case disagreements are listed in §2; there were no ordinary-data disagreements.

**Numerical — fresh simulations.**

Commands:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -u audit_simulation.py base 296101 20000 1000
nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -u audit_simulation.py anchor 296201 20000 1000
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 audit_sim_summary.py
```

Each calibration used **20,000 contests**, with **1,000 for Q17**. The independent scoring engine matched the supplied engine on identical primitive draws for 200 contests per calibration, seeds **296301, 296302**. Further quantity comparisons also found no discrepancies.

Across **60** continuous quantile comparisons, no frozen value fell outside the approximate 3.5-standard-error probability-scale Monte Carlo bands. Across **94** category probabilities, maximum absolute standardized differences were **1.846** for base and **2.720** for anchor, including uncertainty from the frozen 100,000-contest samples.

Selected results below show **5%, median, 95%**:

| Calibration / quantity | Fresh simulation | Frozen |
|---|---|---|
| Base Q4 | 11.543, 18.039, 25.751 | 11.481, 18.050, 25.714 |
| Anchor Q4 | 11.603, 18.057, 25.804 | 11.533, 18.077, 25.683 |
| Base Q14 | 0.013, 0.212, 0.729 | 0.013, 0.211, 0.716 |
| Anchor Q14 | 0.013, 0.213, 0.729 | 0.013, 0.213, 0.729 |

These results are consistent with Monte Carlo variability, not proof of equality.

**Numerical — E, U, tables and scoring.**

Command:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 audit_checks.py
```

- Every E quantile and smoothed category probability reproduced exactly in floating-point output.
- Exhaustive enumeration of **19,683** vote profiles reproduced every U probability exactly.
- U winner-place counts were **8311, 6001, 5371**; unanimity occurred in **3** profiles.
- All **22** forecast-table rows matched the JSON.
- Interval/grid-score arithmetic agreed to maximum error **3.55×10⁻¹⁵**.

Independent reference calculations gave:

| Forecast | Expected hits | \(P(H<15)\), assuming independence |
|---|---:|---:|
| Base | 16.971751 | 0.015630 |
| Anchor | 16.907548 | 0.019621 |
| E, corrected | 16.866212 | 0.022611 |

Each simulation finished in under 98 seconds; measured peak memory remained below 170 MB. The requested priority adjustment was denied, but `nice` itself continued the command; no privilege escalation was attempted.

**Limits:** the original `out/sim_*.npz` files were absent, so original ensembles could not be audited directly. Q17 was checked numerically, without universal exact LP certificates.

## 4. Wording

**GAP / heuristic — P:139:** “would more likely reflect a change” asserts an unsupported comparative explanation. Replace it with “could reflect a change in score level or spread, model misspecification, or sampling variation.”

“Resembles those years” does not establish predictive calibration. Describe the expected coverage as conditional on the forecast distribution being adequate.

“Nine judges were never seen in the calibration” is misleading: the calibration data include two nine-judge contests. Say **the calibration simulations used seven judges**.

**CORRECT — P:5,135,141:** retain the separation between model properties and real judging, the warning that historical checks are in-sample, and the refusal to interpret one prospective result as validation of the mechanisms. No contest-rule recommendation is needed.