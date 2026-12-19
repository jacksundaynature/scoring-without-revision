# Scoring without revision: order-preserving integer labels for items arriving in random order

2026-12-19 (version 1)

> **Status.** Version 1, 2026-12-19. Written by AI systems (Anthropic Claude; refereed by OpenAI Codex, which also contributed Theorem 4′ and several proof repairs; see "Verification"). **No human has verified any proof or computation.** The only human contribution is the check of two column headers of the data against a broadcast recording (§8.5 (a)). Statements about novelty mean only that we found nothing equivalent in the literature we searched (listed in §9). Every result carries one of these labels:
> **[proved]** a proof is given here;
> **[Lean]** also machine-checked in Lean 4 / Mathlib, with no `sorry` and only the standard axioms `propext`, `Classical.choice`, `Quot.sound`;
> **[computed]** verified by exact rational computation over the stated range;
> **[conjecture]**.
> The models are mathematical models. They make no claim about how any real judge behaves.

## Abstract

A judge sees $n$ performances one at a time, in uniformly random order. Right after each performance the judge must give it an integer score from a scale of $m$ values, and a score can never be changed. The judge sees only how the new performance ranks against the ones already seen. How should the judge score so that the final scores reproduce the true order with no ties and no inversions?

We first reduce the problem to binary trees. A strategy that ignores the global history is a binary tree $T$ with $m$ nodes, and it succeeds exactly when the random binary search tree (BST) built from the $n$ items embeds in $T$.

This tree construction goes back to the sparse case of *secretary ranking* (Assadi, Balkanski and Paes Leme), which gives asymptotic bounds. We study the exact finite optimisation.

Results:

- **Worst case [proved, Lean; essentially known].** Against an adversarial order, strict order can be guaranteed iff $m\ge2^n-1$.
- **Universal upper bound [proved, Lean].** For every adaptive strategy and $m\ge1$, the success probability is at most $1-(2^n-1-m)/n!$.
- **Exact optima at the first three non-trivial sizes [proved].** For $h=\lfloor\log_2(m+1)\rfloor$, the optimum is known in closed form at $n=h+1$, $h+2$ and $h+3$, together with the complete sets of optimal first scores. The case $n=h+3$ is due to the referee (OpenAI Codex).
  - In these cases a *heap-shaped* tree is optimal, and adaptive play gains nothing over a clairvoyant bound.
  - The same holds on the diagonal $m=n$, where heap optimality is a theorem of Dobrow and Fill.
- **Computation [computed].** For all $n\le m\le150$ and for $n\le16$, $m\le260$, the heap is optimal.
  - The only first scores that can be optimal for every $n$ sit at a power of two from one end of the scale, not in the middle. Necessity is proved for every $m$.
- **Conjecture A** says that the heap is optimal for all $n$ and $m$.

Two variations change the picture.

- If the goal is instead the fewest tied pairs, the optimal first score is central.
- If there are several judges with independent perception noise, each following a deterministic strategy, the first performer's own total is a constant (Proposition 5). Simulations show a resulting effect of position in the running order.

---

## 1. Introduction

In many contests a panel scores each act immediately after it appears and cannot revise the score later. Examples are televised comedy contests such as the M-1 Grand Prix in Japan, figure skating, gymnastics and music competitions. The running order is often drawn by lot. A judge who wants the scores to reflect the ranking of the acts therefore faces an online problem:

- the scale is finite (integers, in practice a narrow band of a 0–100 scale);
- scores are irrevocable;
- future acts may fall anywhere relative to the ones already seen.

If the first act gets a score near the top and a later act is better still, the room above may run out. The result is then a tie, or worse, an inversion.

This is the "no relabelling" extreme of *online list labelling* (order maintenance): items arriving online receive integer labels whose order must match the order of the items. In the classical problem, relabelling is allowed and its cost is minimised. Here relabelling is forbidden, and we ask for the probability, over a uniformly random arrival order, that the labelling is strictly order-preserving.

We stress that this is a model. We do not claim that actual judges follow (or should follow) any of the strategies below. Section 8.5 reports descriptive statistics of the scores of one real contest; it describes the inputs of the model and does not test it.

**Main messages.**

1. With $m$ labels and an adversarial order, $\lfloor\log_2(m+1)\rfloor$ items can be kept in order: 6 on a 0–100 scale, 4 on a band of 21 values. Random order helps a lot, but not completely. For 10 acts the best achievable probability of a fully correct order is about $0.198$ on 21 values and $0.916$ on 101 values (Table 1).
2. When the goal is a fully correct order, the first score that is optimal for every $n$ is *not* the middle of the scale. Up to mirror symmetry it leaves exactly $2^k-1$ free values on one side: labels 38 or 64 on a 101-value scale, 8 or 14 on 21 values. This is proved to be necessary for every $m$, and sufficiency is computed. The corresponding policy is the "heap" tree used for array-embedded heaps.
3. With several judges, a deterministic first score cannot depend on what the judges perceive, so the first act's own total is a constant. In simulations the first position is then strongly affected, in a direction that matches whether the first score sits below or above the centre.

---

## 2. The model and the reduction to binary trees

**Model.** There are $n$ items with distinct true values, presented in a uniformly random order. Labels are the integers $\{1,\dots,m\}$. When the $k$-th item arrives, the judge knows the relative order of the $k$ items seen so far and nothing else. The judge assigns a label, which is final.

- **Objective A** (main): the probability that all labels are strictly increasing in the true values. We write $V(n,m)$ for the optimum over all adaptive strategies.
- **Objective B** (§7): never invert, and minimise the expected number of tied pairs.

**Gaps.** After $k$ items, the $m-k$ unused labels form $k+1$ gaps, possibly empty, between consecutive used labels. By exchangeability, the next item falls into each gap with probability $1/(k+1)$, independently of the past. In objective A, falling into an empty gap is a failure. Choosing a label inside a gap of $g$ free labels splits it into gaps of $a$ and $g-1-a$ free labels.

**Trees.** A strategy whose choice inside a gap depends only on that gap's own history is a binary tree $T$ with $m$ nodes. The root is the first label; the left and right subtrees are the strategies inside the two gaps. Under such a strategy, success means exactly that the shape of the random BST of the $n$ items is a rooted, left/right-preserving subtree of $T$. Put
$$F_T(z)=\sum_{n\ge0}\Pr[\mathrm{BST}_n\subseteq T]\,z^n .$$
The rank of the root is uniform and the two sides are again random BSTs. Hence
$$F_\varnothing=1,\qquad F_T'=F_{T_{\mathrm{left}}}\,F_{T_{\mathrm{right}}}.$$
For the perfect tree of height $h$ this is the classical recursion $y_h'=y_{h-1}^2$ for the height of a random BST. So $V(n,2^h-1)\ge\Pr[\text{height}(\mathrm{BST}_n)\le h]$.

**Clairvoyant bound.** Define
$$L(n,m)=\max_{0\le a<m}\frac1n\sum_{j=0}^{n-1}L(j,a)\,L(n-1-j,\,m-1-a),\qquad L(0,m)=1 .$$
Write $\delta=1-L$ for the failure probability.

