# Referee report: three-act final running order

## 1. Verdict table

**The conditional equilibrium argument is correct. Condition (S) can be proved strictly for every positive integer \(J\) in the stated Gaussian additive model with \(\sigma>0\).** The indifference claim, signalling interpretation, and several explanatory sentences need correction.

Line references below refer to `section_finalorder.md`. Independence limitation: supplied proofs/code were inspected before reconstruction; the numerical implementation was written separately.

| Lines / claim | Verdict | Assumptions or correction |
|---|---|---|
| 27: FO.1, existence | **CORRECT** | For payoffs satisfying (S), with chooser indifference resolved toward later slots. |
| 27: uniqueness | **CORRECT** | Strict (S) makes the relevant choices strict in every subgame. |
| 29: backward induction and both swaps | **CORRECT** | The continuations are exactly \(132,231,321\); both displayed exchanges improve rank 1’s slot. |
| 31: carry-over equivalence | **CORRECT** | In the additive model, replace \(q_i\) by \(q_i+b_i\). “Table FO.3(d)” is a mistaken cross-reference. |
| 35(a), 37(a): coupling lemma | **CORRECT** | Independent categorical votes, conditionally on common noise. For a zero-probability category, omit its switching fraction. |
| 35(b), 37(b): \(J=1\) | **CORRECT** | Additive effects, fixed noise, fixed tie priority. |
| 25, 33–41: general (S) | **GAP, repaired below** | No oddness restriction is necessary. |
| 64, 66: specified quality/contrast examples | **CORRECT numerically** | Their stated equilibrium outcomes are reproduced. |
| 62, 68: “every slot is a best reply” | **WRONG** | Floating-point equality does not establish indifference; the unique equilibrium remains \(321\). |
| 70: carry-over example | **CORRECT**, misclassified | It supports FO.1; it is not a counterexample or “carry-over only,” since \(a\ne0\). |
| 58: “order of choosing alone” | **WRONG** | First-round tie priority is another asymmetry. |
| 82–84: signalling | **GAP** | Fixed-payoff choices do not establish an equilibrium with endogenous Bayesian judging. |
| 90–111: rule comparisons | **CORRECT numerically, with precision qualifications** | Paired SEs resolve most differences, but not contrast lottery versus fixed for accuracy. |
| 9, 122: frequency and interval | **CORRECT conditionally** | Frequency matches the supplied report; binomial coverage requires independent editions with a common deviation probability. |

## 2. Gaps, repairs, and counterexamples

**Proof of (S) [proved].** Assume \(\lambda=\gamma=0\), finite qualities and carry-overs, \(\sigma>0\), and the stated independent Gaussian judge noise. Count ties always favor the better first-round rank.

Condition on the common performance noise. Write the exchanged acts’ means as
\[
\mu_i=m+t,\qquad \mu_j=m-t,
\]
with the third mean fixed. An exchange benefiting \(i\) increases \(t\) by \(\Delta>0\). Let \(p_i(t),p_j(t),p_k(t)\) be one judge’s voting probabilities.

Each \(p_r\) is log-concave: the event that \(r\) has the greatest perception is an intersection of affine half-spaces in \((t,z)\); its indicator times the Gaussian density is jointly log-concave. Integrating over \(z\) preserves log-concavity by [Prékopa’s marginal theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC4847755/).

Exchangeability gives
\[
p_j(t)=p_i(-t),\qquad p_k(t)=p_k(-t).
\]
Thus \(p_ip_j\) and \(p_k\) are even log-concave functions, nondecreasing on \(t\le0\) and nonincreasing on \(t\ge0\). Direct coupling also shows that \(p_i\) increases strictly and \(p_j\) decreases strictly.

For \(t\le0\), every count vector electing \(i\) satisfies \(n_i\ge n_j\). Its multinomial probability is
\[
\frac{J!}{n_i!n_j!n_k!}
(p_ip_j)^{n_j}p_i^{\,n_i-n_j}p_k^{n_k}.
\]
Every factor is nondecreasing. Summing over the fixed set of winning count vectors proves monotonicity; the included term \(p_i^J\) makes it strict.

For \(t\ge0\), both rival probabilities decrease weakly. FO.2(a)’s coupling applies. Strictness follows from the positive probability that all old votes were for \(j\) and all switch to \(i\).

Split an interval crossing zero at zero, then average over the common noise. This proves strict (S) for **every \(J\ge1\)** and every \(\tau\ge0\). Consequently, \(321\) is the unique equilibrium under ordinary choice, and \(123\) under reverse choice.

The single-opponent example at line 39 is nevertheless valid: independently computed probabilities are \(0.2558523914\to0.1837930192\). It is not a mean-preserving exchange.

