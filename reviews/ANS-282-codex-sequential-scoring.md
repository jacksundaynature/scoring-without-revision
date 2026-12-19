# REQ-282 — Referee report and a further exact solution

## 1. Summary of verdicts

**Theorems 1–4 have correct probability formulas, with repairs needed in the proofs and one exception to the stated optimal-label set. I also prove the next case, \(n=h+3\), including all optimal first labels. Conjecture A remains unresolved in general.**

Here \(h=\lfloor\log_2(m+1)\rfloor\), and all line references refer to the supplied `notes.md`.

| Item | Verdict | Main finding |
|---|---|---|
| Theorem 1, lines 38–40 | **CORRECT** | The adversarial threshold is \(m\ge 2^n-1\). |
| \(V\le L\), line 35 | **GAP — repaired** | The information revealed by the relaxation must be specified chronologically. A product-potential proof below covers every adaptive, randomized strategy. |
| Theorem 2, lines 42–43 | **GAP — repaired** | Require \(m\ge1\). The displayed induction does not cover zero-sized child gaps. |
| Theorem 3, lines 45–49 | **GAP — repaired** | The value and optimal-label interval are correct for \(h\ge1\). The equality proof needs a threshold lemma for \(L\), zero-gap exclusions, and the \(h=1\) case. |
| Theorem 4, lines 114–147 | **GAP; one exceptional statement is WRONG** | The value is correct. At \((n,m)=(4,3)\), every first label is optimal. The arbitrary-tree counting argument also needs a sibling-pair parameter. A complete proof for all heights follows. |
| Proposition 4, \(m=n\), lines 52, 151–154 | **GAP — repaired; heap optimality is known** | \(V(n,n)=L(n,n)\) equals the maximum BST-shape probability. Dobrow–Fill’s Theorem 3 establishes heap optimality. |
| Monotonicity lemmas M1 and M2, lines 105–108 | **CORRECT** | Include the elementary boundary cases. |
| Lemma X, lines 109–111 | **CORRECT for a fixed qualifying split; GAP in unrestricted minimization** | Its sufficient condition can be sharpened to \(h(a)+h(b)\ge n-2\). It cannot automatically be applied to every split in a minimum. |
| Proposition 5, line 176 | **CORRECT under the stated information restriction** | The first score is constant for a deterministic rank-only policy. This does not imply that the final ranking contains no information about the first item. |
| Noisy simulations and qualitative interpretations, lines 166–184 | **NUMERICAL / HEURISTIC** | The implementation matches the described model. The Gaussian simulations were not independently reproduced; an exact noise-free regression was reproduced. |
| Conjecture A | **OPEN in general; further cases PROVED here** | Heap optimality and \(V=L\) hold for every \(n\le h+3\), and for every diagonal case \(n=m\). |
| Prior-work description, especially line 17 | **Needs correction** | Secretary ranking already includes \(m>n\), zero-inversion probability, and the BST construction. It is substantially closer than the notes suggest. |

The finite computations below are reported separately from the proofs. No novelty claim is made.

## 2. Gaps and repairs, with complete proofs

### 2.1 The adaptive model and an exact Bellman equation

Let \(R_k\in\{1,\ldots,k\}\) be the rank of the \(k\)-th arrival among the first \(k\) arrivals. The map from permutations to insertion-rank sequences
\[
(R_1,\ldots,R_n)
\]
is a bijection. Consequently these ranks are independent, with \(R_k\) uniform on \(\{1,\ldots,k\}\).

After a successful prefix, write the free-label gaps as
\[
G=(g_1,\ldots,g_d),
\]
where \(d=k+1\) after \(k\) assignments. Let \(W_r(G)\) be the best probability of surviving another \(r\) arrivals. Then
\[
W_0(G)=1,
\]
and
\[
W_r(G)=\frac1d\sum_{i=1}^d
 \max_{0\le a<g_i}
 W_{r-1}\!\left(G\setminus\{g_i\}\cup\{a,g_i-1-a\}\right),                 \tag{1}
\]
where the maximum over an empty set contributes zero.

The maximum is **inside** the sum because the next insertion rank is observed before its label is chosen.

Equation (1) covers the entire permitted strategy class:

* Past insertion ranks and past labels give no additional information about future insertion ranks.
* An inversion or tie is an absorbing failure.
* Backward induction therefore makes \(G\) and \(r\) sufficient state variables.
* Randomizing an action cannot improve a maximum of finitely many conditional expectations.
* Permuting the gaps leaves the value unchanged, by induction in (1).

Thus
\[
V(n,m)=W_n((m)),
\]
and the supremum is attained by a deterministic strategy. This is the recurrence used in my independent adaptive computation.

### 2.2 A rigorous relaxation proving \(V\le L\)

**Gap at line 35:** “\(V\le L\) is obvious.”

The timing of the extra information matters. Revealing an item’s final rank **before** assigning its label would give a different relaxation.

Use the following oracle instead. Each unresolved interval contains a known number \(q\) of future items and has \(g\) available labels. When its first item arrives:

1. Choose its label, splitting the labels into \(a\) and \(b=g-1-a\).
2. Only after this commitment, reveal how many of its remaining \(q-1\) items lie below it.
3. Continue recursively.

Conditional on the information already revealed, that number is uniform on
\(\{0,\ldots,q-1\}\). Conditional on the split sizes, the two internal relative permutations are independent and uniform; their interleaving supplies no information about either internal permutation.

Assign the current oracle state the potential
\[
\Phi=\prod_I L(q_I,g_I),
\]
over unresolved intervals. Set the potential to zero after failure.