**Proposition 2.1 ($V\le L$) [proved].** *The argument is due to the referee (see "Verification").* "Telling the judge the gap counts" must be made precise in time. Consider an oracle game in which each unresolved interval carries a known number $q$ of future items and $g$ free labels. When the first of its items arrives, the judge commits to a split $(a,b)$. Only then is the number of the remaining $q-1$ items below it revealed; given everything revealed so far, it is uniform on $\{0,\dots,q-1\}$, and the two sides are independent uniform sub-problems.

The potential $\Phi=\prod_I L(q_I,g_I)$ (set to $0$ after a failure) is a supermartingale whatever the judge does, including adaptive and randomised play: processing $(q,g)$ with split $(a,b)$ replaces the factor $L(q,g)$ by a quantity of conditional mean $\frac1q\sum_j L(j,a)L(q-1-j,b)\le L(q,g)$. Initially $\Phi=L(n,m)$, and at the end $\Phi$ is the success indicator. A real judge is an oracle player who ignores the extra information, so $V\le L$.

**Lemma 2.2 (threshold for $L$) [proved].** $L(n,m)=1$ iff $m\ge 2^n-1$; moreover $L(n,m)=0$ for $n>m$.
For $n\ge2$, an average of terms bounded by $1$ equals $1$ only if both endpoint terms do, which forces $a,b\ge 2^{n-1}-1$; induct. Sufficiency: the perfect tree.

**Lemma M1 [proved].** $L(n+1,m)\le L(n,m)$.
*Proof.* Fix $a$. Let $T'_j=L(j,a)L(n-j,b)$ and $T_i=L(i,a)L(n-1-i,b)$. By induction $T'_j\le T_j$ for $j<n$ and $T'_j\le T_{j-1}$ for $j>0$. Splitting $\sum_j T'_j$ with weights $(n-j)/n$ and $j/n$ gives $\sum_j T'_j\le\frac{n+1}{n}\sum_i T_i$. $\square$

**Lemma M2 [proved].** $L(n,m+1)\ge L(n,m)$: an extra label can simply be left unused.

**Lemma X (cross terms) [proved].** Let $h(x)=\lfloor\log_2(x+1)\rfloor$, $A_n(x)=\sum_{j<n}\delta(j,x)$ and
$$\Delta_n(a,b)=\sum_{j<n}\bigl[1-L(j,a)L(n-1-j,b)\bigr],\qquad a+b=m-1,$$
so that $n\,\delta(n,m)=\min_{a+b=m-1}\Delta_n(a,b)$. Expanding $1-xy=(1-x)+(1-y)-(1-x)(1-y)$ gives
$$\Delta_n(a,b)=A_n(a)+A_n(b)-\sum_{j<n}\delta(j,a)\,\delta(n-1-j,b).$$
Hence $\Delta_n(a,b)\ge A_n(a)$. Since $\delta(j,x)>0$ forces $j\ge h(x)+1$ (Lemma 2.2), every cross term vanishes when
$$h(a)+h(b)\ge n-2,$$
and then $\Delta_n(a,b)=A_n(a)+A_n(b)$. This condition is the referee's sharpening of our original $h(a)+h(b)\ge n-1$.

*Caution.* The identity holds split by split. Replacing the whole minimum by the min-plus convolution $\min_{a+b=m-1}\{A_n(a)+A_n(b)\}$ is valid only after the non-qualifying splits have been excluded or bounded separately. Without that step it is false: for $n=m=7$ the convolution is $22/3$, while $7\,\delta(7,7)=62/9$.

---

## 3. Worst case

**Theorem 1 [proved, Lean; essentially known].** Against an adversarial arrival order, the judge can keep strict order for $n$ items iff $n\le\lfloor\log_2(m+1)\rfloor$, i.e. iff $m\ge 2^n-1$. Consequently $V(n,m)=1$ iff $n\le\lfloor\log_2(m+1)\rfloor$. A randomised judge cannot do better: a policy that succeeds with probability one on each of the finitely many orders can be derandomised.

This threshold is essentially folklore. Assadi, Balkanski and Paes Leme [ABP, §1.1 and §4] build a complete binary tree in the same way. Their text states the threshold as $m=2^{n+1}-1$, using a tree "of height $n$" with $2^{n+1}-1$ nodes, and says that every smaller $m$ forces mistakes with positive probability. Read literally, that is off by one level: $n=1$ already works with $m=1$. Theorem 1 gives the exact value $2^n-1$.

*Proof.*
- ($\le$) The adversary keeps sending items into the smaller of the two gaps just created. The tracked gap $g_k$ satisfies $g_k+1\le (g_{k-1}+1)/2$, so $g_h=0$ for $h=\lfloor\log_2(m+1)\rfloor$.
- ($\ge$) The midpoint strategy keeps every gap at $g+1\ge\lfloor (m+1)/2^k\rfloor$ after $k$ items.
- In random order every relative-rank sequence has positive probability, which gives the consequence. $\square$

*Formalisation* (`../../lean/WorstCase.lean`). The game state is the multiset of gap sizes. `Win s (n+1)` says: for every gap size $g\in s$ chosen by the adversary there is $a<g$ with `Win (a ::ₘ (g-1-a) ::ₘ s.erase g) n`. Proved statements:

- `win_iff : Win s n ↔ ∀ g ∈ s, n ≤ Nat.log 2 (g+1)`
- `worst_case : Win {m} n ↔ n ≤ Nat.log 2 (m+1)`

Examples: 6 items on a 101-value scale, 4 on 21 values.

---

## 4. A universal upper bound

**Theorem 2 [proved, Lean].** For $m\ge1$ and all $n$,
$$V(n,m)\le L(n,m)\le 1-\frac{2^n-1-m}{n!}.$$

*Proof.* Induction on $n$, for $m\ge1$.

- If $a,b\ge1$, keep only the terms $j=0$ and $j=n-1$ of $\Delta_n(a,b)$:
  $$\delta(n,m)\ge\frac1n\bigl[\delta(n-1,a)+\delta(n-1,b)\bigr]\ge\frac{2^n-1-m}{n!}.$$
- If $a=0<b$, every term with $j\ge1$ is a certain failure, so the success probability of this split is $L(n-1,b)/n$. The induction hypothesis then needs $k\,k!\ge 2^k-1$.
- The case $b=0<a$ is symmetric.
- If $a=b=0$, then $m=1$ and success is impossible; this needs $n!\ge 2^n-2$.

An earlier version of these notes omitted the zero-gap cases. The referee supplied them, and they were already present in the Lean proof. $\square$

The hypothesis $m\ge1$ is needed: for $(n,m)=(2,0)$ and $(3,0)$ the right-hand side is negative. *Formalisation* (`../../lean/UpperBound.lean`): `L` is defined by well-founded recursion into `ℚ`, and the proved statement is `L_upper : 1 ≤ m → L n m ≤ 1 - (2^n - 1 - m)/n!`. A sanity check `#eval` reproduces $L(4,7)=2/3$, $L(5,7)=1/3$, $L(4,5)=1/3$ and $L(6,7)=1/9$. The modelling step $V\le L$ (the probabilistic semantics of adaptive strategies) is not formalised.

---

