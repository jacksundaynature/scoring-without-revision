# Referee report on REQ-299

**Overall verdict: revision required. The central matching result survives in the explicitly defined stream model.**

Lemma C, Theorem B, and the main optimality claim of Theorem E are sound under the draft’s pointwise ex-post incentive requirement. Theorem E’s construction withstands deviations depending on all of a reviewer’s observations. Its lower bound applies to adaptive mechanisms with disclosure, and its upper bound applies to every stated intermediate bias family.

However, several surrounding claims are false as written: the dominant-strategy threshold in Proposition A4, the unrestricted formula in Remark A6, the unqualified total-budget statistical equality for odd budgets, and the summary’s multiplicative claim for Proposition K′. The relationship between the stream-based ex-post requirement and the published paper also needs explicit qualification.

**Independent computation:** I solved and exactly certified **169 LPs**. No counterexample to Theorem E was found within its stated range. The reproduced supplied values matched; discrepancies concern theorem statements, scope, and reporting details.

References below use **S:L** for line L of `section_bounds.md`, and **P:L** for line L of `paper_AMR-2026-013.md`. “Proved” denotes an argument supplied here or checked in the manuscript; “computed” denotes exact rational verification; numerical exploration is not treated as a general proof.

## 1. Verdict table

| Statement | Verdict | Qualification or required correction |
|---|---|---|
| Stream model, S:29–42 | **CORRECT as a specified model; equivalence claim NOT PROVED** | Equality of observable laws does not establish equivalence of pointwise ex-post IC under different counterfactual noise couplings. |
| Lemma C, S:50–55 | **CORRECT** | Valid for adaptive mechanisms and arbitrary disclosure under the stated stream-based IC. |
| Theorem B, S:57–68 | **CORRECT** | Its displayed lower bound may be negative; use its maximum with zero when presenting a useful bound. |
| Theorem E: optimum and construction, S:72–89 | **CORRECT AFTER A STATED REPAIR** | Handle Bernoulli endpoint probabilities without dividing by zero in the likelihood ratio. |
| Theorem E: fairness, S:76,89 | **CORRECT** | Only under the expressly stated initial-order proviso. |
| Corollary E0, S:91 | **FALSE as written** | At \(\delta=0\), Theorem 4 is attained regardless of \(\tau\). Add \(J\delta>0\) to the “iff” and strict-inequality claims. |
| Corollary E1, S:93–101 | **CORRECT AFTER A STATED REPAIR** | Formulas and zero belief term are correct; strict positivity requires \(\kappa>0\) and \(J\delta>0\). Narrow the explanatory claim about context-independent constraints. |
| Corollary E2, S:103–107 | **CORRECT** | For even \(B\), as stated. The spread comparison additionally needs integer allocations. |
| Theorem K, S:111–117 | **CORRECT** | The claim that it is strictly larger than Theorem 4 needs \(J\delta<1\). |
| Proposition K′(a)–(d), S:119–127 | **CORRECT** | The fixed-marginal construction and its incentive argument are valid. |
| Proposition K′ summary, S:17 | **FALSE as an unqualified factor guarantee** | The pooled term cannot be omitted from a ratio of excess errors. |
| Symmetrisation, S:142 | **CORRECT** | Preserves the full LP constraint sets and objective. |
| Proposition A2, S:144–146 | **CORRECT AFTER A STATED REPAIR** | Formula is correct, including \(J\delta>1\); treat \(q=1\) separately in the proof. |
| Proposition A3, S:148–154 | **CORRECT AFTER A STATED REPAIR** | Knapsack and pivotal threshold are correct; the proof’s strict coefficient argument requires a separate \(q=1\) treatment. |
| Proposition A4: zero-BIC example and pivotal bound | **CORRECT** | Majority is 0-BIC at \(q=1,\ J\ge3\). |
| Proposition A4: DS reaches unconstrained optimum only for \(\delta\ge1\), S:156–158 | **FALSE** | Threshold is \(1/2\) for even \(J\) with \(q<1\), and \(1/J\) for \(q=1\). |
| Remark A6, S:164–166 | **FALSE as an unrestricted formula** | Replace \(\delta/q\) by \(\min(1,\delta/q)\). |
| Theorem D, S:170–172 | **CORRECT** | KL calculation and adaptive change-of-measure argument are valid. |
| Same-experiment exponent comparison, S:174–176 | **CORRECT** | Comparison of displayed exponent coefficients, not an exact error ratio or a matching theorem. |
| Exact statistical result under per-pair caps, S:178 | **CORRECT** | Gaussian and Bernoulli statements follow from pooled testing and dominance. |
| Exact Gaussian statistical result under total budget, S:178 | **FALSE without a parity restriction** | Add even \(B\); \(B=1\) is a counterexample. |
| Transport formula, S:248 | **CORRECT for a fixed equal-prior pair; NOT PROVED for the full composite minimax problem** | State its scope explicitly. |
| Numerical reporting, S:184–235 | **CORRECT values in reproduced cases; reporting repairs required** | Bernoulli LP count is 24, not 20; two spread rows use fractional review counts. |
| Related work and novelty language, S:257–287 | **Mostly CORRECT; qualifications required** | Distinguish voting approximation notions, SP-L from fixed-prior BIC, and the scope of fixed-budget lower bounds. No stronger novelty claim was found. |

