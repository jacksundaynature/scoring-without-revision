# Referee report: REQ-297

The exact M4 results are correct. The general theorems need additional assumptions, and Theorem 3(b) is false for the stated noise class. The stronger interpretation that **adaptivity is necessary for positive interaction is false even at the main parameters**: a report-independent re-review assignment also produces positive interaction.

## 1. Verdicts by statement

Line references below refer to `section_mech.md` unless otherwise specified.

| Statement | Verdict | Finding |
|---|---|---|
| Proposition 1, lines 30–36 | **GAP** | Finite signals, reports and context family do not make the remaining parameter space finite. Information sets and disclosure choices also need specification. |
| Proposition 2, lines 38–55 | **CORRECT**, with explicit assumption | Require \(c_0\in\mathcal C\). Then monotonicity and the algebraic decomposition follow. |
| Theorem 3(a), lines 61–70 | **CORRECT** | Identical observation kernels imply indistinguishability, including under adaptive randomized policies. |
| Theorem 3(b), lines 65–74 | **WRONG** | The displayed KL identity requires Gaussian noise or a suitable KL assumption, not merely sub-Gaussian noise. |
| Theorem 4, lines 76–80 | **GAP** | The contingent-strategy argument needs an admissibility/information-set assumption. The honest-observation TV term needs a precise transcript definition. |
| Theorem 5(i), lines 82–97 | **GAP** | The sensitivity calculation is correct with sealed reports and no feedback to other reviewers; arbitrary disclosure invalidates it. |
| Theorem 5(ii), lines 92–99 | **CORRECT**, within scope | Exact fairness holds when the entire experiment ignores initial order, including initial reviewer context. |
| Theorem 5(iii), lines 94–101 | **CORRECT**, within scope | Both constants are correct for truthful reporting and genuinely bounded signals with conditionally sub-Gaussian noise. |
| Corollary 6, lines 103–108 | **GAP** | Arithmetic comparison is correct, but the experiments differ, target-error dependence is omitted, and the adaptivity conclusion is overstated. |
| Proposition 7, lines 135–147 | **CORRECT** | All main values, decomposition values and reported dual counts were verified exactly. |
| `lean_spec.md` §8, lines 155–162 | **CORRECT** | Both additional certificates pass independent exact checks. |
| Adaptivity-necessity reading of `lean_spec.md`, line 25 | **WRONG** | Exact counterexample below using report-independent re-review assignment. |

## 2. Proofs: gaps and repairs

**Proposition 1.** The phrase “the worst case over finite \(\mathcal C\) is an LP” overlooks the supremum over the continuous \(\Theta_\Delta\). Finite observation alphabets can still yield infinitely many different chance laws and constraints. The result may be a semi-infinite optimization problem.

Repair: specify a finite extensive-form tree, finite reviewer/action/disclosure alphabets, information sets with perfect recall, and finitely many relevant environment laws. Use **mechanism realization weights**, excluding chance probabilities; truthful history probabilities alone do not encode deviations or a common mechanism across environments. Alternatively, use a lottery over finitely many deterministic contingent mechanisms. Each fixed deviation then gives a linear constraint. Attainment, convexity and monotonicity follow. Existence of an optimal dual certificate uses **strong duality**, not merely weak duality.

**Proposition 2.** Assuming \(c_0\in\mathcal C\), enlarging either family adds constraints or enlarges the adversary’s choices. Thus both terms are nonnegative. Event utilities lie in \([0,1]\), so \(\delta\ge1\) makes IC vacuous. The second-difference identity is exact. “Belief term” is a useful label, but in general IC coefficients also contain continuation outcomes, not only posterior beliefs.

**Theorem 3.** Part (a) survives arbitrary adaptive sampling and disclosure: with biases \(\pm\Delta/2\), the conditional observation laws coincide in the two worlds. Induction over the transcript gives identical output laws, whereas the correct sets differ.