## 5. Exact optima at $n=h+1$ and $n=h+2$

Throughout, $h=\lfloor\log_2(m+1)\rfloor$, so $2^h-1\le m\le 2^{h+1}-1$.

**Theorem 3 [proved].**
$$V(h+1,m)=L(h+1,m)=1-\frac{2^{h+1}-1-m}{(h+1)!}.$$
A first label is optimal iff both gaps lie in $[2^{h-1}-1,\,2^h-1]$, i.e.
$$\max(2^{h-1},\,m+1-2^h)\ \le\ \text{label}\ \le\ \min(2^h,\,m+1-2^{h-1}).$$

*Proof.*

- *Upper bound.* This is Theorem 2.
- *Attainment.* Take a tree that contains the perfect tree of height $h$ and puts its remaining nodes at depth $h+1$. An $(h+1)$-node BST fails to embed in it only if it is a path to a missing depth-$(h+1)$ position, and each such path has probability $1/(h+1)!$.
- *Only these labels are optimal.*
  - For $h\ge2$ a zero gap is strictly worse, since $h\,h!>2^h-1$.
  - Equality forces the interior terms to vanish. By Lemma 2.2 this gives $a,b\ge2^{h-1}-1$.
  - A child larger than $2^h-1$ makes the linear bound strict.
  - The case $h=1$ ($m=1,2,3$) is checked directly.

The details of the equality case were completed following the referee's report. $\square$

**Theorem 4 [proved].** Let $r=m-(2^h-1)\in[0,2^h-1]$ and $C_h=\tfrac{(h+1)(h+2)}2-3$. Then
$$1-V(h+2,m)=1-L(h+2,m)=\frac{T_h(r)}{(h+2)!},\qquad T_h(r)=(2^h-r)\,C_h+3\cdot2^h-2\lfloor r/2\rfloor .$$
The value is attained by the heap tree.

For $m\ne3$, the optimal first splits $(a,b)$ are exactly those with $2^{h-1}-1\le a,b\le 2^h-1$ such that the offsets $a-2^{h-1}+1$ and $b-2^{h-1}+1$ are not both odd. At $(n,m)=(4,3)$ success is impossible, so every first label is optimal. This exception was pointed out by the referee; our earlier statement missed it.

Among trees that contain the perfect tree of height $h$ and put $r$ further nodes at depth $h+1$, the failure numerator is $(2^h-r)C_h+3\cdot2^h-2c$, where $c$ is the number of *complete sibling pairs* at depth $h+1$. The heap attains $c=\lfloor r/2\rfloor$. Our earlier counting omitted the parameter $c$. For example, at $h=3$ and $r=2$ (so $n=5$, $m=9$), placing the two added nodes in different sibling pairs gives success $9/20$, against $7/15$ for the heap; we recomputed both values.

*Proof.* Strong induction on $m$, using Theorem 3 and Lemmas M1, M2, X and 2.2. A complete case analysis, including the unbalanced splits and finite base certificates for $h\le2$, is given in the referee's report. We rechecked its inequalities mechanically for all $r$ and $a$ with $h\le11$. Outline:

1. For $2^{h-1}-1\le x\le 2^h-1$ with $r_x=x-2^{h-1}+1$:
   $$(h+1)!\,A(x)=(2^{h-1}-r_x)C_h+3\cdot2^{h-1}-2\lfloor r_x/2\rfloor ,$$
   using $h+1+C_{h-1}=C_h$.
2. *Balanced splits.* Lemma X applies, and the floor terms give the parity condition.
3. *$a\ge 2^h$.* The difference is at least $tC_h-1>0$.
4. *$2^{h-2}-1\le a\le 2^{h-1}-2$.* Bound $\delta(h+1,a)\ge\delta(h+1,2^{h-1}-1)$ by Lemma M2. The constant terms cancel exactly, leaving a margin of at least $uK-1>0$, where $u=2^{h-1}-1-a\ge1$ and $K\ge8$.
5. *Smaller $a$, and $a=0$.* Direct bounds suffice for $h\ge4$; the cases $h\le3$ follow from finite certificates. $\square$

**Theorem 4′ ($n=h+3$) [proved by the referee (OpenAI Codex); recomputed by us and by the coordinating agent; our line-by-line review found no error].** For $h\ge2$ put
$$\alpha_h=\frac{3h^4+26h^3+45h^2-74h-288}{24},\qquad \beta_h=(h-1)(h+6),\qquad \psi(r)=2\lfloor r/4\rfloor+\mathbf 1[r\equiv3\ (\mathrm{mod}\ 4)].$$
Equivalently $\alpha_2=0$ and $\alpha_h-\alpha_{h-1}=(h+2)C_h$. Put $E_h=\alpha_h+(h+2)(h+3)+\beta_h/2+6$ and
$$D_h(r)=2^hE_h-\alpha_h r-\beta_h\lfloor r/2\rfloor-12\,\psi(r).$$
Then, for $m=2^h-1+r$ with $0\le r<2^h$,
$$V(h+3,m)=L(h+3,m)=1-\frac{D_h(r)}{(h+3)!},$$
and the heap attains it.

For $h\ge3$ the optimal first splits are exactly those with $p-1\le a,b\le 2p-1$ (where $p=2^{h-1}$) such that $a-(p-1)\equiv0$ or $b-(p-1)\equiv0 \pmod 4$. For $h=2$ the optimal label sets at $m=3,4,5,6$ are $\{1,2,3\}$, $\{1,2,3,4\}$, $\{2,4\}$ and $\{3,4\}$.

The proof follows the same pattern as Theorem 4:

- central splits: the excess over $D_h(r)$ is $G(x+y)-G(x)-G(y)$ with $G(r)=\beta_h\lfloor r/2\rfloor+12\psi(r)$, which depends only on the residues of the offsets mod 4 and is positive unless one residue is $0$;
- a child above the central window loses at least $(\alpha_h-C_{h+1}-1)t$;
- smaller children are excluded by polynomial identities in $h$ with positive coefficients;
- finite certificates cover $h=2,3$.

Example: $V(9,101)=24719/25920$.

**Corollary [proved].** For every $m$ and every $n\le h(m)+3$, the heap is optimal and $V(n,m)=L(n,m)$. Conjecture A therefore holds in these layers.

**Example ($m=101$, a 0–100 scale).** Here $h=6$.

- At $n=7$ the optimal first labels form the interval $[38,64]$, i.e. scores 37–63 on 0–100.
- At $n=8$ they are the even labels $38,40,\dots,64$.
- At $n=9$ (Theorem 4′) the condition becomes $a\equiv3$ or $a\equiv1 \pmod 4$, so the set is again the even labels $38,\dots,64$.
- At $n=10$ [computed] the set shrinks to $\{38,40,46,48,54,56,62,64\}$.
- Only the two heap labels, 38 and 64, are optimal for every $n$ (§6).

---

## 6. Conjecture A and the computational evidence

**Heap split.** A gap of $g$ free labels is split into $(s,t)$ with
$$H=\lfloor\log_2(g+1)\rfloor,\qquad s=\max(2^{H-1}-1,\;g-2^H),\qquad t=g-1-s .$$
These are exactly the subtree sizes of the array-embedded (heap-shaped) binary tree $H_g$. One side is always a perfect size $2^j-1$. In label terms, the first label lies at a power of two from one end of the scale.