## 2. Detailed findings, in order of severity

### 2.1 The stream convention specifies an ex-post model; observable-law equivalence does not justify treating it as innocuous

**Location:** S:34,40,42; compare P:29–40 and P:113.

The draft says:

> “the joint law of everything observed under any strategies is the same as there; the stream form only fixes how a ‘realisation of all signals’ is indexed.”

The observable-law statement is appropriate for the Gaussian experiment with fresh independent noise. The inference that this merely reindexes an unchanged ex-post incentive requirement is not justified.

Pointwise ex-post IC averages over the mechanism’s randomisation while fixing latent observations across its counterfactual branches. Changing that coupling can change IC even when every observable experiment is unchanged.

**Proved counterexample to coupling invariance.** Fix a constant-bias Gaussian environment with means \(\mu_1,\mu_2\), one reviewer, and one review. The mechanism chooses the reviewed act \(A\) uniformly. It selects act 1 precisely when

\[
(A=1\text{ and }R>\mu_1)
\quad\text{or}\quad
(A=2\text{ and }R\le\mu_2).
\]

Consider two representations of the same observable experiment.

* With one step-indexed noise variable \(Z\), the observation is
  \(X=\mu_A+\sigma Z\). For every fixed \(Z\), truthful reporting selects act 1 with probability \(1/2\). Every deviation therefore gains at most \(1/2\), for either stake sign.
* With separate potential noises \(Z_1,Z_2\), the observation is
  \(X=\mu_A+\sigma Z_A\). At a realisation \(Z_1<0<Z_2\), truthful reporting selects act 1 with probability zero. Reporting above \(\mu_1\) on branch 1 and at most \(\mu_2\) on branch 2 raises this probability to one.

Thus the mechanism is \(1/2\)-IC in the first representation at this environment and fails \(1/2\)-IC in the second. The observable law under every reporting strategy is the same.

This **does not refute Lemma C or Theorem E**: both are valid in the draft’s explicitly adopted per-\((j,a,k)\) stream model. It does refute an argument that observable-law equivalence alone establishes equivalence of their pointwise ex-post requirements.

**Required repair:** describe the stream convention as the precise counterfactual interpretation adopted here. Claim an extension of the published result under that interpretation, rather than asserting that the interpretation follows automatically from equality of observable laws.

For Bernoulli observations there is an additional distinction: the draft introduces a conditional Bernoulli experiment, rather than literally retaining a fixed additive, history-independent noise law. S:174 recognises the martingale distinction; S:34 should do so too.

### 2.2 Proposition A4 gives the wrong dominant-strategy threshold

**Location:** S:156–158, repeated at S:264.

The claim

> “equals the unconstrained optimum only when \(\delta\ge1\)”

is false on the stated domain.

**Proved correction.** For \(1/2<q<1\), the threshold is

\[
\delta_{\mathrm{DS},0}=
\begin{cases}
1,&J\text{ odd},\\[2mm]
1/2,&J\text{ even}.
\end{cases}
\]

For odd \(J\), a symmetric Bayes-optimal rule jumps from zero to one across the central edge. For even \(J\), tie-split majority has two central jumps of \(1/2\). Necessity also follows from the neighbours of a tied profile: its output probability must be within \(\delta\) of both zero and one.

A concrete counterexample is \(J=2,\ q=3/4,\ \delta=1/2\):

\[
f(0)=0,\qquad f(1)=1/2,\qquad f(2)=1.
\]

It is \(1/2\)-DS-IC and has error \(1/4\), the unconstrained optimum. The supplied output already contains this counterexample; my independent LP reproduced it.

At \(q=1\), only the unanimous truthful profiles carry probability. Proposition A2 gives

\[
\operatorname{err}_{\mathrm{DS}}^*
=\max\!\left(0,\frac{1-J\delta}{2}\right),
\]

so the threshold is \(1/J\), for either parity.

**Computed examples:** \(J=3,q=1,\delta=1/3\) and \(J=4,q=1,\delta=1/4\) both have exact DS optimum zero.

The zero-BIC majority example and the exponential upper bound on \(\pi_J\) remain correct.

### 2.3 The unqualified total-budget statistical equality fails for odd budgets

**Location:** S:178.

The final sentence asserts the Gaussian unconstrained minimax value

\[
\Phi\!\left(-\frac{g\sqrt B}{2\sigma}\right)
\]

without restating that \(B\) is even. The proposed attaining procedure requires \(B/2\) reviews of each act.

**Proved counterexample:** take \(B=1,\ \kappa=0,\ \Delta>0\), with the unrestricted Gaussian quality levels of the model. The minimax error is \(1/2\), not \(\Phi(-\Delta/(2\sigma))\).

To prove the lower bound, put equal prior mass on the two orderings

\[
(\theta_1,\theta_2)
=(M+\Delta/2,M-\Delta/2)
\quad\text{and}\quad
(M-\Delta/2,M+\Delta/2),
\]

and independently let \(M\sim N(0,T^2)\). Conditional on whichever act is reviewed, the two observation laws have variance \(T^2+\sigma^2\) and means separated by \(\Delta\). Their Bayes error is