**Dominance is approximate indifference only.** Line 68’s “Every slot is a best reply” must be replaced by “payoff differences are practically negligible.” Positive Gaussian tails preserve strict preferences. Explaining a different choice through near-indifference requires an additional behavioral assumption, such as approximate optimization.

**Contrast is not globally pooling.** With \(q=(-3,.3,0)\), \(\gamma=.5\), \(J=9\), and default noise, the equilibrium is \(321\), whereas the displayed grid selects the middle. Its equilibrium rank-1 probability is \(0.00001796\), versus \(0.00001704\) after choosing the middle. Restrict lines 66 and 84 to the tested configurations.

## 3. Independent recomputation

Commands and seeds:

```text
python3 referee_calc.py fixed
python3 extra_audit.py
python3 swap_audit.py
python3 referee_calc.py rules 6000 24 4242 replicate
python3 referee_calc.py rules 24000 24 293401
python3 final_checks.py
```

Fixed-case Monte Carlo uses seeds **293000–293003**, \(10^6\) trials each. Additional checks use **293303–293304**; the derivative search uses **293202**.

The independent integrator uses an angular bivariate-normal formula, exact multinomial enumeration, and two-dimensional common-noise quadrature after removing the irrelevant common component. Increasing Hermite order \(40\to56\) changes the listed fixed-case probabilities by at most \(4.14\times10^{-13}\). These are convergence checks, not certified error bounds. Across all 20 additive grid matrices, the largest difference from the author’s integrator is \(8.91\times10^{-7}\); all equilibria are \(321\).

### Additive matrices [numerical]

Here \(a=(0,.1,.2)\), \(q=(2d,d,0)\). Every cell is \(W_1/W_2/W_3\).

| Assignment | \(J=7,d=0\) | \(J=7,d=.5\) | \(J=9,d=0\) | \(J=9,d=.5\) |
|---|---|---|---|---|
| 123 | .305837/.335597/.358566 | .636790/.266652/.096558 | .309027/.324150/.366823 | .648882/.258687/.092431 |
| 132 | .305837/.403370/.290793 | .615331/.313836/.070833 | .309027/.395750/.295223 | .625449/.308044/.066507 |
| 213 | .369136/.272297/.358566 | .708404/.201183/.090413 | .374215/.258962/.366823 | .722227/.191787/.085986 |
| 231 | .369136/.397244/.233620 | .667061/.284808/.048131 | .374215/.390627/.235159 | .677605/.278433/.043962 |
| 312 | .442048/.267159/.290793 | .759273/.179088/.061639 | .449919/.254858/.295223 | .772936/.169959/.057105 |
| 321 | .442048/.324333/.233620 | .739789/.215487/.044725 | .449919/.314922/.235159 | .752170/.207256/.040574 |

All six rows were also simulated. Across all 72 entries, the largest standardized integration–simulation difference is **2.205 SE**. Equilibrium-row Monte Carlo results follow; parentheses contain SEs.

| \(J,d\) | \(W_1\) | \(W_2\) | \(W_3\) |
|---|---|---|---|
| 7,0 | .441460(.000497) | .324779(.000468) | .233761(.000423) |
| 7,.5 | .739833(.000439) | .215075(.000411) | .045092(.000208) |
| 9,0 | .449924(.000497) | .314398(.000464) | .235678(.000424) |
| 9,.5 | .751706(.000432) | .207639(.000406) | .040655(.000197) |

Full Monte Carlo matrices and entrywise SEs are in `fixed_output.txt`.

### Counterexample matrices [numerical]

All use \(J=9\). Define:

- **A−/A+**: quality-dependent mechanism of line 64, respectively \(q=(0,.6,.4)\) and \((.6,0,.4)\).
- **B\(_{\gamma,h}\)**: contrast only; \(h=1,2,3\) denotes \(q=(.5,.25,0),(1,0,0),(.3,.3,-1)\).
- **B+**: \(\gamma=.5,\ a=(0,.1,.2),\ q=(1,0,0)\).
- **D**: carry-over example of line 70.