**Theorem 5 [computed; exact rational arithmetic].** The success probability of the heap tree equals the clairvoyant bound, $P_{H_m}(n)=L(n,m)$, on the following ranges:

- by us: all $n\le m\le 150$, and all $n\le16$ with $m\le260$;
- independently by the referee: all $0\le n,m\le200$, and $n\le12$ with $m\le510$.

Hence on these ranges:

1. the heap strategy is optimal;
2. $V=L$, so adaptivity and even knowledge of the future gap counts do not help;
3. for $m\le100$, the first labels that are optimal for *every* $n$ are exactly the two heap labels (mirror images).

In particular this covers the cases relevant to contests with ten finalists: $n=10$ with $m\le31$, and $n=10$ with $m=101$ (Table 1).

**Table 1.** Optimal $V(10,m)$ (exact):

| $m$ | 10 | 11 | 13 | 15 | 16 | 21 | 26 | 31 | 41 | 51 | 101 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $V$ | 1/1080 | 1/189 | 116/4725 | 22/315 | 1861/22400 | 14951/75600 | 590719/1814400 | 27523/56700 | 0.5929 | 0.7038 | 332299/362880 ≈ 0.9157 |

Further values: $V(9,101)=24719/25920$ and $V(8,101)=3293/3360$. The smallest $m$ with $V(10,m)\ge 1/2,\,0.9,\,0.99$ is $33,\ 94,\ 224$ respectively.

**Conjecture A.** For all $n,m$, the heap tree maximises $\Pr[\mathrm{BST}_n\subseteq T]$ over binary trees with $m$ nodes, simultaneously for every $n$. Equivalently, with $P_g=F_{H_g}$, we have $P_aP_b\le P_sP_t$ coefficientwise whenever $a+b=g-1$. In particular $V=L$ everywhere.

*Remarks.*

- Theorems 3, 4 and 4′ prove Conjecture A for all $n\le h(m)+3$.
- The diagonal $m=n$ is also proved; see Proposition 6.1 below.

**Proposition 6.1 ($m=n$) [proved; heap optimality is known].** The proof of the formula is the referee's.
$$V(n,n)=L(n,n)=\frac1{\min_{|T|=n}\prod_{v}|T_v|}.$$
The argument:

- By Lemma 2.2, only the term $j=a$ survives, so $L(n,n)=\max_{a+b=n-1}L(a,a)L(b,b)/n$.
- This is exactly the recursion for $\max_T\Pr[\mathrm{BST}_n=T]=\max_T\prod_v|T_v|^{-1}$.
- A fixed tree of size $n$ attains it.

That the heap shape minimises $\prod_v|T_v|$, uniquely up to independent left/right exchanges at the vertices, is Theorem 3 of Dobrow and Fill (CPC 5 (1996) 351–371), specialised to binary trees. That theorem was read by the referee; we have not read it ourselves. The minimal products $1,2,3,8,15,36,63,192,405,1080,\dots$ form OEIS A132862 (as reported by the referee). Our own check: the heap split is the unique optimal split for every $n\le1500$.

*Consequence [proved].* For every $m$, a first label that is optimal for every horizon $n$ must be one of the two heap labels: apply the requirement at $n=m$. This proves the necessity half of Theorem 5(3) for all $m$. That the two heap labels are indeed optimal for every $n$ remains part of Conjecture A.
- Balance alone is not enough. For $g=12$ the complete-tree split $(5,6)$ has the same depth profile as $(4,7)$, yet it loses for some $n$. Within a dyadic window, $\log P_g$ behaves convexly; across powers of two it behaves concavely.
- Lemma X suggests attacking the splits with $h(a)+h(b)\ge n-2$ through a discrete convexity property of $A_n$. Proposition 6 makes this precise for balanced splits; this covers $(10,101)$.

**Proposition 6 (reduction to dyadic endpoint inequalities) [proved].** Fix $n$ and $m$ with $h=h(m)$ and $n\le 2h$. Assume the heap tree attains $L(j,x)$ for all $j<n$ and $x<m$ (induction hypothesis), and put $A_n(x)=\sum_{j<n}\delta(j,x)$. On the window
$$x=2^{h-1}-1+r,\qquad 0\le r\le W:=2^{h-1},$$
write $\varphi(r)=A_n(x)$ and suppose
$$\text{(C1)}\quad \varphi(r_1)+\varphi(r_2)\ge\varphi(0)+\varphi(r_1+r_2)\qquad (r_1+r_2\le W),$$
$$\text{(C2)}\quad \varphi(r_1)+\varphi(r_2)\ge\varphi(W)+\varphi(r_1+r_2-W)\qquad (r_1+r_2\ge W).$$
Then, among *balanced* first splits (both gaps in the window), the heap split is optimal, and its value is $\frac1n\{A_n(s)+A_n(t)\}$.

*Proof.* For balanced splits $h(a)+h(b)\ge 2h-2\ge n-2$, so by Lemma X (applied split by split) $\Delta_n(a,b)=A_n(a)+A_n(b)$. The heap split has $r_s=0$ or $r_t=W$, and (C1)/(C2) say that moving to that endpoint does not increase the sum. $\square$

The statement concerns balanced splits only. It does not claim that the overall minimum equals the min-plus convolution; see the caution after Lemma X.

- (C1) and (C2) hold **[computed]** for all $n\le16$ and all windows up to $x\le255$: 181,008 inequalities, no violation (`dyadic_test.py`).
- At $n=h+2$, $\varphi$ is affine minus $2\lfloor r/2\rfloor$, and (C1)/(C2) reduce to the superadditivity of $\lfloor\cdot/2\rfloor$. This is the mechanism behind Theorem 4.
- Unbalanced splits still need a separate argument, as in steps 4–5 of the proof of Theorem 4.
- At $n=h+3$ the residue structure mod 4 in Theorem 4′ plays the same role.
- The 0–100 case $(n,m)=(10,101)$ satisfies $n\le 2h=12$, so it is inside the scope of Proposition 6. The narrow-band cases $(10,m\le31)$ are not ($2h\le8$), and there they rest on Theorem 5 alone.

---

## 7. Fewest ties

Under objective B (no inversions, minimise expected tied pairs) we solve the exact dynamic programme. The state is the sequence of free gaps and tied blocks.

| $(n,m)$ | (4,7) | (5,7) | (6,10) | (7,12) | (8,15) | (8,21) | (9,21) | (10,21) |
|---|---|---|---|---|---|---|---|---|
| min E[tied pairs] | 1/3 | 19/20 | 911/720 | 169/105 | 4297/2880 | 4231/4032 | 3275/2016 | 603137/259200 ≈ 2.327 |
| optimal first label | 4 | 4 | 5, 6 | 6, 7 | 8 | 11 | 11 | 11 |

Here the optimal first label is central, unlike under objective A. The "right" first score therefore depends on what the judge is trying to protect.

