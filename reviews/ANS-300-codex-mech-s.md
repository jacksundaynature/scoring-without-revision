# Referee report: REQ-300

**Overall verdict: revise before acceptance.** The principal exact numerical results survive verification, including the positive error increase in S.3 and the approximately 49-fold comparison in S.2. All **44 supplied primal–dual certificates passed exact arithmetic verification**.

The required revisions concern an inaccurate independence assumption, inconsistent scan outputs, an incorrect assertion about the robustness term, an overstatement in the phase-table interpretation, and a repairable error in the proof of P.3.

Two additional results address the open questions:

- **Proved:** in R0, the second difference is nonpositive for every admissible order family when \(p\ge(1+\sqrt{13})/6\).
- **Exactly computed endpoint, with proved interpolation:** at \(p=4/5\), the low-start fixed class has
  \[
  e_{01}=E(\mathcal C,\{c_0\})=e_{11}
  =\frac35-\frac{3477}{9125}\delta
  \]
  throughout \(0\le\kappa\le1/5\), \(0\le\delta\le1/2\), with \(\varepsilon=1/10\). This explains all nine reported zero-belief cells.

Line references below refer to the supplied copies of the files.

## 1. Verdict table

| Claim or step | Verdict | Evidence or required qualification |
|---|---|---|
| M4s experiment and information sets, S:7–25 | **CORRECT AFTER REPAIR** | The implemented fresh-noise experiment is coherent. The literal conditional-independence sentence at S:9 is false under adaptive requests. Bonus disclosure timing and parameter domains should be explicit. |
| Proposition S.1, S:27–29 | **CORRECT for the clarified game** | Realisation weights, information-set masses, and continuation maximisation give an exact finite LP. No missing continuation deviations were found. |
| M4s IC implementation | **CORRECT at the tested parameters** | Independent exact evaluation of all 17 M4s certificate mechanisms checked the actual game-tree deviations, without relying on their epigraph variables. |
| Table S.1 certified values | **CORRECT** | All supplied certificates passed; the inherited M4 values were also reproduced by an independent exact LP. |
| “In every row … robustness term is 0,” S:35 | **WRONG relative to the supplied numerical results** | The last row has a reported robustness term of approximately \(8\times10^{-6}\). |
| Proposition S.2(a) | **CORRECT** | The separate reviewer raises the errors and reduces the second difference at \(\lambda=\mu=0\). |
| Proposition S.2(b), 49-fold comparison | **CORRECT as a comparison of optima** | The exact ratio is \(1407397/28512\approx49.3615671\). “Constraints do not bind” should be replaced by “do not increase the optimum.” |
| Proposition S.3 | **CORRECT as stated with its descriptive qualification** | The exact positive increment agrees with the displayed rational. It does not identify a causal-path contribution. |
| Proposition P.1 | **CORRECT** | The two stake signs give the two sides of the coordinate-range constraint. |
| Corollary P.2 | **CORRECT** | Common support makes the R0 IC constraint sets identical. |
| Proposition P.3 | **CORRECT AFTER REPAIR** | The formulas are correct. The last proof sentence uses an inadmissible \(k=1\) when \(\delta>1\); the symmetry/tie argument should also be made explicit. |
| Proposition P.4 | **CORRECT** | Equal posteriors and a common continuation law give identical normalised IC constraints. |
| Both counterexamples to the proposed characterisation | **CORRECT** | Posterior differences, positive IC costs, and zero belief terms were verified. |
| Phase-table counts and ranges, P:47–61 | **CORRECT as summaries of the supplied floating-point grid** | The counts agree with the JSON. This is not an independent rerun of all 243 cells. |
| “Everywhere else … \(O=0\),” P:65 | **WRONG if read literally** | There are positive-second-difference general-class cells with \(O>0\); an independent reproduction is given below. |
| R0 nonpositivity on the whole parameter range | **PARTIALLY PROVED; otherwise unresolved** | Proved for \(p\ge(1+\sqrt{13})/6\). No counterexample appeared in 72 additional sampled cells. |
| Low-start fixed-class zeros at \(p=4/5\) | **EXPLAINED BY AN EXACT CERTIFICATE ARGUMENT** | The equality extends to the rectangle stated above, not merely the nine grid cells. |