| Case | 123 | 132 | 213 | 231 | 312 | 321 | SPE |
|---|---|---|---|---|---|---|---|
| A− | .1428/.4837/.3735 | .1053/.6749/.2199 | .1653/.4507/.3841 | .1205/.6809/.1985 | .1042/.5333/.3625 | .1025/.5758/.3217 | 231 |
| A+ | .4892/.1267/.3841 | .5627/.0748/.3625 | .5194/.1071/.3735 | .6054/.0730/.3217 | .7059/.0743/.2199 | .7150/.0864/.1985 | 321 |
| B\(_{.25,1}\) | .5079/.3199/.1722 | .4841/.3392/.1767 | .5900/.2594/.1506 | .6068/.2648/.1285 | .5852/.2302/.1847 | .5350/.3446/.1204 | 231 |
| B\(_{.25,2}\) | .7767/.1005/.1229 | .7767/.1270/.0963 | .8527/.0789/.0684 | .8527/.0710/.0763 | .8210/.0602/.1188 | .8210/.1217/.0573 | 213 |
| B\(_{.25,3}\) | .5025/.4817/.0158 | .3778/.6040/.0183 | .5285/.4556/.0158 | .6261/.3632/.0106 | .6499/.3318/.0183 | .4052/.5842/.0106 | 213 |
| B\(_{.5,1}\) | .4696/.3369/.1935 | .4277/.3824/.1899 | .6091/.2353/.1556 | .6331/.2561/.1108 | .6098/.1876/.2026 | .5280/.3736/.0983 | 231 |
| B\(_{.5,2}\) | .7298/.1078/.1624 | .7298/.1675/.1027 | .8661/.0715/.0625 | .8661/.0648/.0692 | .8160/.0438/.1402 | .8160/.1428/.0412 | 213 |
| B\(_{.5,3}\) | .4922/.4891/.0186 | .2826/.6967/.0207 | .5378/.4436/.0186 | .6817/.3099/.0084 | .7396/.2398/.0207 | .3484/.6432/.0084 | 213 |
| B+ | .6586/.1248/.2166 | .6586/.2240/.1174 | .8714/.0521/.0765 | .8714/.0786/.0500 | .8424/.0267/.1309 | .8424/.1325/.0251 | 231 |
| D | .4142/.3198/.2661 | .4074/.3853/.2073 | .4878/.2507/.2615 | .4735/.3695/.1570 | .5619/.2384/.1997 | .5544/.2917/.1539 | 321 |

For the dominant example, direct positive tail integration gives the following complete matrix through \(W_1=1-W_2-W_3\):

| Assignment | \(W_2\) | \(W_3\) |
|---|---:|---:|
| 123 | \(2.0069541\,10^{-37}\) | \(9.4557371\,10^{-45}\) |
| 132 | \(1.0659858\,10^{-35}\) | \(1.0835121\,10^{-46}\) |
| 213 | \(5.3150416\,10^{-41}\) | \(1.0988280\,10^{-46}\) |
| 231 | \(2.0073440\,10^{-37}\) | \(1.0811026\,10^{-50}\) |
| 312 | \(7.4746791\,10^{-43}\) | \(1.0964958\,10^{-50}\) |
| 321 | \(5.3160878\,10^{-41}\) | \(9.4132956\,10^{-53}\) |

Backward induction using rank 1’s negative loss probability avoids subtraction from one and returns **321**.

### Four-rule comparison [numerical Monte Carlo]

Independent \(N=24{,}000\), seed **293401**. Entries are **P(best finalist wins)(SE) / P(first-ranked finalist wins)(SE)**. “Small/large” means the two stated additive effect sizes.

| \(J\), mechanism | Choice | Lottery | Fixed | Reverse |
|---|---|---|---|---|
| 7, none | .6756(.0011)/.5681(.0017) | =choice | =choice | =choice |
| 7, small | .6911(.0012)/.6148(.0017) | .6730(.0011)/.5665(.0017) | =choice | .6550(.0011)/.5190(.0017) |
| 7, large | .7054(.0014)/.6792(.0016) | .6596(.0011)/.5583(.0016) | =choice | .6145(.0011)/.4426(.0017) |
| 7, contrast | .6848(.0012)/.6178(.0016) | .6608(.0010)/.5597(.0016) | .6616(.0012)/.5439(.0017) | .6464(.0011)/.4760(.0018) |
| 7, quality | .7571(.0014)/.6725(.0020) | .7207(.0011)/.5846(.0019) | .7559(.0014)/.6689(.0020) | .6961(.0012)/.5057(.0019) |
| 9, none | .6828(.0011)/.5771(.0017) | =choice | =choice | =choice |
| 9, small | .6984(.0012)/.6245(.0017) | .6800(.0011)/.5753(.0017) | =choice | .6617(.0011)/.5270(.0017) |
| 9, large | .7122(.0014)/.6895(.0016) | .6655(.0011)/.5663(.0016) | =choice | .6197(.0012)/.4487(.0017) |
| 9, contrast | .6923(.0013)/.6278(.0016) | .6674(.0011)/.5683(.0016) | .6682(.0012)/.5515(.0017) | .6525(.0012)/.4829(.0018) |
| 9, quality | .7630(.0014)/.6810(.0020) | .7270(.0011)/.5928(.0019) | .7619(.0014)/.6777(.0020) | .7024(.0012)/.5131(.0020) |