When an interval \((q,g)\) is processed with split \((a,b)\), its conditional expected replacement factor is
\[
\frac1q\sum_{j=0}^{q-1}L(j,a)L(q-1-j,b)\le L(q,g).
\]
All other factors are unchanged. Hence \(\Phi\) is a supermartingale, regardless of dependence of the action on the complete observed history, other intervals, or independent random bits.

Initially \(\Phi=L(n,m)\). At termination it is the success indicator. Therefore
\[
\boxed{V(n,m)\le L(n,m).}                                               \tag{2}
\]

Choosing a maximizing split at every oracle decision gives equality for the oracle itself. This also establishes the intended interpretation of the recurrence for \(L\).

### 2.3 Elementary properties of \(L\)

The recurrence immediately gives
\[
0\le L(n,m)\le1,\qquad L(n,m)=0\quad(n>m).                              \tag{3}
\]
For the latter assertion, a nonzero summand would require
\(j\le a\) and \(n-1-j\le b\), hence \(n\le m\).

It also gives
\[
\boxed{L(n,m)=1\iff m\ge2^n-1.}                                        \tag{4}
\]
For necessity, when \(n\ge2\), an average of terms bounded by one can equal one only if both endpoint terms equal one. Induction therefore requires
\[
a,b\ge2^{n-1}-1.
\]
The case \(n=1\) is immediate. Sufficiency follows from the perfect-tree strategy.

This proves the threshold for \(L\) that line 49 uses without establishing it. The threshold for \(V\) alone would not imply (4).

Monotonicity in \(m\) follows by induction in the recurrence, increasing one child capacity. Monotonicity in \(n\) follows from the weighted-sum argument at lines 106–107, after division by the respective averaging factors; \(L(1,m)\le L(0,m)\) starts the induction.

Write
\[
\delta(j,x)=1-L(j,x),\qquad
A_N(x)=\sum_{j=0}^{N-1}\delta(j,x),
\]
and, for a proposed root split \(a+b=m-1\),
\[
\Delta_N(a,b)=
\sum_{j=0}^{N-1}\bigl[1-L(j,a)L(N-1-j,b)\bigr].
\]
Then
\[
N\delta(N,m)=\min_{a+b=m-1}\Delta_N(a,b).                               \tag{5}
\]

Expanding each summand proves
\[
\Delta_N(a,b)=A_N(a)+A_N(b)
-\sum_{j=0}^{N-1}\delta(j,a)\delta(N-1-j,b).                             \tag{6}
\]
In particular,
\[
\Delta_N(a,b)\ge A_N(a).
\]
Both factors in a cross term can be positive only if
\[
j\ge h(a)+1,\qquad N-1-j\ge h(b)+1.
\]
Consequently the sharpened sufficient condition is
\[
\boxed{h(a)+h(b)\ge N-2
\quad\Longrightarrow\quad
\Delta_N(a,b)=A_N(a)+A_N(b).}                                           \tag{7}
\]

**Gap at line 111:** the minimum can be replaced by a min-plus convolution only after excluding, or separately controlling, nonqualifying splits. Without that qualification the identity is false. For example,
\[
\min_{a+b=6}\bigl(A_7(a)+A_7(b)\bigr)=\frac{22}{3},
\qquad
7\delta(7,7)=\frac{62}{9}.
\]
These exact values are reproduced by `proof_audit.py`.

### 2.4 Theorem 1

**Lines 38–40: CORRECT.**