**Exact position effects for one judge** ($n=10$, $m=21$; all $10!$ orders enumerated). Tie rule for the heap strategies: an item falling into an empty gap joins the neighbouring block of smaller size. The heap strategy with the smaller gap below (the first act scored low, leaving room above) is called *heap-low*.

| position $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| P(in a tie), heap-low | .117 | .117 | .195 | .267 | .323 | .367 | .402 | .433 | .460 | .485 |
| P(in a tie), fewest-ties | .152 | .230 | .252 | .245 | .279 | .332 | .375 | .419 | .455 | .485 |
| P(best is uniquely top \| best at $k$), heap-low | .914 | .985 | .985 | .985 | .985 | .981 | .972 | .959 | .943 | .924 |
| same, heap-high | .914 | .914 | .914 | .920 | .903 | .876 | .844 | .809 | .774 | .739 |
| same, fewest-ties | .793 | .820 | .920 | .933 | .941 | .943 | .956 | .954 | .941 | .924 |

The two heap orientations have the same objective-A value. Overall, the best act ends uniquely on top with probability 0.963 (heap-low), 0.861 (heap-high) and 0.912 (fewest-ties). These numbers depend on the tie rule.

---

## 8. Several judges

**Model.** Each contest draws true strengths $\theta_i\sim N(0,1)$ i.i.d., in a uniformly random running order. Judge $j$ perceives $\theta_i+\sigma\varepsilon_{ij}$, with $\varepsilon$ i.i.d. $N(0,1)$, and labels online with one of the strategies above. The total is the sum over $J$ judges, and ties in the total are broken uniformly at random.

**Proposition 5 [proved].** If every judge uses a deterministic strategy that depends only on perceived relative ranks, the first act's own label does not depend on perception. Its total, $\sum_j\ell_{1,j}$ (equal to $J\ell_1$ when the judges share a policy), is therefore a constant. If the judges randomise independently of the strengths, the first act's total is random but independent of its strength.

This statement is about the first act's *own total* only. The final score vector can still carry information about the first act's strength, because later acts are scored by comparison with it. For example, with $n=2$, $m=3$ and no noise, label the first act $2$ and the second act $1$ or $3$; the final scores then identify the stronger act exactly.

**Simulation.** Monte Carlo with $J=7$, $n=10$, $m=21$, seed 7. $N=200{,}000$ contests for the heap strategies and $N=40{,}000$ for fewest-ties. Binomial standard errors are about $\pm0.001$ for the first table, and $\pm0.002$–$0.008$ for the second, which conditions on about $N/10$ contests. With $\sigma=0$ and $J=1$ the simulation reproduces the exact enumeration of §7 within one to two standard errors.

*heap-mix* means each judge picks one of the two heap orientations by a fair coin.

P(the act appearing $k$-th finishes in the top 3); with no position effect this would be $0.3$:

| strategy | $\sigma$ | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| heap-low | 0.3 | .250 | .297 | .304 | .311 | .310 | .311 | .308 | .305 | .303 | .302 |
| heap-low | 1 | .172 | .300 | .308 | .319 | .319 | .320 | .318 | .315 | .315 | .314 |
| heap-high | 1 | .341 | .269 | .302 | .308 | .303 | .300 | .298 | .294 | .293 | .292 |
| heap-mix | 1 | .249 | .285 | .308 | .315 | .312 | .308 | .307 | .308 | .305 | .303 |
| fewest-ties | 1 | .262 | .296 | .314 | .325 | .317 | .311 | .306 | .301 | .293 | .275 |

P(the truly best act wins | it appears $k$-th):

| strategy | $\sigma$ | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| heap-low | 0.3 | .586 | .797 | .845 | .876 | .892 | .901 | .905 | .906 | .909 | .905 |
| heap-low | 1 | .265 | .572 | .638 | .681 | .696 | .700 | .708 | .710 | .719 | .714 |
| heap-high | 1 | .539 | .535 | .645 | .682 | .688 | .679 | .680 | .675 | .679 | .670 |
| fewest-ties | 1 | .440 | .578 | .689 | .720 | .728 | .685 | .693 | .686 | .679 | .617 |

*Observations from these simulations (not theorems):*

- Within the model, the first position is strongly affected.
- The direction matches the location of the constant first score: scoring the first act low (leaving room above) goes with a penalty for it, and scoring it high with an advantage. Proposition 5 explains why the first act's own total cannot respond to its strength. It does not by itself prove the size or sign of these effects.
- With heap-low, the best act's win probability is lowest at $k=1$ and roughly increasing afterwards, though not monotone in every row. With heap-high and fewest-ties it peaks in the middle positions.
- On a 101-value scale with $\sigma=0.3$ (heap-low), the best act's win probability is 0.634 at $k=1$ and 0.914 at $k=10$.

These are properties of the model, not observations about any contest. The simulations use floating-point random numbers; they are the only non-exact computations in this paper.

### 8.5 Data: the M-1 Grand Prix finals, 2001–2025

This section reports descriptive statistics from real scores. They are the quantities the model of §2 takes as input. They do **not** validate the model: the judges' strategies are unobserved, the label range is not fixed in advance, and there are only 21 contests. Where the data and the model point the same way, we say so and no more. All numbers below are copied from the program outputs listed under *Reproducibility* at the end of this section.

#### (a) Data

**Scope.** The M-1 Grand Prix is an annual manzai (stand-up comedy duo) contest. In the first round of the final, each act performs once, in an order fixed by lot, and each judge gives it an integer score out of 100 right after the performance. Scores are not revised later. The three acts with the highest totals advance to a final round (two acts in 2001). We use every final held so far: 2001–2010 and 2015–2025, 21 contests in all. There was no contest in 2011–2014. The 2026 final had not yet been held when the data were collected (19 December 2026).

| period | acts per final | judges | first-round cells |
|---|---|---|---|
| 2001 | 10 | 7 judges + 3 audience venues | 100 |
| 2002–2010 | 9 | 7 | 63 per year |
| 2015 | 9 | 9 | 81 |
| 2016 | 9 | 5 | 45 |
| 2017–2023 | 10 | 7 | 70 per year |
| 2024–2025 | 10 | 9 | 90 per year |

In total there are 199 acts and 1,463 first-round score cells. In 2001 the official total also included three audience venues, each contributing a score from 0 to 100 (100 spectators with one point each). The tables in (b) and (c) exclude these three columns, leaving 151 judge-years and 1,433 judge cells. The data also contain the 446 final-round vote cells (one vote per judge per year).

**Sources and cross-checking.** The primary source is the Japanese Wikipedia: the main article on the contest for 2001–2010, and one article per contest from 2015 on. Revision ids are recorded in `../../data/sources.md`. The second source is the archive of the official contest website. For 2021 the official page shows scores only as images, so we used a news article that lists every judge's scores instead (ORICON NEWS, <https://www.oricon.co.jp/news/2218321/full/>). On the official pages for 2022–2025, judges' names are rendered from CSS sprite images, and we read these images by eye. We parsed both sources by program and compared them cell by cell.