\[
\Phi\!\left(-\frac{\Delta}{2\sqrt{T^2+\sigma^2}}\right)
\longrightarrow\frac12.
\]

Worst-case error is at least each such Bayes error. A fair coin attains \(1/2\).

**Required repair:** restrict this exact total-budget equality to even \(B\). The displayed expression remains a valid lower bound for arbitrary integer \(B\).

Corollary E2 itself already assumes even \(B\), and is unaffected.

### 2.4 The summary overstates Proposition K′’s noisy approximation factor

**Location:** S:17, versus the correctly qualified calculation at S:131 and discussion at S:249.

The summary says the construction

> “is within a factor \(n\min(K,n-K)/2\) on the excess term otherwise.”

The calculation establishes that factor for the **individual-reviewer Gaussian noise coefficients**, with an additional pooled term. It does not establish that multiplicative factor for the total excess error.

**Proved counterexample to the unqualified interpretation.** Let \(n=4,K=2,\delta=0\), with finite noisy Gaussian tables. Theorem K’s bound and its noiseless value both equal \(1/2\), so its excess is zero.

Here \(M_{\rm mix}\) outputs the pooled top-two set or its complement, each with probability \(1/2\). There is positive probability that the pooled top-two set contains one truly good and one truly bad act. On that event neither possible output is correct. Consequently,

\[
\operatorname{err}(M_{\rm mix})>\frac12.
\]

A finite multiplicative factor times the lower bound’s zero excess cannot bound this positive excess.

**Required repair:** carry the phrase “plus the pooled term” into the summary, and identify the coefficient comparison precisely.

### 2.5 Remark A6 omits saturation

**Location:** S:164–166.

The constraint \(q|f(1)-f(0)|\le\delta\) is correct under the specified own-signal-averaged requirement. But \(f(1)-f(0)\le1\) must also be imposed.

The corrected value is

\[
\boxed{
\operatorname{err}_{\mathrm{avg}}^*
=\frac12\left[1-(2q-1)\min\!\left(1,\frac{\delta}{q}\right)\right].
}
\]

The displayed formula in the draft applies only when \(\delta\le q\).

For \(q=3/4,\delta=1\), the draft gives \(1/6\), below the unconstrained Bayes error \(1/4\). My independent exact LP gives \(1/4\).

The example demonstrating a difference from ex-post IC remains valid. At \(q=3/4,\delta=1/10\), the exact values are

\[
\operatorname{err}_{\mathrm{avg}}^*=\frac7{15},
\qquad
\operatorname{err}_{\mathrm{DS}}^*=\frac{19}{40}.
\]

The sentence that Theorem 4 survives averaging should specify that the other universal quantifiers and the table-admissibility assumptions are retained. It is not a statement about ordinary interim BIC.

### 2.6 Boundary conditions and scope need correction

1. **Corollary E0, S:91.** At \(\delta=0\), both the exact value and Theorem 4’s bound equal \(1/2\) for every \(\tau\). The corrected equality condition is
   \[
   J\delta(1-\tau)=0.
   \]
   Add \(J\delta>0\) before asserting equivalence with \(\tau=1\), or strict inequality for finite Gaussian information.

2. **Corollary E1, S:95,97.** The robustness term is nonnegative. It is strictly positive under the usual \(m>0,\sigma>0\) conditions only if \(\kappa>0\) and \(J\delta>0\). At \(\kappa=0\), both displayed brackets vanish.

3. **Theorem K comparison, S:113.** Strict improvement over Theorem 4 requires \(n\ne2K\) and \(J\delta<1\). At \(J\delta=1\) the displayed bounds coincide at zero; above it, both are vacuous and the claimed numerical ordering reverses.

4. **Spread allocation, S:107,232–233.** For \(J=3,B=14\) and \(J=3,B=70\), the values \(m=B/(2J)\) are not integers. The reported spread entries are evaluations of an interpolation, not performance of the stated equal-allocation mechanism. Valid balanced allocations give, numerically:
   
   | \(B\) | Reviews per act for the three reviewers | Error |
   |---|---|---:|
   | 14 | \(3,2,2\) | 0.34680519 |
   | 70 | \(12,12,11\) | 0.21028717 |

   The random-dictator comparison still favours concentrating the budget in these examples.

5. **Nonmonotonicity, S:162.** The conclusion needs exceptions. With \(J=1\) or \(J=2\), the optimum can be monotone even when the incentive constraint binds. Majority is also monotone when the constraint does not bind.