Part (b) has a direct counterexample. Set
\[
n=2,\quad K=1,\quad B=2,\quad \kappa=0,\quad \sigma=1,\quad \Delta=3,
\]
and let each noise be an independent Rademacher variable. Review each act once and select the larger observation. For every admissible quality pair, the observed quality difference retains its sign because the noise difference has magnitude at most \(2\). Worst-case error is therefore **zero**, whereas the claimed lower bound is \(e^{-18}/4>0\). Take \(\delta=1\); fairness is exact.

For Gaussian noise, put \(g=\Delta-2\kappa>0\). Under the selected constant-bias worlds, conditional action kernels cancel in the likelihood ratio, giving
\[
D(P_0\Vert P_{ab})
=\mathbb E_0(N_a+N_b)\frac{g^2}{2\sigma^2}.
\]
The averaging argument and Bretagnolle–Huber inequality then give exactly the stated \(1/4\) prefactor and exponent. History-dependent biases elsewhere in the admissible family cause no difficulty: the lower bound uses its constant-bias subfamily. Merely sub-Gaussian noise provides no required upper bound on KL.

**Theorem 4.** The intended hybrid argument works if every potential truthful response table in either world is an admissible reporting strategy in the other. This requires complete contingent observations and explicit reviewer information sets. The assertion “its table is indexed by requests” does not establish admissibility when responses depend on hidden history.

Under that additional assumption, each hybrid replacement changes an act’s inclusion probability by at most \(\delta\): both stake signs supply the two inequalities. Summing gives \(J\delta\), then
\[
1-\mathrm{err}_0-\mathrm{err}_1\le J\delta.
\]
Randomization is harmless **when retained inside expectations**; the proof must not condition on a mechanism seed and assume IC still holds seedwise. Utilities here are normalized inclusion/exclusion indicators, not arbitrary unbounded utilities.

For honest reviewers, define \(\tau_h\) on the **joint action–observation transcript**, including relevant mechanism randomness, under a specified common hybrid policy. TV between bare observed values is insufficient: randomly sampling one of two swapped arms can give identical marginal observation distributions while the action–observation pairs distinguish the worlds. The stated \(\tau_h\) does not resolve this.

