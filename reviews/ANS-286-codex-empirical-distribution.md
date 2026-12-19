# REQ-286 — Referee report

## 1. Summary of verdicts

**The drafts need revision, but their principal numerical optima are correct.** The previously unproved necessity for unrestricted top-\(K\) selection can be proved. The cardinal quantizer’s global optimum can be certified to four decimal places. The data comparison requires finite-sample corrections, matched coverage, and substantially more cautious interpretation.

Here, **proved** means supported by an argument below; **numerical** means an executed calculation with its range specified. Line references refer to the supplied drafts: **E** = `empirical_section.md`, **B** = `band20_section.md`.

| Location | Claim | Verdict |
|---|---|---|
| E29, E36 | Expected tied pairs \(=\binom n2\sum p_i^2\) | **CORRECT.** |
| E30, E37 | No-tie probability \(=n!e_n(p)\) | **CORRECT.** |
| E31, E38 | Both optima occur uniquely at uniform \(p\) | **GAP.** Add \(2\le n\le m\) and repair the strictness argument. |
| E32, E39 | Uniform monotone quantization gives the birthday probability | **CORRECT conditionally.** Assume an atomless \(F\) to guarantee the required quantile partition. |
| E76 | Theorem 12.2(a) | **CORRECT for fixed \(n\ge2\).** State that the asymptotic is as \(m\to\infty\). |
| E78–82, E87 | Perfect-tree diagonal asymptotic and exponential advantage | **CORRECT.** The logarithmic error is justified below. |
| E83 | General-\(n\) rate presented as numerical evidence | **Needs revision.** The general limit is already known; an independent \(O(\log n)\) remainder proof is given below. The displayed \(n=10^5\) rounding is also wrong. |
| E89 | Conjecture 12.3 | **UNRESOLVED in full generality.** Exact verification extended to 164,096 parameter pairs. |
| E135–137 | Optimal two-label cut \(1-K/n\) | **CORRECT**, for \(1\le K<n\) and monotone quantization. |
| B60–67 | Lemma 11.1 | **CORRECT as a Bellman-value reduction; GAP as a literal memory claim.** |
| B75–78 | Exact C values and C1=C3, C2=C4 | **CORRECT.** The equalities hold generally, not merely in the computed range. |
| B160–201 | Worst-case threshold \(\binom nK+1\) for C3 | **CORRECT after minor state conventions are repaired.** |
| B160, B163–166 | C1 necessity only numerical | **Repaired by proof.** The same threshold is necessary and sufficient for C1. |
| E139–151 | Approximately \(0.863\) optimal top-three separation | **CORRECT to the stated precision**, with a global certificate below. |
| E153 | \(K=1\) bin masses start at 6.7% | **WRONG.** The first bin is about **59.934%**; 6.659% is the second bin. |
| E43–52 | Observed ties versus cardinal predictions | **Arithmetic largely correct; interpretation GAP.** Correct coverage and finite-sample bias substantially reduce the discrepancy. |
| E121 | Mixed-rule score marginals are identical across positions | **WRONG.** An exact counterexample using the supplied histogram is given below. |
| B135–156 | Noisy-panel simulation | **Main table reproduced.** Specify the chosen optimal policy and distinguish strict separation from advancement after random tie-breaking. |

The recomputations use separately written programs rather than importing the author’s calculation modules. This was not a blind review: supplied derivations and scripts were available during the review.

## 2. Gaps, repairs, counterexamples, and additional proofs

### 2.1 Proposition 12.1

The indicator argument at E36 and the injective-assignment count at E37 are correct:

\[
T=\sum_{a<b}\mathbf 1_{\{L_a=L_b\}},
\qquad
\mathbb ET=\binom n2\sum_i p_i^2,
\]
and
\[
\Pr(\text{all distinct})=n!e_n(p).
\]

The sentence at E31,

> “minimised and … maximised exactly at the uniform distribution”

needs a domain restriction. For \(n=1\), every distribution has zero tied pairs and no-tie probability one. For \(n>m\), the no-tie probability is identically zero.

For \(2\le n\le m\), the uniqueness claim is correct. Here is the missing strictness argument in E38. Uniform \(p\) gives \(e_n(p)>0\), so **every maximizer** has at least \(n\) positive coordinates. Removing any two coordinates therefore leaves at least \(n-2\) positive coordinates. Consequently,
\[
e_{n-2}(R)>0.
\]
If the removed coordinates are unequal, averaging them strictly increases their product and hence strictly increases \(e_n\). Thus a maximizer cannot have unequal coordinates.

For tied pairs, Cauchy–Schwarz gives the unique minimum for every \(n\ge2\):
\[
\sum_i p_i^2\ge\frac1m.
\]

E32 and E39 are correct when the stated quantizer exists. To make existence automatic, specify that \(F\) is atomless. Also explicitly restrict §12.5 to **monotone quantizers**: with arbitrary nonmonotone \(Q\), different bins do not necessarily imply correct top-\(K\) separation.

Finally, E41 should say that \(m_{\rm eff}\) governs the **expected number of tied pairs**, not the entire tie distribution.

### 2.2 Theorem 12.2: both limits, including general \(n\)

Part (a) is correct for fixed \(n\ge2\):
\[
1-\prod_{i=0}^{n-1}\left(1-\frac{i}{m}\right)
=\frac{\binom n2}{m}+O(m^{-2}),
\qquad m\to\infty.
\]
For \(n=1\), the failure probability and expected tied-pair count are both zero.