- **Scores:** 1,443 cells compared, 36 disagreeing. All 36 come from two cases in which the score columns are identical but two adjacent column headers are swapped: 2001 (18 cells) and 2006 (18 cells). In both cases a broadcast recording was checked by a person for one act (19 December 2026): the seating order and the score shown match the Wikipedia assignment, so the official archive's headers are transposed. For 2006, two personal blog posts written on the day of the broadcast and the day after also agree with the Wikipedia assignment. The data use the Wikipedia assignment. In any case, none of the analyses below depend on which judge is which, except the judge-by-judge robustness lists in `../../outputs/data/summary.md`.
- **Totals:** for all 199 acts, the sum of judges' scores equals the published total in both sources.
- **Final-round votes:** these agree judge by judge in every year. For 2021 the comparison rests on a single article (Owarai Natalie, <https://natalie.mu/owarai/news/458406>).
- **Advancement:** the official rule reproduces the set of acts that advanced in all 21 years. The rule is: highest total wins; on equal totals, the act scored higher by more judges ranks higher.
- **Weak points:** the 2021 final-round votes rest on one article, and the 2022–2025 judge names come from images read by eye.
- **A non-independent repository:** the repository <https://github.com/shinjimatsumiya/m1-order-effect> (2017–2025) agrees in all 670 overlapping cells. It was itself transcribed from Wikipedia and the official site, so this is a transcription check, not an independent source. It carries no license, so we used it only for comparison.

**Reproducibility.** `../../scripts/data/run_all.sh` re-runs the whole chain from the saved raw files: parsing, cross-checking, consistency checks, analysis, summaries and independent re-computations. All rank comparisons use integer or rational arithmetic.

#### (b) What the model takes as input

For each judge-year we record the scores actually used:

- the **used range** $m=\max-\min+1$;
- the number of distinct scores;
- the number of tied pairs;
- the tie structure (the sizes of the groups of equal scores).

In the model, $m$ is the number of available labels, fixed before the first act. **In the data, $m$ is the range that turned out to be used, not a range fixed in advance.** It is the range of the realised labels, so it is selected by the outcome. In particular, a judge who gives all $n$ acts different scores must have used $m\ge n$. Comparisons of $L(n,m)$ with observed ties are therefore only indicative.

| quantity (151 judge-years) | min | Q1 | median | Q3 | max |
|---|---|---|---|---|---|
| used range $m$ | 4 | 9 | 11 | 16 | 31 |
| distinct scores | 3 | 6 | 7 | 8 | 10 |
| tied pairs | 0 | 1 | 3 | 4 | 16 |
| lowest score | 50 | 80 | 85 | 88 | 93 |
| highest score | 75 | 94 | 95 | 97 | 100 |

The used range has narrowed over time, while the median number of distinct scores has not changed:

| period | judge-years | median $m$ | $m$ quartiles | range of $m$ | median distinct | median tied pairs | judge-years with no tie |
|---|---|---|---|---|---|---|---|
| 2001–2010 | 70 | 16 | 12 / 16 / 20 | 8–31 | 7 | 2 | 9 |
| 2015–2019 | 35 | 10 | 7 / 10 / 12 | 6–17 | 7 | 3 | 1 |
| 2020–2025 | 46 | 9 | 7 / 9 / 10 | 4–12 | 7 | 3 | 2 |

The most frequent tie structures are 2-2 (36 judge-years), a single tied pair (26), 2-2-2 (25), 3-2-2 (13), no tie (12) and 3-2 (12).

**Comparison with Theorem 1.** The largest used range is 31, giving $h(31)=\lfloor\log_2 32\rfloor=5$. So even the widest range in the data guarantees strict order for at most 5 acts, against 9 or 10 in the contest. The distribution of $h(m)$ over the 151 judge-years is: $h=2$: 8, $h=3$: 94, $h=4$: 47, $h=5$: 2. In 48 judge-years $m<n$, so ties were unavoidable by the pigeonhole principle, and $L(n,m)=0$.

**$L(n,m)$ per judge-year.** We evaluated the clairvoyant bound $L(n,m)$ of §2 at each judge-year's $n$ and used range $m$. We recomputed it independently, reproducing $L(10,21)=14951/75600$ and $L(10,15)=22/315$. $L$ bounds the success probability of every strategy; by Theorem 5 it equals the optimum $V(n,m)$ throughout the range met here.

- Across the 151 judge-years: minimum 0, Q1 0, median 0.0113, Q3 0.1701, maximum 0.6168.
- By period, the median is 0.1701 (2001–2010), 0.0025 (2015–2019) and 0 (2020–2025).
- The sum of $L$ is 13.11 (12.24, 0.80 and 0.065 by period). If every judge-year were independent and played optimally with its used range, this sum would bound the expected number of tie-free judge-years. The observed numbers are 12 overall (9, 1 and 2 by period).

Under the selection effect noted above, this is a statement about orders of magnitude only. Two of the tie-free judge-years occurred at $L<0.006$.

#### (c) Running position

The running order was drawn by lot in every year. In 2002–2016, however, the act that won the same-day repechage was always placed last (position 9), so position 9 in those years mixes a position effect with a selection effect. Position 10 exists only in 2001 and 2017–2025 (74 judge cells).

For every judge cell we record three things:

- (a′) the act's position within that judge's *final* range, $(s-\min)/(\max-\min)\in[0,1]$;
- (b′) whether the score equals that judge's score for some earlier act;
- (c′) whether the score falls outside the range $[\min,\max]$ the judge had used so far.

For (b′) we also give the exact expected share if running order were independent of the scores. This keeps each judge's multiset of scores fixed and averages over uniformly random orders of the lottery-drawn acts, computed combinatorially. The formula was checked against 3,000 simulated permutations.

| position | cells | (a′) median | (a′) mean | at judge's min | at judge's max | (b′) tied with earlier | (b′) expected if order independent | (c′) outside range so far |
|---|---|---|---|---|---|---|---|---|
| 1 | 151 | 0.375 | 0.400 | 28 | 9 | 0 | 0 | — |
| 2 | 151 | 0.333 | 0.372 | 26 | 10 | 0.033 | 0.073 | 0.967 |
| 3 | 151 | 0.400 | 0.428 | 21 | 7 | 0.093 | 0.140 | 0.609 |
| 4 | 151 | 0.556 | 0.527 | 17 | 21 | 0.159 | 0.201 | 0.464 |
| 5 | 151 | 0.600 | 0.605 | 5 | 32 | 0.311 | 0.258 | 0.391 |
| 6 | 151 | 0.500 | 0.507 | 24 | 27 | 0.265 | 0.311 | 0.351 |
| 7 | 151 | 0.500 | 0.522 | 19 | 28 | 0.384 | 0.361 | 0.265 |
| 8 | 151 | 0.500 | 0.517 | 15 | 17 | 0.450 | 0.407 | 0.185 |
| 9 | 151 | 0.667 | 0.598 | 14 | 29 | 0.457 | 0.446 | 0.179 |
| 10 | 74 | 0.500 | 0.504 | 11 | 10 | 0.622 | 0.532 | 0.122 |

The first act sits low in the judge's final range: median 0.375, and 28 of 151 first-act scores are the judge's lowest score of the year. Ties with an earlier act occur less often than the order-independent expectation at positions 2–4, and more often at positions 5 and 7–10.

**Two pre-specified permutation tests.** Both tests were fixed before computing them, and no other tests were run.

- *Null distribution:* within each year, the running order of the lottery-drawn acts was permuted uniformly. In 2002–2016 the repechage act was kept last. The same permutation was applied to all judges of a year, so correlation between judges is preserved.
- *Settings:* 20,000 permutations, seed 20261219. Two-sided $p=(1+\#\{|T-\bar T|\ge|T_{\rm obs}-\bar T|\})/(N+1)$. Bonferroni correction for two tests, level $0.05/2$.
- **T1**, the mean normalised position (a′) of the first acts: observed 0.4002, permutation mean 0.4860, $p=0.1247$. Not below the corrected level.
- **T2**, $\sum$ position $\times$ [tied with an earlier act] over all judge cells: observed 2654, permutation mean 2555.5, $p=0.0064$. Below the corrected level.

T2 says that, with each judge's scores held fixed, the ties fall at later positions more often than a random order would place them. In the exact enumerations of §7, the probability of being in a tie also rises with position. The two directions agree; this is **not a test of the model**, which makes other predictions we have not examined. With 21 contests and one panel per year, we claim no more than this.

#### (d) Aggregation rules (summary)

A separate question is how much the first-round outcome depends on the aggregation rule. We treat each judge's scores as a weak order of the acts and recompute the top three and the top act under several rules:

- Borda with tied ranks averaged (equivalent to the sum of average ranks);
- the sum of ranks with ties given the higher rank;
- Copeland (a pairwise tie counts as 1/2);
- Kemeny (computed exactly by dynamic programming over subsets);
- majority judgment (the Balinski–Laraki majority value);
- the sum with each act's highest and lowest scores removed;
- the sum of per-judge z-scores (evaluated to 80 digits, with every comparison certified).

| | years | rules under which the outcome differs from the official total |
|---|---|---|
| top three differ | 2006 | Copeland, majority judgment, trimmed sum, Kemeny |
| | 2008 | z-score sum |
| | 2009 | Borda, Copeland, majority judgment, Kemeny |
| | 2015 | Borda, rank sum (ties high), Copeland, Kemeny |
| | 2025 | rank sum (ties high) |
| top act differs | 2007 | z-score sum |
| | 2010 | majority judgment, trimmed sum, z-score sum |
| | 2023 | Borda, rank sum (ties high) |

Cases where only some of several Kemeny-optimal orders differ (2002, 2017, 2020, 2024, 2025) are not counted.

**Condorcet winner.** A Condorcet winner (an act scored higher than each other act by more judges than the reverse) exists in 18 of 21 years, and in all 18 it is the act with the highest total. In the remaining three years (2002, 2017, 2020) the two leading acts tie pairwise. In 2023 the Borda winner and the Condorcet winner differ.

**Margin of victory.** Measure a change in the scores by $\sum_{j,a}|s'_j(a)-s_j(a)|$. Then the minimal change that alters the top three is
$$\min_{x\notin I,\;y\in I}\bigl(g_{xy}+\epsilon_{xy}\bigr),$$
where $I$ is the official top three and $g_{xy}=T(y)-T(x)\ge0$ is the gap in totals. The correction is $\epsilon_{xy}=0$ if $g_{xy}$ unit changes can equalise the totals while making the tie-break favour $x$, and $\epsilon_{xy}=1$ otherwise. Whether $\epsilon_{xy}=0$ is decided by a dynamic program over judges. The minimum is 1 point in 2006 and 2024, and the maximum is 38 points (2007). The minimal change of the top act is 1 point in 2010. Proofs and the full lists are in `../../outputs/data/methods.md` and `../../outputs/data/summary.md`.

#### Related work on these data

The repository <https://github.com/shinjimatsumiya/m1-order-effect> uses the 2017–2025 first-round scores to estimate a first-position effect with a within-year permutation test. Arai and Okazawa study running-order effects in a different televised comedy contest (*J. Econ. Behav. Organ.* 234 (2025) 107009, <https://ideas.repec.org/a/eee/jeborg/v234y2025ics0167268125001283.html>). A blog post discusses per-judge standardisation (z-scores) of M-1 scores (<https://zenn.dev/konchu/articles/fd924d70464d8a>). For 2024 it reports a swap of third and fourth place, describing its input as simulated data; on the published 2024 scores, the exact z-score sum leaves the top three unchanged. For other judged competitions, social-choice analyses include:

- figure skating: Truchon (1998) <https://ideas.repec.org/p/fth/lavape/9814.html>; Gordon and Truchon <https://depot.erudit.org/bitstream/001133dd/1/CIRPEE06-24.pdf>; Balinski and Laraki (2007) <https://pdodds.w3.uvm.edu/research/papers/others/2007/balinski2007a.pdf>;
- the Eurovision Song Contest: Ginsburgh and Moreno-Ternero (2022) <https://link.springer.com/10.1007/s10824-022-09456-5>;
- trimming of extreme scores: <https://arxiv.org/pdf/2602.05542>;
- gymnastics judging: <https://arxiv.org/abs/1807.10021>.

In the literature we searched we found no application of Borda, Copeland, Kemeny, Condorcet, majority judgment, the positional family or margin-of-victory computations to M-1 scores, nor a comparison of judges' used ranges with an online-labelling bound.

*Program outputs used in this section:* `out/desc_summary.md`, `out/desc_judge_year.csv`, `out/desc_position.csv` (scripts/descriptive.py); `../../outputs/data/summary.md`, `out/rules.csv`, `out/condorcet.csv`, `out/margin.csv`, `../../outputs/data/methods.md` (scripts/analyze.py, scripts/summarize.py); `../../data/sources.md`, `out/crosscheck.txt` (scripts/crosscheck.py).

---

## 9. Related work

- **Secretary ranking (closest prior work).** Assadi, Balkanski and Paes Leme, "Secretary Ranking with Minimal Inversions" (NeurIPS 2019, arXiv:1811.06444) [ABP]. Elements arrive in random order and are irrevocably assigned one of $m$ positions, using only comparisons with earlier arrivals. This is our model, with "zero inversions" in place of "strict order". We read their introduction and §4 (arXiv HTML rendering).
  - For $m=n$ they prove $\Theta(n^{3/2})$ expected inversions.
  - In the *sparse* case (§4) they place items along a complete binary tree.
    - For any order, zero inversions are achievable when $m\ge2^{n+1}-1$; they call smaller $m$ insufficient (see our remark after Theorem 1).
    - In random order, using the height of the random BST (Reed; Devroye), the tree algorithm has zero inversions with probability $1-o(1)$ when $m\ge n^{2.988+\epsilon}$ (their Theorem 3; the introduction says $\approx n^{2.998}$), and $O(1)$ expected inversions when $m=\Omega(n^{4.41})$ (their Corollary 4).
    - §5 interpolates between the dense and sparse cases.
  - The binary-tree construction, and its link with random-BST heights, are therefore theirs.
  - Our results are finite and exact, and the portion we read contains none of them:
    - the exact optimum $V(n,m)$ over all adaptive strategies, via the reduction "strategy = tree" and the bound $V\le L$;
    - the exact worst-case threshold $2^n-1$ (Theorem 1, which we regard as essentially known);
    - closed forms and the complete sets of optimal first labels for $n\le h+3$ (Theorems 3, 4, 4′);
    - the heap tree as the simultaneous optimiser (Conjecture A, proved for $n\le h+3$ and for $m=n$);
    - the tie-minimising objective and the multi-judge model.
- **Online list labelling / order maintenance.** Itai–Konheim–Rodeh; Dietz; Dietz–Sleator; Bulánek–Koucký–Saks (lower bounds, arXiv:1112.5636); Bender et al., "Online List Labeling: Breaking the $\log^2 n$ Barrier" (arXiv:2203.02763). These works minimise relabelling cost, not the probability of order with zero relabelling.
- **Online sorting.** Aamand–Abrahamsen–Beretta–Kleist, "Online Sorting and Translational Packing of Convex Polygons" (arXiv:2112.03791). Abrahamsen et al., "Online sorting and online TSP: randomized, stochastic, and high-dimensional" (arXiv:2406.19257). Hu, "Nearly Optimal Bounds for Stochastic Online Sorting" (arXiv:2508.07823). Numbers are placed into array cells, the cost is the sum of differences between adjacent cells, and the results are asymptotic competitive bounds. The objective is different.
- **Sequential evaluation bias.** Wang–Pananjady (EC 2023, arXiv:2205.01607). The evaluator scores each candidate irrevocably as a function of its rank among those seen so far, parametrically $r_t/(t+1)$. The statistician then estimates the true ranking; they give a near-linear online estimator with matching information-theoretic lower bounds. In contrast, we optimise the evaluator's own choices on a finite integer scale, with exact optimal values.
  - Rounding their $r/(t+1)$ rule to $m$ labels gives a fully correct order for $n=10$ with probability only $0.0042$ ($m=21$) and $0.0146$ ($m=101$), with about three inverted pairs on average. The optimum is $0.198$ and $0.916$.
  - As far as we read (introduction and abstract), ties, bounded integer scales and the choice of the first score are not treated there.
- **Random BSTs.** The perfect-tree case $m=2^h-1$ is the height distribution of random BSTs (Devroye, J. ACM 1986, and references there).
  - The case $m=n$ is the question of the most probable BST shape, i.e. minimising $\prod_v|T_v|$. It is solved by Dobrow and Fill, "Multiway Trees of Maximum and Minimum Probability under the Random Permutation Model", Combinatorics, Probability and Computing 5 (1996) 351–371, Theorem 3: the complete, left-packed tree is optimal, uniquely up to child exchanges. This was read by the referee in the authors' full text; we have only bibliographic confirmation. See also Fill, Random Structures Algorithms 8 (1996) 1–25.
  - So $m=n$ is their problem, and our $m>n$ is a generalisation: maximise the probability that $\mathrm{BST}_n$ *embeds* in a tree of $m$ nodes, simultaneously for all $n$.
  - Mahmoud and Pittel, SIAM J. Algebraic Discrete Methods 5 (1984) 69–81, has a similar title. According to its publisher abstract (as reported by the referee), it concerns asymptotics of insertion depth, and we do not cite it for the finite extremal result.
- **Psychology.** Calibration accounts of serial-position effects: Unkelbach et al., OBHDP 119 (2012) 103–113; Unkelbach–Memmert, Curr. Dir. Psychol. Sci. 23 (2014) 195–201. Their "avoid extremes early" matches the central first score of objective B. Objective A predicts something different: a power-of-two position.

Searches covered arXiv cs.DS/math.CO/math.PR and general web search, and the referee made further targeted searches. Within them we found no prior treatment of:

- optimal strategies for general $m$ with exact success probabilities;
- the heap split as the strategy that is optimal for every $n$ at once;
- Theorems 3, 4 and 4′;
- the multi-judge observation of Proposition 5.

This does not establish novelty.

---

## 10. Open problems

1. Prove Conjecture A (coefficientwise dominance of heap polynomials), or at least $V=L$.
2. Prove (C1)/(C2) of Proposition 6 for all $n\le 2h$, and control the unbalanced splits in general.
3. Find exact values at $n=h+k$ for $k\ge4$, and the asymptotics of $V(n,m)$ when $m$ is polynomial in $n$.
4. Find the joint optimum of objectives A and B, and the lexicographic optimum "full order first, then identify the winner".
5. Extend the multi-judge model: optimal randomised first scores, and the trade-off between order preservation and fairness to the first act.
6. Formalise Theorems 3–4 and the reduction $V\le L$ in Lean.

## Verification: who checked what

| Item | Checked by | How |
|---|---|---|
| Theorems 1–4 | the referee (OpenAI Codex) | Formulas correct. Five proof repairs adopted: the oracle and supermartingale proof of $V\le L$; zero gaps in Theorem 2; Lemma 2.2 and the equality cases of Theorem 3; the sibling-pair parameter in Theorem 4; the restriction on min-plus use in Lemma X. One exception adopted: $(n,m)=(4,3)$ in Theorem 4. We checked each point ourselves and agree. |
| Theorem 4′ ($n=h+3$) | statement and proof by the referee | We reviewed it line by line and found no error. We also recomputed it: formula and complete optimal-split sets for $m\le254$; the auxiliary formulas for $h\le7$; the coefficient identities, including the polynomial inequalities, for $4\le h\le199$, which as polynomial or exponential-polynomial identities of bounded degree then hold for all $h$. |
| Lean | the coordinating agent | Theorems 1 and 2 recompiled; only the standard axioms are used. |
| Independent recomputations | the coordinating agent; the referee | The coordinating agent's adaptive DP, $m\le40$, including Theorem 4′ for $3\le m\le40$. The referee's adaptive DP, $m\le32$, $n\le m+1$, 560 cases. The referee's comparison of $L$ with the heap value for $0\le n,m\le200$. Our heap-versus-$L$ check for $n\le m\le150$. |
| Position effects for one judge | the referee | The noise-free heap-low enumeration reproduced exactly. The other single-judge tables, objective B, the quantile rule and the noisy simulations were not reproduced independently. |

## Reproducibility

The computations of §§2–8.4 use the Python scripts in `../../scripts/theory/`; those of §8.5 use `../../scripts/data/` on the files in `../../data/` (outputs in `../../outputs/`). Rational arithmetic is exact, except in the noisy simulations of §8, which use floating-point random numbers.

| Script | Computes |
|---|---|
| `dp_perfect.py` | $V$ |
| `verify_heap.py` | heap value $=L$ |
| `h2_case.py` | Theorem 4 formula and optimal splits |
| `check_thm4_bounds.py` | the inequalities of the Theorem 4 proof |
| `dp_ties.py` | objective B |
| `positions.py` | exact position effects for one judge |
| `multijudge.py` | the multi-judge simulation |
| `quantile_rule.py` | the rounded $r/(t+1)$ rule |
| `mn_case.py` | the case $m=n$ |
| `dyadic_test.py` | the inequalities (C1)/(C2) |
| `audit_codex_h3.py` | our audit of Theorem 4′ and of the referee's counterexample |

Lean files are in `../../lean/`. The referee's report is `../../reviews/ANS-282-codex-sequential-scoring.md`.