## 2. Findings by severity

### 2.1 Substantive corrections

**A. The viewing bits are not globally conditionally independent under adaptive selection.**

S:9 says:

> “All viewing bits are conditionally independent given \(\theta\) and the order model.”

Taken literally, this is false. Fix \(\theta\), use context-free re-reviews, and choose the second target to be weak after \(b_1=0\) and strong after \(b_1=1\). Then
\[
P(b_2=1\mid b_1=0,\theta)=\frac14,\qquad
P(b_2=1\mid b_1=1,\theta)=\frac34.
\]
Thus the realised bits are dependent even conditional on \(\theta\).

The code implements the appropriate sequential experiment: independent fresh noise, with the next bit’s conditional distribution determined by the selected target and context. Replace the sentence by that statement. The analogous wording in the inherited M4c description should also be clarified.

This is a specification repair, not an error in the implemented transition probabilities.

**B. `out_s_scan1_r1.txt` is inconsistent with the current model and later output.**

The separate-B rows with positive \(\lambda\), at lines 4–7, do not reproduce under the stated common-\(\lambda\) utility model.

| \(\lambda\) | \(\mu\) | Supplied scan-1 \(e_{01},e_{11}\) | Independent current-model reproduction |
|---:|---:|---:|---:|
| \(1/4\) | \(0\) | \(0.580623,\ 0.587189\) | \(0.532368952962,\ 0.533923951427\) |
| \(1/4\) | \(1/8\) | \(0.569734,\ 0.575398\) | \(0.518886164961,\ 0.521045272620\) |
| \(1/2\) | \(0\) | \(0.543311,\ 0.554684\) | \(0.362792968750,\ 0.363852364676\) |
| \(1/2\) | \(1/8\) | \(0.537574,\ 0.548854\) | \(0.362792968750,\ 0.363852364676\) |

These are **numerical reproductions**, except that I additionally certified the \((\lambda,\mu)=(1/2,0)\) pair exactly as
\[
e_{01}=\frac{743}{2048},\qquad e_{11}=\frac{83459}{229376}.
\]

The later `out_s_scan2_lam12.txt:2` agrees with the current model. I cannot establish which earlier implementation produced scan 1. Regenerate or explicitly supersede the inconsistent rows before citing that file as a reproducible source.

**C. Table S.1’s blanket zero-robustness assertion is contradicted by its sources.**

S:35 states:

> “in every row below the robustness term is 0, so it equals the belief term.”

For the same judge, \(\lambda=1/2,\mu=1/8,\kappa_1=0\), both `out_s_scan1_r1.txt:12` and `out_s_scan2_lam12.txt:4` report
\[
e_{01}\approx0.369030,\quad E(\mathcal C,\{c_0\})\approx0.369038,
\]
and distinguish
\[
\text{second difference}\approx0.080532,\qquad
\beta\approx0.080524.
\]

Thus the supplied numerical evidence gives \(\rho\approx0.000008\), rather than zero. This particular discrepancy is an audit of the supplied outputs, not a new exact certificate or independent optimisation of that row. The universal sentence is nevertheless unsupported by the authors’ own results.

**D. The contrast interpretation at P:65 needs a narrower statement.**

The sentence

> “Everywhere else the order effect alone costs nothing (\(O=0\))”

is false if “everywhere else” means outside the negative cells. Independently reproducing the general class at
\[
p=\frac23,\quad\kappa=\frac13,\quad\delta=\frac14
\]
gave, in floating point,
\[
\begin{aligned}
e_{00}&=0.497942386831, &
e_{10}&=0.504343850023,\\
e_{01}&=0.595055027891, &
e_{11}&=0.608567777258.
\end{aligned}
\]
Consequently,
\[
O=0.006401463192>0,\qquad
\text{second difference}=0.007111286176>0.
\]