Crucially, reusing the author’s **original 6,000 fields**, independently integrated, yields:

| Comparison | \(J\) | Best-finalist difference (paired SE) | First-ranked difference (paired SE) |
|---|---:|---:|---:|
| Contrast: lottery−fixed | 7 | .001262(.001257) | .015608(.001153) |
| Contrast: lottery−fixed | 9 | .001484(.001280) | .016859(.001169) |
| Quality: choice−fixed | 7 | .001097(.000325) | .003457(.000164) |
| Quality: choice−fixed | 9 | .001285(.000333) | .003208(.000158) |

Thus the small quality-dependent differences **are resolved by nominal paired 95% intervals**. Contrast lottery versus fixed accuracy **is not**. At \(N=24{,}000\), the latter differences reverse sign: \(-.000733(.000624)\) and \(-.000778(.000638)\), still unresolved.

Other nonzero within-mechanism rule orderings are resolved at this nominal precision. Best-of-whole-field calculations give the same qualification; complete estimates and paired SEs are in `replicate_output.txt` and `larger_rules_output.txt`. Field quadrature order \(24\to40\), checked on 128 quality vectors per configuration, changed probabilities by at most \(2.03\times10^{-8}\).

## 4. Signalling, wording, and citations

**Signalling.** With the original voting rule held fixed, additive choices pool: observing the constant choice adds no information beyond already observed first-round information. Once judges’ updating changes their decisions, however, the payoff matrix changes. A Bayesian equilibrium requires a prior, information sets for acts and judges, a judging decision rule, and off-path beliefs. These are unspecified.

Table FO.2’s eight points are reproduced, but they neither prove a global threshold nor establish incentive compatibility after updating. A threshold policy would partition types into pools, not fully separate continuous quality. Retain line 84’s explicit admission that no incomplete-information equilibrium was computed.

**Wording.**

- Line 58 is demonstrably misleading: at equal qualities and **zero slot effects**, \(J=9\) gives \((.378536,.322952,.298512)\), solely from tie priority.
- Line 56’s “shrinks as \(d\) grows” is not monotone even in its displayed numbers: .141 first increases to .145. Say “eventually becomes small.”
- Line 66’s explanation omits covariance changes; in the \((.3,.3,-1)\), \(213\) example, the predecessor has equal quality.
- Replace “conditional probabilities exact” at lines 88–90 with “numerically integrated conditional probabilities.”
- “14 of 15” agrees with `paper_selection.md:68`; edition-level records were not independently audited. The recomputed Clopper–Pearson interval is
  \[
  [0.0016864302,\;0.3194845666].
  \]
  Its coverage assumes independent Bernoulli trials with one common rate. It does not establish “high likelihood” for unspecified behavioral models.
- Choices do not identify the judging mechanism, and generally do not identify beliefs uniquely either. Keep the model-only qualification and absence of real-world recommendations.

**Citations.** Records checked on 2026-12-19 agree with the eight listed bibliographic entries: [Kohler–Chandrasekaran](https://econpapers.repec.org/article/inmoropre/v_3a19_3ay_3a1971_3ai_3a2_3ap_3a270-277.htm), [Brams–Straffin](https://www.mindat.org/reference.php?id=12305286), [Bruine de Bruin 2005](https://research.tue.nl/nl/publications/save-the-last-dance-for-me-unwanted-serial-position-effects-in-ju/), [2006](https://pubmed.ncbi.nlm.nih.gov/16542632/), [Glejser–Heyndels](https://researchportal.vub.be/nl/publications/efficiency-and-inefficiency-in-the-ranking-in-competitions-the-ca/), [Grofman–Owen–Feld](https://sites.socsci.uci.edu/~bgrofman/69%20Grofman-Owen-Feld-13%20theorems%20in%20search%20of%20truth.pdf), [Page–Page](https://ideas.repec.org/a/eee/jeborg/v73y2010i2p186-198.html), and [Apesteguia–Palacios-Huerta](https://swlb2.aeaweb.org/articles?id=10.1257%2Faer.100.5.2548).

Content verification was limited to accessible records, abstracts, and excerpts. Page–Page should not be summarized as purely monotone recency: both primacy and recency are reported. [Review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00902/full). The literature-search sentence at line 126 needs a documented search scope; no novelty conclusion is established here.

Execution limitation: the environment rejected lowering CPU priority with `nice`; computations ran at the environment’s default priority.