For part (b), write
\[
S(n)=\sum_{v\in H_n}\log |(H_n)_v|,
\qquad
c=\sum_{j\ge1}2^{-j}\log(2^j-1).
\]
Heap optimality on the diagonal gives \(-\log V(n,n)=S(n)\). The general exponential rate is already covered by Dobrow–Fill, Theorems 3–4; it should not be presented as merely numerical evidence. [Dobrow–Fill, full text](https://people.carleton.edu/~rdobrow/Papers/multiway.pdf)

**Proved here:**
\[
S(n)=cn+O(\log(n+1))
\]
for every positive integer \(n\).

For a perfect tree \(p=2^j-1\), direct counting gives
\[
S(p)=2^j c-(j+2)\log2+\epsilon_j,
\]
where
\[
\epsilon_j=-\sum_{\ell\ge1}2^{-\ell}
 \log(1-2^{-(j+\ell)}),
\qquad
0\le\epsilon_j\le\frac23\,2^{-j}.
\]
The bound follows from \(-\log(1-u)\le2u\) for \(0\le u\le1/2\).

For general \(n\), put
\[
n=2^h-1+r,\qquad 0\le r<2^h.
\]
One root subtree is perfect, of size \(p=2^j-1\), and the other is a heap of size \(q\). Explicitly,
\[
(p,q)=
\begin{cases}
(2^{h-1}-1,\;2^{h-1}-1+r),&r\le2^{h-1},\\
(2^h-1,\;r-1),&r>2^{h-1}.
\end{cases}
\]
These formulas imply
\[
1\le\frac n{2^j}\le3,
\qquad
q+1\le\frac23(n+1).
\]
With \(E(n)=S(n)-cn\), the root recursion becomes
\[
E(n)=E(q)+\log\frac{n}{2^{j+2}}+\epsilon_j.
\]
Each added term is uniformly bounded, and the recursion has \(O(\log(n+1))\) steps. This proves the assertion.

Therefore, for **all** \(n\),
\[
\log\frac{V(n,n)}{n!/n^n}
=(1-c)n+O(\log(n+1)).
\]

The constant is strictly below one without relying on a decimal approximation:
\[
c=2\log2-\sum_{k\ge1}\frac1{k(2^{k+1}-1)}
<\frac75-\frac13-\frac1{14}
=\frac{209}{210}<1.
\]

The executed numerical values are
\[
c=0.945755302159037,
\]
\[
\frac{S(100000)}{100000}=0.945644228846440,
\qquad
\frac{S(1500000)}{1500000}=0.945746200949328.
\]
Thus E83’s first value rounds to **0.9456**, not 0.9457.

A further diagonal comparison is available. The recurrence above gives \(E(n)\le0\): for \(j\ge2\), its increment is at most \(\log(3/4)+1/6<0\); the cases \(j=0,1\) follow from the same displayed bounds. Also \(c<19/20\), using
\[
\log2\le\frac{1123}{1620}
\]
and the first five terms of the positive series subtracted from \(2\log2\). Robbins’ Stirling bound then gives
\[
\frac{n!}{n^n}<e^{-19n/20}<e^{-cn}\le V(n,n)
\quad(n\ge64).
\]
Indeed, at \(n=64\),
\[
\tfrac12\log(128\pi)+\tfrac1{768}
<\tfrac{63}{20}+\tfrac1{768}<\tfrac{64}{20},
\]
and the corresponding difference increases thereafter. The remaining \(1\le n\le63\) were checked exactly by `strict_check.py`. This establishes the diagonal comparison with a finite computational component.

### 2.3 Online clamping proves C1=C3 and C2=C4

**Proved.** Any online scoring policy can be converted into a weakly order-preserving policy that preserves every strict final rank cut achieved by the original policy.

Simulate the original policy privately, retaining its original scores. If it proposes score \(s\), let \(L,U\) be the converted scores of the immediately lower and higher previously seen items. Use \(L=1\) or \(U=m\) when the corresponding neighbor is absent. Output
\[
s'=\max(L,\min(s,U)).
\]
The converted scores remain weakly ordered.

Fix a completed arrival sequence and a rank cut separated by the original scores. There is an integer threshold \(T\) such that original scores below the cut are at most \(T\), and those above it exceed \(T\).

Inductively, a below-cut item has a lower neighbor whose converted score is at most \(T\); its original proposal is also at most \(T\). Clamping therefore cannot raise it above \(T\). Similarly, an above-cut item has an upper neighbor whose converted score exceeds \(T\), so clamping cannot lower it to \(T\) or below. The endpoint sentinels satisfy the required inequalities.

This preserves every successful cut, path by path. C1 concerns cut \(K\); C2 concerns cuts \(K\) and \(1\). Since constrained policies are also unconstrained policies,
\[
\boxed{\operatorname{opt}(C1)=\operatorname{opt}(C3),\qquad
\operatorname{opt}(C2)=\operatorname{opt}(C4).}
\]
The result holds for every admissible \(n,m,K\), every arrival-order distribution, and worst-case guarantees.

This upgrades B78 from a numerical observation to a theorem and proves the previously missing C1 necessity.

### 2.4 Lemma 11.1: value state versus execution state

The reduction is correct for continuation values, with the arrival count \(k\) understood.

An item already below the current top \(K\) can never enter the final top \(K\). For C1/C2, its score matters only through the outsider maximum \(M\), and assigning it score 1 minimizes its effect on that maximum. Entering-top arrivals insert a score into the retained top list and, if necessary, demote its last entry into \(M\).

For C3/C4, restrict to histories already weakly ordered. Top-entering actions have bounds determined by retained neighbors. An outsider can inherit its immediate lower neighbor’s score, or 1 at the lower endpoint, without changing the relevant state beyond \(M\leftarrow\max(M,1)\).

However, the statement at B60,

> “an optimal policy needs only two pieces of information”

is too strong as a generic implementation description. For example, with \(K=1\), the descending score histories
\[
(5,4,4,4),\qquad (5,4,1,1)
\]
have the same retained top score and \(M\). An arrival between the third and fourth items must receive 4 in the first history and 1 in the second.

This does not invalidate the Bellman values. It shows that the routine legal extension below the top may require information omitted from the reduced value state. Repair the lemma by distinguishing:

- the reduced state used to calculate continuation values and consequential decisions; and
- the ordered score list, or equivalent information, used to execute legal outsider assignments.

### 2.5 Worst-case threshold, including unrestricted C1

Use
\[
F=\max(M,1)
\]
throughout. B183’s assertion that \(F=M\) once \(c=K\) is not literally true when the top first reaches size \(K\) and no outsider has yet appeared.

For \(c=0\), define the sole gap separately as \(h_0=m-F\). Define out-of-range binomial coefficients as zero.

For an order-consistent state with \(c=\min(k,K)\), \(r=n-k\), and \(v=K-c\), the exact winning condition is
\[
h_i\ge\binom r{v+i}\qquad(0\le i\le c).
\]

**Base case.** At \(r=0\), necessarily \(c=K\). The condition is precisely \(h_0\ge1\), with all other gaps nonnegative.

**Sufficiency.** An outsider arrival leaves the relevant gaps unchanged. For an entering-top arrival in gap \(i\), place its score
\[
a=\binom{r-1}{v+i-1}
\]
above the lower endpoint. Pascal’s identity gives
\[
h_i-a\ge\binom{r-1}{v+i}.
\]
If \(c<K\), splitting the gap decreases \(v\) by one. If \(c=K\), demotion deletes the old bottom gap and shifts the lower indices. Every unsplit gap satisfies its new bound by Pascal’s identity.

**Necessity.** If a gap violates its bound, send an item into that gap. No split can satisfy both next-step bounds, because they sum to the violated current bound. Induction gives a losing continuation. The exception is \(c=K,i=0\): then \(h_0<1\), and sending all remaining items below the top preserves failure. If the floor was artificial, the first such outsider has score at least 1 and makes the failure actual.

Initially \(c=0,r=n,v=K,h_0=m-1\), so
\[
\boxed{m\ge\binom nK+1.}
\]
This proves necessity and sufficiency for C3. The clamping theorem proves the same result for C1.

The examples at B170–172 are consequently correct: top-three separation requires 121 labels for ten items; a 20-label scale guarantees it only through five items; a 101-label scale guarantees it through nine.

### 2.6 Top-\(K\) quantization and a global certificate

Proposition 12.4 is correct. With two bins and cut \(t\), success requires exactly \(K\) observations above it:
\[
\binom nK(1-t)^Kt^{n-K}.
\]
For \(1\le K<n\), differentiation gives the unique optimum \(t=1-K/n\).

For general \(m\), put \(r=n-K\) and
\[
c_0=\frac{n!}{(r-1)!(K-1)!}.
\]
For uniform quantiles, the adjacent order statistics relevant to selection have joint density
\[
c_0x^{r-1}(1-y)^{K-1},\qquad 0<x<y<1.
\]
Define
\[
C(a,b)=c_0\int_{a<x<y<b}x^{r-1}(1-y)^{K-1}\,dx\,dy.
\]
For cuts \(0=t_0\le\cdots\le t_m=1\), failure probability is exactly
\[
F(t)=\sum_{i=1}^m C(t_{i-1},t_i).
\]

On an integer grid of denominator \(G\), every cell cost has an integer numerator:
\[
G^nC(a/G,b/G)
=
\sum_{A=0}^{r-1}\sum_{B=0}^{K-1}
\frac{n!}{A!B!(n-A-B)!}
a^A(G-b)^B(b-a)^{n-A-B}.
\]
Thus the grid optimum can be computed entirely with integers.

The cost is Monge:
\[
C(a,b')+C(a',b)-C(a,b)-C(a',b')
=
c_0\!\left(\int_a^{a'}x^{r-1}dx\right)
\left(\int_b^{b'}(1-y)^{K-1}dy\right)\ge0
\]
for \(a\le a'\le b\le b'\). Consequently, divide-and-conquer minimization of
\[
D_\ell(b)=\min_{0\le a\le b}\{D_{\ell-1}(a)+C(a,b)\}
\]
is valid. Repeated cuts are allowed.

Every continuous optimum has positive bin widths: removing an empty bin and splitting a positive-width bin strictly decreases failure. Hence its free-cut gradient vanishes.

For \(r,K\ge2\), define
\[
\begin{aligned}
D&=c_0\max_t t^{r-1}(1-t)^{K-1},\\
A&=\frac{c_0(K-1)}r\max_t t^r(1-t)^{K-2},\\
B&=\frac{c_0(r-1)}K\max_t t^{r-2}(1-t)^K,\\
H&=\max(2D,A+B)+2D.
\end{aligned}
\]
Differentiating \(F\) shows that its Hessian has absolute row sums at most \(H\): the diagonal lies between \(-(A+B)\) and \(2D\), and each of its at most two neighboring entries has magnitude at most \(D\).

Rounding an optimal cut vector to the nearest grid preserves order and moves each cut by at most \(1/(2G)\). Taylor’s formula therefore gives
\[
0\le F_{\rm grid}-F_{\rm optimum}
\le\frac{H(m-1)}{8G^2}.
\]

For \(n=10,K=3,m=20\),
\[
H=\frac{15303015}{131072}.
\]
The executed \(G=4000\) calculation gives the rigorous enclosure
\[
\boxed{0.8634046344138345
\le P_{\rm optimum}
\le0.8634219648985229.}
\]
This certifies the global optimum as **0.8634 to four decimal places**. It does not prove uniqueness or exact optimality of the floating-point stationary vector.

For \(K=1\), there is a simpler global solution. Here
\[
C(a,b)=b^n-nba^{n-1}+(n-1)a^n.
\]
If \(f_m\) is the optimal failure probability with \(m\) bins, homogeneity gives
\[
f_m=\min_{0\le t\le1}
\left\{1-nt^{n-1}+(n-1+f_{m-1})t^n\right\}.
\]
Therefore
\[
\boxed{
t_m=\frac{n-1}{n-1+f_{m-1}},\qquad
f_m=1-t_m^{n-1},\qquad f_1=1.
}
\]
Earlier cuts are rescaled by \(t_m\). This is a global optimization proof, not merely a local numerical search.

## 3. Recomputation results

### 3.1 Methods and reproducibility

Exact calculations used integer counts or `Fraction`; simulations and stationary-point calculations used floating point. No SciPy dependency was used.

Principal commands, run sequentially in the working folder:

```text
python3 strict_check.py
python3 recompute_b.py 8 8 70
python3 recompute_b.py 9 9 39
python3 recompute_b.py 10 10 30
python3 small_windows.py
python3 certify_windows.py
python3 recompute_c.py
python3 recompute_quant.py --grid 4000
python3 quant_extra.py
python3 recompute_sim.py 20000
python3 recompute_sim.py 20000 --clamped
python3 extra_forward.py
python3 recompute_intermediate.py
python3 data_audit.py --permutations 9999 --seed 286
python3 verify_small.py
python3 final_checks.py
```

The panel simulations use seed **2026**. The independent intermediate-model simulation uses NumPy seed **286**. Deterministic calculations have no seed.

The verification program passed 45 comparisons against literal full-state B/C Bellman calculations for \(n=4,5,6\), \(m=2,3,4\), and an exhaustive small-grid check of the optimized quantizer DP.

The environment rejected the attempted priority reduction with `nice: setpriority: Operation not permitted`; that command nevertheless executed its calculation. No priority-change workaround was attempted.

### 3.2 Two-pole comparison

The following values were computed exactly; decimals are rounded for display.

| \(n=10,\ m\) | Rank strict-order \(V\) | Cardinal strict order | Rank expected ties \(W\) | Cardinal expected ties |
|---:|---:|---:|---:|---:|
| 10 | 0.000925926 | 0.000362880 | 5.791389164 | 4.500000000 |
| 12 | 0.011309524 | 0.003868072 | 4.738062445 | 3.750000000 |
| 15 | 0.069841270 | 0.018897562 | 3.196921847 | 3.000000000 |
| 20 | 0.169977403 | 0.065472908 | 2.458476631 | 2.250000000 |
| 25 | 0.302398589 | 0.124378691 | 1.806058752 | 1.800000000 |
| 26 | 0.325572641 | 0.136541904 | 1.676552028 | 1.730769231 |
| 30 | 0.443915895 | 0.184638775 | 1.158527888 | 1.500000000 |

The exact rank strict-order values, in the same order, are
\[
\frac1{1080},\quad
\frac{19}{1680},\quad
\frac{22}{315},\quad
\frac{308407}{1814400},\quad
\frac{8573}{28350},\quad
\frac{590719}{1814400},\quad
\frac{115063}{259200}.
\]
The explicit heap lower bound matched the independently maximized oracle upper bound in all 255 checked cases \(1\le n\le\min(10,m)\), \(m\le30\), certifying these optima.

For objective B, the cardinal-winning windows are:

| \(n\) | All \(m\ge n\) for which cardinal has strictly fewer expected ties |
|---:|---|
| 3, 4, 5 | None |
| 6 | \(6\) |
| 7 | \(8,9\) |
| 8 | \(8,\ldots,12\) |
| 9 | \(9,\ldots,14\) |
| 10 | \(10,\ldots,25\) |

These are now certified for **all \(m\ge n\)** for these fixed \(n\), rather than merely within the original scan.

The finite scans establish the comparisons through 70, 39, and 30 for \(n=8,9,10\), respectively. To cover the rest, a policy using \(m_0\) labels can ignore extra labels. If its expected tie count is \(E\), then
\[
W(n,m)\le E<\frac{\binom n2}{b}
\quad(m_0\le m\le b).
\]
The following exact policy bounds cover the remaining intervals:

| \(n\) | Available scale \(m_0\) | Exact expected ties of an available policy | Covered interval |
|---:|---:|---:|---|
| 8 | 70 | \(919/20160\) | 70–254 |
| 9 | 39 | \(46463/90720\) | 39–70 |
| 9 | 71 | \(5743/51840\) | 71–324 |
| 9 | 325 | \(31/60480\) | 325–510 |
| 10 | 30 | \(2102033/1814400\) | 30–38 |
| 10 | 39 | \(1013891/1209600\) | 39–53 |
| 10 | 54 | \(1703957/3628800\) | 54–95 |
| 10 | 96 | \(123917/907200\) | 96–329 |
| 10 | 330 | \(3007/1209600\) | 330–1022 |

Beyond those intervals, \(m\ge2^n-1\) gives zero rank-model ties. The additional policies are explicit heap policies; their optimality is unnecessary for these upper bounds.

E85’s phrase “for \(n\ge8\)” on the diagonal still needs qualification: the displayed objective-B values verify \(n=8,9,10\), not every larger \(n\).

### 3.3 Conjecture 12.3

**Numerical, exact integer verification:**

- all \(1\le n\le m\le512\);
- all \(1\le n\le64\), \(513\le m\le1024\);
- **164,096 parameter pairs; no violations.**

The calculation uses the success-count recurrence for an explicit heap:
\[
G(n,m)=\sum_j\binom{n-1}{j}G(j,a)G(n-1-j,b),
\]
where \(a,b\) are its root subtree sizes and \(G(n,m)=n!P_{H_m}(n)\). It checks
\[
G(n,m)m^n\ge n!(m)_n.
\]
Since \(V(n,m)\ge P_{H_m}(n)\), this verifies the conjectured inequality without assuming general heap optimality.

Equality occurred only at \(n=1\) and at \((n,m)=(2,2)\) in this range.

**The full conjecture remains unresolved.** The numerical extension and the diagonal result above should not be promoted to a proof for arbitrary \(n\le m\).

### 3.4 Cardinal top-\(K\) quantizers

| \(n,K\) | Uniform bins | Empirical histogram | Numerical optimum candidate |
|---|---:|---:|---:|
| 10, 3 | 0.784036835133 | 0.609538007418 | 0.863405568992 |
| 9, 3 | 0.802549011469 | 0.632278757163 | 0.867131151385 |
| 10, 1 | 0.768706328066 | 0.749280563095 | 0.916198996628 |

For example,
\[
P_{\rm uniform}(10,3,20)=\frac{100356714897}{128000000000}.
\]

The global \(n=9,K=3\) certificate is
\[
0.8671306464645945
\le P_{\rm optimum}
\le0.8671448374776928.
\]
The \(n=10,K=1\) value follows from the proved global recurrence.

For \(n=10,K=3\), the stationary candidate has:

- bottom mass \(0.387357575911\);
- eighteen interior masses between \(0.022009876979\) and \(0.061257778595\);
- top mass \(0.089446596239\).

Thus the draft’s qualitative shape is correct.

An explicitly certified feasible quantizer uses the following integer cut numerators, divided by 4000:
```text
1549 1794 1973 2120 2248 2364 2471 2572 2668 2760
2850 2939 3027 3116 3206 3300 3399 3509 3642
```
Its success probability is the lower endpoint of the global enclosure above.

For \(K=1\), the first two masses are
\[
0.599340405276,\qquad 0.066593378364,
\]
and the last is \(0.009677501183\). E153 omits the large first bin.

The empirical-to-candidate difference for \(n=10,K=3\) is
\[
0.253867561574,
\]
or **25.39 percentage points**, approximately **29.40%** of the candidate optimum. E155 should not call this “a quarter of the achievable probability” without distinguishing absolute from relative loss.

### 3.5 Exact results on the twenty-label band

All four C values and optimal first scores agree with the draft:

| \(n\) | C1 = C3 | Optimal first score | C2 = C4 | Optimal first score |
|---:|---|---:|---|---:|
| 9 | \(115261/120960=0.952885251323\) | 86 | \(56183/60480=0.928951719577\) | 85 |
| 10 | \(81521/86400=0.943530092593\) | 86 | \(3329093/3628800=0.917408785273\) | 86 |

The first moves at B100–104 were reproduced exactly:
```text
First: 86
Second, better/worse: 92 / 81
After (92,86), new best/between/worst: 96 / 88 / 81
After (86,81), new best/between/worst: 93 / 83 / 80
```

The forward calculations also reproduce the A/B tie and distinct-score distributions. Their common expected distinct count is
\[
\frac{7341497}{907200}\quad(n=10),
\qquad
\frac{34457}{4536}\quad(n=9).
\]
This verifies the stated coincidence at both sample sizes; no general theorem about that coincidence is asserted.

The cross-objective table needs one clarification: the two entries in its “C-optimal” row use **different optimizing policies**. Under the specified lowest-optimal-label convention:

| Actual policy, \(n=10\) | C1 success | C2 success |
|---|---|---|
| C1-optimal | \(81521/86400\) | \(119743/172800\) |
| C2-optimal | \(3329093/3628800\) | \(3329093/3628800\) |
| A, heap-low | \(597521/725760\) | \(2924017/3628800\) |
| A, heap-high | \(1339501/1814400\) | \(32489/48384\) |
| B | \(34551/44800\) | \(526597/725760\) |

The exact position calculation was also reproduced:

| Position | C1-optimal | A, heap-low | B |
|---:|---:|---:|---:|
| 1 | 0.989583 | 0.980679 | 0.931682 |
| 2 | 0.985968 | 0.979575 | 0.908074 |
| 3 | 0.981498 | 0.960853 | 0.936172 |
| 4 | 0.969935 | 0.958472 | 0.950334 |
| 5 | 0.974198 | 0.949097 | 0.943352 |
| 6 | 0.962321 | 0.933650 | 0.932649 |
| 7 | 0.944312 | 0.916262 | 0.912427 |
| 8 | 0.982531 | 0.899575 | 0.887323 |
| 9 | 0.972117 | 0.884811 | 0.841650 |
| 10 | 0.923553 | 0.872039 | 0.825663 |

Two entries appear to have suffered double rounding: at three decimal places, C1 position 3 is **0.981**, and heap-low position 4 is **0.958**.

### 3.6 Several judges

With \(N=20{,}000\), seed 2026, the independently implemented simulation reproduces the main table:

| \(\sigma\) | Judges | C1 policy | C2 policy | A, heap-low | B |
|---:|---:|---:|---:|---:|---:|
| 0.3 | 7 | 0.59405 | 0.60915 | 0.74930 | 0.73865 |
| 0.3 | 9 | 0.60245 | 0.62250 | 0.76360 | 0.75450 |
| 1 | 7 | 0.29615 | 0.31490 | 0.40580 | 0.41050 |
| 1 | 9 | 0.31755 | 0.34425 | 0.44340 | 0.45320 |

These are probabilities of the correct advancing set **after uniform random tie-breaking**. Their binomial standard errors range from approximately 0.0030 to 0.0035.

The large deficit is a property of the **specified representative policies**, not a general consequence of single-judge C optimality. Applying the proved online clamping construction preserves their respective single-judge optima but changes panel performance:

| Judges, \(\sigma=0.3\) | Raw C1 | Clamped C1 | Raw C2 | Clamped C2 |
|---:|---:|---:|---:|---:|
| 7 | 0.59405 | 0.73725 | 0.60915 | 0.73685 |
| 9 | 0.60245 | 0.75140 | 0.62250 | 0.75640 |

For C1 with seven judges, the last-position advancement probability rises from **0.498334** to **0.859760**. Thus the draft should identify the lowest-optimal-label convention and avoid attributing the large loss to C optimality alone.

B135 also conflates validation targets. At \(\sigma=0,J=1\), the C1 simulation gives:

- correct advancing set after tie-breaking: **0.94500**;
- strict top-three separation: **0.94130**;
- exact C1 strict-separation optimum: **0.943530092593**.

The first quantity is not the event defining C1. The strict estimate is also not within one standard error of its exact value, although the discrepancy is ordinary Monte Carlo variation.

### 3.7 Intermediate model

An independent run with \(N=20{,}000\), NumPy seed 286, gives:

| Rule | Histogram | \(\sigma\) | Mean ties | No tie | No inversion | Top-three separation |
|---|---|---:|---:|---:|---:|---:|
| Quantile | Empirical | 0 | 4.11250 | 0.00480 | 1 | 0.61110 |
| Quantile | Empirical | 0.3 | 4.11420 | 0.00500 | 0.12640 | 0.40110 |
| Quantile | Empirical | 0.6 | 4.08915 | 0.00375 | 0.01245 | 0.22645 |
| Quantile | Uniform | 0 | 2.24460 | 0.06670 | 1 | 0.78410 |
| Quantile | Uniform | 0.3 | 2.25980 | 0.06635 | 0.06500 | 0.48125 |
| Quantile | Uniform | 0.6 | 2.25950 | 0.06675 | 0.00640 | 0.26935 |
| Mixed | Empirical | 0 | 2.14280 | 0.09830 | 1 | 0.75150 |
| Mixed | Empirical | 0.3 | 2.89735 | 0.06395 | 1 | 0.69970 |
| Mixed | Empirical | 0.6 | 4.04345 | 0.03435 | 1 | 0.63115 |
| Mixed | Uniform | 0.6 | 3.17985 | 0.07955 | 1 | 0.72755 |
| Heap | — | — | 2.54560 | 0.17065 | 1 | 0.82155 |

The qualitative comparisons are reproduced. These are separate Monte Carlo estimates, not exact identities or fits to real scoring behavior.

## 4. The data comparison

### 4.1 Data checks and summary

The supplied 2015–2025 records contain:

- **796 scores**, **81 judge-editions**, and **24 anonymous judges**;
- 14 groups with nine acts and 67 groups with ten;
- **270 tied pairs among 3519 within-group pairs**;
- mean tied pairs \(10/3\), median 3;
- mean distinct scores \(7.037037037\), median 7;
- three no-tie groups: \(3/81=0.037037037\).

No duplicate judge-year-order or judge-year-act keys were found. Orders are consecutive within groups, and the act attached to each year/order agrees across judges.

The pooled histogram, for scores 80 through 99 respectively, is:
```text
1 1 2 5 5 14 16 31 49 86 96 88 85 97 83 58 43 24 9 3
```
Consequently,
\[
\sum_i\widehat p_i^2
=\frac{14407}{158404}
=0.09095098608620994,
\]
\[
m_{\rm eff}
=\frac{158404}{14407}
=10.99493301867148.
\]

The first-act mean is **90.456790123**, with quartiles **89, 90, 93**. The all-score mean is **91.488693467**.

The histogram is concentrated in the middle, but not literally unimodal: the counts at 90–93 are \(96,88,85,97\).

### 4.2 Observed tied pairs by judge-edition

The identifiers below are anonymous and used only to distinguish records.

| Year | Acts per group | Total tied pairs | Anonymous judge: tied pairs |
|---|---:|---:|---|
| 2015 | 9 | 24 | J03:3, J04:3, J05:2, J07:2, J09:4, J12:3, J15:4, J20:2, J21:1 |
| 2016 | 9 | 13 | J02:3, J08:2, J13:2, J17:2, J21:4 |
| 2017 | 10 | 28 | J02:8, J08:5, J10:7, J13:2, J17:1, J19:2, J21:3 |
| 2018 | 10 | 20 | J02:3, J06:2, J09:4, J13:4, J16:2, J17:0, J21:5 |
| 2019 | 10 | 28 | J02:7, J06:2, J09:6, J13:6, J16:1, J17:1, J21:5 |
| 2020 | 10 | 36 | J02:10, J06:7, J09:5, J13:7, J16:3, J17:1, J21:3 |
| 2021 | 10 | 22 | J02:2, J06:3, J09:4, J13:3, J16:5, J17:1, J21:4 |
| 2022 | 10 | 18 | J06:4, J08:4, J09:1, J16:3, J17:0, J21:3, J23:3 |
| 2023 | 10 | 23 | J01:2, J06:7, J08:4, J09:0, J17:2, J21:5, J23:3 |
| 2024 | 10 | 30 | J01:8, J05:3, J06:5, J08:1, J11:3, J18:2, J20:2, J21:3, J22:3 |
| 2025 | 10 | 28 | J01:6, J05:5, J06:3, J08:1, J11:2, J14:2, J18:2, J21:4, J24:3 |

### 4.3 Corrected, matched predictions

For a training histogram \(c_i\) of size \(N\), the ordinary plug-in concentration is
\[
\widehat\theta=\sum_i(c_i/N)^2.
\]
Under i.i.d. sampling from a common distribution with concentration \(\theta\),
\[
\mathbb E\widehat\theta=\theta+\frac{1-\theta}{N}.
\]
The unbiased collision estimator is
\[
\widehat\theta_U
=\frac{\sum_i c_i(c_i-1)}{N(N-1)}.
\]
It is also exactly the collision probability for two draws without replacement from the training multiset.

Applying this correction gives:

| Training source | Covered groups | Matched observed mean ties | Ordinary plug-in | Corrected benchmark |
|---|---:|---:|---:|---:|
| All scores pooled | 81 | 3.333333333 | 3.951315062 | 3.901638170 |
| Same year, other judges | 81 | 3.333333333 | 4.646924297 | 4.014930022 |
| Same judge, other years | 71 | 3.352112676 | 5.129755766 | 3.954640816 |

The last comparison covers **701 scores in 71 groups**, not all 81 groups. Ten judge-editions have no other year available. The draft’s single observed row conceals this difference.

The corrected same-judge prediction is substantially smaller than 5.13. Its remaining descriptive gap is approximately \(3.95464-3.35211\), not \(5.13-3.33\).

For no ties, the corresponding formulas are
\[
\widehat P_{\rm plug}=\frac{n!e_n(c)}{N^n},
\qquad
\widehat P_U=\frac{e_n(c)}{\binom Nn}.
\]
The latter requires \(N\ge n\).

| Training source | Matched observed no-tie share | Plug-in prediction | Corrected prediction and coverage |
|---|---:|---:|---|
| Pooled | \(3/81=0.037037037\) | 0.006697023 | 0.007055342; 81 groups |
| Same year, other judges | \(3/81=0.037037037\) | 0.002462461 | 0.005227674; 81 groups |
| Same judge, other years | \(3/71=0.042253521\) | 0.002168692 | 0.004893086; 70 groups, observed \(3/70\) |

One target group has ten acts but only nine training observations from another year. Its collision prediction is valid; its without-replacement no-tie prediction is undefined. Sparse training sets also make these high-order no-tie estimates unstable.

### 4.4 Heterogeneity: the mixture inequality has the opposite direction

The suggestion that mixtures inflate \(\sum p_i^2\) reverses the relevant inequality. For common weights \(w_g\),
\[
\sum_g w_g\|p_g\|_2^2
-\left\|\sum_gw_gp_g\right\|_2^2
=
\sum_gw_g\|p_g-\bar p\|_2^2\ge0.
\]
Pooling therefore **reduces** concentration relative to the correspondingly weighted component average.

This does not make the original interpretation sound. Three separate issues remain:

1. **Finite-sample bias:** the ordinary squared-frequency plug-in is upward biased under i.i.d. sampling.
2. **Distribution mismatch:** different judges and years need not share the target distribution.
3. **Dependence:** same-year training scores include repeated assessments of the same acts. They are not independent observations from a common score law.

The finite-population corrections above are exact descriptive benchmarks. Calling them unbiased estimates of a target cardinal model additionally requires i.i.d. training data from that target distribution.

Fitting each judge-year separately does not supply an independent check. With \(T\) observed tied pairs in a cell,
\[
\binom n2\frac{\sum_i c_i(c_i-1)}{n(n-1)}=T.
\]
The corrected prediction then equals the observed statistic identically.

### 4.5 A defensible comparison and its limits

A useful alternative is a **conditional random-allocation reference**: retain each stratum’s score multiset and the actual group sizes, and randomly allocate scores among its judge-edition slots.

The exact expected totals are:

| Preserved stratum | Expected total ties | Expected mean ties |
|---|---:|---:|
| Entire pooled multiset | 316.032691761 | 3.901638170 |
| Separate year multisets | 326.427317138 | 4.029966878 |
| Separate judge multisets | 318.853512771 | 3.936463121 |
| Observed | 270 | 3.333333333 |

The last reference controls judge-specific marginal score use; the second controls year-specific marginal use. Neither permits unrestricted judge-by-year distributions.

The descriptive deficit survives these corrections. However, aggregate permutation significance would require joint exchangeability that shared acts do not justify. Per-judge marginal permutation tests followed by Bonferroni over 14 repeated judges give a Monte Carlo family \(p=0.0014\), using 9999 permutations. This permits dependence between judges but still assumes each judge’s scores are exchangeable across years. It tests that stationary reference, not adaptation or a psychological mechanism.

A fixed cardinal rule can produce fewer ties than an i.i.d. prediction without adapting at all—for example, if the sampled field contains one item from each of several bins and is then randomly ordered. The missing assumption is independent sampling, not necessarily a missing comparison-based scoring mechanism.

For Table 12.2, the appropriate observed comparison to \(n=10\) simulations is the **67 ten-act groups**:

| Quantity | \(n=10\) observations |
|---|---:|
| Mean ties | 3.477611940 |
| Median distinct scores | 7 |
| No-tie share | \(3/67=0.044776119\) |
| First/last-position tie shares | 0.537313433 / 0.582089552 |
| First-act mean score | 90.820895522 |
| All-score mean | 91.764179104 |

The pooled \(n=9,10\) row is not directly comparable without qualification.

## 5. Prior work

The following targeted literature check was conducted on **2026-12-19 JST**. It is not an exhaustive priority search, and no novelty claim is made.

**Unequal-probability birthdays and collisions.** Proposition 12.1 consists of classical occupancy identities and a standard majorization result. Relevant references include Joag-Dev–Proschan, *Birthday Problem with Unlike Probabilities* (1992), and Clevenson–Watkins, *Majorization and the Birthday Inequality* (1991). Publisher bibliographic records were verified; their complete primary texts were not available for inspection. [Joag-Dev–Proschan record](https://www.jstor.org/stable/2324542), [Clevenson–Watkins publisher issue](https://www.tandfonline.com/toc/umma20/64/3)

**Elementary symmetric functions.** Their Schur-concavity is standard; Marshall–Olkin–Arnold, *Inequalities: Theory of Majorization and Its Applications*, second edition, §3.F.1, is a suitable reference. The indexed proposition text was inspected, but the complete book PDF was not retrieved. The draft should present its smoothing argument as a self-contained proof of a standard fact. [Publisher book page](https://link.springer.com/book/10.1007/978-0-387-68276-1)

**Diagonal tree probability.** Dobrow–Fill identify the complete tree as the probability maximizer and establish the general-\(n\) exponential rate. Their Theorems 3–4 directly overlap the diagonal discussion. [Full primary text](https://people.carleton.edu/~rdobrow/Papers/multiway.pdf)

**Dubey–Geanakoplos.** *Grading exams: 100,99,98,… or A,B,C?* studies absolute grading, grading on a curve, and coarse partitions through effort and status incentives. The model definitions and Theorem 9 were inspected in the working paper. Its comparison does not establish the present online strict-order or top-\(K\) inequality. [Full working paper](https://cowles.yale.edu/sites/default/files/2022-08/d1710.pdf), [Published record](https://researchconnect.stonybrook.edu/en/publications/grading-exams-1009998-or-abc/)

**Moldovanu–Sela–Shi.** *Contests for Status* partitions final effort ranks into status categories to maximize expected effort. Its singleton optimal top category is relevant background, but is not a theorem about optimal quantile-bin masses or irrevocable online labels. The model and relevant theorem were inspected. [Author-hosted full text](https://tzin.bgu.ac.il/~anersela/Papers/WP/WP_Contests_for_Status.pdf)

**Harbaugh–Rasmusen.** *Coarse Grades: Informing the Public by Withholding Information* studies posterior mean-squared error with voluntary costly certification. Coarsening can increase participation. Its honors construction is related to finer top resolution, but neither its objective nor its information constraints match this manuscript. The published model and Proposition 2 were inspected. [Published article](https://www.rasmusen.org/published/Rasmusen-18-AEJMicro-Coarse-Grades.pdf)

**Task-specific quantization.** Misra–Goyal–Varshney, *Distributed Scalar Quantization for Computing: High-Resolution Analysis and Extensions*, gives maximum and median examples in which resolution depends on the downstream task. This is a closer technical analogy, although its loss is numerical estimation error rather than exact top-\(K\) recovery. [Primary arXiv text](https://arxiv.org/pdf/0811.3617)

These sources establish that collision identities, uniform birthday optimality, and the general principle of task-dependent coarse grading are not new. No exact prior match for the full Conjecture 12.3 or the present finite-bin top-\(K\) objective was established by this limited search; that is not evidence of novelty.

## 6. Wording and interpretation

The following changes are needed.

- **E7:** Replace the claim about real judges’ experience with a model statement: “We also consider a benchmark in which the population quality distribution is known.”
- **E13:** Replace “single-peaked” with “concentrated in the middle of the observed band.”
- **E19:** Give position-specific denominators. Position 10 has 67 observations, not 81; its naive Bernoulli standard error is about 0.06026. These naive errors do not account for shared acts or repeated judges.
- **E41 and E72:** Do not substitute \(m_{\rm eff}\) for the actual label count in the rank model. It matches one cardinal expectation; it does not turn a twenty-label rank problem into an eleven-label problem.
- **E52:** Remove the inference that the observed deficit points to comparison with earlier acts. The corrected comparisons remain descriptive and assumption-dependent.
- **E85:** Replace “for \(n\ge8\)” with the explicitly verified diagonal values, unless a separate all-\(n\) result is supplied.
- **E121:** Delete the identical-marginals assertion for the mixed rule.
- **E133:** State explicitly that the bin criterion assumes monotone quantization.
- **E153:** Replace the first-bin figure by 59.934%; 6.659% is the second bin.
- **B106 and B156:** Say “items arriving below the current provisional top \(K\).” Not every eventual non-qualifier receives the floor.
- **B112:** Label the C entries as separately optimized values, rather than implying that one policy simultaneously achieves both.
- **B127 and B156:** Restrict “every policy” and “C-optimal policy is worse” to the specified policies and conventions.
- **B9:** Describe the band as a data-selected illustrative parameter, not as an independently validated or prospectively fixed scale.

For E121, an exact counterexample occurs within the supplied empirical-histogram model at \(\sigma=0\). For an interior label \(i\), the mixed rule’s second-act marginal is
\[
q_i=p_i(1-p_i)+\frac12p_{i-1}^2+\frac12p_{i+1}^2.
\]
For score 90, whose neighboring counts are \(86,96,88\),
\[
p_{90}=\frac{24}{199}=0.120603015075,
\]
whereas
\[
q_{90}=\frac{37385}{316808}=0.118005227141.
\]
Thus even in this specific model, the first and second score distributions differ.

A suitable replacement for the data interpretation is:

> Under the specified i.i.d. plug-in benchmarks, the predicted mean number of tied pairs exceeds the observed mean. Finite-sample corrections reduce this difference, and comparisons using other years require matched coverage. These discrepancies do not identify a scoring mechanism: heterogeneity, shared-act dependence, and the sampling of the field remain relevant assumptions. Probabilities calculated from the empirical score histogram are model-based predictions, not observed top-\(K\) selection accuracies.

No real judge or contestant names are needed in either section.