**Theorem 5.** Repair the construction by sealing reports until all reviews finish and permitting no report-dependent feedback or requests. Then changing one reviewer changes at most \(B/J\) entries, so
\[
|\Delta u(S)|\le 2LB/J,\qquad
\frac{P'(S)}{P(S)}\le e^{4\beta LB/J}=1+\delta.
\]
Summing over an event gives additive gain at most \(\delta\), including randomized deviations.

Without sealing, other fixed strategies can react. A concrete counterexample uses \(n=2,K=1,B=J=100,L=1,\delta=0.1\), with uniform request order and one review per reviewer. Before a distinguished reviewer sends an endpoint report, everyone else contributes \(-1\) to \(T_1-T_2\); afterwards they contribute \(+1\). Truthful signals can have magnitude at most \(3/4\), using qualities \(\pm1/2\) and Rademacher noise of scale \(1/4\). An endpoint deviation triggers the switch. Its gain exceeds \(0.416\), violating \(0.1\)-IC. These are fixed reactive strategies of the others.

For accuracy, the martingale tail at deviation \(g/4\) is
\[
2e^{-mg^2/(32\sigma^2)}.
\]
A union bound gives the first term. On the good event, every incorrect set loses at least \(mg/2\) in score; substitution of \(\beta\) gives the second term exactly. This is accuracy **under truthful reporting**, not under arbitrary strategic play.

Fairness is ex ante over the randomized schedule. It requires initial order to affect neither assignments nor retained reviewer context.

**Corollary 6.** The exponent ratio \(16n^2/[K(n-K)]\) is arithmetically correct. However, repairing Theorem 3 with Gaussian noise does not establish matching bounds for Theorem 5’s bounded-signal experiment. Bounded signals also require restricting the original unbounded quality domain.

For target error \(\eta\), the construction’s strategic requirement includes
\[
J\ln(1+\delta)\ge
\frac{8Ln}{g}\log\frac{2\binom nK}{\eta}.
\]
The omitted \(\log(1/\eta)\) matters. Comparing statistical exponents does not bound adaptivity’s improvement in total error when the displayed upper bound contains a strategic error floor. Replace “attained” and broad adaptivity claims with a conditional comparison of the displayed statistical terms.

## 3. Independent M4 recomputation and parameter settings

**Exact computational proofs.** `independent_m4.py` constructs coefficients directly from the specification; it was written before inspecting the author’s LP builder. SciPy proposes solutions, followed by rational reconstruction and exact primal/dual verification using `Fraction`.

Commands:
```text
python3 independent_m4.py recompute > independent_recompute.log
python3 independent_m4.py certificates > independent_certificates.log
python3 verify_independent.py > independent_final_verification.log
```

The seven independent solves returned:

| Value | \(R=0\) | \(R=1\) |
|---|---:|---:|
| \(e_{00}\) | \(59/128\) | \(179/512\) |
| \(e_{10}\) | \(893/1920\) | \(179/512\) |
| \(e_{01}\) | \(173/256\) | \(1147/2176\) |
| \(e_{11}\) | \(173/256\) | Supplied certificate verified below |

All **10 supplied certificates** passed: nonnegativity, every equality and inequality, dual signs, every dual column inequality, and equal objectives. In particular,
\[
e_{11}^{R=1}
=\frac{90442011295760902586273}{165898096415751904632320}.
\]
The \(R=1,e_{11}\) model has 581 variables, 3,906 inequality rows and 80 equality rows. Its certificate has 40 nonzero IC multipliers, 35 from contrast.

The independent checker returned
\[
\begin{array}{c|ccc}
R&\text{interaction}&\text{robustness}&\text{belief}\\ \hline
0&-1/240&0&0\\
1&
\frac{50911718677408511050461}{2820267639067782378749440}
&0&
\frac{50911718677408511050461}{2820267639067782378749440}
\end{array}
\]

**Encoding and scope.** `mech4.py`, lines 111–175, implements the stated validity, fairness, IC and minimax constraints. The eight stakes are exactly the two signs for each of four acts. Randomized report deviations add nothing because gains are linear. The posterior assumes the stake itself supplies no additional information about quality.

The mechanism representation is complete for the specified timing: set
\[
p_c(r)=\sum_d y(r,c,0,d).
\]
Choose \(c\) with this probability, then drop \(d\) with probability \(y(r,c,b,d)/p_c(r)\). Zero-mass branches are arbitrary. Thus randomized assignment, adaptive targeting and randomized terminal decisions are included. This is not a completeness theorem for additional communications or interventions during the first pass.

The unknown-model minimax choice and honest context-free re-review are stated clearly in `lean_spec.md`, lines 148–153. Emphasize that this is worst-case **Bayes error**, with a uniform quality prior and IC imposed separately under each context model. It is not a prior mixture over contexts. Context amplification during re-review is excluded by construction.

**Additional settings [numerical].** Command:
```text
python3 independent_m4.py scan > independent_scan.log
```

All unspecified parameters retain their main values. These are floating-point results, not exact certificates.

| Change | Interaction, \(R=0\) | Interaction, \(R=1\) |
|---|---:|---:|
| \(\delta=1/5\) | −0.004166666667 | +0.016456943341 |
| \(\delta=1/3\) | −0.004166666667 | +0.020736641793 |
| Base probabilities \(2/3,1/3\) | −0.000205226024 | +0.009143699828 |
| Symmetric contrast family \(\{0,\kappa,-\kappa\}\) | −0.117059681672 | −0.081798517743 |
| Low-start effect | −0.007031250000 | +0.004305248349 |

Thus positive interaction is not confined to one parameter tuple, but its sign is family-dependent.

**Adaptivity counterexample [exact computational proof].** Impose \(p_c(r)=p_c(r')\) for every report pair: re-review assignment is independent of reports. The terminal decision still uses the observations. Command:
```text
python3 independent_m4.py fixed-exact > independent_fixed_exact.log
```

Output:
```text
FIXED EXACT e00=403/1024
FIXED EXACT e10=403/1024
FIXED EXACT e01=5939/10880
FIXED EXACT e11=1417685/2585088
FIXED interaction=32893/12925440
```

All four independently generated primal/dual certificates passed. Positive interaction therefore occurs without adaptive targeting. The original comparison changes **budget, access to an honest signal, and permission to adapt simultaneously**; it isolates none of them.

The small analytic counterexample checks are reproducible with:
```text
python3 check_counterexamples.py
```

## 4. Wording and literature

Necessary wording changes:

- Specify truthful-report error throughout; approximate IC does not force truthful play.
- Replace “appears only when an adaptive re-review is allowed” with the literal comparison of the two original classes.
- Keep the posterior explanation at line 149 as **interpretation**. “More informative” needs a specified criterion; it does not automatically mean Blackwell dominance.
- At line 108, replace “fairness becomes a real constraint only when…” with a statement limited to the defined model.
- `notes.md`, lines 9–10, overstates both Bayesian “inversion” of known effects and the claim that approximate IC forces strategic re-reviews to be uninformative.
- The restricted novelty wording at line 179 is appropriate. Preserve it; no novelty claim is established here. No inference about actual contests or recommendation follows.

Bibliographic checks used title/author searches and publisher, proceedings, author and bibliographic records on **2026-12-19 JST**:

- **Correction:** Lyon’s initial is **H.**, not N., at line 192: the author is Harper Lyon. [Published reading list](https://www.sigecom.org/exchanges/volume_22/1/LEV.pdf)
- Dwork–Roth has a **version/metadata discrepancy**: the draft’s 211–487 agrees with indexed metadata, while the author PDF prints 211–407. Identify the version and DOI rather than silently mixing them. [Author PDF](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf), [metadata record](https://researchmonitor.ie/institutions/ucd/search/publication?pid=10.1561%2F0400000042)
- The stated records agree for [McSherry–Talwar](https://dblp.org/rec/conf/focs/McSherryT07.html), [Nissim–Smorodinsky–Tennenholtz](https://dblp.org/rec/conf/innovations/NissimST12.html), and [Kearns et al.](https://ideas.repec.org/a/aea/aecrev/v104y2014i5p431-35.html). The first supports approximate truthfulness and the exponential mechanism, subject to the sensitivity conditions discussed above.
- The records agree for [Bretagnolle–Huber](https://www.numdam.org/item/SPS_1978__12__342_0/), [Bubeck–Munos–Stoltz](https://mlanthology.org/alt/2009/bubeck2009alt-pure/), [Lattimore–Szepesvári](https://www.cambridge.org/core/books/bandit-algorithms/8E39FD004E6CE036680F90DD0C6F09FC), and [Koller–Megiddo–von Stengel](https://www.sciencedirect.com/science/article/pii/S0899825696900512).
- Alon et al., Holzman–Moulin and Xu et al. agree with the [reading list](https://www.sigecom.org/exchanges/volume_22/1/LEV.pdf) and [IJCAI record](https://www.ijcai.org/Proceedings/2019/87). The two order-effect references also agree: [Bruine de Bruin](https://research.tue.nl/nl/publications/save-the-last-dance-for-me-unwanted-serial-position-effects-in-ju/), [Page–Page](https://www.sciencedirect.com/science/article/pii/S016726810900211X).

Closely related omissions include:

- [Kaufmann–Cappé–Garivier, JMLR 17(1), 1–42 (2016)](https://www.jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf): change of measure and top-\(m\) identification.
- [Audibert–Bubeck–Munos, COLT 2010, 41–53](https://www.learningtheory.org/colt2010/conference-website/papers.html): fixed-budget identification.
- [Kurokawa–Lev–Morgenstern–Procaccia, IJCAI 2015, 582–588](https://mlanthology.org/ijcai/2015/kurokawa2015ijcai-impartial/): impartial peer review.
- [PeerNomination, Artificial Intelligence 316, 103843 (2023)](https://www.sciencedirect.com/science/article/pii/S0004370222001837): strategic selection with noisy assessments.
- [Jecmen et al., NeurIPS 2020](https://papers.nips.cc/paper_files/paper/2020/hash/93fb39474c51b8a82a68413e2a5ae17a-Abstract.html): manipulation and randomized reviewer assignment.

These are relevant comparisons, not evidence that the precise M4 decomposition was previously established.