The corresponding general-class cells at \(\delta=1/10\) and \(1/2\) also have positive \(O\) in the supplied grid. State the intended restriction explicitly—for example, distinguish the \(\kappa<1-p\) cells from all cells having nonnegative second difference.

### 2.2 Proof and modelling qualifications

**E. Repair the end of the P.3 proof.**

P:41 says:

> “Without (I) (\(\delta\ge1\), so \(k\le1\)) the maximum is at \(k=1\).”

For \(\delta>1\), the actual constraint is \(k\le1/\delta<1\), so \(k=1\) is inadmissible. The formulas remain correct.

Two valid repairs are:

- Represent the unconstrained problem by \(\delta=1\), where \(k=1\) is admissible; or
- For \(\delta>1\), maximise at \(k=1/\delta\). Since \(S_k=ks_1\) on \(0\le k\le1\), this again gives success \(s_1/4\).

Also specify that the general formula containing \(1/\delta\) assumes \(\delta>0\), with \(e_{01}=3/4\) at \(\delta=0\).

At P:39–41, add that fractional allocation among tied likelihoods is chosen symmetrically. This ensures the enlarged rowwise optimisation attains its optimum with a symmetric mechanism satisfying fairness.

**F. Complete the operational information specification.**

For S.1 to describe exactly the implemented game, state that:

- \(0\le\lambda\le1\) and \(\mu\ge0\);
- stake types carry no additional information about \(\theta\);
- no true-quality or bonus-payment feedback is disclosed before subsequent reports;
- the reviewer observes no extra mechanism randomisation or messages beyond those listed.

The bonus timing matters: an immediately revealed payment can disclose quality and enlarge a later information set.

The parameter domain also explains why nonnegative epigraph variables are harmless in the implementation: the quantities they majorise are nonnegative continuation utilities. The current parameter points satisfy this condition.

**G. Equal optima do not establish strict slackness of all IC constraints.**

At S:55 and S:74, replace “constraints do not bind” by a statement about their effect on the optimum. Equality with the unconstrained or honest-review optimum does not imply that every relevant inequality has positive slack.

### 2.3 Status and scope wording

The new sections make no empirical assertion about an actual contest, act, or reviewer. Their explicit limitations on causal interpretation are appropriate. Several evidence labels still need tightening:

| Location | Required correction |
|---|---|
| S:31 | Replace “exactly in floating point” by “agrees numerically,” unless an exact equivalence or certificate is supplied. `s_test.py` prints comparisons; it does not certify equality. |
| S:51–55 | The heading labels all of S.2 “[computed],” while the separate-\(B\), \(\lambda=1/2\) row was labelled “[simulated].” Split the evidence labels or add certificates. The independent exact reproduction above can support an upgrade. |
| S:62 | Restrict the claimed decrease with \(\lambda\) to the tested comparisons. Increasing \(\lambda\) does not by itself establish nesting of the IC-feasible sets. |
| S:100 | Specify the four \(\lambda=0\) strategic comparisons. The displayed \(\lambda=1/2\) cases have zero, rather than negative, effects. |
| S:106 | Replace “one parameter point” by “fixed base signal probabilities, first-pass contrast, \(\varepsilon\), and \(\delta\), with the stated variations in \(R,\lambda,\mu,\kappa_1,\kappa_2\).” |
| P:43 | `phase_closed.py:26–32` compares exact formula evaluations with displayed floating-point grid values. It does not certify those grid solves “exactly.” |
| P:80 | Describe the certified examples as examples of the listed signs; they do not locate or bracket every phase boundary. |
| P:102 | Large rational denominators alone do not establish that the parametric optimum has many pieces. Remove that inference or identify it explicitly as a heuristic. |