6. **Transport formula, S:248.** For a fixed pair \(L,L'\), equal-prior Bayes error over direct mechanisms is
   \[
   \frac12\left(1-\sup_{f:\,|f(x)-f(y)|\le c(x,y)}
                    (E_Lf-E_{L'}f)\right)
   =\frac12(1-W_c(L,L')),
   \]
   with \(c(x,y)=\min(1,\delta d_H(x,y))\) and the appropriate bounded measurable test class. For a symmetric swap pair, symmetry also gives its two-state minimax interpretation. This does not by itself solve the composite minimax problem over all qualities and contexts.

7. **Continuous-signal interim discussion, S:251.** The statement about a report moving the outcome by “about \(1/2\)” needs a specified experiment and conditioning, or a heuristic label. It is not a proved general statement about all continuous signal models.

## 3. Proof audit of the principal results

### 3.1 Lemma C: adaptivity and disclosure do not invalidate the hybrid

**Locations:** S:42,48,53–55.

The proof is valid in the adopted stream model.

* A hard-coded table strategy uses only the current act and the reviewer’s own occurrence count. It does not require access to future observations.
* Under a constant bias, fixing the stream fixes each potential observation independently of the request history. Truthful reporting therefore agrees pathwise with the corresponding table strategy.
* In hybrid step \(i\), reviewer \(i\) is still using its original table \(\omega_i\). That table can be realised in environment \(e\).
* Earlier replacements are admissible strategies of the other reviewers. They need not be truthful or jointly realisable in either environment.
* The two stake signs give both directions of the probability bound.
* The mechanism may change its future requests or disclosures following the replacement. Those changes are already included in the outcome probability compared by the ex-post IC requirement.
* Independent maximal couplings have the required product-law marginals. Therefore
  \[
  E\,d_H(\Omega,\Omega')
  =\sum_j\operatorname{TV}(L_j,L'_j),
  \]
  giving the stated bound, followed by truncation at one.

No coupling of realised adaptive transcripts is being asserted. The coupling is of complete potential tables, which is why the adaptive argument works.

“Admissibility is automatic” is justified here under the ordinary common report alphabet and availability of the reviewer’s request history. It should not be presented as a conclusion about every alternative interpretation of the published model.

### 3.2 Theorem B: testing reduction and distances

**Locations:** S:57–68.

The error reduction is correct:

\[
\operatorname{err}_e+\operatorname{err}_{e'}
\ge 1-\bigl(P_e(a\in S)-P_{e'}(a\in S)\bigr).
\]

For the Gaussian pair, the relevant difference statistic has laws

\[
D\sim N(\pm mg,2m\sigma^2),
\]

so

\[
\tau_G=2\Phi\!\left(\frac{g\sqrt{m/2}}{\sigma}\right)-1.
\]

Unchanged independent coordinates do not affect TV.

For Bernoulli observations, counts are sufficient: conditional on the two counts, the arrangements within the acts have the same distribution under both swap states. Consequently, TV of the complete binary table equals TV of the product-binomial count experiment.

The lower-bound argument uses only the constant-bias subfamily. Adding other bounded context functions cannot remove those instances.

### 3.3 Theorem E: all-deviation IC, robust accuracy, and fairness

**Locations:** S:72–89.

#### Incentives

With the fixed schedule and sealed reports, one reviewer’s deviation cannot change another reviewer’s requests, observations, or information. This relies on the stated context model: contexts depend on that reviewer’s own review history.

Whatever the deviator does—including adapting every report to all observations available so far—its resulting vote remains in \([0,1]\). Thus

\[
\left|p_{\rm dev}-p_{\rm truth}\right|
=\delta\left|V_j^{\rm dev}-V_j^{\rm truth}\right|
\le\delta.
\]

The same conclusion holds for randomised deviations by averaging. This is a bound for replacing the reviewer’s **entire strategy**, not a per-report bound accumulated \(2m\) times.

#### Gaussian error

The pathwise inequality

\[
D_j\ge mg+\sigma Z_j,\qquad Z_j\sim N(0,2m),
\]

is valid despite history-dependent contexts. The proof does not assume that the bias sum is independent of \(Z_j\).

The equality \(1-EV_j=P(D_j<0)\) uses absence of an atom at zero. A short justification should be added: on the fixed schedule, the last observation entering the difference contains a fresh Gaussian innovation, while its context is determined beforehand.

#### Bernoulli error

The uniform-variable coupling gives pathwise lower and upper counts as claimed. Lowering the better act’s success probability to \(p_2+g\) produces a gap-\(g\) comparison, with

\[
t=\theta_2+\Delta/2
\]

in the stated admissible interval.

For interior probabilities, the likelihood ratio is a strictly increasing exponential in the count difference, and exchange symmetry gives

\[
Ev(\widetilde D)=\frac{1+\tau_t}{2}.
\]

**Repair at S:87:** the displayed ratio is undefined when \(p_-=0\) or \(p_+=1\). Such cases remain possible when \(\kappa=0\), despite the theorem’s strict inequality on \(\Delta/2+\kappa\). Handle them directly, or obtain the finite-space identity by continuity. This repairs the proof without changing the theorem.

#### Bias families and fairness

The two sides use different inclusions:

\[
\mathcal C^{\rm const}_\kappa\subseteq\mathcal C
\quad\text{for the lower bound},\qquad
\mathcal C\subseteq\mathcal C^{\rm all}_\kappa
\quad\text{for the upper bound}.
\]

They therefore match for **every** stated intermediate family.

Fairness follows under the proviso that the initial order affects neither the schedule nor any context. There is no proof here for forced first viewing or an externally order-dependent initial context.

#### Notation for \(\tau\)

The distances should remain distinguished:

* \(\tau_G(m,g)\) also has the fixed parameter \(\sigma\);
* \(\tau_t(m,g)\) is a Bernoulli distance at a specified level;
* the defined \(\tau_B\) minimises over an interval involving both \(\Delta\) and \(\kappa\);
* Theorem K deliberately uses \(\tau_0\), not that minimum.

Until independence from the level interval is proved, retain the interval or the suppressed parameters explicitly. Theorem E does not need the conjecture that its minimum occurs at zero.

### 3.4 Corollaries E1 and E2

**Locations:** S:93–107.

For E1, pooled Gaussian testing gives the unconstrained values, and Theorem E gives the constrained values. With \(c_0\) meaning **no context effect**, as defined at P:66, every finite Gaussian table is available under \(c_0\). The necessary hybrid bound can therefore be obtained using IC under \(c_0\) alone. Since the achieving mechanism is IC under all contexts, the two optimisation values coincide:

\[
E(\mathcal C,\{c_0\})=E(\mathcal C,\mathcal C).
\]

This proves the zero belief term. It does **not** prove equality of the entire feasible mechanism classes, or that arbitrary adaptive history-dependent IC constraints depend only on a set of possible tables. Narrow S:101 accordingly.

The second-difference identity and both signs are correct after the strict-positivity qualifications above.

For E2, a total budget gives the valid, loose cap \(m=B\). The random-dictator upper bound is also valid: a reviewer can affect the output only on its branch, whose unconditional probability is \(\delta\).

This is ex-post IC **averaged over mechanism randomisation**, as defined. It is not an incentive guarantee conditional on learning that one has been chosen dictator. That distinction should be explicit.

The factor \(\sqrt2\) compares the arguments of \(\Phi\), not the errors themselves.

### 3.5 Theorem K and Proposition K′

**Locations:** S:115–131.

The counting argument checks out. Writing \(\alpha=J\delta\tau\), summing the directed swap inequalities yields

\[
(n-K)\Sigma\le K(KN-\Sigma)+KN(n-K)\alpha,
\]

hence

\[
\frac{\Sigma}{N}\le\frac{K^2}{n}+
                       \frac{K(n-K)}{n}\alpha.
\]

Using \(K\mathbf1_{\{S=A\}}\le |S\cap A|\), and then repeating the argument for complements, gives the stated lower bound in its nonvacuous range. Outside that range the displayed bound remains valid but negative.

For Proposition K′:

* The proposed distributions have marginals \(K/n\), including the complement construction for \(K>n/2\).
* Their report dependence therefore costs nothing for the specified single-act inclusion utilities.
* A reviewer changes only its own vote contribution to a marginal, by at most \(\delta\).
* The success-probability lower bound in part (b) gives exactly the displayed error upper bound.
* Perfectly informative sums attain the noiseless bound.
* The Gaussian pairwise tail bound and the Bernoulli martingale-Hoeffding bound are valid. Each Bernoulli pair comparison has \(2m\) increments with conditional range length one and drift at least \(mg\).
* The union bounds and pooled versions have the displayed constants.

The noiseless equality is correct. The separate pooled error term remains essential with noise.

### 3.6 Binary-signal results

**Locations:** S:135–166.

The full-profile DS constraints compare replacement of one reviewer’s report. The BIC constraints instead average over the posterior distribution of truthful opponents’ reports, conditional on the reviewer’s signal. The latter interpretation effectively assumes that the stake supplies no additional information about the state; state this explicitly.

Symmetrisation is valid for both problems.

For A2, the central condition and Lipschitz chain give

\[
f(k)\ge \max\!\left(0,\frac12-\delta(J/2-k)\right),
\qquad k<J/2,
\]

and the clipped ramp attains all these bounds simultaneously. At \(q=1\), avoid the likelihood-ratio division in S:146: only the unanimous state-0 profile contributes to error, and the same formula follows directly.

For A3, the stated posterior weights are correct. If

\[
G(f)=\sum_m w(m)(f(m+1)-f(m)),
\]

substitution of symmetry gives

\[
G(f)=\pi_J-\sum_k b_kg_k.
\]

The other own-signal constraint gives the same absolute-value restriction; the signed gain of the opposite deviation has the opposite sign. For \(q<1\), positive objective coefficients justify ignoring \(b_k\le0\) and filling positive-capacity entries in increasing \(a_k/b_k\). Stopping at \(G=\delta\) ensures that the other side of the absolute-value constraint is satisfied.

At \(q=1\), some objective coefficients vanish. The proof should separately state:

\[
\pi_1=1,\qquad \pi_2=\frac12,\qquad \pi_J=0\quad(J\ge3).
\]

The knapsack values, majority threshold, and equality of DS and BIC optima for \(J\le2\) remain correct.

### 3.7 Theorem D and the statistical comparison

**Locations:** S:170–178.

For \(p=(1+g)/2\),

\[
\operatorname{KL}(\operatorname{Ber}(p)\|
                   \operatorname{Ber}(1-p))
=g\log\frac{1+g}{1-g}=k(g).
\]

The reverse divergence is the same. Adaptive sampling therefore gives

\[
\operatorname{KL}(P_0\|P_{ab})
=E_0[N_a+N_b]\,k(g).
\]

Selecting one top and one outside act with the stated expected-count bounds, followed by Bretagnolle–Huber, gives Theorem D.

Also,

\[
\operatorname{artanh}(g)
=\int_0^g\frac{du}{1-u^2}
\le\frac{g}{1-g^2},
\]

which proves its inequality for \(k(g)\).

For centred Bernoulli signals, conditional Hoeffding bounds apply with range one. The statistical upper exponent \(Bg^2/(8n)\), and the resulting coefficient ratio

\[
\frac{16n^2}{K(n-K)(1-g^2)},
\]

are correct. This does not make Theorem D’s lower bound exact at \(n=2\): the exact two-act result is a separate pooled-testing result, with the resource qualifications already discussed.

## 4. Independent reproduction and attempted counterexamples

### 4.1 Method and artifacts

I wrote `independent_review.py` without importing the supplied LP builders or `xlp.py`.

The program builds full decision-rule LPs. HiGHS proposes solutions; rational arithmetic then verifies

\[
x\ge0,\quad Ax\le b,\quad y\ge0,\quad A^\top y\ge c,
\quad c^\top x=b^\top y
\]

for the maximisation formulation. No floating-point tolerance is accepted as a final certificate.

Some larger cases required reconstruction on the rational coefficient grid. For the multi-environment problems, an explicit rational feasible vote rule supplies the primal witness and the independently solved LP supplies the dual bound. Both are checked against every constraint.

Artifacts are:

* `independent_review.py`
* `independent_audit.py`
* `independent_*_results.json`
* `independent_*_certificates.json`
* `independent_*.log`
* `independent_audit_summary.json`

All were written in the authorised working folder. Supplied files were not overwritten.

| Experiment | Exactly certified LPs | Result |
|---|---:|---|
| Binary signals: DS, BIC, unconstrained | 36 | Formula and reproduced values agree |
| Bernoulli swap pairs | 54 | All agree with Theorem E’s pair formula |
| Noiseless \((n,K)\) | 24 | All agree with Theorem K/K′ |
| Ternary swap experiments | 36 | All agree with the corresponding TV formula |
| Multiple Bernoulli environments simultaneously | 10 | All agree with the worst-pair formula |
| Bernoulli tests with \(J\delta>1\) | 6 | Linear extrapolation fails, as expected |
| Own-signal-averaged, one reviewer | 3 | Confirm the corrected saturated formula |
| **Total** | **169** | **All reported optima have exact certificates** |

The largest LP had 730 variables and 18,245 inequality rows.

### 4.2 Binary-signal reproduction

These independently certified values reproduce all six selected rows of Table 1:

| \(J\) | \(q\) | \(\delta\) | Unconstrained | BIC | DS |
|---:|---:|---:|---:|---:|---:|
| 1 | \(3/4\) | \(1/10\) | \(1/4\) | \(19/40\) | \(19/40\) |
| 2 | \(3/4\) | \(1/4\) | \(1/4\) | \(3/8\) | \(3/8\) |
| 3 | \(3/4\) | \(1/10\) | \(5/32\) | \(67/200\) | \(17/40\) |
| 3 | \(9/10\) | \(1/4\) | \(7/250\) | \(7/250\) | \(1/5\) |
| 5 | \(3/4\) | \(1/10\) | \(53/512\) | \(38/205\) | \(3/8\) |
| 6 | \(3/4\) | \(1/10\) | \(53/512\) | \(781/4880\) | \(7/20\) |

There were **23 distinct supplied binary-output entries** reproduced, with no mismatch. Additional cases included zero tolerance, even-panel majority thresholds, and perfectly informative signals.

### 4.3 Bernoulli reproduction and expanded search

The expanded grid was

\[
J\in\{1,2,3\},\quad m\in\{1,2\},
\]

\[
(t,g)\in\{(0,1/2),(1/10,1/2),(0,1/5)\},
\qquad
\delta\in\{1/10,1/4,1/J\}.
\]

All 54 exact optima equal \((1-J\delta\tau_t)/2\).

Representative results:

| \(J\) | \(m\) | \(t\) | \(g\) | \(\delta\) | \(\tau_t\) | Exact error |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | \(1/2\) | \(1/10\) | \(11/16\) | \(149/320\) |
| 1 | 2 | \(1/10\) | \(1/2\) | \(1/4\) | \(279/400\) | \(1321/3200\) |
| 3 | 2 | 0 | \(1/2\) | \(1/4\) | \(11/16\) | \(31/128\) |
| 3 | 2 | 0 | \(1/2\) | \(1/3\) | \(11/16\) | \(5/32\) |
| 3 | 2 | 0 | \(1/5\) | \(1/4\) | \(37/125\) | \(389/1000\) |

All **24** supplied Bernoulli LP rows were independently reproduced. S:208 and `notes.md:35` incorrectly say **20**; the script and output contain 24.

For multiple-environment minimax tests, I used both state orderings at all levels

\[
t\in\{-1/5,-1/10,0,1/10,1/5\}
\]

and gaps \(g\in\{1/5,2/5\}\). The five \((J,m)\) combinations were

\[
(1,2),(2,1),(2,2),(3,1),(3,2),
\]

with \(\delta=1/10,1/4\). All ten LPs matched the bound from the least informative included pair. Thus these tests searched for a larger robust optimum caused by incompatible environments, as well as a smaller optimum for an individual pair.

### 4.4 Ternary experiments

Each act produced values in \(\{-1,0,1\}\). The better-act laws were

\[
(1/10,3/10,3/5)
\quad\text{or}\quad
(1/5,2/5,2/5),
\]

and the worse-act law reversed the probabilities. I tested every \(J=1,2,3\), \(m=1,2\), and \(\delta=1/10,1/4,1/J\).

The likelihood ratio is exponential in the difference sum. This statistic is sufficient with a state-independent conditional distribution. Averaging within its fibres preserves coordinate-replacement IC, so the compressed LP does not restrict optimal decision rules for these experiments.

All 36 exact values matched \((1-J\delta\tau)/2\). For \(J=3,m=2,\delta=1/4\), the errors were respectively

\[
\frac{613}{3200}
\quad\text{and}\quad
\frac{1759}{5000}.
\]

These are tests of the coupling-and-attainment mechanism in symmetric ternary experiments. They are not a claim that Theorem E already covers arbitrary ternary context families.

### 4.5 Noiseless \((n,K)\) reproduction

I reproduced all 21 supplied exact cases, using

\[
(n,K,J)\in
\{(3,1,1),(4,1,1),(4,2,1),(5,1,1),
(3,2,1),(3,1,2),(4,3,1)\}
\]

and \(\delta\in\{1/10,1/5,3/10\}\).

I additionally exactly certified the three \((5,2,1)\) cases reported only in floating point by the author:

\[
\frac{27}{50},\qquad\frac{12}{25},\qquad\frac{21}{50}.
\]

All agree with

\[
\frac{\max(K,n-K)}n(1-J\delta).
\]

### 4.6 Tests outside \(J\delta\le1\)

These cases confirm that the linear formula should not be extrapolated:

| \(J\) | \(m\) | \(\delta\) | Exact Bernoulli pair optimum | Linear extrapolation |
|---:|---:|---:|---:|---:|
| 2 | 1 | \(3/4\) | \(13/64\) | \(1/8\) |
| 2 | 2 | \(3/4\) | \(929/8192\) | \(-1/64\) |
| 3 | 1 | \(1/2\) | \(347/2048\) | \(1/8\) |
| 3 | 2 | \(1/2\) | \(344455/4194304\) | \(-1/64\) |

Here \(t=0,g=1/2\). These are not counterexamples to Theorem E, whose range excludes them.

### 4.7 Other numerical and code checks

* Independently evaluated all 21 displayed numerical entries in Table 3 and all 12 in Table 4; they agree to the displayed rounding. The fractional-allocation interpretation issue remains.
* Inspected all supplied programs and outputs. The certificate checks in `xlp.py` verify the appropriate primal feasibility, dual feasibility, and equal-objective conditions.
* The supplied binary grid contains 234 LPs as stated:
  \(6\cdot3\cdot(1+2\cdot6)=234\).
* `bic_table.py` evaluates proven formulas in rational arithmetic, then prints decimals. It does not independently solve and certify every larger-\(J\) full LP. Its status should be described accordingly.
* `bic_table.py:3` contains a stale “only the unanimous profiles” comment; its own output correctly reports that assertion as false.
* I did not rerun the Monte Carlo experiment. Its implementation and saved output were inspected; no independent simulation replication is claimed.

## 5. Comparison with the published paper

The substantive improvements are correctly identifiable, with these limits.

1. **Open item 1, P:568:** Lemma C and Theorem B introduce information-dependent strategic bounds, and Theorem E matches them for two acts under per-pair caps and \(J\delta\le1\). This is a genuine resolution within the specified model and counterfactual IC interpretation.

2. **Theorem 4, P:110–119:** The draft supplies concrete admissible table deviations for constant-bias stream environments and sharpens the bound using TV. It should not erase the modelling qualifications discussed in §2.1 of this report.

3. **Open item 4, P:571:** A2–A4 give exact DS and fixed-prior interim solutions for the binary model, and disprove an information-free interim analogue. They do not settle general interim versions with continuous signals or structured context uncertainty.

4. **Open item 6, P:573:** Theorem D makes the lower and upper statistical comparison occur in a common bounded experiment. General-\((n,K)\) bounds remain unmatched. The exact two-act statistical claims concern per-pair caps, plus the separate even-total-budget Gaussian result.

5. **Theorem 5:** The new constructions improve the strategic dependence in their favourable regime. They do not make Theorem 5’s displayed statistical upper term itself exact. Nor is there a general dominance result between pooled exponential selection and individual-reviewer voting.

6. **M4 and the belief term:** The contrast is correctly reported: M4’s stated overlap is a belief term under its interim model, whereas the present exact Gaussian model has zero belief term. This is a comparison of different models, not an isolation of the causal effect of replacing interim by ex-post IC.

7. **Remaining open items:** Forced-first-viewing fairness, structured families excluding constant biases, general noisy selection, and the strategic context-amplification channel remain unresolved. The draft does model repeated observations by strategic reviewers, but does not settle that amplification question.

## 6. Related-work check

The checks below were made on **2026-12-20 JST** using primary records, accessible papers, and indexed primary text. Some direct IJCAI and publisher retrievals failed; the corresponding checks used indexed primary content. No MathOverflow or Stack Exchange page was opened, and no competition results were sought.

| Work or comparison | Assessment |
|---|---|
| **Gibbard (1977)** | The draft’s title-level description is accurate but unnecessarily limited. The primary abstract states a mixture-of-unilateral-or-duple characterisation, with stronger conclusions under Pareto conditions. Its domain is preference-order reporting, unlike noisy observations with fixed inclusion stakes. The draft should explain that distinction rather than suggest a direct characterisation of its mechanisms. [Primary record](https://www.jstor.org/stable/1911681). |
| **Birrell–Pass (2011)** | The abstract-level summary is accurate. Their approximation concerns an outcome obtainable after changing a bounded number of votes; it is not the same as high-probability recovery of a latent correct act. Add that distinction before comparing accuracy parameters. [Proceedings paper](https://ijcai.org/proceedings/2011/0023.pdf). |
| **McSherry–Talwar (2007)** | The attribution of approximate incentives to differential privacy is correct. Proposition K′ stabilises only the marginals relevant to its restricted utility family; it need not satisfy privacy or stability for arbitrary outcome events. [Primary publication record](https://www.microsoft.com/en-us/research/publication/mechanism-design-via-differential-privacy/). |
| **Azevedo–Budish** | The SP-L description is substantially correct, but its quantification is over **all** full-support i.i.d. distributions of opponents’ play. A3 uses one specified signal model and its conditional posterior; opponents’ signals are generally correlated after mixing over the latent state. A3 is not an SP-L result. Bibliography: the journal issue is **86(1), 81–116, 2019**, with advance publication in 2018. [Publisher record](https://academic.oup.com/restud/article-abstract/86/1/81/5067760). |
| **Kaufmann–Cappé–Garivier (2016)** | The description of two-arm Gaussian/Bernoulli matching results is supported. Their complexity statements should not be confused with the draft’s exact finite-cap robust strategic optimum. [JMLR record](https://jmlr.org/papers/v17/kaufman16a.html). |
| **Carpentier–Locatelli (2016)** | The logarithmic fixed-budget lower-bound summary is broadly accurate. Its quantifiers and adaptation-to-unknown-complexity setting matter. The logarithmic factor does not by itself establish that uniform allocation is suboptimal for this draft’s known-gap minimax class with incentives and context uncertainty. Recast the last inference at S:265 as a research direction, not evidence of a proved improvement. [Paper](https://proceedings.mlr.press/v49/carpentier16.pdf). |
| **Bergemann–Morris (2005)** | The summary of equivalence in separable environments and failure in general is supported. This concerns implementation across type spaces; it is not a direct theorem about the draft’s fixed-prior BIC LP. [Publisher abstract](https://onlinelibrary.wiley.com/doi/pdf/10.1111/j.1468-0262.2005.00638.x). |

Two further editorial points:

* At S:263, pivotality is an appropriate conceptual connection to strategic information aggregation. Saying that the quantity in those analyses “is” this model’s \(\pi_J\) is too literal without identifying matching assumptions.
* S:278 gives Dwork–Roth pagination 211–487. The publisher’s preferred-citation excerpt gives 211–407. Reconcile the conflicting metadata rather than reporting one record as definitive. [Publisher citation excerpt](https://www.nowpublishers.com/article/DownloadSummary/TCS-042).

**Novelty:** I found no sentence claiming novelty more strongly than “not found in the literature searched.” The qualifications at S:5 and S:268 are appropriate. This review does not certify originality or independently reproduce the author’s historical search log.

## 7. Required changes

1. **Make the counterfactual stream convention explicit.** Remove the inference that equality of observable laws establishes equivalent pointwise ex-post IC.
2. **Correct Proposition A4 and S:264:** distinguish odd panels, even panels, and \(q=1\).
3. **Add saturation to Remark A6:** use \(\min(1,\delta/q)\).
4. **Add even \(B\)** to the exact total-budget Gaussian statistical equality at S:178.
5. **Correct the Proposition K′ summary:** retain the additional pooled term; do not claim an unqualified multiplicative approximation of excess error.
6. **Repair endpoint proofs:** Bernoulli likelihood ratios at zero/one probabilities, and the \(q=1\) arguments in A2–A3.
7. **Correct strictness statements:** E0 requires \(J\delta>0\); E1 positivity requires positive context magnitude and incentive weight; Theorem K’s strict comparison requires \(J\delta<1\).
8. **Keep incentive notions distinct:** whole-strategy ex-post IC, own-signal-averaged IC, fixed-prior BIC, and incentives conditional on being chosen dictator are different requirements.
9. **Preserve the fairness proviso** in summaries and any statement comparing with forced running-order models.
10. **Clarify \(\tau\) notation:** distinguish fixed-level Bernoulli distance, its admissible-level minimum, and Theorem K’s level-zero distance.
11. **Scope the transport formula** to the fixed-pair problem unless a composite minimax argument is supplied.
12. **Repair computation descriptions:** 24 Bernoulli LPs, integer or explicitly interpolated spread allocations, and formula evaluation versus independently certified LP solution.
13. **Narrow explanatory overclaims:** context-independence of all ex-post constraints, universal nonmonotonicity, the continuous-signal \(1/2\) assertion, and the inference from fixed-budget literature to uniform-allocation suboptimality.
14. **Update the related-work distinctions and bibliography** while retaining the existing cautious novelty language.