For the upper bound, follow a single gap. After a split of a gap of size \(g\), the smaller child has size \(g'\) satisfying
\[
g'+1\le\frac{g+1}{2}.
\]
After \(h=\lfloor\log_2(m+1)\rfloor\) such choices, its size is zero. An additional insertion in that gap fails.

For the lower bound, always split as evenly as possible. After \(k\) assignments, every remaining gap satisfies
\[
g+1\ge\left\lfloor\frac{m+1}{2^k}\right\rfloor.
\]
This follows inductively for the two new gaps and remains true for unchanged gaps. If \(k<h\), every gap is nonempty, so the next assignment is possible.

Every finite insertion-rank sequence is realized by a permutation. Thus the adversarial argument applies to arrival orders of the given ordered items.

The probability-one corollary follows because every permutation has positive probability. Randomization cannot change the threshold: if a randomized policy succeeded with probability one for every permutation, the intersection of those finitely many probability-one events would supply a deterministic successful policy.

### 2.5 Theorem 2

**Gap at line 43:** “By the induction hypothesis” is applied to child capacities that may be zero.

The qualification \(m\ge1\), supplied later at line 159, is essential. At \(m=0\), the asserted upper bounds for \(n=2,3\) are negative.

Here is a complete induction for \(m\ge1\). The cases \(n=0,1\) are immediate. Suppose \(n\ge2\).

If \(a,b\ge1\), keeping just the two endpoint failure terms gives
\[
\Delta_n(a,b)\ge\delta(n-1,a)+\delta(n-1,b)
\ge\frac{2^n-1-m}{(n-1)!}.
\]

If \(a=0<b\), the success probability for this root choice is
\(L(n-1,b)/n\). Since \(b=m-1\), induction gives
\[
n!\left(1-\frac{L(n-1,b)}n\right)
\ge(n-1)(n-1)!+2^{n-1}-m
\ge2^n-1-m.
\]
The last inequality uses
\[
k\,k!\ge2^k-1\qquad(k\ge1).
\]
For \(k\ge2\), it follows from \(k!\ge2^{k-1}\); the case \(k=1\) is equality. The case \(b=0<a\) is symmetric.

If \(a=b=0\), then \(m=1\) and success is impossible. The required inequality is
\[
n!\ge2^n-2\qquad(n\ge2).
\]
It holds at \(n=2\), and multiplication by \(n+1\) proves the induction step.

Taking the best root choice and using (2) establishes
\[
\boxed{V(n,m)\le L(n,m)\le
1-\frac{2^n-1-m}{n!}\qquad(m\ge1).}                                    \tag{8}
\]

The supplied `lean/UpperBound.lean` includes the missing zero-capacity cases. I inspected its source but did not recompile it.

### 2.6 Theorem 3 and its equality cases

Assume \(h\ge1\) and
\[
2^h-1\le m\le2^{h+1}-1,\qquad n=h+1.
\]

A tree containing every vertex through level \(h\), with the remaining vertices at level \(h+1\), fails on an \(n\)-vertex BST precisely when that BST is a path ending at a missing level-\(h+1\) position. There are \(2^{h+1}-1-m\) such positions. Each specified path shape has probability \(1/(h+1)!\). Thus (8) is attained.

For completeness, consider necessity of the stated root interval.

For \(h\ge2\), a zero child gap gives strict inequality in the zero-gap calculation above, since
\[
h\,h!>2^h-1.
\]
Hence an optimal root has positive child gaps. Equality in (8) requires every interior failure term to vanish. The terms with indices \(1\) and \(h-1\), together with (4), force
\[
a,b\ge2^{h-1}-1.
\]
Also, if either child exceeds \(2^h-1\), its linear failure lower bound is negative whereas its actual failure probability is nonnegative, making the bound strict. Therefore
\[
a,b\le2^h-1.
\]

Conversely, every split satisfying both bounds supports the construction just described. For \(h=1\), direct consideration of \(m=1,2,3\) gives the same interval.

Therefore
\[
\boxed{V(h+1,m)=L(h+1,m)
=1-\frac{2^{h+1}-1-m}{(h+1)!},}
\]
and the complete optimal-first-label set is
\[
\boxed{
\max(2^{h-1},m+1-2^h)
\le \ell\le
\min(2^h,m+1-2^{h-1}).
}
\]

This repairs the omitted equality details at line 49.

### 2.7 Theorem 4: statement corrections and line-by-line assessment

Let
\[
m=2^h-1+r,\qquad 0\le r<2^h,\qquad
C_h=\frac{(h+1)(h+2)}2-3.
\]
Define
\[
T_h(r)=(2^h-r)C_h+3\cdot2^h-2\left\lfloor\frac r2\right\rfloor.
\]

The correct value is
\[
\boxed{V(h+2,m)=L(h+2,m)=1-\frac{T_h(r)}{(h+2)!}.}                      \tag{9}
\]

Except at \(m=3\), the optimal first labels are exactly those whose gaps satisfy
\[
2^{h-1}-1\le a,b\le2^h-1
\]
and whose offsets
\[
x=a-(2^{h-1}-1),\qquad y=b-(2^{h-1}-1)
\]
are not both odd.

At \(m=3,n=4\), success is impossible, so **all three first labels are optimal**. The parenthetical parity formulation at line 118 also needs \(h\ge2\); the offset formulation handles \(h=1\).

| Lines | Verdict | Detail |
|---|---|---|
| 114–115 | **CORRECT** | The value formula is valid for every \(m\ge1\). |
| 116–119 | **WRONG without the stated exception** | At \(m=3\), the displayed set gives only label \(2\), whereas all labels are optimal. |
| 122–126 | **WRONG for arbitrary placements of the last-level vertices** | “The total is the formula above” requires maximizing the number of complete sibling pairs. |
| 127–129 | **CORRECT** | The expression for \(A(x)\), including its upper endpoint, follows from the preceding layers. |
| 130–132 | **CORRECT** | The cross terms vanish, and the floor-function equality condition is correct. |
| 133–134 | **GAP** | The formula for the other child presupposes its range. Separate this case from splits with a small child. |
| 135–142 | **GAP — repaired below** | The three lower bounds are correct. The additivity condition and the algebraic comparison need to be made explicit. |
| 143–144 | **CORRECT** | The displayed lower bound implies strict exclusion for all \(h\ge4\). |
| 145 | **CORRECT** | This handles the remaining zero-gap case. |
| 146–147 | **GAP — repaired below** | Supply complete case coverage and explicit finite base calculations. |

To correct the counting argument, let \(c\) be the number of complete sibling pairs among the \(r\) added vertices. For an arbitrary tree of the indicated form, the failure numerator is
\[
\boxed{(2^h-r)C_h+3\cdot2^h-2c.}                                       \tag{10}
\]
Indeed:

* The \(2^{h+1}\) paths of length \(h+2\) all fail.
* For each missing level-\(h+1\) position, adding a side leaf at level \(e=2,\ldots,h\) contributes weight \(h+3-e\). Their sum is \(C_h\).
* There are \(2^{h-1}-c\) unavailable terminal sibling forks, each of weight \(2\).

All weights here are in units of \(1/(h+2)!\). Equation (9) uses \(c=\lfloor r/2\rfloor\), which the heap attains.

For example, at \(h=3,r=2,m=9\), placing the two added vertices in different sibling pairs gives success \(9/20\); the heap gives \(7/15\). These are independently reproduced in `proof_audit.py`.

### 2.8 Complete proof of Theorem 4, including unbalanced splits

The proof is inductive in \(h\). The following base certificates cover \(h=1,2\). Each vector lists \(n!\) times the relaxed success probability with first lower gap
\(a=0,\ldots,\lfloor(m-1)/2\rfloor\); the other entries follow by reflection.

| \(n\) | \(m\) | Root-success numerators |
|---:|---:|---|
| 3 | 1 | \([0]\) |
| 3 | 2 | \([0]\) |
| 4 | 3 | \([0,0]\) |
| 4 | 4 | \([2,3]\) |
| 4 | 5 | \([3,8,6]\) |
| 4 | 6 | \([4,9,11]\) |

These entries are direct substitutions of Theorem 3 and (3) into the recurrence. They are also printed by `proof_audit.py`.

Now let \(h\ge3\), and put
\[
p=2^{h-1},\quad q=p/2,\quad
Z=p(C_h+3),\quad N=h+2.
\]
Scale all \(A_N\)-values by \((h+1)!\), writing
\[
F(a)=(h+1)!\,A_N(a).
\]

For \(0\le y\le p\), the preceding layers give
\[
f(y):=F(p-1+y)=Z-C_hy-2\left\lfloor\frac y2\right\rfloor.                \tag{11}
\]
For \(p\le y\le3p-1\), Theorem 3 gives
\[
f(y)=3p-y.                                                            \tag{12}
\]
The two formulas agree at \(y=p\).

**Central splits.** If \(a=p-1+x,b=p-1+y\), with \(x,y\in[0,p]\), then \(x+y=r\), and (7) applies. Hence
\[
(h+1)!\Delta_N(a,b)
=2Z-C_hr-2\left(\left\lfloor\frac x2\right\rfloor+
                 \left\lfloor\frac y2\right\rfloor\right)
\ge T_h(r).
\]
Equality holds exactly when \(x,y\) are not both odd.

**One child above the central interval, neither below it.** Write
\[
a=p-1+x,\qquad b=2p-1+t,\qquad t\ge1.
\]
Compare with the central split having offsets \(x+t,p\). Its sum is unchanged. Equations (11)–(12) give
\[
f(x)+f(p+t)-f(x+t)-f(p)\ge(C_h-1)t>0.
\]
Equation (7) applies to both splits. Thus this case is strictly worse.

**A moderately small child.** Suppose
\[
a=p-1-u,\qquad 1\le u\le q,
\]
so \(b=p-1+r+u\). The three lower bounds used in the notes yield
\[
\begin{aligned}
F(a)\ge{}&
h(h+1)(u+q)\\
&+(h+1)\left[uC_{h-2}+3q
       -2\left\lfloor\frac{q-u}{2}\right\rfloor\right]\\
\ge{}&Z+Ru,
\end{aligned}                                                        \tag{13}
\]
where
\[
R=(h+1)(h+C_{h-2})=(h+1)C_{h-1}.
\]
At \(u=0\), the expression in the first two lines equals \(Z\); increasing \(u\) adds at least \(R\) per unit.

The largest downward step of \(f\) is at most
\[
M=C_h+2.
\]
Moreover
\[
R-M=h(C_{h-1}-1)-3>0\qquad(h\ge3).
\]
The comparison with offsets \(0,r\) therefore gives
\[
F(a)+F(b)
\ge Z+f(r)+(R-M)u>T_h(r).
\]
Here \(Z+f(r)\ge T_h(r)\): this follows from the central case for \(r\le p\), and from the preceding above-interval case for \(r>p\).

Additivity is legitimate: \(h(a)=h-2\), \(h(b)\ge h-1\), so their sum is at least \(2h-3\ge N-2\).

**A still smaller child.** If \(a\le q-2\), use
\[
(h+1)!\Delta_N(a,b)\ge F(a)\ge F(q-1)\ge Z+Rq.
\]
For \(h\ge4\),
\[
R-2(C_h+3)=(h+1)(C_{h-2}-2)>0,
\]
so \(Rq>Z\). Since \(T_h(r)\le T_h(0)=2Z\), the split is strictly worse.

For \(h=3\), this remaining case is only \(a=0\). Then
\[
(h+1)!A_N(0)=24\cdot4=96>80=T_h(0).
\]

These cases exhaust all splits, up to reflection. Thus the minimum in (5) has the claimed value and equality set.

Finally, heap children attain every coefficient needed in each central root convolution, by induction and Theorem 3. The heap root has one offset equal to \(0\) or \(p\), hence attains equality. Therefore its success probability equals \(L\), and (2) proves (9) for \(V\) as well.

This is a proof for every height, not an extrapolation from the finite checks.

### 2.9 Proposition 5 and the simulation interpretations

**Line 176: CORRECT with its information assumptions.**

At the first arrival, the only observed relative rank is \(1\). A deterministic policy with fixed parameters therefore outputs a constant. If all \(J\) evaluators use the same policy, the total is \(J\ell_1\). With different fixed policies, it is \(\sum_j\ell_{1,j}\). If policy randomization is independent of strengths, the first score may be random but is still independent of the first strength.

The stronger interpretation must be avoided: later scores depend on comparisons with the first item, so the vector of final scores can contain information about its strength.

For example, with \(n=2,m=3\) and no noise, assign the first item label \(2\), and the second label \(1\) or \(3\) according to its relative rank. The first score is constant, yet the final scores identify the stronger item perfectly.

The code in `author_scripts/multijudge.py` correctly implements:

* independent Gaussian perception noise;
* policies using only perceived relative ranks;
* one orientation coin per evaluator per run for `heapmix`;
* uniform random ordering within equal-total groups, in the intended continuous-random-key model.

However:

* Lines 177–178 are interpretations or finite-simulation observations, not consequences of Proposition 5.
* No proof is supplied that winning probability is monotone in arrival position for every stated noise level.
* The Gaussian simulation uses floating-point arithmetic, so line 3’s blanket “all computations are exact rational calculations” must exclude this section.
* I did not independently reproduce the noisy Monte Carlo estimates. I did reproduce the full noise-free enumeration described in §4 below.

## 3. Further results, with complete proofs

### 3.1 Exact solution for \(n=h+3\)

This extends the two nontrivial layers in the notes.

Define, for \(h\ge2\),
\[
\alpha_h=
\frac{3h^4+26h^3+45h^2-74h-288}{24},
\qquad
\beta_h=(h-1)(h+6),
\]
and
\[
\psi(r)=2\left\lfloor\frac r4\right\rfloor+
        \mathbf1_{\{r\equiv3\pmod4\}}.
\]
Equivalently,
\[
\alpha_2=0,\qquad
\alpha_h-\alpha_{h-1}=(h+2)C_h\quad(h\ge3).
\]

Put
\[
E_h=\alpha_h+(h+2)(h+3)+\frac{\beta_h}{2}+6
\]
and
\[
D_h(r)=
2^hE_h-\alpha_hr-\beta_h\left\lfloor\frac r2\right\rfloor-12\psi(r).      \tag{14}
\]

**Theorem.** If \(h\ge2\) and \(m=2^h-1+r\), \(0\le r<2^h\), then
\[
\boxed{
V(h+3,m)=L(h+3,m)=1-\frac{D_h(r)}{(h+3)!}.
}                                                                    \tag{15}
\]
The heap attains this value.

For \(h\ge3\), all optimal first labels are characterized by
\[
\boxed{
\begin{gathered}
p-1\le a,b\le2p-1,\qquad p=2^{h-1},\\
a-(p-1)\equiv0\pmod4
\quad\text{or}\quad
b-(p-1)\equiv0\pmod4,
\end{gathered}}
                                                                         \tag{16}
\]
where the first label is \(a+1\).

For \(h=2\), the optimal-label sets at \(m=3,4,5,6\) are respectively
\[
\{1,2,3\},\quad\{1,2,3,4\},\quad\{2,4\},\quad\{3,4\}.
\]

#### Proof: base cases

The following complete root-score certificates establish the cases \(h=2,3\). As before, entries are \((h+3)!\) times success probabilities for lower gaps \(a=0,\ldots,\lfloor(m-1)/2\rfloor\).

| \(n\) | \(m\) | Root-success numerators |
|---:|---:|---|
| 5 | 3 | \([0,0]\) |
| 5 | 4 | \([0,0]\) |
| 5 | 5 | \([3,8,6]\) |
| 5 | 6 | \([8,15,20]\) |
| 6 | 7 | \([20,48,45,80]\) |
| 6 | 8 | \([40,75,88,115]\) |
| 6 | 9 | \([47,120,125,168,150]\) |
| 6 | 10 | \([56,132,180,215,203]\) |
| 6 | 11 | \([63,146,192,280,250,256]\) |
| 6 | 12 | \([72,158,206,292,315,303]\) |
| 6 | 13 | \([79,172,218,306,327,368,350]\) |
| 6 | 14 | \([88,184,232,318,341,380,415]\) |

These are finite arithmetic certificates: each entry is
\[
\sum_{j=0}^{n-1}\binom{n-1}{j}
 \bigl(j!L(j,a)\bigr)
 \bigl((n-1-j)!L(n-1-j,m-1-a)\bigr).                                   \tag{17}
\]
All child values follow from the preceding theorems, except \(L(5,5)\) and \(L(5,6)\), which are supplied by the preceding two rows. Thus the table can be checked without assuming the new theorem. `layer3_check.py` prints the same certificate.

The endpoint identity
\[
D_h(2^h)=2^h(h+2)(h+3)                                                \tag{18}
\]
agrees with Theorem 4 at the next perfect-tree size. We may therefore use the displayed formula at this endpoint during induction.

#### Proof: central intervals

Assume \(h\ge4\), with the result established at smaller heights. Set
\[
p=2^{h-1},\quad q=p/2,\quad N=h+3,\quad
F(a)=(h+2)!A_N(a),\quad Z=D_h(0)/2.
\]

Theorems 3–4 and the induction hypothesis give, for \(0\le y\le p\),
\[
f(y):=F(p-1+y)
=Z-\alpha_hy-\beta_h\left\lfloor\frac y2\right\rfloor-12\psi(y).          \tag{19}
\]
To verify the coefficients, use
\[
\alpha_h-\alpha_{h-1}=(h+2)C_h,\qquad
\beta_h-\beta_{h-1}=2(h+2),
\]
and
\[
E_h-E_{h-1}=(h+2)(C_h+3).
\]
The endpoint follows from (18).

For \(p\le y\le3p-1\), Theorems 3–4 instead give
\[
f(y)=(3p-y)C_{h+1}+6p
      -2\left\lfloor\frac{y-p}{2}\right\rfloor.                         \tag{20}
\]
Equations (19)–(20) agree at \(y=p\).

For central root offsets \(x,y\), cross terms vanish by (7). Define
\[
G(r)=\beta_h\left\lfloor\frac r2\right\rfloor+12\psi(r).
\]
Then
\[
F(a)+F(b)-D_h(r)=G(x+y)-G(x)-G(y).
\]

The right-hand side depends only on \(x,y\pmod4\). It is zero if either residue is zero. For the six unordered pairs of nonzero residues, it is:

| Residues | Difference |
|---|---:|
| \(1,1\) | \(\beta_h\) |
| \(1,2\) | \(12\) |
| \(1,3\) | \(\beta_h+12\) |
| \(2,2\) | \(24\) |
| \(2,3\) | \(12\) |
| \(3,3\) | \(\beta_h\) |

Every entry is positive. This proves the central lower bound and exactly the equality condition (16).

#### Proof: exclusion of a large child

Suppose neither child is below \(p-1\), but one exceeds \(2p-1\). Write
\[
a=p-1+x,\qquad b=2p-1+t,\qquad t\ge1.
\]
Compare with central offsets \(x+t,p\).

The improvement obtained by decreasing a central offset by \(t\) is at least \(\alpha_ht\), whereas the loss from increasing \(p\) to \(p+t\) in (20) is at most \((C_{h+1}+1)t\). Therefore
\[
f(x)+f(p+t)-f(x+t)-f(p)
\ge(\alpha_h-C_{h+1}-1)t>0.                                          \tag{21}
\]
The strict inequality holds at \(h=3\), and its left-hand coefficient increases with \(h\), because its successive increment is
\[
(h+3)(C_{h+1}-1)>0.
\]
Additivity follows from (7). This excludes the case.

#### Proof: exclusion of a moderately small child

Let
\[
a=p-1-u,\qquad1\le u\le q,\qquad b=p-1+r+u.
\]
Using the exact deficits at orders \(h-1,h,h+1\), and monotonicity for order \(h+2\), gives
\[
\begin{aligned}
F(a)\ge{}&
(h+2)(h+1)h\,u\\
&+(h+2)(h+1)
 \left[uC_{h-2}+3q-2\left\lfloor\frac{q-u}{2}\right\rfloor\right]\\
&+(h+2)D_{h-2}(q-u)+D_{h-1}(0).
\end{aligned}                                                        \tag{22}
\]
At \(u=0\), this expression equals \(Z\). Since the floor and \(\psi\) terms are nondecreasing,
\[
F(a)\ge Z+R_hu,
\]
where
\[
R_h=(h+2)\left[h(h+1)+(h+1)C_{h-2}+\alpha_{h-2}\right].                 \tag{23}
\]

The largest downward step of \(f\), across both formulas, is at most
\[
M_h=\alpha_h+\beta_h+12.
\]
For all \(h\ge4\), \(R_h>M_h\). An explicit positive-coefficient identity proves this: setting \(x=h-4\),
\[
24(R_h-M_h)
=1464+5558x+3199x^2+739x^3+77x^4+3x^5>0.                              \tag{24}
\]

Consequently
\[
F(a)+F(b)
\ge Z+f(r)+(R_h-M_h)u>D_h(r).
\]
As before, \(Z+f(r)\ge D_h(r)\) follows from the central case when \(r\le p\), and from (21) when \(r>p\).

Here (7) applies because
\[
h(a)+h(b)\ge2h-3\ge h+1=N-2.
\]

#### Proof: exclusion of a still smaller child

If \(a\le q-2\), then
\[
(h+2)!\Delta_N(a,b)\ge F(a)\ge F(q-1)\ge Z+R_hq.
\]
For \(h\ge5\), this exceeds \(2Z=D_h(0)\), hence exceeds \(D_h(r)\).

Indeed, \(Z=pE_h=2qE_h\), and, with \(x=h-5\),
\[
24(R_h-2E_h)
=2760+9950x+4975x^2+991x^3+89x^4+3x^5>0.                              \tag{25}
\]

At \(h=4\), the remaining capacities are \(a=0,1,2\). Since \(L(j,a)=0\) for \(j>a\),
\[
F(a)\ge4\cdot6!=2880>2720=D_4(0).
\]

This exhausts all root splits.

Finally, the heap has one central offset equal to \(0\) or \(p\). For \(h\ge3\), \(p\) is divisible by four, so it satisfies (16). Its children attain all needed coefficients by induction and the earlier layers. Thus the heap attains \(L\), and (2) proves (15) for adaptive strategies. ∎

For example, the new theorem gives
\[
V(9,101)=L(9,101)=\frac{24719}{25920}.
\]

### 3.2 What this proves about Conjecture A

Combining the results gives the following **proved** statement:
\[
\boxed{
P(\mathrm{BST}_n\subseteq H_m)=V(n,m)=L(n,m)
\quad\text{whenever }n\le h(m)+3.
}                                                                    \tag{26}
\]
For \(m=1,2\), the extra cases beyond Theorem 4 are immediate from \(n>m\).

The full assertions remain distinct:

* **Heap assertion:** \(H_m\) attains \(L(n,m)\) for every \(n,m\).
* **Relaxation assertion:** \(V(n,m)=L(n,m)\) for every \(n,m\).

The first implies the second. No converse has been established here.

The coefficientwise inequality in line 63 would prove the heap assertion: induct on the number of available labels, substitute the heap polynomials for the child optima, and maximize each coefficient of their product. Conversely, simultaneous optimality among fixed trees implies that product inequality by comparing the heap with a root having heap children of sizes \(a,b\).

The present theorem proves the corresponding coefficient comparisons through degree \(h(m)+2\) in those root products. It does not prove every coefficient, every case \(n\le2h\), or arbitrary horizons for capacities close to a perfect-tree size.

### 3.3 The diagonal \(m=n\)

By (3), the only nonzero term in the recurrence for \(L(n,n)\), for a split \(a+b=n-1\), is \(j=a\). Hence
\[
L(n,n)=\max_{a+b=n-1}\frac{L(a,a)L(b,b)}n.                              \tag{27}
\]

For a fixed ordered binary tree \(T\), root-rank conditioning proves
\[
P(\mathrm{BST}_{|T|}=T)
=\frac1{|T|}P(\mathrm{BST}_{|T_L|}=T_L)
             P(\mathrm{BST}_{|T_R|}=T_R)
=\frac1{\prod_{v\in T}|T_v|}.                                         \tag{28}
\]
Its maximum obeys precisely (27). A fixed-tree labeling policy attains that probability, since inclusion between two trees of the same size is equality. Together with (2), this proves
\[
\boxed{
V(n,n)=L(n,n)=\frac1{\min_{|T|=n}\prod_v|T_v|}.
}                                                                    \tag{29}
\]

Heap optimality in this minimization is known: **Dobrow and Fill, “Multiway Trees of Maximum and Minimum Probability under the Random Permutation Model,” Theorem 3**, specialized to binary trees. Their definition of the complete tree is the last-level-left-packed heap shape. I read the theorem, its definition, and its proof in §3 of the [author-hosted paper](https://people.carleton.edu/~rdobrow/Papers/multiway.pdf). It proves uniqueness after recursively normalizing child order.

Thus, for every \(n\), the diagonal optimum is attained by the heap, with first labels exactly
\[
s+1,\quad t+1
\]
for its two child sizes. “Unique” must be understood up to independent left/right exchanges at vertices, not merely a single global reflection.

A further consequence is that, for any fixed \(m\), a first label optimal for **every** horizon must be one of these two heap labels: apply the requirement at \(n=m\). This proves necessity, without proving that the intersection over all horizons is nonempty.

## 4. Computations: ranges, values, and commands

All programs and logs named here are in the working folder. The independent probability computations use integer counts and `fractions.Fraction`; no author module is imported.

### 4.1 Adaptive optimization

Command:
```text
nice -n 15 python3 independent_check.py --adaptive 32 --N 32 --M 260 > independent_check_32_260.log
```

The adaptive calculation implements (1), storing the integer number of successful future insertion-rank sequences. Its probability denominator is
\[
d(d+1)\cdots(d+r-1).
\]

Output included:
```text
L versus heap: 32 260 mismatches []
Theorem 4 exception 4 3 (Fraction(0, 1), (1, 2, 3)) (Fraction(0, 1), (2,))
adaptive cases 560 cache CacheInfo(hits=8217513, misses=1094254, maxsize=None, currsize=1094254)
maxrss_bytes 334086144
```

The 560 adaptive cases are
\[
1\le m\le32,\qquad1\le n\le m+1.
\]
The program also checks the complete first-label sets in Theorems 3–4 and the intersection of optimal first-label sets over all \(1\le n\le m\). The only reported theorem-set exception is \((4,3)\).

### 4.2 Independent relaxation/heap comparison

Command:
```text
nice -n 15 python3 independent_check.py --adaptive 0 --N 200 --M 200 > independent_check_200.log
```

Output:
```text
L versus heap: 200 200 mismatches []
```

Thus the independent exact calculation verifies
\[
U(n,m)=L(n,m)\qquad(0\le n,m\le200).
\]
This is numerical verification in a finite range, not a general proof.

Selected exact output:

| \(n\) | \(m\) | \(L(n,m)=U(n,m)\) |
|---:|---:|---:|
| 4 | 7 | \(2/3\) |
| 5 | 7 | \(1/3\) |
| 4 | 5 | \(1/3\) |
| 6 | 7 | \(1/9\) |
| 10 | 10 | \(1/1080\) |
| 10 | 15 | \(22/315\) |
| 10 | 21 | \(14951/75600\) |
| 10 | 31 | \(27523/56700\) |
| 10 | 41 | \(537883/907200\) |
| 10 | 51 | \(159617/226800\) |
| 10 | 63 | \(9497/11340\) |
| 10 | 101 | \(332299/362880\) |
| 10 | 127 | \(5497/5670\) |

### 4.3 New layer and proof arithmetic

Commands:
```text
python3 explore_layer.py > explore_layer.log
nice -n 15 python3 layer3_check.py > layer3_check.log
python3 proof_audit.py > proof_audit.log
```

Relevant output:
```text
layer3 checks 508 value mismatches [] set mismatches []
all L=H rectangle 0<=n<=12 0<=m<=510 True
new proof moderate-gap lower-bound checks 64
polynomial and endpoint identities checked through h=100
all audit assertions passed
```

The 508 layer checks cover \(3\le m\le510\), with \(n=h(m)+3\). Both the value and, for \(h\ge3\), the complete root equality set were checked.

The threshold output also reproduces line 68:
```text
n=10 threshold 1/2 minimum m 33
n=10 threshold 9/10 minimum m 94
n=10 threshold 99/100 minimum m 224
```

The proof of the new theorem uses the displayed identities (24)–(25), valid algebraically for all relevant \(h\). Checking them through \(h=100\) is an additional arithmetic regression check, not the justification for their general validity.

### 4.4 Exact noise-free enumeration

Command:
```text
nice -n 15 python3 exact_position_check.py 10 21 > exact_position_10_21_low.log
```

This independently enumerates all insertion-rank sequences, implementing the heap-low policy and the stated smaller-block tie rule.

Output:
```text
orders 3628800 success count 717648 probability 14951/75600
strict best counts by best position [331644, 357280, 357280, 357284, 357554, 356012, 352687, 347927, 342055, 335312] conditional denominator 362880
strict best overall 699007/725760
tie involvement counts by position [424474, 423290, 706102, 970659, 1173869, 1331772, 1460294, 1570321, 1669021, 1761128] denominator 3628800
```

This reproduces the heap-low success probability and the main noise-free position statistics in lines 76–78. It also illustrates why “almost monotone” must not be replaced by “monotone”: the first tie-involvement count exceeds the second.

The other position tables, objective-B tables, quantile-rule enumeration, and noisy Monte Carlo estimates were not independently recomputed. They should retain their stated computational status.

Computations ran sequentially. The operating system rejected the requested `nice` priority adjustment, while the commands themselves proceeded and completed; no permission bypass was used. No Lean process was run.

## 5. Prior work

Searches were conducted on **2026-12-19 JST**. The following distinguishes material actually read from inaccessible or merely indexed material.

### 5.1 The diagonal extremal theorem is already available

The precise reference is:

Robert P. Dobrow and James Allen Fill, **“Multiway Trees of Maximum and Minimum Probability under the Random Permutation Model,”** *Combinatorics, Probability and Computing* **5** (1996), 351–371, DOI [10.1017/S096354830000211X](https://doi.org/10.1017/S096354830000211X).

Theorem 1 gives the shape-probability product, and Theorem 3 establishes the complete-tree maximizer. The relevant definition and proof were read in the [author-hosted full text](https://people.carleton.edu/~rdobrow/Papers/multiway.pdf).

The suspected 1984 paper is by **Hosam Mahmoud and Boris Pittel**, *SIAM Journal on Algebraic Discrete Methods* **5** (1984), 69–81. Its publisher abstract concerns insertion-depth and comparison-count asymptotics. I did not obtain its full text and do not use it as the reference for the finite extremal theorem. [Publisher record](https://epubs.siam.org/doi/abs/10.1137/0605010).

The denominator sequence in (29) is also recorded as [OEIS A132862](https://oeis.org/A132862), including its interpretation as the product of subtree sizes of a complete binary tree.

### 5.2 Secretary ranking is the closest verified formulation

Sepehr Assadi, Eric Balkanski, and Renato Paes Leme, **“Secretary Ranking with Minimal Inversions.”**

I read the model, introduction, and §4 of the [full preprint](https://arxiv.org/pdf/1811.06444). It uses random arrival, relative-comparison information, irrevocable placement, and a general number \(m\) of positions. Its principal objective is expected inversions, but its sparse case explicitly studies zero inversions with high probability using a complete binary tree and random-BST height.

Therefore line 17’s description “label count \(=n\), asymptotic only” is too narrow, and the tree construction should be attributed to this earlier work. The preprint’s displayed worst-case threshold is not used in the proofs above.

I did not find in the portions read an exact characterization of \(V(n,m)\), the coefficientwise heap inequality, or the optimal-first-label sets obtained here. [Paper record](https://arxiv.org/abs/1811.06444).

### 5.3 Related problems have different objectives or information

* **Online list labeling:** the standard objective is the number of moves or relabelings needed to maintain sorted order. This differs from maximizing the probability of perfect order with zero changes. I checked the definition in [Bender et al., “Online List Labeling: Breaking the \(\log^2n\) Barrier”](https://arxiv.org/abs/2203.02763).
* **Random-order online sorting:** the checked formulation minimizes adjacent numerical differences after irrevocable placement. This is a different loss and uses numerical inputs. [Platanos–Tolias, “Online Sorting with Our Eyes Wide Shut”](https://arxiv.org/abs/2607.17289).
* **Sequential evaluation:** Wang–Pananjady studies a rating model and correction of rankings inferred from its scores. It is relevant to the relative-rank score \(r/(t+1)\), but does not establish optimality for the finite-label success objective here. I read the model and relevant inference discussion in [“Modeling and Correcting Bias in Sequential Evaluation”](https://arxiv.org/pdf/2205.01607).
* **The Chewi–Yang citation needs a version qualifier:** the original title is recorded by [DBLP](https://dblp.dagstuhl.de/rec/journals/corr/abs-1806-06766.html), but the current arXiv version is titled [“Matching Observations to Distributions: Efficient Estimation via Sparsified Hungarian Algorithm”](https://arxiv.org/abs/1806.06766). I could not retrieve the original-version full text.

### 5.4 Search coverage and limitations

Search terms included:

* “irrevocable labeling random probability”;
* “online labeling random order”;
* “no relabeling random labeling”;
* “secretary ranking probability optimal zero inversions”;
* “binary search tree containment optimal probability”;
* the exact titles of the two extremal-tree papers;
* the diagonal denominator sequence.

I also made targeted indexed searches of `the-omega-institute/trureturing` and Left to Solve’s GitHub pull requests for secretary-ranking, labeling, and relevant tree terminology. Those searches produced no relevant result; they were not exhaustive repository or PR audits.

The 1984 full text, original-version absolute-ranking paper, and PDF screenshot requests were unavailable through the web tool. The accessible Dobrow–Fill text suffices for the precise diagonal reference.

These searches do **not** establish that the general conjecture is new or absent from the literature.

## 6. What I would try next

1. **Extend the deficit induction to \(n=h+4\).** The new proof suggests deriving the next exact heap deficit, identifying its residue-dependent marginal gains, and repeating the explicit exclusion of unbalanced splits. The main issue is controlling cross terms at the smaller induction heights.

2. **Investigate the coefficientwise inequality directly.** A transformation increasing every coefficient would settle the full conjecture. The diagonal product-minimization theorem alone does not supply that transformation.

3. **Strengthen the bibliography around sparse secretary ranking.** Its BST construction is directly relevant. A focused search of citing papers is more promising than treating this solely as a list-labeling problem.

4. **Revise the notes before further formalization.** Add the oracle timing, zero-gap cases, \(m=3\) exception, sibling-pair parameter, and restrictions on min-plus minimization. Keep noisy empirical observations separate from proved statements.

The general equality \(V=L\) and simultaneous heap optimality remain open in this report. The completed additional result is the exact solution, with all first-label equality cases, for \(n=h+3\).