## 3. LP and information-set review

### 3.1 Realisation weights

The normalisation and consistency equations are sufficient and necessary for the stated mechanism timing. In particular, the request mass
\[
p_{ru}
=\sum_d y_1(r,u,b,d)
+\sum_{v,d}y_2(r,u,b,v,0,d)
\]
is independent of \(b\), and the second-request mass is independent of the second report. Division by positive branch masses reconstructs a behavioural mechanism; zero-mass histories can be completed arbitrarily.

Replacing observed bits by reported bits does not change this argument.

### 3.2 Separate reviewer

At B’s first information set \((u,b_1)\), the correct unnormalised mass is
\[
h_c(u,b_1)
=\sum_{\theta,r}\frac14P_c(r\mid\theta)
  Q_c(b_1\mid\theta,u)\,p_{ru}.
\]
This correctly includes what receiving request \(u\) reveals about the hidden first-pass report.

The condition
\[
G_c(u,b_1;\text{deviation})\le\delta h_c(u,b_1)
\]
is equivalent to the intended conditional IC constraint whenever \(h_c>0\). At zero mass it imposes no substantive conditional restriction. There is no inappropriate division by a mechanism-dependent probability.

For \(R=2\), the complete later information includes
\[
(u,b_1,\beta_1,v,b_2).
\]
In the first-stage deviation constraint, \(u,b_1,\beta_1\) are fixed, and the continuation map therefore needs only \((v,b_2)\) as its varying arguments. In the separately imposed on-path second-stage constraints, \(\beta_1=b_1\).

Crucially, the implementation sums over the hidden report \(r\) **before** maximising over B’s report. It does not give B access to \(r\).

### 3.3 Same judge

For a fixed first-pass signal \(s\), the deviation consists of a first report \(r'\) and a complete map
\[
(u,b_1)\longmapsto\beta_1.
\]
Because \(s\) and \(r'\) are fixed within that constraint, this is sufficient to represent all subsequent reporting choices.

The implementation compares truthful play after \(s\) with the stop branch and all request branches after \(r'\), including the changed distribution of requested acts. It also imposes conditional IC at every on-path \((s,u,b_1)\).

The later context is implemented as specified: its reference is the actual last first-pass act, at position 3; the report changes the selected target, and thereby the relevant target/reference-quality combination. It does not rewrite the actual preceding act or its quality.

### 3.4 Continuation maximisation and completeness

For each fixed earlier deviation, later choices enter as a sum of independent binary maximisations. Consequently, the epigraph formulation is exact. Randomised deviations add no larger gain than pure deviations.

This establishes the LP representation for the stated robust, model-by-model interim IC requirement. It does **not** establish dominant-strategy IC, coalitional IC, or sequential rationality at arbitrary off-path histories. Those omissions are consistent with S:108.

## 4. Reproduction results

### 4.1 Verification methods and coverage

I used three distinct checks:

1. **Independent LP construction.** `referee_lp.py` constructs the experiments and mechanism constraints without importing the submitted model code. Its fairness constraints use pairwise differences. Small LP optima were reconstructed and verified in rational arithmetic by `referee_exact_small.py`.
2. **Independent certificate checking.** `referee_certificates.py` uses the submitted builders only to obtain matrices. It independently checks all primal inequalities, equalities, nonnegativity, dual signs, reduced-cost inequalities, and objective equality.
3. **Independent game-tree evaluation.** `referee_semantics.py` imports no submitted model code. For all 17 M4s certificates, it evaluates the actual mechanism, fairness, and full continuation deviations in exact integer arithmetic after common-denominator conversion. It ignores the submitted epigraph values.

Results:

| Check | Result |
|---|---:|
| MECH-P supplied certificates | **27/27 PASS** |
| MECH-S supplied certificates | **17/17 PASS** |
| Independent M4s game-tree checks | **17/17 PASS** |
| Independently reconstructed M4 optima | **12/12 PASS** |
| Independent exact separate-\(B\), \(\lambda=1/2,\mu=0\) optima | **2/2 PASS** |
| Independent exact R2 order-only values at \(\kappa_2=0,\pm1/4\) | **3/3 PASS** |

No supplied exact certificate had a feasibility or objective mismatch.

### 4.2 Central M4s values

The following values agree with the certified results:

| Case | \(e_{01}\) | \(e_{11}\) |
|---|---:|---:|
| R1, separate B, \(\lambda=\mu=0\) | \(27763/46080\) | \(0.605305975900\) |
| R1, honest, \(\lambda=1/2\) | \(743/2048\) | \(83459/229376\) |
| R1, separate B, \(\lambda=1/2,\mu=0\) | \(743/2048\) | \(83459/229376\) |
| R1, same judge, \(\lambda=1/2,\mu=0\) | \(157141/360448\) | \(39421775/80740352\) |
| R2, separate B, \(\lambda=\mu=0,\kappa_2=0\) | \(724591191361854989/1336568484096278528\) | \(0.551756651995\) |

Decimals in this table abbreviate the verified exact rationals, including the 230-digit-denominator R2 value. The corresponding \(e_{C0}\) certificates supplied for the R1 comparisons also passed.

For S.3:
\[
\begin{aligned}
e_{11}^{\rm same}(0)
&=\frac{88146069830216030133653653}
        {148374041435218066457493504},\\
e_{11}^{\rm same}(-1/8)
&=\frac{168164052484747021296295839425731278939}
        {283016985177663848335168078749655040000}.
\end{aligned}
\]
Their difference is exactly
\[
\frac{3896207801909370787838392680024354611805289099071913}
     {37653686040684450168928584922953465752564638167367680000}
>0,
\]
or approximately \(0.00010347480450385536\).

The honest comparison also passed:
\[
e_{11}^{\rm honest}(0)\approx0.469620844150,\qquad
e_{11}^{\rm honest}(-1/8)
=\frac{66568085975}{145365921792}
\approx0.457934604991.
\]

The 49-fold comparison is exactly
\[
\frac{4222191/80740352}{243/229376}
=\frac{1407397}{28512}
\approx49.3615670595.
\]

### 4.3 Interpretation and robustness of those comparisons

Both headline numerical claims are correct for their specified optimised problems.

They are **not established as robust to changes in the game specification**. In particular:

- Separate and same-judge cases differ in available information and in whether one agent can coordinate the initial report with later reports.
- Changing \(\lambda\) or \(\mu\) changes the IC constraints, rather than merely rescaling an unchanged problem.
- Changing the context changes the truthful statistical experiment as well as incentives.
- Disclosing the first-pass report to B, revealing bonus payments early, or changing the context reference would define different LPs.

S:83 already acknowledges the central confound. Retain that qualification. The DiD subtracts the optimised honest-review contrast; it does not prove that a causal component has been removed. Neither comparison measures a manipulation gain.

### 4.4 Phase-map representative cells

All five supplied representative cells were independently reproduced numerically, and all their supplied exact certificates passed.

| Cell | Second difference | Belief term | Robustness term | Order cost |
|---|---:|---:|---:|---:|
| Contrast, \(p=2/3,\kappa=1/3,\delta=1/4\), fixed | \(-6812041/3320488080\) | \(2671/1061424\) | \(0\) | \(250019/54733320\) |
| Low start, \(p=4/5,\kappa=1/10,\delta=1/4\), fixed | \(0\) | \(0\) | \(0\) | \(0\) |
| Same parameters, general | \(0.002095097126\) | Same | \(0\) | \(0\) |
| Symmetric, \(p=3/4,\kappa=1/4,\delta=1/4\), general | \(-0.081798517743\) | \(0.022245879649\) | \(0.000902566531\) | \(330457/3148800\) |
| Low start, \(p=3/4,\kappa=1/8,\delta=1/4\), R0 | \(-9/2560\) | \(0\) | \(0\) | \(9/2560\) |

The inherited main-instance second differences were independently reconstructed exactly:
\[
-\frac1{240},\qquad
\frac{32893}{12925440},\qquad
\frac{50911718677408511050461}{2820267639067782378749440}
\]
for R0, fixed, and general, respectively.

For R2, independent backward induction gives the context-free Bayes error \(1333/4096\). Independent exact LPs attain the same order-only value at \(\kappa_2=0,\pm1/4\).

### 4.5 Floating-point samples

Independent samples included:

| Case | Reproduced value(s) |
|---|---:|
| R1 separate B, \(\lambda=0,\mu=1/8\) | \(e_{01}=0.600378003441,\ e_{11}=0.602006989723\) |
| R2 honest, \(\lambda=0\), \(c_0\) only | \(e_{01}=0.427978515625\) |
| R2 honest, \(\lambda=0,\kappa_2=0\) | \(e_{11}=0.450881622619\) |
| R2 honest, \(\lambda=0,\kappa_2=1/4\) | \(e_{11}=0.432763809567\) |
| R2 honest, \(\lambda=1/2,\kappa_2=0\) | \(e_{11}=0.325439453125\) |

The supplied grid JSON reproduces all nine rows of the phase-table summary. Exact support calculations confirmed positive marginal probability for every first-pass report in every grid model.

An audit of the 36 supplied path-search records reproduced the counts of **17 positive raw effects** and **11 jointly positive raw effects and DiDs**. These counts were checked against the records; the whole 36-point optimisation scan was not rerun.

## 5. Proof review of P.1–P.4 and the counterexamples

### P.1 — CORRECT

P:25 correctly factors the unnormalised stake gain as
\[
P_c(s)\,[x(r',a)-x(s,a)].
\]
The keep type gives its negative. Division is valid precisely on positive-probability signals. Zero-probability signals impose no conditional restriction.

### P.2 — CORRECT

Under the common-support hypothesis, P.1 gives identical IC sets under each model. Error and fairness constraints are unchanged between the two problems being compared. Hence the two optima agree.

In the present setting, \(c_0\) has full report support. Its R0 constraints already impose the range bound on every pair of reports, so another model cannot strengthen them even if that model has smaller support.

### P.3 — CORRECT AFTER THE REPAIRS IN §2.2

The likelihood formulas and all four polynomials \(s_j\) are correct. The symmetry reduction, common coordinate minimum, fractional top-\(k\) optimisation, and slope test yield the stated formulas.

The sign tests are correct:
\[
s_1>1,\qquad
s_2-1=-(2p-1)(3p^2-p-1),\qquad s_3<1.
\]
Thus, for \(0<\delta\le1/2\), the optimum uses \(k=2\) below \(p^*\), and \(k=1\) above it; either is optimal at equality.

Independent off-grid numerical LP checks gave:

| \(p\) | \(\delta\) | \(e_{01}\) |
|---:|---:|---:|
| \(0.57\) | \(0.13\) | \(0.738669590\) |
| \(0.61\) | \(0.43\) | \(0.691447330\) |
| \(0.71\) | \(0.61\) | \(0.600091080\) |
| \(0.76\) | \(0.85\) | \(0.491164800\) |
| \(0.79\) | \(0.37\) | \(0.620483535\) |
| \(0.87\) | \(0.63\) | \(0.443834805\) |
| \(0.93\) | \(1.20\) | \(0.149096500\) |
| \(0.69\) | \(0\) | \(0.750000000\) |

All agreed with the appropriate formula within \(10^{-14}\). These comparisons are numerical checks of a proved formula, not independent exact certificates for every listed off-grid LP.

### P.4 — CORRECT

After division by \(P_c(s)>0\), the IC constraint depends on the posterior and the continuation law. The hypotheses make both identical to those under \(c_0\), so the IC sets coincide. The common continuation-law hypothesis is essential.

### Counterexamples — CORRECT

For both examples, exact calculation found posterior differences at **all 16 reports**.

1. **Main-instance R0.** The exact values satisfy
   \[
   e_{01}=\frac{173}{256}>\frac{59}{128}=e_{00},
   \qquad \beta=0.
   \]
   IC also has a positive cost in the robust problem.

2. **Low-start fixed class.**
   \[
   e_{01}=e_{C0}=e_{11}=\frac{18423}{36500}
   >\frac{969}{3125}=e_{00}=e_{10}.
   \]
   The two report-independent certificates both give error \(3/5\), strictly larger than \(18423/36500\).

Thus posterior differences plus a positive IC cost do not imply a positive belief term, even with a re-review and meaningful use of the initial report.

## 6. Open item (a): R0 nonpositivity

### 6.1 Partial theorem — PROVED

Let
\[
p^*=\frac{1+\sqrt{13}}6.
\]
For \(p\ge p^*\), any admissible order family containing \(c_0\), and \(\delta\ge0\), the R0 second difference is nonpositive.

**Proof.** For \(0\le\delta\le1\), P.3 gives
\[
e_{01}=(1-\delta)\frac34+\delta e_{00}.
\]
Take an order-robust mechanism attaining \(e_{10}\). Mix it with the uniform-drop mechanism, using weights \(\delta\) and \(1-\delta\).

Every coordinate’s report-to-report variation is at most \(\delta\), so the mixture satisfies IC under every model. Its fairness differences shrink by the factor \(\delta\). Its worst-case error is
\[
(1-\delta)\frac34+\delta e_{10}.
\]
Therefore,
\[
\begin{aligned}
e_{11}-e_{10}-e_{01}+e_{00}
&\le -(1-\delta)(e_{10}-e_{00})\\
&\le0.
\end{aligned}
\]
For \(\delta\ge1\), stake-utility IC is vacuous, and the second difference is zero. \(\square\)

### 6.2 Remaining range — NUMERICAL SEARCH ONLY

I searched 72 additional off-grid cells, 24 per specified family, using seed 300, with draws from
\[
p\in(0.505,0.995),\qquad
\kappa=t(1-p),\quad t\in(0.005,1),\qquad
\delta\in(0.005,1).
\]
The largest computed second difference was \(8.33\times10^{-16}\), consistent with zero. None exceeded \(10^{-7}\).

This search does not settle the remaining range \(1/2<p<p^*\). No general proof or counterexample for that range is claimed.

## 7. Open item (b): the low-start fixed-class zeros

### 7.1 Result

For the fixed class, \(p=4/5\), \(\varepsilon=1/10\), and
\[
\mathcal C_\kappa=\{c_0,\ell_\kappa\},
\]
the following equality holds:
\[
\boxed{
e_{01}=E(\mathcal C_\kappa,\{c_0\})=e_{11}
=\frac35-\frac{3477}{9125}\delta
}
\]
for
\[
0\le\kappa\le\frac15,\qquad 0\le\delta\le\frac12.
\]

The endpoint feasibility is **exactly computed**; the extension over the rectangle follows by the proof below.

### 7.2 Exact ingredients

First, the already verified \(c_0\), fixed-class dual certificate at \(\delta=1/4\) yields the affine lower bound
\[
e_{01}(\delta)\ge \frac35-\frac{3477}{9125}\delta.
\]
Its feasibility is independent of \(\delta\): in this honest-re-review model, \(\delta\) changes the IC right-hand sides. Summing their dual contributions gives exactly the slope \(-3477/9125\), and the intercept is exactly \(3/5\).

Second, an independently constructed rational mechanism at \(\delta=1/2\) has error
\[
\frac{7473}{18250}
\]
under both \(\kappa=0\) and \(\kappa=1/5\). Direct rational evaluation checked:

- nonnegative weights, normalisation, and branch consistency;
- report-independent request probabilities;
- fairness with \(\varepsilon=1/10\);
- every first-pass IC constraint.

Its largest conditional IC gain is \(1/2\) at \(\kappa=0\), and \(437/876<1/2\) at \(\kappa=1/5\).

### 7.3 Extension over \(\kappa\) and \(\delta\) — PROVED

For a fixed mechanism, every first-pass likelihood in the low-start model is affine in \(\kappa\), because only the first bit’s probability changes. Error, pairwise fairness inequalities, and unnormalised IC inequalities are therefore affine in \(\kappa\).

Consequently, the mechanism just described is feasible throughout \(0\le\kappa\le1/5\), with constant error \(7473/18250\).

At \(\delta=0\), use this report-independent mechanism: choose the re-review target uniformly; drop that target after bit 0; after bit 1, drop a uniformly chosen other act. Its error is \(3/5\), its fairness differences are zero, and its first-pass IC gains are zero.

For \(0\le\delta\le1/2\), mix these two mechanisms with weight \(2\delta\) on the \(\delta=1/2\) mechanism. The mixture is fixed-class, fair, and \(\delta\)-IC, and has error
\[
(1-2\delta)\frac35
+2\delta\frac{7473}{18250}
=\frac35-\frac{3477}{9125}\delta.
\]
This attains the \(c_0\) dual lower bound. Since
\[
e_{01}\le E(\mathcal C_\kappa,\{c_0\})\le e_{11},
\]
all three values coincide. \(\square\)

At the three grid tolerances, the common values are
\[
\frac{51273}{91250},\qquad
\frac{18423}{36500},\qquad
\frac{7473}{18250}.
\]

This explains the nine zeros through a common optimal family of mechanisms satisfying the additional constraints. It does not require equal posteriors or ignoring the first-pass report. It also does not assert that \(4/5\) is an exact threshold in \(p\).

## 8. Required changes

1. Replace global conditional independence by the correct sequential fresh-noise assumption.
2. State the utility domain, type-information assumption, bonus disclosure timing, and complete reviewer information sets.
3. Regenerate or supersede the inconsistent positive-\(\lambda\) rows in `out_s_scan1_r1.txt`.
4. Correct S:35’s zero-robustness assertion and preserve the distinction between the second difference and belief term.
5. Repair P.3’s \(\delta>1\) argument, specify the \(\delta=0\) case, and make symmetric tie handling explicit.
6. Correct P:65 using the positive-\(O\), positive-second-difference general-class counterexample.
7. Replace “does not bind” by “does not increase the optimum” unless strict slackness is separately established.
8. Tighten the evidence and scope wording listed in §2.3.
9. Retain the descriptive qualification on S.2–S.3. The verified numbers support comparisons of optimal values, not a causal-path decomposition or robustness to other game specifications.
10. Update the open-items paragraph to distinguish the proved high-\(p\) R0 range, the unresolved lower-\(p\) range, and the certificate-based explanation of the low-start fixed-class zeros.

## 9. Reproducibility and limitations

The main independent programs are `referee_lp.py`, `referee_exact_small.py`, `referee_certificates.py`, and `referee_semantics.py`. Their associated `referee_*.log` files record the checks. The endpoint mechanism used in §7 is `referee_low_witness_d1o2.json`.

The environment rejected the requested `nice` priority change. I interrupted the long standalone same-judge reoptimisation and did not bypass that restriction. Those exact optima were instead verified through complete primal–dual checking and independent exact evaluation of their game-tree constraints. The inherited R2 honest IC values were independently reproduced numerically, but their original exact certificates were not supplied and were not independently regenerated here.

No full rerun of the 243-cell phase grid or 36-point same-judge scan is claimed. No external searches, Git operations, outward writes, competition-result lookups, or novelty claims were made.