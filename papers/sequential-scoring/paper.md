# Scoring without revision: order-preserving integer labels for items arriving in random order

2026-12-19 (version 3)

2026-12-19 (version 1)

> **Status.** Version 3, 2026-12-19. Version 3 adds §11.6–11.7 (close margins at the cut; the sequence of style types) and §12.11–12.14 (quality gap and swapping two running positions; sequence-of-type mechanisms), refereed once by OpenAI Codex (report ANS-288), which reproduced their numbers independently and proposed Proposition 12.7b; the revised text of these additions has not been refereed again, and the rest is unchanged from version 2. Written by AI systems: Anthropic Claude wrote the text, and OpenAI Codex refereed it. Codex also contributed Theorems 4′, 4″ and 6.2–6.5, Theorem 8.2, the general-$n$ remainder in Theorem 9.2, several proof repairs and certified numerical bounds; see "Verification". **No human has verified any proof or computation.** Version 2 adds the following:
>
> - the fourth exact layer and the strip $n=m-1$ (§§5–6);
> - top-$K$ selection (§8);
> - a judge who knows the quality distribution, compared with the observed score distribution (§9);
> - top-3 selection by a panel (§10);
> - sections on data and on running order, disclosure and review (inserted separately).
>
> Statements about novelty mean only that we found nothing equivalent in the literature we searched (§13). Every result carries one of these labels:
> **[proved]** a proof is given here;
> **[Lean]** also machine-checked in Lean 4 / Mathlib, with no `sorry` and only the standard axioms `propext`, `Classical.choice`, `Quot.sound`;
> **[computed]** verified by exact rational computation over the stated range;
> **[simulated]** Monte Carlo with a fixed seed and standard errors;
> **[conjecture]**.
> The models are mathematical models. They make no claim about how any real judge behaves.

## Abstract

A judge sees $n$ performances one at a time, in uniformly random order. Right after each one, the judge must give it an integer score from a scale of $m$ values, and a score can never be changed. The judge sees only how the new performance ranks against those already seen. How should the judge score so that the final scores reproduce the true order?

A strategy that ignores the global history is a binary tree with $m$ nodes, and it succeeds exactly when the random binary search tree (BST) of the $n$ items embeds in it. This tree construction goes back to the sparse case of *secretary ranking* (Assadi, Balkanski and Paes Leme), which gives asymptotic bounds. We study the exact finite optimisation.

- **Strict order.**
  - *Worst case [proved, Lean; essentially known].* Strict order can be guaranteed against every arrival order iff $m\ge2^n-1$.
  - *Universal bound [proved, Lean].* The success probability is at most $1-(2^n-1-m)/n!$.
  - *Exact optima [proved].* With $h=\lfloor\log_2(m+1)\rfloor$, the optimum and all optimal first scores are known in closed form for $n\le h+4$, for $n=m-1$ and for $n=m$. In all these cases a heap-shaped tree is optimal, and adaptivity gains nothing over a clairvoyant bound.
  - *Computation [computed].* The heap is optimal for all $n,m\le320$.
  - *Conjecture A.* The heap is optimal in general.
  - *First score.* The first score that is optimal for every $n$ sits at a power of two from one end of the scale.
- **Top-$K$ selection.** Asking only that the best $K$ acts be scored strictly above the rest changes the answer [proved]. The worst-case threshold becomes $m\ge\binom nK+1$, polynomial rather than exponential in $n$. Forbidding inversions costs nothing. On a twenty-value band the best first score for selecting three of ten acts leaves twice as much room above as below.
- **A judge who knows the quality distribution [proved; computed].** For such a judge the expected number of tied pairs is $\binom n2\sum p_i^2$ for label frequencies $p$. We compare this judge with the rank-only judge (adaptivity is worth more for strict order, prior knowledge for ties on narrow scales) and with the observed score distribution of eleven contest editions. That distribution resolves the top of the field coarsely compared with the quantiser that is optimal for selecting three acts.
- **Running order, disclosure and revision (§12) [simulated; some statements proved].** In a model of irrevocable integer scoring calibrated to the score data, strict order consistency alone gives only a small running-order effect at the cut ($D_{\rm adv}=+0.017$), whereas a lower score level for the first few acts gives a large one ($+0.35$ to $+0.53$); among the specifications examined, only the latter could reproduce the observed pattern in which the first three positions rank worse (mean normalised rank gap $+0.194$), and the data do not determine its size. Showing all scores after each act with a moderate reaction is nearly equivalent in the model to never showing them, while showing other judges' scores for the current act before committing lowers the rate of selecting exactly the true top three by 0.013–0.034 when there is no low start, in line with an effective-panel-size theorem (seven judges who each put weight 0.6 on the earlier judges' mean act like 3.34 independent judges). A full rescoring after the last act removes the order effect exactly, whereas the effect of revising a single act depends strongly on how ties among the candidate acts are broken.

With several judges and perception noise, the first act's own total is fixed by the strategy (Proposition 5), and simulations show the resulting effects of position.

---

**Quality gaps and style sequences (added in version 3).** For two acts near the cut, we prove that under continuous scores with a position penalty the effect of swapping their running positions on the probability that the weaker act finishes ahead is largest when their qualities are equal and decays with a Gaussian tail; its half-width always exceeds the penalty, and simulations of the calibrated model give 0.5–0.8 quality standard deviations, about 8–11 points of a seven-judge total. At a boundary decided by at most one point, re-ordering the two acts lets the former fourth advance in about a quarter of simulated contests whenever any part of the scoring depends on order, even when no position is systematically favoured. Effects of the sequence of style types can single out the first position (a bonus for a change of type) or favour it (a penalty for repetition), but order-consistent scoring absorbs such level shifts, so that in a synthetic design of the data's size the power to detect them stays near 0.5 or below even for shifts of six points per judge. In the data, comparisons by margin at the cut and by whether the previous act had the same style label show no clear pattern relative to permutation references, which does not establish the absence of an effect.

## 1. Introduction

In many contests a panel scores each act immediately after it appears and cannot revise the score later. Examples are televised comedy contests such as the M-1 Grand Prix in Japan, figure skating, gymnastics and music competitions. The running order is often drawn by lot. A judge who wants the scores to reflect the ranking of the acts therefore faces an online problem:

- the scale is finite (integers, in practice a narrow band of a 0–100 scale);
- scores are irrevocable;
- future acts may fall anywhere relative to the ones already seen.

If the first act gets a score near the top and a later act is better still, the room above may run out. The result is then a tie, or worse, an inversion.

This is the "no relabelling" extreme of *online list labelling* (order maintenance): items arriving online receive integer labels whose order must match the order of the items. In the classical problem, relabelling is allowed and its cost is minimised. Here relabelling is forbidden, and we ask for the probability, over a uniformly random arrival order, that the labelling is strictly order-preserving.

We stress that this is a model. We do not claim that actual judges follow (or should follow) any of the strategies below. Real scores enter in two places only: as summary statistics compared with models (§9), and in the separate data section.

**What this paper adds.**

1. **Strict order, exactly.** With $m$ labels and an adversarial order, $\lfloor\log_2(m+1)\rfloor$ items can be kept in order: 6 on a 0–100 scale. Random order helps a lot, but not completely: for 10 acts the best probability of a fully correct order is $0.170$ on 20 values and $0.916$ on 101 values. We find the exact optimum in four layers above the worst-case threshold ($n\le h+4$), next to the diagonal ($n=m-1$, $m$) and, by computation, for all $n,m\le320$. In every case it is attained by the heap-shaped tree used for array-embedded heaps (§§5–6).
2. **The first score depends on the goal.** For a fully correct order, the first score that is optimal for every $n$ is not central: it leaves exactly $2^k-1$ values free on one side. For fewest ties it is central (§7). For top-$K$ selection it leaves more room above than below (§8).
3. **Selection is much easier than ordering.** Separating the top $K$ needs $\binom nK+1$ labels in the worst case, against $2^n-1$ for full order (§8).
4. **Prior knowledge against adaptivity.** A judge who knows the quality distribution and scores by quantiles is governed by the effective number of labels $1/\sum p_i^2$. Compared with the rank-only judge, such a judge loses for strict order but wins for ties when the scale is narrow. The observed score distribution is compared with both (§9).
5. **Panels.** With several judges, a deterministic first score does not depend on perception, so the first act's own total is fixed. In simulations this produces position effects. Policies that are optimal for one noiseless judge can behave very differently in a noisy panel (§10).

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

*Formalisation* (`lean/WorstCase.lean`). The game state is the multiset of gap sizes. `Win s (n+1)` says: for every gap size $g\in s$ chosen by the adversary there is $a<g$ with `Win (a ::ₘ (g-1-a) ::ₘ s.erase g) n`. Proved statements:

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

The hypothesis $m\ge1$ is needed: for $(n,m)=(2,0)$ and $(3,0)$ the right-hand side is negative. *Formalisation* (`lean/UpperBound.lean`): `L` is defined by well-founded recursion into `ℚ`, and the proved statement is `L_upper : 1 ≤ m → L n m ≤ 1 - (2^n - 1 - m)/n!`. A sanity check `#eval` reproduces $L(4,7)=2/3$, $L(5,7)=1/3$, $L(4,5)=1/3$ and $L(6,7)=1/9$. The modelling step $V\le L$ (the probabilistic semantics of adaptive strategies) is not formalised.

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

**Theorem 4″ ($n=h+4$) [proved by the referee (OpenAI Codex), with finite computational bases; reviewed line by line and recomputed by us].** Keep the notation of Theorem 4′. Write $D^{(3)}_h$ for its numerator $D_h$, $E^{(3)}_h$ for $E_h$, and $p=2^{h-1}$.

*Ingredients.*

- A second periodic function:
  $$\theta(r)=10\lfloor r/8\rfloor+\vartheta_{r\bmod 8},\qquad(\vartheta_0,\dots,\vartheta_7)=(0,0,0,0,1,3,5,7).$$
- Four polynomials in $h$, of degrees 6, 4, 2 and 6:
  $$\lambda_h=130+\sum_{t=4}^h(t+3)\alpha_t,\qquad \mu_h=108+\sum_{t=4}^h(t+3)\beta_t,\qquad \nu_h=6h^2+42h-88,$$
  $$\eta_h=\lambda_h+\tfrac12(\mu_h+\nu_h)+50+2E^{(3)}_{h+1}.$$

*Statement.* For $h\ge3$ and $m=2^h-1+r$ with $0\le r<2^h$,
$$V(h+4,m)=L(h+4,m)=1-\frac{\mathcal D_h(r)}{(h+4)!},\qquad \mathcal D_h(r)=2^h\eta_h-\lambda_h r-\mu_h\lfloor r/2\rfloor-\nu_h\psi(r)-40\,\theta(r),$$
and the heap attains this value.

*Optimal first labels.*

- For $h\ge4$, a first split $(a,b)$ is optimal iff $p-1\le a,b\le2p-1$ and at least one of the offsets $a-(p-1)$, $b-(p-1)$ is divisible by $8$.
- For $h=3$ only the two heap labels are optimal.
- For $h\le2$ the cases are finite. At $(n,m)=(6,6)$ the value is $1/36$ with labels $3,4$; at $(6,m)$ with $m\le5$ success is impossible.

*Idea of the proof.* The structure is the same as for Theorems 4 and 4′, one layer deeper.

- Inside the central window the factor-scaled deficit of a split exceeds $\mathcal D_h(r)$ by $G(x+y)-G(x)-G(y)$, where $G=\mu_h\lfloor\cdot/2\rfloor+\nu_h\psi+40\theta$. This depends only on the offsets mod 8, is positive unless one offset is $\equiv0$, and is checked on the $7\times7$ table of nonzero residues.
- A child above the window loses at least $(\lambda_h-\alpha_{h+1}-\beta_{h+1}-12)t$.
- Children below the window are excluded by three polynomial inequalities, each certified by positive Newton coefficients.
- The heights $h\le4$ are covered by finite computations: the 26 bases $(6,3..6)$, $(7,7..14)$, $(8,15..30)$, together with the exact value $8!A_9(7)=156160$ used at $h=5$.

**Corollary [proved].** For every $m$ and every $n\le h(m)+4$, the heap is optimal and $V(n,m)=L(n,m)$. Conjecture A therefore holds in these layers.

**Example ($m=101$, a 0–100 scale).** Here $h=6$.

- At $n=7$ the optimal first labels form the interval $[38,64]$, i.e. scores 37–63 on 0–100.
- At $n=8$ they are the even labels $38,40,\dots,64$.
- At $n=9$ (Theorem 4′) the condition becomes $a\equiv3$ or $a\equiv1 \pmod 4$, so the set is again the even labels $38,\dots,64$.
- At $n=10$ (Theorem 4″: offsets divisible by 8) the set shrinks to $\{38,40,46,48,54,56,62,64\}$, and $V(10,101)=332299/362880$ is now proved.
- Only the two heap labels, 38 and 64, are optimal for every $n$ (§6).

---

## 6. Conjecture A and the computational evidence

**Heap split.** A gap of $g$ free labels is split into $(s,t)$ with
$$H=\lfloor\log_2(g+1)\rfloor,\qquad s=\max(2^{H-1}-1,\;g-2^H),\qquad t=g-1-s .$$
These are exactly the subtree sizes of the array-embedded (heap-shaped) binary tree $H_g$. One side is always a perfect size $2^j-1$. In label terms, the first label lies at a power of two from one end of the scale.

**Theorem 5 [computed; exact rational arithmetic].** The success probability of the heap tree equals the clairvoyant bound, $P_{H_m}(n)=L(n,m)$, on the following ranges:

- by us: all $n\le m\le 150$, and all $n\le16$ with $m\le260$;
- independently by the referee: all $0\le n,m\le320$ (every root split compared with the heap split in exact integer arithmetic), and $n\le12$ with $m\le510$;
- spot checks by the referee near $m\approx2n$ (up to $m=640$) and near the diagonal (up to $m=2063$), without a violation.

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

- Theorems 3, 4, 4′ and 4″ prove Conjecture A for all $n\le h(m)+4$.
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
$$\text{(D1)}\quad \varphi(r_1)+\varphi(r_2)\ge\varphi(0)+\varphi(r_1+r_2)\qquad (r_1+r_2\le W),$$
$$\text{(D2)}\quad \varphi(r_1)+\varphi(r_2)\ge\varphi(W)+\varphi(r_1+r_2-W)\qquad (r_1+r_2\ge W).$$
Then, among *balanced* first splits (both gaps in the window), the heap split is optimal, and its value is $\frac1n\{A_n(s)+A_n(t)\}$.

*Proof.* For balanced splits $h(a)+h(b)\ge 2h-2\ge n-2$, so by Lemma X (applied split by split) $\Delta_n(a,b)=A_n(a)+A_n(b)$. The heap split has $r_s=0$ or $r_t=W$, and (D1)/(D2) say that moving to that endpoint does not increase the sum. $\square$

The statement concerns balanced splits only. It does not claim that the overall minimum equals the min-plus convolution; see the caution after Lemma X.

- (D1) and (D2) hold **[computed]** for all $n\le16$ and all windows up to $x\le255$: 181,008 inequalities, no violation (`dyadic_test.py`).
- At $n=h+2$, $\varphi$ is affine minus $2\lfloor r/2\rfloor$, and (D1)/(D2) reduce to the superadditivity of $\lfloor\cdot/2\rfloor$. This is the mechanism behind Theorem 4.
- Unbalanced splits still need a separate argument, as in steps 4–5 of the proof of Theorem 4.
- At $n=h+3$ the residue structure mod 4 in Theorem 4′ plays the same role.
- The 0–100 case $(n,m)=(10,101)$ satisfies $n\le 2h=12$, so it is inside the scope of Proposition 6. The narrow-band cases $(10,m\le31)$ are not ($2h\le8$), and there they rest on Theorem 5 alone.
- At $n=h+4$ the residues are taken mod 8 (Theorem 4″).

### 6.3 Next to the diagonal, a failed proof strategy, and asymptotics

All results in this subsection are due to the referee (OpenAI Codex). We reviewed each one line by line and recomputed the finite parts.

**Integer form.** For a fixed tree $T$, the number $c_T(n)=n!\Pr[\mathrm{BST}_n\subseteq T]$ is an integer. It counts the sequences of $n$ distinct vertices of $T$ in which every vertex appears after its parent. For a root with subtrees $A$ and $B$,
$$c_T(n)=\sum_j\tbinom{n-1}{j}c_A(j)\,c_B(n-1-j).$$
The clairvoyant bound has the same integer recursion with a maximum over root splits.

**Theorem 6.2 ($n=m-1$) [proved, using Dobrow–Fill].** For every $m\ge1$,
$$V(m-1,m)=L(m-1,m)=m\,L(m,m).$$
The heap attains this value, and for $m\ge2$ the optimal first labels are exactly the two heap labels.

*Why.*

- A history of $m-1$ vertices in a tree with $m$ vertices has exactly one completion. Hence $c_T(m-1)=c_T(m)$ for every fixed tree.
- For the bound, fix a split $(a,b)$ with $a+b=m-1$. At horizon $m-1$ only two terms of the recursion survive, $j=a-1$ and $j=a$. By induction both carry the product $C(a,a)C(b,b)$. Their binomial weights add up, by Pascal's rule, to the single weight $\binom{m-1}{a}$ of the horizon-$m$ recursion.
- So every split scores the same at horizons $m-1$ and $m$, and the diagonal result (Proposition 6.1) transfers, including the uniqueness of the optimal root split.

We checked the identity and the optimal labels for $m\le90$.

**Remark (a natural proof strategy fails) [proved].** One might try to prove Conjecture A by moving one node at a time across the root towards the heap split, never decreasing any coefficient. At $(n,m)=(6,7)$ the root scores $6!\times$(success) of the splits $(0,6),(1,5),(2,4),(3,3)$ are $20,48,45,80$; we recomputed these. From $(1,5)$ both one-node moves lower the score, yet $(3,3)$ is best. The scores are relaxation maxima, so choosing other subtrees cannot help either. This blocks that particular strategy; it is not a counterexample to Conjecture A.

**Theorem 6.3 (every fixed layer of the heap) [proved, for the heap only].** Fix $k\ge1$ and write $1-P_{H_m}(h+k)=\widehat B_{h,k}(r)/(h+k)!$ with $m=2^h-1+r$, $0\le r\le2^h$. Then for all $h\ge k-1$
$$\widehat B_{h,k}(r)=2^hU_k(h)+r\,W_k(h)+Q_{k,\,r\bmod 2^{k-1}}(h).$$
Here $U_k$ and $W_k$ are polynomials of degree at most $2k-2$, the periodic part has degree at most $2k-4$, and $Q_{k,0}=0$.

*Why.*

- For $h\ge k$ the cross terms of the two heap children vanish.
- One heap child has offset $0$ or $2^{h-1}$, which is divisible by every period $2^{i-1}$ with $i\le k$.
- The deficit therefore obeys a linear recursion in $h$, with weights $(h+k-1)!/(h+i-1)!$, and discrete summation raises the degrees as stated.

Layers 1 to 4 (Theorems 3–4″) are instances; we checked the affine-plus-periodic form for $k\le5$ and $h\le8$. For $k\ge5$ the theorem does not give optimality. The remaining tasks are the sign of the residue polynomials $Q_{k,x}+Q_{k,y}-Q_{k,x+y}$ and the control of unbalanced splits.

**Theorem 6.4 (polynomial scales) [proved, using known results on the height of random BSTs].** The heap is sandwiched between perfect trees, so
$$\Pr[\mathcal H_n\le h]\ \le\ P_{H_m}(n)\ \le\ \Pr[\mathcal H_n\le h+1],$$
where $\mathcal H_n$ is the height of $\mathrm{BST}_n$ and $h=h(m)$. Combined with $\mathcal H_n=\alpha\ln n-\beta\ln\ln n+O_P(1)$, where $\alpha\approx4.311$ solves $\alpha\ln(2e/\alpha)=1$ and $\beta=3\alpha/(2\alpha-2)$ (Reed's theorem; the referee took the statement from a published secondary source, and we have not read Reed's paper), this gives the following.

- For $m=\lfloor n^c\rfloor$ the heap succeeds with probability tending to $1$ if $c\ge c_*=\alpha\ln2\approx2.988$, and to $0$ if $c<c_*$. The transition sits at $m\approx n^{c_*}/(\ln n)^{\beta\ln2}$.
- This is the exponent in the sparse theorem of [ABP]. The heap does not improve it, and the smallest heap capacity reaching a given success level is within a factor $2$ of the smallest adequate perfect tree.

**Theorem 6.5 (linear scales) [proved].** For fixed $c\ge1$, $P_{H_{\lfloor cn\rfloor}}(n)=e^{-\Theta_c(n)}$.

- *Lower bound.* Since there are fewer than $4^n$ shapes, the most probable shape has probability at least $4^{-n}$, and the heap of size $n$ sits inside the heap of size $\lfloor cn\rfloor$.
- *Upper bound.* Cut the random BST $K$ levels above the maximal allowed depth. Linearly many of the subtrees below the cut must each be large yet fit into a perfect tree of height $K$. Each does so with probability at most $1-2^K/(K+1)!$, independently given the sizes.

At $c=1$ the exact rate is $c^*=\sum_j2^{-j}\log(2^j-1)\approx0.946$ (Theorem 9.2). These statements concern the heap. They bound $V$ from below; they bound $V$ from above only where the heap is known to be optimal.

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

## 8. Selecting the top $K$

In many contests the scores decide who advances; a full ranking is not needed. Here we replace "strict order" by "the best $K$ acts are scored strictly above the rest", keeping the model of §2: uniformly random arrival, labels $1,\dots,m$ fixed on arrival, and only relative ranks observed.

**Objectives.** Fix $1\le K<n$.

- **C1:** every act of the true top $K$ receives a label strictly higher than every other act. Ties and inversions inside the top $K$, and inside the rest, are allowed.
- **C2:** C1, and the true best act has the unique highest label.
- **C3:** C1, with weakly order-preserving labels (no inversions anywhere; ties allowed).
- **C4:** C2, with weakly order-preserving labels.

### 8.1 Reduction and the clamping theorem

**Lemma 8.1 (value reduction) [proved; checked by exhaustive search for $n,m\le6$, $K\le3$].** For C1–C4, the optimal continuation value after $k$ arrivals depends only on two things:

- the labels $y_1,\dots,y_K$ of the current top $K$ (in true order);
- the largest label $M$ among the other acts seen ($M=0$ if there are none).

*Proof.* An act that is below the $K$-th among those seen stays outside the top $K$, because later arrivals can only push it down. Its label therefore matters only through $M$, and success requires $\min_iy_i>M$.

- When an act enters the top $K$, the previous $K$-th act is demoted and $M\leftarrow\max(M,y_K)$.
- An act arriving below the current $K$-th is best given label $1$ under C1/C2, or its lower neighbour's label (or $1$) under C3/C4. Either way $M\leftarrow\max(M,1)$. $\square$

The lemma is a statement about values. To *execute* a legal C3/C4 assignment below the top, the judge needs the ordered list of labels, not just $M$. For example, with $K=1$ the label lists $(5,4,4,4)$ and $(5,4,1,1)$ (from the top down) have the same $y_1$ and $M$, but an act arriving between the third and fourth items must receive $4$ in the first case and $1$ in the second. This distinction was pointed out by the referee.

**Theorem 8.2 (clamping) [proved; the argument is the referee's; we checked it line by line].** Any online policy can be converted into a weakly order-preserving policy that keeps every strict rank cut the original achieves, on every arrival sequence. Hence C1 and C3 have the same optimal value, and so do C2 and C4. This holds for random as well as worst-case arrival.

*Proof.* Run the original policy privately. When it proposes $s$ for a new act, let $L$ and $U$ be the converted labels of the act's current lower and upper neighbours in true rank ($L=1$ and $U=m$ if a neighbour is missing), and output $\max(L,\min(s,U))$. The converted labels are weakly ordered by construction.

Fix an arrival sequence and a cut that the original separates, with threshold $T$: acts below the cut have original labels $\le T$, and acts above it have original labels $>T$. We argue by induction over arrivals.

- An act below the cut has a lower neighbour that is also below the cut, so that neighbour's converted label is $\le T$; or the neighbour is the sentinel $1\le T$. Its own proposal is $\le T$, so its converted label is $\le T$.
- Symmetrically, an act above the cut has an upper neighbour whose converted label is $>T$, or the sentinel $m>T$, so its converted label is $>T$.

C1 is the cut at $K$; C2 adds the cut at $1$. $\square$

The exact computations below found C1 = C3 and C2 = C4; Theorem 8.2 explains why this holds in general.

### 8.2 Worst case

**Theorem 8.3 [proved].** Let $n>K\ge1$. Against every arrival order, the judge can guarantee C1 (equivalently, C3) if and only if
$$m\ \ge\ \binom nK+1 .$$

Examples:

- $K=1$ (a unique winner) needs $m\ge n+1$.
- Separating the top three of ten acts needs $121$ labels.
- Twenty labels guarantee the top three only up to $n=5$; 101 labels, up to $n=9$.

Compare this with Theorem 1: strict order needs $2^n-1$ labels.

*Proof (C3; C1 follows by Theorem 8.2).*

*Floor.* Put $F=\max(M,1)$. Since $n>K$, some act finishes outside the top $K$ with label $\ge1$, so the top labels must finish above $F$. The referee pointed out that $F$, not $M$, is the right floor at the moment the top first fills.

*State.* Let $c=\min(k,K)$ be the number of acts currently in the top (labels $x_c\le\dots\le x_1$), $r$ the number of arrivals left, and $v=K-c$. The gaps are $h_0=x_c-F$, $h_i=x_{c-i}-x_{c-i+1}$ for $0<i<c$, and $h_c=m-x_1$; for $c=0$ there is the single gap $h_0=m-F$. Binomial coefficients out of range are $0$.

*Claim.* The judge wins iff
$$h_i\ge\binom r{v+i}\qquad(0\le i\le c).\tag{$*$}$$

- *Base.* At $r=0$ we have $c=K$, and $(*)$ is exactly the success condition $h_0\ge1$.
- *Sufficiency.* An arrival below the top changes nothing, and $\binom ri\ge\binom{r-1}i$. An arrival into gap $i$ is placed $\binom{r-1}{v+i-1}$ above the gap's lower end. By Pascal's rule, the two new gaps and every shifted old gap satisfy $(*)$ with $r-1$. When $c<K$ the value of $v$ drops by one; when $c=K$ the old bottom act is demoted and becomes the floor.
- *Necessity.* If $h_i<\binom r{v+i}$, the adversary sends an act into gap $i$. The two next-step bounds sum to the violated bound, so every split fails one of them, and induction applies. In the remaining case $c=K$, $i=0$, the adversary sends all remaining acts below the top.

*Conclusion.* Initially $c=0$ and $h_0=m-1$, so $(*)$ reads $m-1\ge\binom nK$. $\square$

The sufficiency part gives an explicit rule, which we call the *Pascal rule*: place an entering act $\binom{r-1}{t}$ labels above its lower neighbour, where $t$ is the index of its gap counted from the bottom of an imagined full top $K$.

### 8.3 An illustration on a twenty-label band

For a concrete scale we take $m=20$, with score $=79+$label (scores 80–99). This band was chosen after looking at the published scores of one contest: in 2015–2025 every final-round score lies in 80–99. It is a data-selected illustrative parameter. It is not an independently validated scale, and the argument of §9 does not depend on it. Each edition has $n=9$ or $10$ acts.

**Objectives A and B [computed, exact].**

| $n$ | $V(n,20)$ (A) | best first scores (A) | min $E$[tied pairs] (B) | best first scores (B) |
|---|---|---|---|---|
| 10 | $308407/1814400\approx0.170$ | 87, 92 | $223033/90720\approx2.458$ | 89, 90 |
| 9 | $50447/181440\approx0.278$ | 87, 92 | $10421/6048\approx1.723$ | 89, 90 |

At $n=10$ the probability of no tie at all is $0.170$ under the A-optimal heap policies and $0.145$ under the B-optimal policy. The expected number of distinct scores is the same under all three policies, $7341497/907200\approx8.09$ (and $34457/4536$ at $n=9$). We have no explanation for this coincidence.

**Objective C [computed, exact; recomputed by the referee].**

| $n$ | C1 = C3 | best first score | C2 = C4 | best first score |
|---|---|---|---|---|
| 10 | $81521/86400\approx0.9435$ | 86 | $3329093/3628800\approx0.9174$ | 86 |
| 9 | $115261/120960\approx0.9529$ | 86 | $56183/60480\approx0.9290$ | 85 |

The first score therefore depends on the objective. At $n=10$:

- 87 or 92 for full order: a power-of-two position, with 12 or 7 values free above;
- 89 or 90 for fewest ties: near the centre;
- 86 for top-three selection: 13 values free above and 6 below.

So, within the model, leaving more room above than below is favoured by the selection objective. The optimum is flat near the top: under C1 the first scores 85, 86, 87, 88 and 92 give $0.9416$, $0.9435$, $0.9424$, $0.9394$ and $0.9004$.

**Opening moves of one C1-optimal policy** ($n=10$; the lowest optimal label is used when there are ties):

| step | situation | score |
|---|---|---|
| act 1 | — | 86 |
| act 2 | better / worse than act 1 | 92 / 81 |
| act 3, after (92, 86) | new best / between / worst | 96 / 88 / 81 |
| act 3, after (86, 81) | new best / between / worst | 93 / 83 / 80 |
| any act arriving below the current provisional top 3 | — | 80 |

The last row is allowed because C1 ignores the order below the cut. It is one choice among optimal ones: clamping (Theorem 8.2) gives another optimal policy that keeps the order.

**Each policy evaluated under C** ($n=10$, exact). The two "C-optimal" rows are different policies, each optimised for its own objective.

| policy | C1 | C2 |
|---|---|---|
| C1-optimal (lowest label on ties) | 0.9435 | 0.6930 |
| C2-optimal (lowest label on ties) | 0.9174 | 0.9174 |
| A, heap-low (first 87) | 0.8233 | 0.8058 |
| A, heap-high (first 92) | 0.7383 | 0.6715 |
| B (first 89) | 0.7712 | 0.7256 |

**Position effects for one judge [computed, exact].** The table gives the probability that a true top-3 act appearing $k$-th is scored strictly above every act outside the top 3.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-optimal | .990 | .986 | .981 | .970 | .974 | .962 | .944 | .983 | .972 | .924 |
| A, heap-low | .981 | .980 | .961 | .958 | .949 | .934 | .916 | .900 | .885 | .872 |
| B | .932 | .908 | .936 | .950 | .943 | .933 | .912 | .887 | .842 | .826 |

For these three policies, position 10 is the worst place for a strong act. Under heap-low the decline is almost monotone; under the C1-optimal policy it is not.

---

## 9. A judge who knows the quality distribution: the cardinal model and the two poles

> This section compares models with summary statistics of published scores. Saying that a model is closer to the data describes numbers only. It is not a claim about how any real judge thinks or scores, and no judge or act is named or assessed.

The rank model of §§2–8 gives the judge no absolute information at all. As a second benchmark we assume the opposite: the judge knows the population distribution $F$ of quality and can place each act on it.

### 9.1 The cardinal model

**Model.** The judge maps quality to a label by a fixed function $Q$, the same for every position and independent of the other acts. Put $p_i=P(Q(X)=i)$ for $X\sim F$. If the $n$ acts are i.i.d. from $F$, their labels are i.i.d. with law $p$.

**Proposition 9.1 [proved; classical].** In the cardinal model:

1. $E[\#\text{tied pairs}]=\binom n2\sum_ip_i^2$.
2. $P(\text{all labels distinct})=n!\,e_n(p)$, where $e_n$ is the $n$-th elementary symmetric polynomial.
3. If $n\ge2$, (1) is minimised only by the uniform $p$. If $2\le n\le m$, (2) is maximised only by the uniform $p$. (For $n=1$ every $p$ is optimal; for $n>m$ the probability in (2) is $0$.)
4. If $F$ is atomless, the monotone quantile rule with uniform $p$ exists. It never inverts, and it gives $P(\text{strict order})=n!\binom mn/m^n$.

*Proof.*

- (1): each of the $\binom n2$ pairs ties with probability $\sum p_i^2$.
- (2): count injective assignments of labels.
- (3), first part: Cauchy–Schwarz gives $\sum p_i^2\ge1/m$, with equality only for uniform $p$.
- (3), second part: fix all coordinates except $p_i,p_j$ and call the rest $R$. Then $e_n(p)=p_ip_j\,e_{n-2}(R)+(p_i+p_j)\,e_{n-1}(R)+e_n(R)$. The uniform $p$ has $e_n>0$, so every maximiser has at least $n$ positive coordinates, and hence $e_{n-2}(R)>0$ for every pair $i,j$ (this repair is the referee's). Replacing two unequal coordinates by their average then strictly increases $e_n$. So a maximiser, which exists by compactness, has all coordinates equal.
- (4): with uniform $p$ the labels are distinct with probability $\prod_{i<n}(1-i/m)$, and a monotone rule never inverts. $\square$

These are standard facts: the birthday problem with unequal probabilities (Joag-Dev and Proschan 1992; Clevenson and Watkins 1991) and the Schur-concavity of $e_n$ (Marshall, Olkin and Arnold, §3.F). We include the short proof for completeness.

Part (1) shows that the *expected* number of tied pairs depends only on the effective number of labels $m_{\rm eff}=1/\sum p_i^2$ (the inverse Simpson index): it equals $\binom n2/m_{\rm eff}$. The rest of the tie distribution is not determined by $m_{\rm eff}$, and $m_{\rm eff}$ is not a substitute for the label count in the rank model.

### 9.2 The observed score distribution

We use the final-round scores of eleven editions (2015–2025) of one contest. That is 81 judge-editions with 796 scores; 14 editions have nine acts and 67 have ten. All scores lie in 80–99 [data, descriptive]. Our counts agree with the referee's independent audit.

| quantity | all 81 groups | the 67 ten-act groups |
|---|---|---|
| shape of the pooled distribution | concentrated in the middle of the band; scores 89–94 each carry at least 10% | — |
| $\sum\hat p_i^2$ and $m_{\rm eff}$ | $14407/158404\approx0.0910$; $m_{\rm eff}\approx10.99$ | — |
| mean tied pairs (median) | 3.33 (3) | 3.48 |
| median number of distinct scores | 7 | 7 |
| share of groups with no tie | $3/81$ | $3/67$ |
| share of acts tied with another act, first / last position | 0.53 (81 groups) / 0.58 (67 groups) | 0.54 / 0.58 |
| mean score, first act / all acts | 90.46 / 91.49 | 90.82 / 91.76 |

The tie shares by position range from 0.43 to 0.58 with no trend. Naive binomial standard errors are about 0.055 (0.060 at position 10). These standard errors ignore the fact that acts and judges are shared across groups.

**Comparison with Proposition 9.1 [descriptive].** We plug the observed score frequencies into Proposition 9.1(1). Doing this naively, with the squared frequencies $\sum(c_i/N)^2$ of a training histogram of size $N$, is biased upwards: its expectation is $\theta+(1-\theta)/N$. The referee pointed this out. The unbiased collision estimate is $\sum c_i(c_i-1)/(N(N-1))$. With it, and with each prediction compared only on the groups it covers:

| training scores | groups covered | observed mean tied pairs | naive prediction | corrected prediction |
|---|---|---|---|---|
| all scores pooled | 81 | 3.33 | 3.95 | 3.90 |
| same edition, other judges | 81 | 3.33 | 4.65 | 4.01 |
| same judge, other editions | 71 | 3.35 | 5.13 | 3.95 |

The large gaps in the naive column were mostly bias. A second reference keeps each stratum's multiset of scores and the actual group sizes, and allocates the scores to groups at random. This gives expected means of 3.90 (pooled), 4.03 (by edition) and 3.94 (by judge), against 3.33 observed.

So a deficit of roughly half a tied pair per group remains, but it does not identify a mechanism. Independence is itself an assumption: a fixed cardinal rule produces fewer ties than the i.i.d. formula whenever the field is spread more evenly than an i.i.d. sample, for instance one act from each of several bins. Heterogeneity between judges and editions, and the fact that all judges in an edition score the same acts, also matter. Probabilities computed from the score histogram below are model predictions, not observed selection accuracies.

### 9.3 The two poles on equal terms

We compare the rank judge (no prior, adaptive) with the cardinal judge (full prior, not adaptive) on the same $(n,m)$:

- for strict order, $V(n,m)$ against $n!\binom mn/m^n$;
- for ties, the objective-B optimum $W(n,m)$ against $\binom n2/m$.

The cardinal values are optimal by Proposition 9.1.

**Table 9.1 [computed, exact; recomputed by the referee]** ($n=10$):

| $m$ | 10 | 12 | 15 | 20 | 25 | 26 | 30 |
|---|---|---|---|---|---|---|---|
| strict order, rank | .00093 | .0113 | .0698 | .1700 | .3024 | .3256 | .4439 |
| strict order, cardinal | .00036 | .0039 | .0189 | .0655 | .1244 | .1365 | .1846 |
| tied pairs, rank | 5.791 | 4.738 | 3.197 | 2.458 | 1.806 | 1.677 | 1.159 |
| tied pairs, cardinal | 4.500 | 3.750 | 3.000 | 2.250 | 1.800 | 1.731 | 1.500 |

- **Strict order.** The rank judge does better in every case checked.
- **Ties.** The cardinal judge does strictly better exactly when:

| $n$ | values of $m$ |
|---|---|
| 6 | $m=6$ |
| 7 | $8$–$9$ |
| 8 | $8$–$12$ |
| 9 | $9$–$14$ |
| 10 | $10$–$25$ |
| 3–5 | none |

  These windows are established for all $m\ge n$. We scanned $m\le70$, $39$ and $29$ for $n=8,9,10$. Beyond those ranges the referee covered the remaining $m$ with explicit heap policies whose expected ties lie below $\binom n2/m$, together with $W=0$ for $m\ge2^n-1$.

**Theorem 9.2 (two limits) [proved].**

*(a) Large scales.* Fix $n\ge2$. For $m\ge2^n-1$ the rank judge achieves strict order with probability $1$ (Theorem 1). The cardinal judge fails with probability $1-\prod_{i<n}(1-i/m)=\binom n2/m+O(m^{-2})$ as $m\to\infty$.

*(b) The diagonal $m=n$.* By Proposition 6.1, $-\log V(n,n)=S(n):=\sum_{v}\log|(H_n)_v|$. Moreover
$$S(n)=c\,n+O(\log(n+1)),\qquad c=\sum_{j\ge1}2^{-j}\log(2^j-1)=2\log2-\sum_{k\ge1}\frac1{k(2^{k+1}-1)}\approx0.94576 .$$
Here $c<\frac75-\frac13-\frac1{14}=\frac{209}{210}<1$. Hence
$$\log\frac{V(n,n)}{n!/n^n}=(1-c)n+O(\log(n+1)),$$
so the rank judge is exponentially better on the diagonal. Furthermore, $V(n,n)>n!/n^n$ for every $n\ge3$, with equality at $n=1,2$.

*Proof of (b).* The exponential rate is already in Dobrow and Fill (Theorems 3–4), as the referee reports; we have not read that part. The remainder bound is the referee's, and we checked it line by line.

- *Perfect trees.* For a perfect tree of size $2^j-1$, direct summation gives $S(2^j-1)=2^jc-(j+2)\log2+\epsilon_j$ with $0\le\epsilon_j\le\frac23 2^{-j}$.
- *Recursion.* For general $n$ the heap has one perfect child of size $2^j-1$, with $1\le n/2^j\le3$, and one heap child of size $q\le\frac23(n+1)-1$. Writing $E(n)=S(n)-cn$, the root recursion becomes $E(n)=E(q)+\log(n/2^{j+2})+\epsilon_j$. Each step adds a bounded amount, and there are $O(\log n)$ steps.
- *Strict inequality.* The same recursion gives $E(n)\le0$, so $V(n,n)\ge e^{-cn}$. Combined with $c<19/20$ and Stirling's bound, this gives $V(n,n)>n!/n^n$ for $n\ge64$. The cases $n\le63$ were checked exactly by the referee and again by us. We also checked $E(n)\le0$ for $n\le2\cdot10^5$.

Numerically, $S(n)/n=0.94564$ at $n=10^5$ and $0.94575$ at $n=1.5\cdot10^6$. $\square$

On the diagonal the tie comparison goes the other way at $n=8,9,10$: rank $3.91$, $4.79$, $5.79$ against cardinal $3.5$, $4.0$, $4.5$. We have not determined this for larger $n$.

**Conjecture 9.3.** $V(n,m)\ge n!\binom mn/m^n$ for all $n\le m$. In other words, for strict order, adaptivity always beats full prior knowledge of $F$. The referee verified it in exact arithmetic, through the heap lower bound, for all $n\le m\le512$ and for $n\le64$, $m\le1024$ (164,096 pairs). Equality occurs only at $n=1$ and $(n,m)=(2,2)$.

### 9.4 An intermediate model [simulated]

**Model.**

- Qualities are $X\sim N(0,1)$, and the judge perceives $Y=X+\sigma\varepsilon$.
- The judge knows the law of $Y$, so they can compute the perceived quantile $q=\Phi(Y/\sqrt{1+\sigma^2})$.
- The judge knows the exact relative ranks among the acts seen so far.

**Three rules.**

- **Quantile:** label $Q_p(q)$, ignoring ranks.
- **Heap:** the rank-only rule of §6, ignoring the prior.
- **Mixed:** the target $Q_p(q)$ is clamped into the room left by the act's neighbours in true rank. If there is no room, the act shares the label of the neighbour nearer the target. This rule never inverts.

Bins $p$ are uniform on the twenty-label band or equal to the observed pooled frequencies. We use $n=10$, $N=20{,}000$ runs and seed 2026; standard errors are at most $0.004$. The referee's independent implementation (seed 286) agrees within Monte Carlo error.

| rule | $p$ | $\sigma$ | mean tied pairs (median) | P(no tie) | tie share, position 1 → 10 | P(no inversion) | P(top 3 separated) |
|---|---|---|---|---|---|---|---|
| quantile | observed | 0 / .3 / .6 | 4.1 (4) | .005 | .56 → .55 | 1 / .13 / .01 | .61 / .40 / .22 |
| quantile | uniform | 0 / .3 / .6 | 2.25 (2) | .065 | .37 → .37 | 1 / .07 / .005 | .78 / .48 / .26 |
| mixed | observed | 0 | 2.12 (2) | .102 | .25 → .45 | 1 | .75 |
| mixed | observed | 0.3 | 2.86 (2) | .064 | .30 → .50 | 1 | .70 |
| mixed | observed | 0.6 | 4.02 (3) | .035 | .38 → .57 | 1 | .63 |
| heap | — | — | 2.55 (2) | .168 | .12 → .51 | 1 | .83 |
| *data, 67 ten-act groups* | | | *3.48* | *.045* | *.54 → .58* | | |

*Descriptive comparison.*

- **Tie counts.** The observed number lies between the mixed rule at moderate noise and the quantile rule.
- **Tie shares by position.** The flat observed profile resembles the quantile rule. The mixed and heap rules concentrate ties late.
- **First act.** In the data the first act's mean score is about one point below the overall mean (90.82 against 91.76 in the ten-act groups). Under both the quantile and the mixed rule the first act's score follows $p$ itself, whose mean is the pooled mean 91.5, so neither rule produces a lower first score. Under the mixed rule the later positions do not all share the first act's distribution: its second act's distribution already differs from its first.[^mixed] Among the rules here, only rank-based optimisation produces a low fixed first score: 87 for objective A, 86 for top-3 selection (§8.3).

None of this identifies a mechanism.

[^mixed]: The referee's exact counterexample: at $\sigma=0$ with the observed histogram, score 90 has probability $24/199\approx0.1206$ for the first act and $37385/316808\approx0.1180$ for the second.

### 9.5 Selecting the top $K$ with a prior

For a *monotone* quantiser, top-$K$ selection succeeds iff the $K$-th and $(K+1)$-th best qualities fall into different bins. In quantile coordinates, the failure probability is a sum of explicit cell costs.

**Proposition 9.4 [proved].** With two labels, the optimal cut is at the quantile $1-K/n$. The resulting success probability is $\binom nK(K/n)^K(1-K/n)^{n-K}$. So the uniform cut is optimal only when $K=n/2$.

*Proof.* Success means exactly $K$ acts above the cut $t$, which has probability $\binom nK(1-t)^Kt^{n-K}$. This is maximised at $1-t=K/n$. $\square$

**Proposition 9.5 ($K=1$, any $m$) [proved; the referee's argument, checked by us].** Let $f_m$ be the optimal failure probability with $m$ bins, and $t_m$ the optimal lowest cut of the top bin. Then $f_1=1$ and
$$t_m=\frac{n-1}{n-1+f_{m-1}},\qquad f_m=1-t_m^{\,n-1},$$
and the remaining cuts are those of the $(m-1)$-bin optimum scaled by $t_m$.

*Proof.* Split according to the top bin $[t,1]$:

- the two best acts both land in $[t,1]$: failure;
- exactly one act lands in $[t,1]$: success;
- all acts lie below $t$: the problem restarts on $[0,t]$, scaled by $t$.

This gives failure $1-nt^{n-1}+(n-1+f_{m-1})t^n$. Minimising over $t$ gives the stated formulas. $\square$

**Optimal quantisers on twenty labels.**

| $n,K$ | uniform | observed $p$ | optimum | status |
|---|---|---|---|---|
| 10, 3 | 0.784 | 0.610 | 0.8634 | [computed with a global certificate by the referee] |
| 9, 3 | 0.803 | 0.632 | 0.8671 | [computed with a global certificate by the referee] |
| 10, 1 | 0.769 | 0.749 | 0.9162 | [proved, Prop. 9.5] |

Our numerical optimum for $(10,3)$, 0.863406, lies inside the referee's certified interval $[0.863405,\,0.863422]$. That interval comes from an integer grid computation plus a Hessian bound; we have not checked the Hessian bound ourselves.

**Shape of the optimal quantisers.**

- For $K=3$, $n=10$ there is one wide bottom bin with 39% of the mass, so every clearly weaker act gets the floor. Eighteen narrow bins of 2.2–6.1% each cover the quantiles 0.39–0.91, where the third and fourth best acts are likely to fall. The top bin holds 9%.
- For $K=1$ the bottom bin holds 59.9% of the mass, and the remaining bins shrink upwards from 6.7% to 1.0%.

The observed frequencies are largest (10–12% per score) in the middle of the field, which means coarse resolution there. Under this model they lose 25.4 percentage points of top-3 separation against the optimum (0.610 against 0.863), a relative loss of 29%.

In short, selection rewards fine resolution above the middle and coarse resolution at the bottom, the same lesson as in §8.

---

## 10. Several judges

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

### 10.1 Selecting three of ten by a panel [simulated]

We use the same panel model with $m=20$ and $n=10$, scores $79+$label, and $J$ judges sharing one policy. The three highest totals advance, with ties broken uniformly at random. Runs: $N=20{,}000$, seed 2026, standard errors $0.003$–$0.0035$. The referee's independent implementation reproduces the first table.

The C1 and C2 rows use one specific optimal policy each: on ties between optimal labels, the lowest optimal label is taken (§8.3). The table reports the probability that the advancing set is exactly the true top 3, after tie-breaking.

| $\sigma$ | $J$ | C1 policy | C2 policy | A, heap-low | B |
|---|---|---|---|---|---|
| 0.3 | 7 | 0.594 | 0.609 | 0.749 | 0.739 |
| 0.3 | 9 | 0.602 | 0.623 | 0.764 | 0.755 |
| 1 | 7 | 0.296 | 0.315 | 0.406 | 0.411 |
| 1 | 9 | 0.318 | 0.344 | 0.443 | 0.453 |

The low C rows come from these particular policies, not from single-judge C-optimality as such. The lowest-label convention gives every act below the provisional top 3 the floor score. With noise, a true top-3 act that one judge misperceives as weak then loses many points, and the effect is largest at late positions: under the C1 policy at $\sigma=0.3$, $J=7$, a true top-3 act advances with probability $0.92$ at position 1 but $0.50$ at position 10.

Clamping the same policies (Theorem 8.2) keeps their single-judge optimality. The referee's simulation with clamping gives the following; we have not rerun it.

| $\sigma=0.3$ | C1 raw | C1 clamped | C2 raw | C2 clamped |
|---|---|---|---|---|
| $J=7$ | 0.594 | 0.737 | 0.609 | 0.737 |
| $J=9$ | 0.602 | 0.751 | 0.623 | 0.756 |

With clamping, the C1 policy at $J=7$ advances a true top-3 act at position 10 with probability $0.860$, up from $0.498$. So among single-judge optima, the choice among tied labels matters for panels.

*Validation.* At $\sigma=0$ and $J=1$ the C1 simulation gives:

- $0.9413$ for strict top-3 separation, against the exact $0.94353$ (a deviation of about 1.4 standard errors);
- $0.9450$ for the correct advancing set after tie-breaking.

The second is a different event from C1: a tie at the cut can still resolve correctly.

---

## 11. Data: first-round scores of a televised comedy contest, 2001–2025

> **Status.** This section is descriptive. It reports the quantities that the models of §§2–10 and §12 take as input, and places them beside those models. It does **not** validate any model: the judges' strategies are unobserved, and there are only 21 contests. Two permutation tests were fixed in advance (T1 and T2 in §11.4). Every other $p$-value below is a further measure of the same hypothesis as T1, not an additional test. Three facts rest on a person viewing broadcasts rather than on documents: the judge-to-column assignment in 2001 and in 2006, and the order of commitment and disclosure (§11.4). No judge or act is named. The comparisons with the models are not independent checks of them. All numbers are copied from the program outputs listed at the end of the section, and every ranking uses integer or rational arithmetic.

### 11.1 Data and sources

**Scope.** The contest is the M-1 Grand Prix, an annual competition for manzai (stand-up comedy duos) broadcast in Japan (official site <https://www.m-1gp.com/>). In the first round of the final, each act performs once, and each judge gives it an integer score of at most 100 right after the performance. The three acts with the highest totals advance to a final round (two acts in 2001). We use every final held so far: 2001–2010 and 2015–2025, 21 contests in all. There was no contest in 2011–2014. The 2026 final had not been held when the data were collected (19 December 2026).

**Table 11.1.** Size of the first round.

| years | acts per final | judges | first-round cells |
|---|---|---|---|
| 2001 | 10 | 7 judges + 3 audience venues | 100 |
| 2002–2010 | 9 | 7 | 63 per year |
| 2015 | 9 | 9 | 81 |
| 2016 | 9 | 5 | 45 |
| 2017–2023 | 10 | 7 | 70 per year |
| 2024–2025 | 10 | 9 | 90 per year |

There are 199 acts and 1,463 first-round cells. In 2001 the official total also included three audience venues, each contributing 0–100 points (100 spectators with one point each). All analyses of judges exclude these three columns, which leaves 151 judge-years, 1,433 judge cells and 37 people. One short name in the source tables covers two different people, and they are kept apart. The data also contain the 446 final-round vote cells.

**Running order.** The order was drawn by lot in every year, but the procedure changed. In 2001–2004 the lots were drawn on the day of the final, and in 2005–2016 at the press conference that announced the finalists. From 2002 to 2016, the act that came through the same-day repechage was placed last. In our data it is last in all 15 of these contests. Since 2017 the order has been drawn live during the broadcast, one lot at a time, and the repechage act is part of the draw. There was no repechage in 2001. The position is therefore random for every act in 2001 and from 2017 on, and for every act except the last in 2002–2016. All permutations below permute positions only among the acts whose position was drawn, and the same permutation is applied to all judges of a contest.

**Sources and cross-checking.** The primary source is the Japanese Wikipedia: the main article for 2001–2010, and one article per contest from 2015 on. Revision ids are in `data/sources.md`. The second source is the archive of the official site. For 2021 the official page shows scores only as images, so a news article listing every judge's scores is used instead (<https://www.oricon.co.jp/news/2218321/full/>). On the official pages for 2022–2025, judges' names are rendered from image sprites, which were read by eye. Both sources were parsed by program and compared cell by cell.

- **Scores:** 1,443 cells compared, 36 disagreeing. All 36 come from two cases where the score columns agree but two adjacent column headers are swapped: 2001 (18 cells) and 2006 (18 cells). In each case a person checked one act in a broadcast recording (19 December 2026). The seating order and the scores shown agree with the Wikipedia assignment, so the archive's headers are transposed. For 2006, two personal blog posts from the day of the broadcast and the day after also agree with Wikipedia. Only the judge-by-judge lists depend on which judge is which.
- **Totals:** for all 199 acts, the judges' scores sum to the published total in both sources.
- **Final-round votes:** agree judge by judge in every year. For 2021 they rest on a single article (<https://natalie.mu/owarai/news/458406>).
- **Advancement:** the official rule reproduces the advancing acts in all 21 years. The rule is: highest total first; on equal totals, the act scored higher by more judges ranks higher.
- **A non-independent repository:** <https://github.com/shinjimatsumiya/m1-order-effect> (2017–2025) agrees in all 670 overlapping cells. It was itself transcribed from the same two sources, so this is a transcription check. It carries no license and was used only for comparison.

### 11.2 The empirical score distribution

**Table 11.2.** Judge scores by period. $p_i$ is the share of cells with score $i$ and $H=-\sum p_i\log p_i$. Standard deviations and skewness use population formulas.

| period | cells | mean | s.d. | min | Q1 | median | Q3 | max | skewness | distinct scores | $1/\sum p_i^2$ | $\exp(H)$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2001–2007 | 448 | 84.54 | 8.38 | 50 | 80 | 85 | 90 | 99 | −1.09 | 36 | 20.89 | 25.00 |
| 2008–2010 | 189 | 89.72 | 4.03 | 79 | 87 | 90 | 92 | 100 | 0.10 | 21 | 12.81 | 15.15 |
| 2015–2019 | 336 | 90.62 | 3.26 | 80 | 89 | 90.5 | 93 | 99 | −0.21 | 20 | 10.87 | 13.11 |
| 2020–2025 | 460 | 92.12 | 2.85 | 84 | 90 | 92 | 94 | 99 | −0.17 | 16 | 10.39 | 11.53 |

The distribution narrows mainly from below. The mean rises from 84.5 to 92.1, the standard deviation falls from 8.4 to 2.9, and the lowest score rises from 50 to 84, while the highest stays at 99 or 100. The yearly standard deviation is 10.7 in 2001 and 9.1 in 2002. It is 5.2–7.0 in 2003–2007 and 3.6–4.3 in 2008–2010. From 2015 on it is 2.4–4.0, and at most 3.2 in every year except 2018. The window 85–95 holds 224 of 448 cells in the first period and 400 of 460 in the last. The effective numbers of labels fall from about 21–25 to about 10–12. From 2015 on the yearly $1/\sum p_i^2$ lies between 8.4 and 12.5. Per-period histograms are in `outputs/data/empirical_hist_<period>.csv`, for use in the cardinal model of §9.

**The range each judge used.** For each judge-year we also record the realised range $m=\max-\min+1$. It is selected by the outcome: a judge who gives all $n$ acts different scores must have $m\ge n$. It is therefore a description, not the label count of §2, which is fixed before the first act. §11.3 uses a label set fixed in advance instead.

**Table 11.3.** Realised range and ties per judge-year. $L(n,m)$ is the clairvoyant bound of §2, which equals the optimum $V(n,m)$ throughout this range (Theorem 5).

| period | judge-years | $m$ quartiles | $m$ range | median distinct scores | median tied pairs | no tie | $m<n$ | $\sum L(n,m)$ |
|---|---|---|---|---|---|---|---|---|
| 2001–2007 | 49 | 15 / 17 / 21.5 | 10–31 | 7 | 2 | 8 | 0 | 10.771 |
| 2008–2010 | 21 | 9.5 / 11 / 15 | 8–19 | 7 | 2 | 1 | 3 | 1.468 |
| 2015–2019 | 35 | 7 / 10 / 12 | 6–17 | 7 | 3 | 1 | 14 | 0.801 |
| 2020–2025 | 46 | 7 / 9 / 10 | 4–12 | 7 | 3 | 2 | 31 | 0.065 |
| all | 151 | 9 / 11 / 16 | 4–31 | 7 | 3 | 12 | 48 | 13.106 |

The range has narrowed, but the median number of distinct scores has stayed at 7. The most frequent tie structures are 2-2 (36 judge-years), a single tied pair (26), 2-2-2 (25), 3-2-2 (13), no tie (12) and 3-2 (12). The widest range, 31, gives $h(31)=\lfloor\log_2 32\rfloor=5$ in Theorem 1, so even that range guarantees strict order for at most 5 acts, against 9 or 10 in the contest. Over the 151 judge-years, $h=2$ occurs 8 times, $h=3$ 94 times, $h=4$ 47 times and $h=5$ twice. In 48 judge-years $m<n$, so ties were forced and $L(n,m)=0$. If every judge-year had played optimally on its realised range, $\sum L$ would bound the expected number of tie-free judge-years. The bound is 13.11 against 12 observed. Because $m$ is selected by the outcome, this agreement is one of order of magnitude only.

**Differences between judges.** Within one year, the standard deviation of the judges' mean scores is 2.0–8.1 in 2001–2007, 0.9–2.1 in 2008–2010, 0.5–1.2 in 2015–2019 and 0.9–1.4 in 2020–2025. The standard deviation of one judge's scores within one year has quartiles 2.38 / 3.20 / 4.79 over the 151 judge-years. From 2008 on, the differences between judges' means are small compared with the spread of each judge's own scores. To see whether a judge's level persists, take each judge-year's mean minus the mean of all judges that year. For the 23 people who judged in two or more years (137 judge-years), the standard deviation of their average deviation is 1.63 across people. The median of each person's standard deviation across years is 1.08. Of the total variance of the deviations (7.04), 4.17, or 59%, lies within persons. Over 114 pairs of consecutive appearances of the same person, the deviations have Pearson correlation 0.56.

### 11.3 An a-priori label set, and three benchmarks for ties

**The 80–99 band.** Since 2015 every first-round score lies in 80–99. Taking labels $k=1,\dots,20$ for scores $79+k$ gives $m=20$, fixed in advance, for every judge-year. The share of judge cells in this band is 0.50 in 2001 and 0.59 in 2002. It is 0.825–0.968 in 2003–2007. From 2008 on only two cells lie outside (100 in 2009, 79 in 2010), and in 2015–2025 all 796 cells are inside. The main set for this subsection is 2015–2025: 81 judge-years, 14 with $n=9$ and 67 with $n=10$. Adding 2008–2010, without the two judge-years with an out-of-band score, gives 100 judge-years, with close results (`outputs/data/band20_summary.md`). The band is about twice the effective number of labels of Table 11.2: the scores 80–83 hold 9 of the 796 cells.

**Table 11.4.** Main set, 796 cells.

| score | 80 | 81 | 82 | 83 | 84 | 85 | 86 | 87 | 88 | 89 | 90 | 91 | 92 | 93 | 94 | 95 | 96 | 97 | 98 | 99 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all cells | 1 | 1 | 2 | 5 | 5 | 14 | 16 | 31 | 49 | 86 | 96 | 88 | 85 | 97 | 83 | 58 | 43 | 24 | 9 | 3 |
| first act | 0 | 0 | 1 | 1 | 1 | 5 | 1 | 5 | 4 | 14 | 10 | 8 | 7 | 8 | 9 | 2 | 3 | 2 | 0 | 0 |

Per judge-year, the width actually used has quartiles 7 / 9 / 11. The room left above the highest score ($99-\max$) has quartiles 2 / 3 / 5, and the room below the lowest ($\min-80$) has 6 / 8 / 9.

**Benchmark 1: the rank model on 20 labels.** By the recursion of §2 (equal to $V$ here by Theorem 5), $V(10,20)=308407/1814400\approx0.170$ and $V(9,20)=50447/181440\approx0.278$. The objective-A optimal first label is 8 or 13 for both $n$, that is, a score of 87 or 92 (§8.3). Under objective B (§7), the minimum expected number of tied pairs is $223033/90720\approx2.458$ for $n=10$ and $10421/6048\approx1.723$ for $n=9$, with optimal first score 89 or 90. Three of the 81 judge-years have no tie, against $\sum V(n,20)=15.28$ if each judge-year followed the objective-A optimum on all 20 labels. The observed mean number of tied pairs is 3.478 for $n=10$ and 2.643 for $n=9$, 270 in all, against 188.84 at the objective-B optimum. Of the 81 first acts, 12 received 87 or 92 and 24 received 89 or 90. These figures are placed beside the theory only. They do not show which objective, if any, a judge follows. The gap between 3 and 15.28 agrees with the observation that judges use only part of the band.

**Benchmark 2: the realised range.** This is Table 11.3.

**Benchmark 3: the cardinal model.** If a judge maps quality to a score by a fixed rule, independently of the other acts, the expected number of tied pairs is $\binom n2\sum p_i^2$ (Proposition 9.1(1)). The judge-year's own scores cannot estimate $p$ without circularity: with the unbiased estimator below, $\binom n2\hat\theta_U=T$ exactly, where $T$ is the observed number of tied pairs. So $\sum p_i^2$ is estimated from other scores. The plug-in $\sum_i(c_i/N)^2$ from a histogram of $N$ scores is biased upward, since its expectation under independent sampling is $\theta+(1-\theta)/N$. We use the unbiased collision estimator $\hat\theta_U=\sum_ic_i(c_i-1)/(N(N-1))$.

There are two kinds of reference. The first is conditional random allocation. Within a stratum (the period, one year, or one person's judge-years in the period), keep the multiset of scores and each judge-year's number of acts, and deal the scores out at random. The expected number of tied pairs is exactly $\sum\binom n2\hat\theta_U$. The second uses only scores from outside the judge-year: the same year's other judges, or the same person's other years in the period.

**Table 11.5.** Observed tied pairs against the cardinal benchmarks (unbiased estimator).

| period | judge-years | observed $\sum T$ | random allocation: period | random allocation: year | random allocation: person | same year, other judges | same person, other years: judge-years, observed, benchmark |
|---|---|---|---|---|---|---|---|
| 2001–2007 | 49 | 125 | 83.59 | 93.73 | 114.75 | 94.52 | 44, 94, 85.46 |
| 2008–2010 | 21 | 55 | 55.32 | 53.42 | 57.49 | 53.46 | 16, 41, 45.47 |
| 2015–2019 | 35 | 113 | 129.35 | 131.39 | 120.27 | 130.87 | 26, 85, 88.58 |
| 2020–2025 | 46 | 157 | 195.12 | 195.04 | 193.04 | 194.34 | 42, 147, 174.76 |
| 2015–2025 | 81 | 270 | 316.03 | 326.43 | 318.85 | 325.21 | 71, 238, 280.78 |

Per judge-year in 2015–2025, the observed mean is 3.33. The random-allocation benchmarks give 3.90, 4.03 and 3.94, and the same year's other judges give 4.01. For the 71 judge-years with another year available, the same person's other years give 3.95 against 3.35 observed. These are the figures used in §9.2. The observed total is below every benchmark in 2015–2019 (by 6–14%) and in 2020–2025 (by about 19%). It is close in 2008–2010 and above in 2001–2007. Failure of independent sampling alone is enough to produce a shortfall like the one after 2015. For example, a fixed rule gives fewer ties than independent draws whenever a year's acts are spread more evenly in quality than random draws. So the shortfall is not evidence about how judges score. Pooling judges whose distributions differ makes $\sum p_i^2$ no larger than the weighted average of their own values, so the year and period benchmarks tend to understate the ties expected from one judge. Across judge-years, $T$ correlates weakly with the outside benchmarks. The Pearson correlation is 0.15 with the same year's other judges (151 judge-years) and 0.34 with the same person's other years (137).

### 11.4 Running order and the first-round outcome

**Where each position falls in the judge's own scores.** For every judge cell we record three quantities:

- (a′) the score's position in the judge's final range, $(s-\min)/(\max-\min)$;
- (b′) whether the score equals the judge's score for some earlier act;
- (c′) whether it falls outside the range used so far.

For (b′), the expectation under an order independent of scores is computed exactly. It holds each judge's multiset of scores fixed.

**Table 11.6.** All 151 judge-years.

| position | cells | (a′) median | at judge's min | at judge's max | (b′) tied with earlier | (b′) if order independent | (c′) outside range so far |
|---|---|---|---|---|---|---|---|
| 1 | 151 | 0.375 | 28 | 9 | 0 | 0 | — |
| 2 | 151 | 0.333 | 26 | 10 | 0.033 | 0.073 | 0.967 |
| 3 | 151 | 0.400 | 21 | 7 | 0.093 | 0.140 | 0.609 |
| 4 | 151 | 0.556 | 17 | 21 | 0.159 | 0.201 | 0.464 |
| 5 | 151 | 0.600 | 5 | 32 | 0.311 | 0.258 | 0.391 |
| 6 | 151 | 0.500 | 24 | 27 | 0.265 | 0.311 | 0.351 |
| 7 | 151 | 0.500 | 19 | 28 | 0.384 | 0.361 | 0.265 |
| 8 | 151 | 0.500 | 15 | 17 | 0.450 | 0.407 | 0.185 |
| 9 | 151 | 0.667 | 14 | 29 | 0.457 | 0.446 | 0.179 |
| 10 | 74 | 0.500 | 11 | 10 | 0.622 | 0.532 | 0.122 |

Position 9 in 2002–2016 is the repechage act, and position 10 exists only in 2001 and 2017–2025. The first act sits low in the judge's final range: 28 of 151 first-act scores are the judge's lowest of the year. Ties with an earlier act are rarer than the order-independent expectation at positions 2–4 and more frequent at positions 5 and 7–10. In the 80–99 main set, the median room above the highest score so far shrinks from 9 before position 2 to 3 before position 8. The room below stays at 8–10. The median first-act score is 84, 88, 89 and 93 in the four periods of Table 11.2. In 2020–2025 the second act scored below the first in 36 of 46 judge-years.

**The two pre-specified tests.** Both were fixed before they were computed. The null is a uniform within-contest permutation of the drawn positions. We used 20,000 permutations, seed 20261219, two-sided $p=(1+\#\{|T-\bar T|\ge|T_{\rm obs}-\bar T|\})/(N+1)$, and a Bonferroni level of $0.05/2$.

- **T1**, the mean (a′) of the first acts: observed 0.4002, permutation mean 0.4860, $p=0.1247$. Not below the corrected level.
- **T2**, $\sum$ position $\times$ [tied with an earlier act]: observed 2654, permutation mean 2555.5, $p=0.0064$. Below the corrected level.

T2 says that, with each judge's scores fixed, ties fall at later positions more often than a random order would place them. In the exact enumerations of §7 the probability of being in a tie also rises with position. The directions agree. This is not a test of the model.

**Passing to the final round.**

**Table 11.7.** Acts passing by position, 2002–2025 (top three of 9 or 10).

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| passed / entries | 3/20 | 3/20 | 4/20 | 8/20 | 8/20 | 8/20 | 6/20 | 6/20 | 11/20 | 3/9 |
| without the fixed-last repechage acts | 3/20 | 3/20 | 4/20 | 8/20 | 8/20 | 8/20 | 6/20 | 6/20 | 3/9 | 3/9 |

Without an order effect, each position would pass about 6.4 times, or 5.8 without the fixed-last repechage acts. Positions 1–3 passed 10 times in 60, and positions 4–6 passed 24 times in 60. The first half of the order passed 20 of 89 times, and the second half 34 of 89 (26 of 78 without the repechage acts). The first act passed once in nine contests in 2002–2010 and twice in eleven in 2015–2025. In 2001 the acts at positions 1 and 10 were the two finalists. The repechage act passed in 8 of 11 contests where it was fixed last, and in none of the 9 since 2017, where its position was drawn. Position and entry route are confounded in the earlier contests.

Over all 21 contests the mean first-round rank (ties averaged) is 6.29 at position 1, 6.71 at position 2, and 4.21–5.05 at positions 4–9. The mean standardized total is −0.45 and −0.53 at positions 1 and 2, and 0.04–0.37 at positions 4–10. The mean within-contest correlation between position and rank is −0.240, against a permutation mean of −0.072 (two-sided $p=0.015$). The first act's normalized rank $(r-1)/(n-1)$ averages 0.627 against 0.514 ($p=0.105$). These two $p$-values were not pre-specified. They measure the same hypothesis as T1, carry no multiplicity adjustment, and are not an additional confirmation. With 21 contests the power to detect a moderate effect is low.

Fifty-three acts reached the final in two or more years (149 appearances). After subtracting each act's own mean normalized position and rank, the correlation is −0.21 and the slope −0.19. A move from first to last position goes with a rank better by about 1.5 places in a field of nine. Without the 11 fixed-last repechage appearances the values are −0.19 and −0.18. This removes each act's level, but not changes between years or differences in the field.

**What judges can see.** When a judge scores act $t$, all scores for acts $1,\dots,t-1$ have been shown on air with the running totals. In the broadcasts that were checked, each judge's score for act $t$ is final before the scores for act $t$ are announced. Only then does the judge see the other judges' scores for that act. A person viewing broadcasts confirmed this (19 December 2026). It is not tied to particular years, and we found no written source for it. Of the three conditions of §12 (no disclosure, disclosure before commitment, disclosure after commitment), the contest corresponds to disclosure after commitment.

**Traces of a response to the other scores.** For judge $j$ and position $k\ge3$, let $x$ be $j$'s score for act $k-1$ minus the other judges' mean for that act. Let $y$ be $j$'s score for act $k$ minus $j$'s mean over acts $1,\dots,k-1$. Over 1,131 cells the slope of $y$ on $x$ is −0.131. Giving each judge another judge's $x$-series within the contest (2,000 random derangements) yields slopes with median 0.020 and a 2.5–97.5% range from −0.054 to 0.101. Regression to the mean produces the same sign, because $x$ and $y$ share $j$'s score for act $k-1$. The slope therefore cannot be attributed to the disclosure. With $y_2$, $j$'s score for act $k$ minus the others' mean for act $k$, the slope on $x$ is 0.509. The slope on the corresponding difference two acts earlier is 0.479 (2015–2025: 0.178 and 0.167). A judge's difference from the panel persists within a contest, and the most recent difference predicts no better than an earlier one. From 2015 on, the between-judge standard deviation on each act shows no trend with position: its mean by position is 1.80–2.25, and its mean within-contest correlation with position is −0.035.

**The cut to the final.** In 96 of 151 judge-years the judge's own four highest scores contain a tie. In 36 the third and fourth are equal. On the panel's totals, the third place exceeds the fourth by a median of 6 points (quartiles 2.5 / 6 / 10.5, range 1–38). The difference is 1 point in 2006, 2024 and 2025. In 2001 the third–fourth boundary was not the cut. In the 2015–2025 main set, the act placed third received the higher score from 45 of 81 judge-years, an equal score from 11 and a lower score from 25. In 44 of 81, a judge gave one of the finalists the same score as an act that did not advance.

### 11.5 Aggregation rules (summary)

We treat each judge's scores as a weak order and recompute the top three and the top act under these rules:

- Borda with tied ranks averaged;
- the sum of ranks with ties given the higher rank;
- Copeland (a pairwise tie counts 1/2);
- exact Kemeny (dynamic programming over subsets);
- majority judgment;
- the sum with each act's highest and lowest scores removed;
- the sum of per-judge z-scores, evaluated to 80 digits with every comparison certified.

**Table 11.8.** Years in which the outcome under some rule differs from the official total.

| | years | rules under which the outcome differs |
|---|---|---|
| top three differ | 2006 | Copeland, majority judgment, trimmed sum, Kemeny |
| | 2008 | z-score sum |
| | 2009 | Borda, Copeland, majority judgment, Kemeny |
| | 2015 | Borda, rank sum (ties high), Copeland, Kemeny |
| | 2025 | rank sum (ties high) |
| top act differs | 2007 | z-score sum |
| | 2010 | majority judgment, trimmed sum, z-score sum |
| | 2023 | Borda, rank sum (ties high) |

Cases where only some of several Kemeny-optimal orders differ (2002, 2017, 2020, 2024, 2025) are not counted. A Condorcet winner exists in 18 of 21 years, and it is always the act with the highest total. In 2002, 2017 and 2020 the two leading acts tie pairwise. In 2023 the Borda winner differs from the Condorcet winner.

**Margin of victory.** Measure a change in the scores by $\sum_{j,a}|s'_j(a)-s_j(a)|$. The minimal change that alters the top three is $\min_{x\notin I,\,y\in I}(g_{xy}+\epsilon_{xy})$. Here $I$ is the official top three and $g_{xy}=T(y)-T(x)$. The correction $\epsilon_{xy}\in\{0,1\}$ is decided by a dynamic program over judges: whether $g_{xy}$ unit changes can equalize the totals while turning the tie-break toward $x$. The minimum is 1 point in 2006 and 2024, and the maximum 38 points in 2007. The minimal change of the top act is 1 point in 2010. Proofs are in `outputs/data/methods.md`.

**Prior work on these data.** The repository cited in §11.1 estimates a first-position effect on the 2017–2025 scores with a within-year permutation test. Arai and Okazawa study running-order effects in a different televised comedy contest (*J. Econ. Behav. Organ.* 234 (2025) 107009, <https://ideas.repec.org/a/eee/jeborg/v234y2025ics0167268125001283.html>). A blog post discusses per-judge z-scores for this contest (<https://zenn.dev/konchu/articles/fd924d70464d8a>). For 2024 it reports a swap of third and fourth place on what it describes as simulated input. On the published 2024 scores, the exact z-score sum leaves the top three unchanged. Social-choice analyses of other judged competitions are discussed in §13. In the literature we searched we found no application of the rules above, of margin-of-victory computations, or of an online-labelling bound to this contest's scores.

*Program outputs used in this section:* `outputs/data/empirical_summary.md`, `outputs/data/empirical_ties_benchmark.csv`, `outputs/data/empirical_hist_<period>.csv` (scripts/empirical.py); `outputs/data/band20_summary.md` (scripts/band20.py); `outputs/data/desc_summary.md`, `outputs/data/desc_position.csv` (scripts/descriptive.py); `outputs/data/order_summary.md` (scripts/order.py); `outputs/data/summary.md`, `outputs/data/rules.csv`, `outputs/data/margin.csv`, `outputs/data/methods.md` (scripts/analyze.py, scripts/summarize.py); `data/sources.md`, `data/rules.md`, `outputs/data/crosscheck.txt` (scripts/crosscheck.py). `scripts/run_all.sh` reruns the chain from the saved raw files.

---

### 11.6 Close margins at the cut

Section 11.4 found that late positions pass to the final round more often than early ones. Here we ask whether this depends on how close the contest is at the boundary. If the running order matters mostly when two acts are nearly equal, its trace should be strongest between acts whose totals are close. Every number is copied from `outputs/data/gapstyle_summary.md` (script `scripts/data/gapstyle.py`). This subsection and §11.7 add no hypothesis test. The permutation figures are reference intervals for description. Specific contests and acts are not named.

**Gaps at the boundary.** Let $g_{34}$ be the difference in totals between the official third and fourth places, and define $g_{23}$ and $g_{45}$ likewise. Over the 21 contests, the median of $g_{34}$ is 6 points, with range 1–38. The median of $g_{23}$ is 8 (range 0–45) and the median of $g_{45}$ is 3 (range 0–29). We call a contest *close at the cut* when $g_{34}$ is at most the number of score columns, that is, less than about one point per judge on average. In the first contest the cut was between second and third place, so it is left out of the comparisons (i) and (ii). Of the remaining 20 contests, 13 are close at the cut and 7 are not.

**(i) Who performed later.** In the 13 close contests, the third-placed act performed later than the fourth-placed act in 5. In the 7 others it did so in 3. Pairs that contain a repechage act fixed in the last position are excluded in a second count, which gives 4 of 12 and 1 of 5. At the cut itself, then, the act placed third did not perform later more often than not, in either group.

**(ii) Judge by judge.** For each judge we compare the scores given to the third- and fourth-placed acts.

**Table 11.9.** Judges' scores for the official third against the fourth place.

| contests | judge comparisons | third scored higher | equal | fourth scored higher |
|---|---|---|---|---|
| close at the cut (13) | 97 | 50 | 12 | 35 |
| not close (7) | 47 | 33 | 4 | 10 |

In close contests the panel is more evenly split, as the definition of closeness implies. In 47 of 97 comparisons the judge either tied the two acts or preferred the act that did not advance.

**(iii) All adjacent ranks.** For every pair of acts in adjacent official places, in all 21 contests, we record whether the higher-placed act performed later. Places are ordered by total and, on equal totals, by the number of judges who scored one act above the other. Two adjacent pairs remain tied after both steps. Officially they share a place, so neither act can be called higher, and both pairs are excluded. This leaves 176 pairs. No tied pair lies at the third–fourth boundary, so (i) and (ii) are unaffected. In §11.7 the two acts of each tied pair receive their average rank. If position played no role, this share would be about one half in every band of gap sizes. As a reference we permute the drawn positions within each contest (10,000 permutations, seed 20261219; the repechage act stays last in the years when it was fixed). We report the mean share and the 2.5–97.5% range of the permutation distribution.

**Table 11.10.** Share of adjacent pairs in which the higher-placed act performed later, by the gap in totals per score column.

| gap per column | pairs | higher act later | share | permutation mean | 2.5–97.5% |
|---|---|---|---|---|---|
| 0 (equal totals, resolved by judges) | 9 | 3 | 0.333 | 0.554 | 0.222–0.889 |
| (0, 1] | 97 | 47 | 0.485 | 0.500 | 0.423–0.577 |
| (1, 2] | 43 | 25 | 0.581 | 0.523 | 0.395–0.651 |
| (2, 4] | 19 | 12 | 0.632 | 0.500 | 0.316–0.684 |
| > 4 | 8 | 5 | 0.625 | 0.500 | 0.250–0.750 |

Without the pairs that contain a fixed-last repechage act, the shares are 0.250 (8 pairs), 0.483 (87), 0.564 (39), 0.647 (17) and 0.667 (6). All observed shares lie inside their reference ranges. Among the closest pairs, with gaps of at most one point per column, the share is 0.485 on 97 pairs, close to one half. In the bands with larger gaps the shares lie between 0.56 and 0.67. One might expect position to matter most where acts are nearly equal. The models of §12 do not imply this. Their results concern gaps in latent quality, and they do not imply a monotone pattern across bands of observed score gaps, which already contain any order effect and the judges' noise. Descriptively, the smallest observed gaps do not show the largest departure from one half. The above-half shares at larger gaps agree in direction with the overall association between position and rank in §11.4. With 176 pairs spread over five bands, none of these differences is well determined. The permutation ranges are reference distributions under random positions, not confidence intervals for an effect.

### 11.7 The sequence of styles

A second question is whether an act is scored differently when it follows an act of the same kind. Answering it needs a style label for each act. Any such label involves judgement, so we fixed a mechanical rule and applied it before the labels were joined to any score.

**Classification rule.** The source for each act is the "style" section of its article on the Japanese Wikipedia. The article title is taken from the links in the saved contest pages, and each article was fetched once on 19 December 2026. Only the section whose level-2 heading contains the word for style is read. References and comments are removed, and link targets are replaced by their displayed text. Two keyword families are searched for: one names a conversational form of manzai, the other a form built around an acted scene.

- An act matching only the first family is **type A**.
- An act matching only the second is **type B**.
- An act matching both is **mixed**.
- An act whose style section matches neither is **type C**. This group mixes acts with another style and acts whose style is described without these words.
- An act whose article has no style section is **unknown**.

The label is per act and reflects the current article, so it ignores changes of style between years. The rule is in `data/styles_rules.md`. The per-act label file (source URL and matched phrase for each act) and the per-act derived tables are not part of the public repository; the scripts regenerate them from the rule. The assignment script reads only the year, the position and the name of each act, and no score column. The rule was amended once before joining: link targets had produced spurious double matches, which we found while reading the matched phrases.

**Coverage.** The strict scheme uses types A and B only. It labels 44 of the 199 appearances (21 A, 23 B), 35 of the 108 in 2015–2025. The broad scheme adds mixed and type C. It labels 156 of the 199 appearances (A 21, B 23, mixed 37, C 75, unknown 43), and 105 of the 108 in 2015–2025.

**Levels by type.** These differences belong to the types themselves, not to the sequence. In mean standardized score $z$ (each judge-year standardized, then averaged over judges), type A averages 0.27, type B 0.07, mixed 0.24 and type C −0.18 over all years. The pass counts are 7/21, 9/23, 15/37 and 16/75. Any comparison of sequences must remove these levels. A sequence in which one type is more common, and is followed more often by the same type, would otherwise show the type's level as a sequence effect.

**Same or different from the previous act.** Under the strict scheme, only 14 acts have a labelled predecessor (4 same, 10 different). Their difference in mean $z$ (same minus different) is −0.65. The reference ranges below are about two points wide, so the strict scheme carries almost no information. Under the broad scheme, 116 acts over all years have a labelled predecessor, 44 of them the same type.

**Table 11.11.** Broad scheme, all years. $c$ is the number of consecutive preceding acts of the same type.

| group | acts | mean $z$ | mean normalized rank | passed | mean between-judge s.d. |
|---|---|---|---|---|---|
| different type from the previous act | 72 | 0.146 | 0.446 | 28/72 | 2.14 |
| same type, $c=1$ | 34 | −0.225 | 0.574 | 4/34 | 2.80 |
| same type, $c=2$ | 9 | 0.327 | 0.372 | 4/9 | 2.10 |
| same type, $c\ge3$ | 1 | 0.725 | 0.222 | 1/1 | 3.16 |

The difference in mean $z$, same minus different, is −0.236. We compare it with two references, 2,000 permutations each:

- **(a)** Keep each act's type and permute the drawn positions within each contest. Mean −0.118, 2.5–97.5% range −0.380 to 0.142.
- **(b)** Keep the positions and permute the type labels among the acts of each contest. Mean 0.010, range −0.316 to 0.332.

The mean of (a) is itself negative. This is the level effect described above: same-type pairs come disproportionately from type C, whose level is low. The observed −0.236 should therefore be compared with the mean of (a), −0.118, and not with zero. Reference (b) also breaks the association between type and score, so it is the less relevant of the two. Within single types the differences are mixed in sign. For type C, the most numerous, it is +0.05 (29 same, 23 different). For mixed acts it is −0.28 (11, 15). For types A and B it is −0.63 and −0.69, but each has only 2 same-type cases. Stratifying by position band (2–4, 5–7, 8–10) and current type, and averaging the within-stratum differences with weights equal to stratum size, gives −0.145. This comparison is the closest the data allow to holding the type and the position fixed and varying only what came before. In 2015–2025 alone the broad scheme gives 91 acts, a difference of −0.151, and references (a) −0.420 to 0.206 and (b) −0.335 to 0.399. In every version the observed value lies inside both reference ranges. These ranges are reference distributions, not confidence intervals for an effect.

**Disagreement between judges.** After a same-type act, the between-judge standard deviation is larger on average by 0.52 points over all years. Reference (a) gives a mean of 0.28 and a range from −0.19 to 0.75. In 2015–2025 the difference is 0.11 against a reference range from −0.17 to 0.33. No consistent widening of disagreement after a same-type act is visible.

**Limits.** Both subsections are descriptive and have low power: 21 contests, 176 adjacent pairs, and at most 116 acts with a labelled predecessor. The style labels are coarse. They come from encyclopedia text written for other purposes, they ignore the material actually performed in the contest, and type C is a residual group. An act's style may also go with its strength, and the type levels above show differences of that kind. The sequence comparisons remove the type levels only approximately. The assignment script reads no score, but this does not make the labels statistically independent of the scores. The articles were written after the contests and may reflect an act's results. The order of fetching, labelling and joining is recorded only in our notes, and the referee could not verify it. These descriptive comparisons show no clear sequence pattern relative to the chosen references. They do not establish the absence of an effect. The simulations of §12 show limited sensitivity under specified scoring and labelling models; they do not give confidence bounds for real sequence effects.

*Program outputs used:* `outputs/data/gapstyle_summary.md`, `outputs/data/gap_year.csv`, `outputs/data/gap_adjacent.csv` (`scripts/data/gapstyle.py`); `data/styles_rules.md` (`scripts/data/style_titles.py`, `fetch_styles.sh`, `classify_styles.py`). The referee report is `reviews/ANS-288-codex-gap-style.md`.

## 12. Running order, disclosure of the other judges' scores, and revision

> **Status of this section.** The results are mainly simulations of a model; **[proved]** marks proofs given here, **[computed]** exact or deterministic computations, **[simulated]** Monte Carlo with fixed seeds and stated standard errors (SE). Written by an AI system (Anthropic Claude). It was revised once after one referee report by a second AI system (OpenAI Codex, report ANS-285), which re-implemented the model; the revised version has not been refereed again, and no human has checked any proof or computation. The model is compared with the same data that were used to calibrate it (§11), so these comparisons are not independent validation. Everything below is a property of a *model*, not a claim about any real judge's behaviour or any real contest's fairness. We do not claim novelty for any statement; related literature is in §12.9 and §13.

### 12.1 Questions

$J$ judges score $n$ acts in random order, each giving an irrevocable integer right after each act; the three highest totals advance. Within a model calibrated to the data of §11 we ask:

1. **Order.** Does an act of fixed quality advance with a probability that depends on its position $k$?
2. **Disclosure.** How do three regimes compare: (N) judges never see each other's scores; (B) a judge sees other judges' scores *for the current act* before committing; (A) all scores of an act are shown after it has been scored and may influence later acts? The motivating contest announces scores after each act, the *timing* of (A) (confirmed by a person watching broadcasts; we know of no published document stating it). The timing says nothing about reaction strength; $\lambda=0.25$ below is illustrative.
3. **Revision.** If each judge may revise once after the last act (all scores; each by at most $\pm K$; one act; tied acts only), does the order effect shrink?

### 12.2 Model (complete specification)

*Random inputs.* For each simulated contest, one generator (NumPy `default_rng(seed)`) draws, in this order: $q$ ($n$), $c$ ($n$), $e$ ($J\times n$), $b$ ($J$), $\nu$ ($J$), $\zeta$ (1), $d$ (1), all standard normal, then $u$ ($n$) and $v$ ($J\times n$) uniform on $[0,1)$; arrays are drawn for all $N$ contests at once (shape $N\times\cdots$). Every configuration in a table uses the same draws (common random numbers).

*Acts and perceptions.* Position $k$ has quality $q_k$; positions are therefore exchangeable and the running order is uniform. Judge $j$ perceives $x_{jk}=q_k+\tau c_k+\delta d+\sigma e_{jk}$. "True rank" is the rank of $q_k$.

*Target.* Judge $j$ has level $L_j=\mu+\zeta_{sd}\zeta+\beta b_j$ and slope $\kappa_j=\kappa e^{\omega\nu_j}$. For the act at position $k$,
$$t_{jk}=L_j+o_{jk}+g_{jk}\kappa_j z_{jk}-p_k,\qquad z_{jk}=(x_{jk}-\hat m_{jk})/s_0,\quad s_0^2=1+\tau^2+\sigma^2+\delta^2 .$$
The *low start* is $p_k=\eta/k$ ("$1/k$") or $p_k=\eta\,\mathbf 1[k\le3]$ ("step"). Without learning $\hat m_{jk}=0$; with learning $\hat m_{jk}=\sum_{l<k}x_{jl}/(\lambda_0+k-1)$. The disclosure terms $o,g$ are $0,1$ except under (A).

*Scoring rules.* Scores are integers in $80..99$; $\mathrm{rnd}$ is round-half-to-even, $\mathrm{clip}$ clips to $80..99$.
- **R1:** $s=\mathrm{clip}(\mathrm{rnd}(t))$.
- **R3:** let $\ell_S$ ($\ell_W$) be the largest earlier own score among acts perceived lower by more than $\theta$ (by at most $\theta$), $u_S,u_W$ the smallest among acts perceived higher by more than (at most) $\theta$; empty sets give $79$ and $100$. The admissible interval is $[\max(\ell_S+1,\ell_W,80),\ \min(u_S-1,u_W,99)]$; if it is empty, $[\max(\ell_S,\ell_W,80),\ \min(u_S,u_W,99)]$. The score is $\mathrm{rnd}(t)$ clipped to that interval.
- **HEAP-d / MID-d:** let $\ell$ ($u$) be the largest (smallest) earlier own score among acts perceived lower (higher), with $79,100$ if none, and $g=u-\ell-1$. If $g\ge1$: $s=\ell+1+h(g)$ with $h(g)=\max(2^{H-1}-1,\,g-2^H)$, $H=\lfloor\log_2(g+1)\rfloor$ (HEAP), or $s=\ell+1+\lfloor(g-1)/2\rfloor$ (MID). If $g\le0$: $s=u$ if $\ell=79$, or if $u\le99$ and the act is nearer in perception to the upper neighbour; else $s=\ell$. This tie rule uses perception *distances*, so these rules are **not** rank-only.
- **HEAP-b / MID-b:** as above, but an empty gap joins the neighbouring score with fewer earlier acts (the lower one if equal; virtual ends excluded). This is the heap-low/midpoint rule of §§2–7 with the tie rule used there, and is rank-only.

*Disclosure.* (N): $o=0,g=1$. (A): for $k\ge2$, $o_{jk}=-\lambda\,\frac1{k-1}\sum_{l<k}(s_{jl}-\bar s_l)$ with $\bar s_l$ the panel mean; with "spread", for $k\ge3$, $g_{jk}=(\overline{\mathrm{sd}}/\mathrm{sd}_j)^{\lambda m/(m+3)}$, $m=k-1$, where $\mathrm{sd}_j$ is the population SD of judge $j$'s earlier scores floored at 0.5 and $\overline{\mathrm{sd}}$ the mean of the floored SDs. (B), applied to the target before the scoring rule:
- **BSIM** (hybrid, as implemented): $r_i=\mathrm{clip}(\mathrm{rnd}(t_i))$; $t'_j=(1-\lambda)t_j+\frac{\lambda}{J-1}\sum_{i\ne j}r_i$. **BSIM-int** uses $r_j$ in place of $t_j$.
- **BSEQ:** seat 1 uses $t_1$; seat $j\ge2$ uses $(1-\lambda)t_j+\lambda\cdot$mean of seats $1..j-1$'s final scores on this act.
- **Affine inversion (formerly "BBAYES"):** seat $j$ takes seat $j-1$'s final integer score, inverts the target map to $\hat z_{j-1}=(s_{j-1}-L_{j-1}-o_{j-1}+p_k)/(g_{j-1}\kappa_{j-1})$, sets $\hat S=\hat z_{j-1}\sqrt{(j-1)^2v+(j-1)\sigma^2}$ with $v=1+\tau^2+\delta^2$, and reports $z_j=(\hat S+x_j-\hat m_j)/\sqrt{j^2v+j\sigma^2}$. Because the score is quantised, this is a heuristic, not exact Bayesian updating.

*Revision.* After the last act each judge computes $t^{\rm fin}_{jk}=L_j+o^{\rm f}_j+g^{\rm f}_j\kappa_j(x_{jk}-\hat m^{\rm f}_j)/s_0$ (no low start; $\hat m^{\rm f}_j=\sum_l x_{jl}/(\lambda_0+n)$ with learning; under (A) $o^{\rm f},g^{\rm f}$ as above from all $n$ online scores) and $r_{jk}=\mathrm{clip}(\mathrm{rnd}(t^{\rm fin}_{jk}))$. **V1:** $s\leftarrow r$. **VK1/VK2:** $s\leftarrow s+\mathrm{clip}(r-s,-K,K)$, $K=1,2$. **V2:** one act per judge, among the maximisers of $|r_{jk}-s_{jk}|$, is set to $r$: the *earliest* position (V2-e) or one chosen uniformly using $v_{jk}$ (V2-u: the maximiser with the largest $v$). **V3:** every act whose online score equals that of another act of the same judge (determined once, before any move) moves by at most 1 toward $r$. No R3 projection is applied in revision.

*Outcome.* $T_k=\sum_j s_{jk}+0.5u_k$ (random tie-break); the three largest advance. $P_r(k)$ = P(the act of true rank $r$ advances | it is at $k$), $\Pi(k)$ = P(the act at $k$ advances), $D_r=P_r(10)-P_r(1)$, $D_{\rm adv}=\frac12(D_3+D_4)$, $D_{\rm acc}=\frac12(D_3-D_4)$, and the "exact top 3" rate (selected set = true top 3). $D_{\rm adv}\approx0$ does not imply that every position and rank is treated alike.

### 12.3 Calibration

Data: first-round scores 2017–2025 (9 contests, $n=10$, order drawn live by lot; 67 judge-years, 670 cells). Seven summaries are fitted by fixed-point iteration ($N=20{,}000$, $J=7$, seed 11; updates of $\mu,\kappa,\sigma,\beta,\zeta_{sd},\omega$ and, for R3, $\theta$; `calibrate.py`): mean score, mean within-judge-year SD, SD of judge means within a contest, mean pairwise inter-judge correlation, tied pairs per judge-year, SD of contest means, SD of log within-judge SD.

**Parameter sets** (`calib_*.json`; $\tau=0$, $\alpha=0$, $\lambda_0=2$ throughout)

| set | rule fitted | $\mu$ | $\kappa$ | $\sigma$ | $\beta$ | $\omega$ | $\zeta_{sd}$ | $\theta$ | $\eta$ ($1/k$) | learning, $\delta$ |
|---|---|---|---|---|---|---|---|---|---|---|
| base | R3 | 91.786 | 2.654 | 0.833 | 1.019 | 0.256 | 0.575 | 0.112 | 0 | no, 0 |
| anchor | R3 | 92.541 | 2.508 | 0.814 | 1.009 | 0.281 | 0.604 | 0.002 | 1.5 | no, 0 |
| learn | R3 | 91.787 | 2.476 | 0.818 | 1.068 | 0.263 | 0.458 | 0.052 | 0 | yes, 0.5 |
| full | R3 | 92.565 | 2.374 | 0.805 | 1.052 | 0.272 | 0.439 | 0.000 | 1.5 | yes, 0.5 |

"R1 + low start" uses the *anchor* set with R1, "R1 + learning" *learn* with R1; HEAP/MID and disclosure rows use *base* unless stated. Step variants replace $\eta$ and its shape only.

**Table 12.1** [simulated, seed 1011, $N=45{,}000$]

| quantity | data | base (R3) | R1 refitted |
|---|---|---|---|
| mean | 91.764 | 91.772 | — |
| within-judge SD | 2.573 | 2.569 | 2.570 |
| SD of judge means | 1.049 | 1.046 | 1.046 |
| inter-judge correlation | 0.554 | 0.554 | 0.554 |
| tied pairs per judge-year | 3.478 | 3.480 | **4.741** |
| SD of contest means | 0.968 | 0.973 | 0.974 |
| SD of log SD | 0.321 | 0.320 | 0.320 |

R1 has no tie parameter; the fitted R1 gives 4.7 tied pairs against 3.5 (we have not shown that no R1 variant matches). "full" overshoots the ties (3.71) because $\theta$ reaches its floor 0.

*Statistics not used in calibration (same data).* By position: headroom ($99-$ running maximum), share exceeding the judge's previous maximum, share tied with an earlier act, relative position in the judge's final range, mean score; 48 cells. These are other functions of the same observations, not held-out data (the mean of the position means *is* the calibration mean). Against the model's pointwise 95% intervals for a data set of this size, 3 cells fall outside for base and for anchor, 4 for full; the cells are dependent, so this is not a joint test. These summaries do not separate base from low start.

### 12.3a Comparison with the running-order pattern (exploratory)

Tabulation of §11, 2002–2025 (20 contests), acts reaching the top three by position 1–10: 3/20, 3/20, 4/20, 8/20, 8/20, 8/20, 6/20, 6/20, 11/20, 3/9. In 2002–2016 the repechage winner was always last (8 of 11 advanced); excluding it, position 9 gives 3/9. Excluding that act (still counted in the others' ranks) we recomputed, and the referee reproduced:

- mean normalised rank $(r-1)/(n-1)$, midranks for ties (0 = best), by position: 0.661, 0.688, 0.577, 0.469, 0.345, 0.458, 0.454, 0.485, 0.463, 0.500;
- early-minus-late gap $+0.194$: pooled mean over all early cells (positions 1–3) minus pooled mean over all late cells ($k\ge4$, value 0.448). The "$k\ge4$" column of Table 12.1a is the unweighted mean of the seven position means (0.454); the two weightings differ;
- mean within-contest correlation of position with rank: $-0.226$;
- first half $k\le\lfloor n/2\rfloor$: 20/89 advance; second half $k>\lceil n/2\rceil$: 26/78 (the middle act of odd $n$ is omitted; assigning it to the second half gives 32/89);
- judge-standardised score (standardised over each judge's retained acts), positions 1–3 minus $k\ge4$, averaged over contests: $-0.463$;
- reaction traces (2017–2025, $k\ge3$): (R1) slope of $s_k-\bar s_{<k}$ on the judge's deviation from the others at $k-1$, $-0.178$; (R2) slope of the deviation at $k$ on that at $k-1$, $+0.188$; (R3) within-contest correlation of position with the between-judge SD, $+0.039$.

Simulated design: 11 contests with $n=9$ (last act excluded) plus 9 with $n=10$, $J=7$; 2000 replicated data sets (seed 4242); mean and 2.5–97.5% range; trace ranges from all 2000 blocks (first draft: 200). Nine-judge panels (2024–2025) and the special selection of the fixed-last act are not modelled.

Penalty shape, duration, size, $\theta$ and $\lambda$ were chosen *after* seeing these summaries: this is exploration, not confirmation. For $\lambda$: the persistence trace (R2) gives $+0.136$ $[0.014,0.251]$ at $\lambda=0.25$, $+0.219$ $[0.094,0.339]$ at $\lambda=0$, and $+0.020$ $[-0.091,0.134]$ at $\lambda=1$ (level only), against $+0.188$.

**Table 12.1a** [simulated] (`out_validate_order.txt`)

| mechanism (regime A, $\lambda=0.25$) | rank at $k$=1 / 2 / 3 | $k\ge4$ | gap [95%] | P(gap ≥ data) | score $z$-gap | (R1) | (R2) | (R3) |
|---|---|---|---|---|---|---|---|---|
| data | 0.661 / 0.688 / 0.577 | 0.454 | +0.194 | — | −0.463 | −0.178 | +0.188 | +0.039 |
| none (R1) | 0.500 / 0.500 / 0.499 | 0.500 | +0.000 [−0.098, +0.106] | <0.0015 | +0.001 | −0.175 | +0.112 | −0.030 |
| (i) irrevocability, R3 base | 0.500 / 0.500 / 0.499 | 0.500 | +0.000 [−0.099, +0.106] | <0.0015 | +0.001 | −0.160 | +0.136 | +0.011 |
| (i) R3 strict, $\kappa\times0.5$ | 0.501 / 0.500 / 0.500 | 0.500 | +0.000 [−0.099, +0.103] | <0.0015 | +0.001 | −0.117 | +0.346* | +0.119 |
| (ii) low start $\eta=1.5$, $1/k$ | 0.589 / 0.518 / 0.500 | 0.483 | +0.051 [−0.045, +0.155] | 0.002 | −0.138 | −0.151 | +0.149 | +0.062 |
| (ii) low start $\eta=3$, $1/k$ | 0.655 / 0.528 / 0.496 | 0.472 | +0.087 [−0.007, +0.187] | 0.018 | −0.227 | −0.146 | +0.147 | +0.121 |
| (ii) low start $\eta=3$, step | 0.592 / 0.591 / 0.590 | 0.458 | +0.133 [+0.038, +0.232] | 0.118 | −0.335 | −0.131 | +0.144 | +0.221 (edge) |
| (ii) low start $\eta=5$, step | 0.613 / 0.613 / 0.611 | 0.449 | +0.164 [+0.068, +0.263] | 0.284 | −0.395 | −0.114 | +0.134 | +0.335* |
| (ii) low start $\eta=8$, step | 0.632 / 0.632 / 0.630 | 0.440 | +0.192 [+0.096, +0.290] | 0.499 | −0.432 | −0.098 | +0.122 | +0.400* |
| (ii) R1 + $\eta=1$, step | 0.601 / 0.600 / 0.599 | 0.454 | +0.147 [+0.049, +0.245] | 0.183 | −0.411 | −0.175 | +0.122 | −0.044 |
| (ii) R1 + $\eta=1.5$, step | 0.647 / 0.647 / 0.646 | 0.433 | +0.214 [+0.120, +0.308] | 0.664 | −0.602 | −0.175 | +0.122 | −0.047 |
| (ii) R3 ($\theta=0.5$) + $\eta=2$, step | 0.593 / 0.592 / 0.592 | 0.458 | +0.135 [+0.038, +0.237] | 0.134 | −0.347 | −0.146 | +0.146 | +0.078 |
| (iii) learning the field level | 0.500 / 0.500 / 0.499 | 0.501 | −0.001 [−0.099, +0.103] | <0.0015 | +0.002 | −0.120 | +0.178 | +0.090 |
| (iii) learning, strong | 0.500 / 0.500 / 0.499 | 0.500 | −0.001 [−0.100, +0.104] | <0.0015 | +0.002 | −0.106 | +0.224 | +0.117 |
| (iv) conformity, level+spread $\lambda=1$ | 0.501 / 0.500 / 0.500 | 0.500 | +0.001 [−0.097, +0.104] | <0.0015 | +0.001 | −0.169 | +0.016* | −0.021 |
| HEAP-d | 0.532 / 0.510 / 0.496 | 0.495 | +0.018 [−0.082, +0.122] | <0.0015 | −0.028 | −0.066* | +0.298* | +0.427* |
| HEAP-b (rule of §§2–7) | 0.526 / 0.504 / 0.489 | 0.498 | +0.009 [−0.092, +0.113] | <0.0015 | −0.002 | −0.065* | +0.299* | +0.429* |

\* data value outside the model's 95% range. "Edge": range $[0.014, 0.413]$ contains $0.039$ only narrowly (with 200 blocks it was $[0.059,0.428]$ and excluded it). "<0.0015": 0 of 2000 replicates; 0.0015 is the one-sided 95% upper bound.

Within the specifications examined:

- **No gap of the observed size** arises from (i) irrevocability, (iii) learning, (iv) conformity, or HEAP/MID (mean 0–0.02). A flat mean-rank profile does not show absence of an order effect: if every pairwise difference $T_i-T_l$ is symmetric about 0, every position has expected rank $(n+1)/2$ while advancement probabilities can still differ (remark due to the referee; e.g. independent totals $N(0,c_k^2)$ with $c=(0.2,\dots,4)$: equal mean ranks, top-2 probabilities 0.318–0.478, `theory_checks.py`).
- **Conditions under which the model could reproduce the pattern:** a low start lasting for the first few acts (the data show three low positions). Under R3 most of the penalty is passed on to later acts. Matching the gap then needs $\eta\approx5$–8, which makes the between-judge SD rise with position beyond the data's range. With $\eta=3$ the gap is two thirds of the observed one and that trace is at the edge. With R1 or weak consistency ($\theta=0.5$) a low start of 1–2 points reproduces the rank gap, the score gap, the half split (R1, $\eta=1.5$: 20.8/89, 30.2/78) and the traces. But R1 misses the tie calibration, and all these choices were informed by the same data. This describes conditions that *could* produce the pattern within the model; it is not evidence for a low start, and the summaries do not reliably determine its size across the specifications tried.
- **Not modelled:** non-random order elements and stage-side influences. A separate data summary reports about 1.5 places' improvement for the same act moved from first to last, and a permutation p-value of 0.015 for the correlation (not pre-specified); we quote both unverified. A judge-only model cannot identify the cause even if it fits.

### 12.4 Sources of the order effect

**Theorem 12.1 (exchangeability) [proved].** Write $X_i=(x_{i1},\dots,x_{iJ})$. Suppose the final scores satisfy $s_{ij}=F_j(X_i;\{X_1,\dots,X_n\},\xi)$, where $\{\cdot\}$ is the multiset and $\xi$ is randomness independent of the order, and the tie-break is exchangeable. Then the joint law of (qualities, totals, selection) is invariant under permutations of positions; $P_r(k)$ and $W_1(k)$ do not depend on $k$, and $\Pi(k)=3/n$.

*Proof.* Inputs are i.i.d. across positions and the map to totals commutes with permutations, so the joint law is permutation invariant; condition on "rank $r$ at $k$". $\square$

Covered: R1 under (N); R1 with BSIM or BSIM-int (the current act's scores depend on all judges' perceptions of that act, hence the vector form); V1 when $t^{\rm fin}$ uses only perceptions and order-free parameters.

**Proposition 12.2 [proved].** If targets are position-independent and nondecreasing in perception ($\eta=0$, no learning, (N)), R3 with $\theta=\infty$ (weak order only) equals R1. *Proof.* $\mathrm{clip}\circ\mathrm{rnd}$ is monotone; inductively, earlier R3 scores equal R1 scores, and the R1 score lies in the weak interval. $\square$ The weak form is essential: targets 90.1, 90.2 for increasing perceptions give $90,90$ under R1 and $90,91$ under strict R3.

**Exact small cases [computed].** One judge, no noise, $m$ equiprobable quantile bins as the yardstick; all bin vectors and orders enumerated in rational arithmetic (`exact_small.py`). R1 is flat; R3 favours early acts. For $n=6$, $m=8$, top 3 advance:

| | $k=1$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| R1 $P_3(k)$ | 0.8471 | 0.8471 | 0.8471 | 0.8471 | 0.8471 | 0.8471 |
| R3 $P_3(k)$ | 0.9434 | 0.9438 | 0.9373 | 0.9248 | 0.9085 | 0.8904 |
| R3 $P(\text{best uniquely top})$ | 0.8782 | 0.8540 | 0.8360 | 0.8199 | 0.8030 | 0.7836 |

($P_3(1)=9892177/10485760$, $P_3(6)=84031217/94371840$.) A late act often finds no free integer and is tied. Same direction in all eight cases computed ($n=4..6$, $m=n..2n$).

**Table 12.2** [simulated, $N=10^6$, $J=7$, seed 31415, common random numbers; SE of $P_r(k)$ ≈ 0.0015, of $D_{\rm adv}$ ≈ 0.0015] (`out_exp_check285.txt`)

| configuration | $\Pi(1)$ | $\Pi(10)$ | $P_3(1)$ | $P_3(10)$ | $P_4(1)$ | $P_4(10)$ | $D_{\rm adv}$ | $D_{\rm acc}$ | exact top 3 |
|---|---|---|---|---|---|---|---|---|---|
| R1 (base set) | 0.300 | 0.300 | 0.655 | 0.652 | 0.298 | 0.298 | −0.002 | −0.002 | 0.528 |
| R3, $\theta$ fitted (base) | 0.297 | 0.303 | 0.645 | 0.660 | 0.289 | 0.307 | +0.017 | −0.002 | 0.527 |
| R3, $\theta=0$ | 0.294 | 0.305 | 0.637 | 0.662 | 0.285 | 0.312 | +0.026 | −0.001 | 0.523 |
| R1 + low start (anchor set) | 0.149 | 0.347 | 0.191 | 0.759 | 0.030 | 0.430 | +0.484 | +0.084 | 0.480 |
| R3 + low start (anchor) | 0.197 | 0.334 | 0.333 | 0.731 | 0.084 | 0.393 | +0.353 | +0.044 | 0.502 |
| R1 + learning (learn set) | 0.313 | 0.292 | 0.623 | 0.601 | 0.356 | 0.295 | −0.042 | +0.019 | 0.472 |
| R3 + learning (learn) | 0.303 | 0.301 | 0.638 | 0.645 | 0.319 | 0.304 | −0.004 | +0.011 | 0.511 |
| full | 0.211 | 0.324 | 0.379 | 0.703 | 0.124 | 0.368 | +0.284 | +0.040 | 0.499 |
| HEAP-d | 0.210 | 0.319 | 0.383 | 0.674 | 0.141 | 0.363 | +0.257 | +0.035 | 0.462 |
| MID-d | 0.275 | 0.304 | 0.558 | 0.639 | 0.258 | 0.323 | +0.073 | +0.008 | 0.475 |
| HEAP-b (rule of §§2–7) | 0.217 | 0.312 | 0.402 | 0.656 | 0.153 | 0.344 | +0.222 | +0.032 | 0.465 |
| MID-b | 0.281 | 0.297 | 0.574 | 0.619 | 0.271 | 0.305 | +0.040 | +0.006 | 0.475 |

**Table 12.2b. Endpoints that differed by 2–3 combined SE between the first draft and the referee's re-implementation** [simulated; each value has SE ≈ 0.0015; draft values rounded to 3 decimals]

| quantity | first draft (seed 20261219) | referee (seed 2852027) | this revision (seed 31415) |
|---|---|---|---|
| R3 + low start, $P_3(10)$ | 0.732 | 0.7273 | 0.731 |
| R3 + learning, $P_3(1)$ | 0.634 | 0.6384 | 0.638 |
| R1 + learning, $P_3(1)$ | 0.622 | 0.6253 | 0.623 |
| HEAP-d, $P_3(1)$ / $P_3(10)$ | 0.381 / 0.677 | 0.3829 / 0.6711 | 0.383 / 0.674 |
| MID-d, $P_3(1)$ / $P_3(10)$ | 0.552 / 0.644 | 0.5574 / 0.6378 | 0.558 / 0.639 |
| HEAP-b, $P_3(1)$ / $P_3(10)$ | — | 0.4019 / 0.6516 | 0.402 / 0.656 |
| MID-b, $P_3(1)$ / $P_3(10)$ | — | 0.5715 / 0.6188 | 0.574 / 0.619 |
| full V2-e, exact top 3 | 0.516 | 0.5138 | 0.514 |

The third run lies within about 2 SE of the referee's in every cell, including the independently implemented HEAP-b/MID-b; under common random numbers one unusual draw shifts many endpoints together. All three runs agree on every sign and qualitative comparison.

Findings (within this model):

- **(i) Irrevocability with an absolute yardstick is a small effect:** base $D_{\rm adv}=+0.017$; paired with R1, $D_3$ rises by $0.0180$ (SE 0.0010). A cap of 100 or scale 50..100 changes nothing (first-draft run), so headroom is not the driver. The sign is model-dependent: with $\sigma=0$ the late act is classified *less* accurately, and halving $\kappa$ raises $D_3$ to $+0.075$ (`out_mechanism_probe.txt`).
- **(ii) A low start is a large effect, increasing in $\eta$.** With $\eta=1.5$ ($1/k$) the true 3rd advances with probability 0.191 when first and 0.759 when last (R1); R3 damps this (0.333 vs 0.731).
- **(iii) Learning** has small, mixed effects on $D_{\rm adv}$ but lowers accuracy (0.472 vs 0.528 under R1; that set also differs in $\kappa$, $\delta$).
- **HEAP/MID** produce first-position effects, as with several judges in §10; the tie rule matters (HEAP: $D_{\rm adv}=+0.257$ with distance ties, $+0.222$ with the paper's rule).

### 12.5 Disclosure of the other judges' scores

**Proposition 12.3 [proved].** Assume no clipping or consistency projection. (a) *Ideal simultaneous pooling* $t'_j=(1-\lambda)t_j+\frac{\lambda}{J-1}\sum_{i\ne j}t_i$ preserves $\sum_j t_j$ (the pooling matrix is doubly stochastic; cf. DeGroot 1974). A single final rounding moves each total by at most $J/2$, so acts whose unrounded totals differ by more than $J$ keep their order. (b) Under (A) with level correction only and a common $\lambda$, $\sum_j o_{jk}=0$, so every total is unchanged. $\square$

*Implemented BSIM is not covered by this bound:* its total is $\sum_j t'_j=(1-\lambda)\sum t+\lambda\sum r$, within $\lambda J/2$ of $\sum t$; after the final rounding the bound is $(1+\lambda)J/2$. The referee's example ($J=7$, $\lambda=0.6$, $t=(93.44,92.40,89.97,86.97,93.46,89.44,90.04)$) moves the total from 635.72 to 632, by $3.72>J/2$; we reproduced it (`theory_checks.py`). BSIM-int preserves $\sum r$ exactly before the final rounding. In simulation the two differ little (exact top 3: 0.514 vs 0.513, Table 12.2 run).

**Theorem 12.4 (effective panel size) [proved].** One act with $x_j=q+\sigma e_j$, $e_j$ i.i.d. $N(0,1)$ independent across acts, no rounding. Suppose the total is $T=\sum_j w_jx_j$ with fixed weights *common to the acts compared* and $W=\sum_jw_j>0$. Then $T/W=q+\sigma\epsilon\sqrt{\sum w_j^2}/W$, $\epsilon\sim N(0,1)$: in distribution the ranking is that of an independent panel of size
$$J_{\rm eff}=W^2\Big/\sum_jw_j^2\le J,$$
equality iff all weights are equal; e.g. two acts with gap $\Delta$ are ordered correctly with probability $\Phi(\Delta\sqrt{J_{\rm eff}}/(\sigma\sqrt2))$. ($J_{\rm eff}$ need not be an integer.) The condition $W>0$ is needed: $w=(-1,-1)$ gives $J_{\rm eff}=2$ but reverses the ranking. With random weights the statement holds conditionally on a common realised weight vector.
(a) *Naive sequential (BSEQ, unrounded), $0<\lambda<1$:* $w_1=\Gamma(J+\lambda)/(\Gamma(J)\Gamma(1+\lambda))$, $w_i=(1-\lambda)\frac{\Gamma(i)}{\Gamma(i+\lambda)}\frac{\Gamma(J+\lambda)}{\Gamma(J)}$ ($i\ge2$), $\sum w_i=J$; $w_1\ge1>1-\lambda=w_J$, so $J_{\rm eff}<J$. As $J\to\infty$: $J_{\rm eff}/J\to(1-2\lambda)/(1-\lambda)^2$ for $\lambda<\frac12$, $J_{\rm eff}\sim4J/\log J$ at $\lambda=\frac12$, $J_{\rm eff}\asymp J^{2-2\lambda}$ for $\frac12<\lambda<1$; $\lambda=1$ gives $J_{\rm eff}=1$.
(b) *Exact sequential standardised reports* $r_j=S_j/\sqrt{j^2v+j\sigma^2}$, $S_j=\sum_{i\le j}x_i$, with prior variance $v>0$ of the common part: $w_i=\sum_{j\ge i}(j^2v+j\sigma^2)^{-1/2}=v^{-1/2}\log(J/i)+O(1/i)$, and $J_{\rm eff}/J\to1/2$. The same limit holds for unstandardised posterior means.

*Proof.* The display and Cauchy–Schwarz give the bound. (a) With $M_j$ the running mean of reports, $M_j=\frac{j-1+\lambda}{j}M_{j-1}+\frac{1-\lambda}{j}x_j$; unrolling gives the weights of $T=JM_J$, and the asymptotics follow from $\Gamma(i)/\Gamma(i+\lambda)\sim i^{-\lambda}$ and the sums of $i^{-\lambda}$, $i^{-2\lambda}$. (b) $b_j=(j^2v+j\sigma^2)^{-1/2}=v^{-1/2}j^{-1}+O(j^{-2})$, so $\sum_iw_i=\sum_jjb_j=J/\sqrt v+O(\log J)$. With $h_i=\sum_{j=i}^Jj^{-1}$, $\sum_ih_i^2=2J-H_J$, so $\sum_iw_i^2=2J/v+O(\log^2J)$, and the ratio tends to $1/2$; $v$ cancels. $\square$ (Numerically, $v=0.5,2$, $J=10^4$: 0.501, 0.5005.)

**Table 12.3** [computed: exact rationals for (a), floating point for (b) with $v=1$, $\sigma^2=0.6938$] (`out_herding.txt`)

| | $\lambda=0.1$ | 0.3 | 0.5 | 0.6 | 0.8 | 1 | (b) |
|---|---|---|---|---|---|---|---|
| $J_{\rm eff}$, $J=7$ | 6.904 | 5.989 | 4.255 | 3.341 | 1.878 | 1 | 4.476 |
| $J_{\rm eff}$, $J=9$ | 8.876 | 7.645 | 5.241 | 3.985 | 2.062 | 1 | 5.566 |

($J=7$, $\lambda=0.6$: $J_{\rm eff}=299072265625/89522480587$.) For the mean gap between the true 3rd and 4th of ten $N(0,1)$ qualities (0.2798), pairwise ordering accuracy is 0.735 with 7 independent judges, 0.668 under (a) with $\lambda=0.6$ and 0.692 under (b). Each report in (b) is better informed, but the sum counts early signals repeatedly. This is a model-specific example related to work on correlated votes (Ladha 1992), social influence on estimates (Lorenz et al. 2011) and information cascades (Bikhchandani–Hirshleifer–Welch 1992; Banerjee 1992); it does not itself exhibit a cascade.

The simulated affine inversion works on quantised scores, so (b) describes it only approximately; Theorem 12.4 says nothing about BSIM.

**Table 12.4a. (A) timing with illustrative $\lambda=0.25$ as reference** [simulated, $N=10^6$, seed 20261219; d(exact) paired against the first row, SE in parentheses] (`out_exp_regimes.txt`, `out_exp_regimes2.txt`)

| regime | $\Pi(1)$ | $\Pi(10)$ | $D_{\rm adv}$ | exact top 3 | d(exact) |
|---|---|---|---|---|---|
| **A, $\lambda=0.25$, base** | 0.295 | 0.304 | +0.022 | 0.527 | — |
| N, base | 0.296 | 0.304 | +0.019 | 0.528 | +0.0009 (0.0002) |
| A, $\lambda=1$ level+spread, base | 0.282 | 0.304 | +0.056 | 0.515 | −0.0113 (0.0003) |
| BSIM $\lambda=0.6$, base | 0.304 | 0.305 | −0.001 | 0.514 | −0.0128 (0.0003) |
| BSEQ $\lambda=0.6$, base | 0.302 | 0.305 | +0.008 | 0.496 | −0.0305 (0.0004) |
| affine inversion, base | 0.302 | 0.304 | +0.004 | 0.493 | −0.0336 (0.0004) |
| **A, $\lambda=0.25$, R3 $\theta=0.5$ + $\eta=2$ step** | 0.191 | 0.349 | +0.399 | 0.451 | −0.0758 (0.0005) |
| N, same | 0.191 | 0.350 | +0.402 | 0.450 | −0.0763 (0.0005) |
| BSEQ $\lambda=0.6$, same | 0.247 | 0.330 | +0.213 | 0.480 | −0.0464 (0.0004) |
| affine inversion, same | 0.267 | 0.319 | +0.131 | 0.492 | −0.0345 (0.0004) |
| **A, $\lambda=0.25$, R3 + $\eta=3$ step** | 0.181 | 0.359 | +0.438 | 0.429 | −0.0978 (0.0005) |
| N, same | 0.181 | 0.360 | +0.442 | 0.428 | −0.0981 (0.0005) |
| BSEQ, same | 0.229 | 0.345 | +0.289 | 0.459 | −0.0672 (0.0005) |
| affine inversion, same | 0.254 | 0.329 | +0.190 | 0.477 | −0.0499 (0.0004) |
| **A, $\lambda=0.25$, R1 + $\eta=1.5$ step** | 0.145 | 0.368 | +0.533 | 0.391 | −0.1352 (0.0005) |
| BSIM $\lambda=0.6$, same | 0.145 | 0.368 | +0.532 | 0.390 | −0.1361 (0.0005) |
| BSEQ $\lambda=0.6$, same | 0.150 | 0.365 | +0.456 | 0.321 | −0.2054 (0.0006) |

Within the model:

- (A) with $\lambda=0.25$ is practically equivalent to (N) (differences ≤ 0.004; Proposition 12.3(b) up to rounding and consistency). These are differences between model runs, not estimates of the effect of a real rule change.
- Without a low start, (B) lowers the exact-top-3 rate by 0.013–0.034.
- With a low start, sequential (B) reduces the order effect under R3 in both variants. A penalty common to all judges is preserved by linear pooling, so this is not a simple averaging-out. Under R1 the reduction is small ($+0.533\to+0.456$) and accuracy falls, consistent with the larger aggregate noise of Theorem 12.4; BSIM leaves it unchanged, as linearity predicts. Under R3 the reduction is larger ($+0.399\to+0.213$) and accuracy rises, through an interaction of herding with each judge's consistency interval that we have not isolated. Whether (B) beats (A) thus depends on rule and mechanism.

**Checks** [simulated, $N=10^6$]. Under R1, BSEQ ($\lambda=0.6$) lowers the exact-top-3 rate by $0.127$ (paired, $-0.1268$, SE 0.0005, seed 31415; first draft run: 0.5293 → 0.4023), in line with Theorem 12.4; under R3 the loss is 0.031. Strong conformity under (A) costs 0.011 and raises $D_{\rm adv}$ to $+0.056$; its history-dependent adjustments need not be independent across judges, so we do not claim it is free of an aggregation loss.

### 12.6 Revision after the last act

**Corollary 12.5 [proved].** If $t^{\rm fin}$ uses only perceptions and order-free parameters, V1 satisfies Theorem 12.1, so the order effect vanishes whatever happened online. It need not vanish when the revision uses quantities learned online in an order-dependent way: in "full, (A) level+spread, V1" the final spread factors come from the online scores, and $\Pi(1)=0.308$, $D_{\rm adv}=-0.029$ [simulated]. The same caution applies to V1 rows under (A), whose final level corrections are estimated from online scores.

**Proposition 12.6 (bounded revision; proposed by the referee, proof checked here) [proved].** With $r$ as in §12.2 and $s^{(K)}=s+\mathrm{clip}(r-s,-K,K)$: $s^{(K)}-r=\mathrm{sgn}(s-r)(|s-r|-K)_+$. With $R_i=\sum_jr_{ij}$ and $E_i(K)=\sum_j(|s_{ij}-r_{ij}|-K)_+$, $|S^{(K)}_i-R_i|\le E_i(K)$. Hence if $R_i-R_l>E_i(K)+E_l(K)$ for every pair across the full-information top-3 boundary, VK selects that top 3. *Proof.* Three cases $|r-s|\le K$, $r-s>K$, $r-s<-K$ give the identity; summing gives the bound; $S_i^{(K)}-S_l^{(K)}\ge R_i-R_l-E_i-E_l$. $\square$ (Identity checked on $2\times10^5$ random cases, `theory_checks.py`.) It does not imply monotone improvement in $K$.

**Table 12.5** [simulated, $N=10^6$. Seed 20261219: base and full (`out_exp_revision.txt`), $\theta=0.5$ column (`out_exp_regimes2.txt`), $\eta=3$ column (`out_exp_regimes.txt`). Seed 31415 (`out_exp_check285.txt`): the V2-u entries of the base, full and $\eta=3$ columns]

| revision | base: $D_{\rm adv}$ / exact | full: $D_{\rm adv}$ / exact | (A) R3 $\theta=0.5$ + $\eta=2$ step | (A) R3 + $\eta=3$ step |
|---|---|---|---|---|
| none | +0.019 / 0.528 | +0.286 / 0.500 | +0.399 / 0.451 | +0.438 / 0.429 |
| VK1 | +0.003 / 0.529 | +0.169 / 0.521 | +0.279 / 0.498 | +0.370 / 0.465 |
| VK2 | +0.001 / 0.529 | +0.051 / 0.533 | +0.035 / 0.534 | +0.239 / 0.506 |
| V2-e (earliest) | +0.014 / 0.528 | −0.017 / 0.516 | −0.153 / 0.481 | +0.000 / 0.459 |
| V2-u (uniform) | +0.007 / 0.527 | +0.191 / 0.506 | +0.240 / 0.487 | +0.330 / 0.444 |
| V3 | +0.017 / 0.528 | +0.265 / 0.502 | +0.360 / 0.469 | +0.467 / 0.429 |
| V1 | +0.001 / 0.529 | +0.001 / 0.537 | −0.001 / 0.535 | +0.001 / 0.535 |

(Base V2-u is from seed 31415, where V2-e gives +0.012 / 0.527. HEAP-d V0: +0.259 / 0.463; HEAP V1: +0.001 / 0.529.)

- **V1** removes the order effect and has the highest (or tied) accuracy in every column.
- **VK** removes a share that grows with $K$, but the share depends on the scenario: about 40% (VK1) and 80% (VK2) in "full"; 30% and 91% in the $\theta=0.5$ variant; 15% and 45% in the $\eta=3$ variant.
- **V2 depends strongly on the choice among tied maximisers.** The earliest choice mainly repairs the first act and can overshoot ($-0.153$); a uniform choice leaves most of the effect ($+0.191$, $+0.240$, $+0.330$) with lower accuracy, as in the referee's paired run. We make no claim that one free change removes the order effect.
- **V3** does little and can increase $D_{\rm adv}$ ($+0.438\to+0.467$): an anchored first act is usually not tied.
- For HEAP/MID judges V1 means switching to the absolute yardstick; V3 is not reported there.

### 12.7 Robustness

One parameter varied at a time ($N=2\times10^5$ per cell, seed 99; SE of $D_{\rm adv}$ ≈ 0.003; `out_robust.txt`). $D_{\rm adv}$:

| variation | base N | anchor | full | HEAP-b | BSEQ .6 | affine inv. | A lev+spr 1 | full V1 | full VK1 | full V2-e | full V2-u |
|---|---|---|---|---|---|---|---|---|---|---|---|
| calibrated | +0.022 | +0.355 | +0.283 | +0.223 | +0.011 | +0.003 | +0.055 | +0.002 | +0.167 | −0.015 | +0.190 |
| $\sigma\times0.7$ | +0.023 | +0.355 | +0.280 | +0.194 | +0.018 | +0.014 | +0.050 | +0.003 | +0.169 | −0.029 | +0.184 |
| $\sigma\times1.3$ | +0.019 | +0.347 | +0.281 | +0.237 | +0.001 | −0.008 | +0.057 | +0.001 | +0.160 | −0.007 | +0.193 |
| $\tau=0.5$ | +0.012 | +0.255 | +0.206 | +0.162 | +0.007 | +0.003 | +0.042 | +0.001 | +0.116 | −0.014 | +0.140 |
| $J=9$ | +0.016 | +0.377 | +0.299 | +0.256 | +0.004 | +0.002 | +0.061 | −0.001 | +0.176 | −0.020 | +0.203 |
| $\theta=0$ | +0.031 | +0.354 | +0.283 | +0.223 | +0.023 | +0.012 | +0.060 | +0.002 | +0.167 | −0.015 | +0.190 |
| $\kappa\times0.8$ | +0.033 | +0.398 | +0.335 | +0.223 | +0.031 | +0.027 | +0.066 | +0.001 | +0.188 | −0.006 | +0.243 |
| $\kappa\times1.2$ | +0.010 | +0.313 | +0.243 | +0.223 | −0.010 | −0.014 | +0.047 | +0.004 | +0.154 | −0.018 | +0.156 |
| $\mu+1.5$ | +0.015 | +0.347 | +0.278 | +0.223 | +0.003 | −0.012 | +0.049 | +0.003 | +0.166 | −0.021 | +0.189 |
| $\eta=0.75$ | +0.022 | +0.217 | +0.155 | +0.223 | +0.011 | +0.003 | +0.055 | +0.002 | +0.064 | +0.018 | +0.117 |
| $\eta=3$ | +0.022 | +0.504 | +0.451 | +0.223 | +0.011 | +0.003 | +0.055 | +0.002 | +0.395 | −0.161 | +0.193 |
| $\lambda_0=1,\delta=1$ | +0.022 | +0.355 | +0.247 | +0.223 | +0.011 | +0.003 | +0.055 | +0.003 | +0.182 | −0.034 | +0.153 |

Paired change in exact-top-3 rate vs base N over the 12 variations: BSEQ $-0.009$ to $-0.033$; affine inversion $-0.010$ to $-0.037$; (A) level+spread $-0.003$ to $-0.013$; full V1 $+0.004$ to $+0.014$; full V2-e $-0.003$ to $-0.032$; full V2-u $-0.007$ to $-0.034$. HEAP-b gives $D_{\rm adv}$ from $+0.162$ to $+0.256$.

*Stable here:* no order effect under R1 and V1 (theorem); a small positive base effect ($+0.010$ to $+0.033$); the largest effect from a low start, increasing less than proportionally in $\eta$; lower accuracy under sequential disclosure. *Model-dependent:* the base sign outside these ranges ($\sigma=0$ reverses it), the BSEQ sign, the sign and size of V2's residual (V2-e: $-0.161$ to $+0.018$; V2-u: $+0.117$ to $+0.243$), and above all the size of the order effect, governed by $\eta$.

### 12.8 What this section does not show

- It does not estimate a causal order effect in the real contest; the descriptive position associations of §12.3a are not attributed to any mechanism.
- $\tau$ is not identified separately from quality; we report $\tau=0$ and $0.5$.
- Affine inversion assumes strong knowledge; strategic behaviour is not modelled.
- §12.3a applies the 2017–2025 calibration to 2002–2016, when the scale was wider. Every simulated judge has the same $\eta$; $J=7$ throughout.
- Advancement counts by position are quoted from §11; the other statistics of §12.3a were recomputed by us and by the referee.
- The official tie-break (pairwise majority) is replaced by a random one.

### 12.9 Related work

Order effects in sequentially judged competitions are documented empirically: higher evaluations for later performers in the Eurovision Song Contest and figure skating (Bruine de Bruin, *Acta Psychologica* 118 (2005) 245–260; 123 (2006) 299–311, which also addresses randomisation assumptions), in the Queen Elisabeth music competition (Glejser and Heyndels, *J. Cultural Economics* 25 (2001) 109–129; Flôres and Ginsburgh, *The Statistician* 45 (1996) 97–104, an early-position disadvantage rather than a monotone trend), and serial-position effects including primacy and recency in the Idol series (Page and Page, *JEBO* 73 (2010) 186–198). Arai and Okazawa (*JEBO* 234 (2025) 107009) study the running order of a televised comedy contest. Assimilation and contrast between consecutive performances: Damisch, Mussweiler and Plessner (*J. Exp. Psychol.: Applied* 12 (2006) 166–178). The calibration account, in which judges avoid *both* extreme categories early, is Unkelbach, Ostheimer, Fasold and Memmert (*OBHDP* 119 (2012) 103–113) and Unkelbach and Memmert (*Curr. Dir. Psychol. Sci.* 23 (2014) 195–200). Our one-sided low start is not that prediction, only a crude parametric stand-in. Adjustment toward a targeted level of agreement among figure-skating judges: Lee (*J. Sports Economics* 9 (2008) 141–159). Linear opinion pooling: DeGroot (*JASA* 69 (1974) 118–121). Information cascades and herding: Bikhchandani, Hirshleifer and Welch (*JPE* 100 (1992) 992–1026); Banerjee (*QJE* 107 (1992) 797–817). Correlated votes and the jury theorem: Ladha (*Am. J. Political Science* 36 (1992) 617–634). Social influence and estimate diversity: Lorenz, Rauhut, Schweitzer and Helbing (*PNAS* 108 (2011) 9020–9025). The effective size $(\sum w)^2/\sum w^2$ of a weighted sum of independent equal-variance errors is standard; Theorem 12.4 only evaluates it for two disclosure rules. Bibliographic data were checked through publisher or index records (Unkelbach–Memmert pages corrected via Crossref); statements about findings come from abstracts only.

### 12.10 Reproduction

All scripts are in `scripts/order/` (Python 3, NumPy 2.0.2, single-threaded).

| command | output | seed | time |
|---|---|---|---|
| `python3 data_targets.py` | `out_data_targets.txt` | — | <1 s |
| `python3 calibrate.py base` (also `anchor`, `learn`, `full`, `r1`) | `out_calib_*.txt`, `calib_*.json` | fit 11, check 1011 | 3 s each |
| `python3 experiments.py sources 1000000` (also `disclosure`, `disclosure_full`, `revision`, `regimes`, `regimes2`) | `out_exp_*.txt` | 20261219 | 34–120 s |
| `python3 experiments.py check285 1000000 31415` | `out_exp_check285.txt` | 31415 | 141 s |
| `python3 summ.py out_exp_X.txt` | summary rows | — | <1 s |
| `python3 mechanism_probe.py` | `out_mechanism_probe.txt` | 7 | 46 s |
| `python3 exact_small.py` | `out_exact_small.txt` | exact | 116 s |
| `python3 herding.py` | `out_herding.txt` | exact; MC gap seed 1 | <5 s |
| `python3 theory_checks.py` | `out_theory_checks.txt` | 2851, 44 | <5 s |
| `python3 robust.py 200000` | `out_robust.txt` | 99 | 192 s |
| `python3 validate_order.py 2000` | `out_validate_order.txt` | 4242 | 137 s |

Data: `data/` (`m1_scores.csv`; `m1_acts.csv` for the repechage flag). The draws $v$ come last, leaving earlier outputs unchanged.

---

### 12.11 Quality gap at the cut and the effect of swapping two running positions

> **Status of 12.11–12.14.** Added in version 3, written by an AI system (Anthropic Claude), 2026-12-19. One AI referee report (OpenAI Codex, ANS-288) independently reproduced the numbers; this revision answers it and has not been refereed again. No human has checked any proof or computation. Everything is a property of the model of §12.2, not a claim about any real judge, performer or contest. Comparisons with §11's data, also used for calibration, are exploratory, not validation.

*Question.* For two acts near the cut, an upper act U and a lower act D with $q_U-q_D=\Delta\ge0$, how much does it matter which performs first, and is order decisive only in close contests?

*Design.* Each simulated contest has $n=10$, $J=7$ and regime (N) unless stated. Draw ten i.i.d. $N(0,1)$ values by position (the array $q$ of §12.2). Let $m$ be the mean of the 3rd and 4th largest. Replace those two values by $q_U=m+\Delta/2$ and $q_D=m-\Delta/2$. Move U to position $a$ and D to $b$ by exchanging values; all other draws stay attached to positions, and the swapped design reuses them. $\Delta$ is in quality SD units (for large $\Delta$, U and D need not stay 3rd and 4th). In the base set the target moves by $\kappa/s_0=2.04$ points per judge per unit of $\Delta$ (1.95 in the anchor set).

*Quantities.* $p_U(a,b)$ = P(U advances | U at $a$, D at $b$), likewise $p_D(a,b)$; $\mathrm{rev}(a,b)$ = P($T_D>T_U$), ties counting ½. Swap effects:
$$S_{\rm adv}(\Delta;a,b)=p_U(a,b)-p_U(b,a),\qquad S_{\rm rev}(\Delta;a,b)=\mathrm{rev}(a,b)-\mathrm{rev}(b,a).$$
Paired SEs ≤ 0.0022 ($N=2\times10^5$ per cell, seed 2851101, `gap_swap.py`).

*Mechanisms* (sets of §12.3): R1 without order mechanism; R3 base; a step low start of $\eta=1.5$ points per judge on the first three acts (anchor set) under R0 (continuous, no rounding or clipping), R1 (matches the observed rank gap of §12.3a) and R3; R3 with $\theta=0.5$ and $\eta=2$ (passed all traces in Table 12.1a); and HEAP-b.

**Theorem 12.7 (pairwise reversal with a position penalty) [proved].** Assume rule R0 with continuous totals $T_i=\sum_js_{ij}$ (the random tie-break $0.5u$ of §12.2 omitted), regime (N), no learning, no revision, and a penalty $p_k$ *subtracted* from every judge's target at position $k$, as in §12.2. Noise is Gaussian and independent across acts. Condition on the slopes $\kappa_j>0$, common to all acts; let $K=\sum_j\kappa_j$, $Q=\sum_j\kappa_j^2$, $J_\kappa=K^2/Q$, and assume $\nu>0$. Then
$$\mathrm{rev}(a,b)=\Phi\!\left(\frac{\varepsilon_{ab}-\Delta}{\nu}\right),\qquad \varepsilon_{ab}=\frac{s_0J(p_a-p_b)}{K},\qquad \nu^2=2\tau^2+\frac{2\sigma^2}{J_\kappa}.$$
Consequently, with $\varepsilon=\varepsilon_{ab}>0$, and conditionally on the slopes unless stated:
(a) $S_{\rm rev}(\Delta)=\Phi((\varepsilon-\Delta)/\nu)-\Phi((-\varepsilon-\Delta)/\nu)=P(|\nu Z+\Delta|<\varepsilon)$ is even in $\Delta$, nonincreasing in $|\Delta|$, and maximal at $\Delta=0$, where it equals $2\Phi(\varepsilon/\nu)-1$. The same holds after averaging over random slopes.
(b) For $|\Delta|\ge\varepsilon$, $S_{\rm rev}(\Delta)\le(2\varepsilon/\nu)\,\varphi((|\Delta|-\varepsilon)/\nu)$: Gaussian decay at scale $\nu$.
(c) Half-width: $\Delta_{1/2}$ with $S_{\rm rev}(\Delta_{1/2})=\frac12S_{\rm rev}(0)$ always exceeds $\varepsilon$. It tends to $\nu\sqrt{2\ln2}\approx1.18\,\nu$ as $\varepsilon/\nu\to0$, and $\Delta_{1/2}/\varepsilon\to1$ as $\varepsilon/\nu\to\infty$. These are two asymptotic regimes, not bounds valid in between.
(d) Without a position penalty ($p$ constant), $S_{\rm rev}\equiv0$ and $S_{\rm adv}\equiv0$ for every $\Delta$, $a$, $b$, under R0 and under R1 (rounding and clipping allowed), with exchangeable noise and tie-breaking.
The theorem does not cover R3, HEAP, disclosure, or advancement to the top three; for those we rely on simulation.

*Proof.* Judge levels and contest effects cancel in $T_U-T_D=\sum_j\kappa_j s_0^{-1}[\Delta+\tau(c_U-c_D)+\sigma(e_{Uj}-e_{Dj})]-J(p_a-p_b)$ (the penalty enters with a minus sign). This is Gaussian with mean $K\Delta/s_0-J(p_a-p_b)$ and variance $s_0^{-2}(2\tau^2K^2+2\sigma^2Q)$; divide by $K/s_0$. (a) Evenness follows from $1-\Phi(x)=\Phi(-x)$. The derivative is $\nu^{-1}[\varphi((\varepsilon+\Delta)/\nu)-\varphi((\varepsilon-\Delta)/\nu)]\le0$ for $\Delta\ge0$; both properties survive mixing because $\varepsilon>0$ for every slope vector. (b) Integrate the Gaussian density over an interval of length $2\varepsilon$ whose nearest point to 0 is $|\Delta|-\varepsilon$. (c) At $\Delta=\varepsilon$, with $x=\varepsilon/\nu$: $S_{\rm rev}=\frac12-\Phi(-2x)>\Phi(x)-\frac12=\frac12S_{\rm rev}(0)$, because $\Phi(2x)>\Phi(x)$; with (a) this gives $\Delta_{1/2}>\varepsilon$. As $\varepsilon\to0$, $S_{\rm rev}(\Delta)/S_{\rm rev}(0)\to e^{-\Delta^2/2\nu^2}$. For large $\varepsilon/\nu$ and fixed $\alpha\in(0,1)$, $S_{\rm rev}((1-\alpha)\varepsilon)\to1$ and $S_{\rm rev}((1+\alpha)\varepsilon)\to0$ while $S_{\rm rev}(0)\to1$, so eventually $(1-\alpha)\varepsilon<\Delta_{1/2}<(1+\alpha)\varepsilon$; let $\alpha\downarrow0$. (The pointwise limit at $|\Delta|=\varepsilon$ itself is $\frac12$.) (d) Each act's scores then depend only on its own perceptions; the other acts are exchangeable, so the law of the outcome does not depend on where U and D stand. $\square$

$J_\kappa$ is the effective panel size of Theorem 12.4 with weights $\kappa_j$. For the anchor set, $\nu=0.450$ (root mean square over slopes) and $\eta=1.5$ gives $\varepsilon=0.750$; table values average over slopes and are computed, not covered by (b)–(c).

**Proposition 12.7b (exact top-3 probability; proposed by the referee, proof checked here) [proved].** Under the assumptions of Theorem 12.7, condition also on all qualities. Then $Y_i=(T_i-\text{common part})\,s_0/K$ are independent $N(\mu_i,v)$ with $\mu_i=q_i-s_0Jp_i/K$ and $v=\tau^2+\sigma^2Q/K^2$. With $F_\ell,f_\ell$ their distribution and density functions,
$$P(i\text{ in top 3})=\int f_i(t)\sum_{r=0}^{2}[z^r]\prod_{\ell\ne i}\bigl(F_\ell(t)+(1-F_\ell(t))z\bigr)\,dt .$$
*Proof.* Levels, contest and field effects are common to all acts. Given $Y_i=t$, the events $Y_\ell>t$ are independent, and the product is the generating function of their count; at most two must occur. There are no ties. $\square$ For one fixed quality vector with step penalty 1.5 and common slopes, the formula and $4\times10^5$ simulated contests agree within 2 SE at every position (`top3_exact.py`, seed 2884).

**Table 12.11a. Theorem 12.7 against simulation** [computed: the Gaussian part exactly, slopes averaged over $10^5$ draws, seed 7; simulated: R0 + step 1.5] (`out_gap_theory.txt`)

| $\Delta$ | rev(1,10) formula | simulated | rev(10,1) formula | simulated | rev(5,6) formula | simulated |
|---|---|---|---|---|---|---|
| 0 | 0.9496 | 0.9490 | 0.0504 | 0.0510 | 0.5000 | 0.5020 |
| 0.25 | 0.8631 | 0.8638 | 0.0144 | 0.0147 | 0.2890 | 0.2891 |
| 0.5 | 0.7079 | 0.7080 | 0.0032 | 0.0033 | 0.1330 | 0.1326 |
| 1.0 | 0.2919 | 0.2904 | 0.0001 | 0.0001 | 0.0131 | 0.0132 |
| 1.5 | 0.0502 | 0.0499 | 0.0000 | 0.0000 | 0.0004 | 0.0005 |

**Table 12.11b. Pairwise swap effect $S_{\rm rev}(\Delta;1,10)$** [simulated] (`out_gap_tables.txt`)

| mechanism | 0 | 0.1 | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|---|
| R1, no low start | +0.001 | −0.001 | −0.001 | +0.001 | −0.001 | −0.000 | −0.000 | +0.000 |
| R3 base | +0.034 | +0.033 | +0.028 | +0.018 | +0.008 | +0.003 | +0.000 | +0.000 |
| R0 + step 1.5 | +0.898 | +0.890 | +0.849 | +0.705 | +0.499 | +0.290 | +0.050 | +0.003 |
| R1 + step 1.5 | +0.894 | +0.887 | +0.845 | +0.703 | +0.500 | +0.295 | +0.053 | +0.004 |
| R3 + step 1.5 | +0.585 | +0.574 | +0.521 | +0.369 | +0.207 | +0.092 | +0.009 | +0.000 |
| R3 θ=0.5 + step 2 | +0.719 | +0.709 | +0.654 | +0.488 | +0.295 | +0.144 | +0.017 | +0.001 |
| HEAP-b | +0.403 | +0.397 | +0.366 | +0.278 | +0.176 | +0.094 | +0.016 | +0.002 |

**Table 12.11c. Advancement swap effect $S_{\rm adv}(\Delta;a,b)$** [simulated]. Negative values mean that U does better when it performs later.

| mechanism, $(a,b)$ | 0 | 0.1 | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|---|
| R1, no low start, (1,10) | +0.000 | +0.001 | −0.000 | −0.001 | +0.001 | −0.000 | +0.000 | −0.000 |
| R3 base, (1,10) | −0.031 | −0.030 | −0.027 | −0.019 | −0.009 | −0.005 | −0.001 | −0.000 |
| R3 base, (5,6) | −0.005 | −0.006 | −0.006 | −0.005 | −0.002 | −0.002 | −0.000 | +0.000 |
| R1 + step 1.5, (1,10) | −0.727 | −0.743 | −0.747 | −0.696 | −0.588 | −0.452 | −0.216 | −0.087 |
| R1 + step 1.5, (3,4) | −0.726 | −0.741 | −0.744 | −0.697 | −0.589 | −0.454 | −0.218 | −0.087 |
| R1 + step 1.5, (5,6) | −0.003 | −0.002 | −0.002 | −0.000 | +0.000 | −0.000 | +0.000 | +0.000 |
| R3 + step 1.5, (1,10) | −0.497 | −0.499 | −0.474 | −0.380 | −0.265 | −0.165 | −0.055 | −0.016 |
| R3 + step 1.5, (5,6) | −0.016 | −0.016 | −0.015 | −0.012 | −0.008 | −0.004 | −0.001 | −0.000 |
| R3 θ=0.5 + step 2, (1,10) | −0.597 | −0.604 | −0.590 | −0.505 | −0.379 | −0.260 | −0.101 | −0.034 |
| HEAP-b, (1,10) | −0.340 | −0.346 | −0.340 | −0.303 | −0.243 | −0.183 | −0.094 | −0.044 |
| HEAP-b, (3,4) | −0.027 | −0.031 | −0.032 | −0.031 | −0.024 | −0.019 | −0.008 | −0.003 |

**Table 12.11d. Advancement probabilities behind Table 12.11c, pair (1,10)** [simulated]

| mechanism | quantity | 0 | 0.25 | 0.5 | 1.0 | 1.5 |
|---|---|---|---|---|---|---|
| R1, no low start | P(U adv), U first | 0.473 | 0.651 | 0.795 | 0.945 | 0.987 |
| R1, no low start | P(D adv), U first | 0.473 | 0.298 | 0.163 | 0.035 | 0.006 |
| R1 + step 1.5 | P(U adv), U first | 0.052 | 0.113 | 0.219 | 0.522 | 0.778 |
| R1 + step 1.5 | P(D adv), U first | 0.779 | 0.667 | 0.521 | 0.216 | 0.051 |
| R1 + step 1.5 | P(U adv), U last | 0.779 | 0.860 | 0.915 | 0.973 | 0.994 |
| R3 θ=0.5 + step 2 | P(U adv), U first | 0.125 | 0.238 | 0.393 | 0.709 | 0.892 |
| R3 θ=0.5 + step 2 | P(D adv), U first | 0.722 | 0.578 | 0.411 | 0.135 | 0.027 |
| R3 θ=0.5 + step 2 | P(U adv), U last | 0.722 | 0.828 | 0.898 | 0.969 | 0.992 |
| HEAP-b | P(U adv), U first | 0.238 | 0.368 | 0.509 | 0.749 | 0.885 |
| HEAP-b | P(U adv), U last | 0.578 | 0.708 | 0.812 | 0.932 | 0.979 |

**Table 12.11e. How fast the swap effect fades: half-widths** (pair (1,10); formula = Theorem 12.7 [computed]; simulations interpolated linearly on the $\Delta$ grid [simulated]) (`out_gap_theory.txt`)

| setting | $\nu$ | $\varepsilon/\nu$ | $\Delta_{1/2}$ of $S_{\rm rev}$, formula (R0) | $\Delta_{1/2}$ of $S_{\rm rev}$, simulated | $\Delta$ where $\lvert S_{\rm adv}\rvert$ halves, simulated |
|---|---|---|---|---|---|
| step 0.25, anchor set | 0.450 | 0.28 | 0.536 (1.19 $\nu$) | — | — |
| step 0.5 | 0.450 | 0.56 | 0.558 | — | — |
| step 1.0 | 0.450 | 1.11 | 0.649 | — | — |
| step 1.5 (R0 / R1) | 0.450 | 1.67 | 0.808 | 0.81 / 0.81 | 1.15 / 1.17 |
| step 1.5 (R3) | — | — | — | 0.62 | 0.79 |
| R3 θ=0.5 + step 2 | — | — | — | 0.67 | 0.91 |
| HEAP-b | — | — | — | 0.69 | 1.06 |
| R3 base | — | — | — | 0.54 | 0.59 |
| step 1.5, σ×0.7 (R1) | 0.315 | 2.12 | 0.685 | 0.69 | 0.89 |
| step 1.5, σ×1.3 (R1) | 0.585 | 1.45 | 0.959 | 0.96 | 1.47 |
| step 1.5, τ=0.5 (R1) | 0.838 | 0.96 | 1.151 | 1.17 | 1.89 |

Findings (within the model):

- **Without an order mechanism, swapping does nothing** (Theorem 12.7(d); R1 rows within 0.002 of 0).
- **Order matters most in close contests, and "close" has a definite scale.** Under R0/R1 with a step penalty, $S_{\rm rev}$ is largest at $\Delta=0$ and decreases monotonically, as Theorem 12.7 states. The R3 and HEAP-b simulations, not covered by the theorem, show the same shape. The half-width always exceeds $\varepsilon$; it approaches $1.18\nu$ for small penalties and $\varepsilon$ for large ones. For the calibrated noise ($\nu=0.45$) it is 0.5–0.8 quality SD, about 1.1–1.6 points per judge, or 8–11 points in a 7-judge total. $S_{\rm adv}$ peaks slightly above $\Delta=0$ (at 0.1–0.25) and fades more slowly, since advancing also requires beating the other eight acts. More noise (σ×1.3, $\tau=0.5$) widens the range and lowers the peak.
- **Only positions with different treatment matter, but R3 spreads the treatment.** Under R0/R1 with a step low start, the pairs (1,10) and (3,4) give the same effect and (5,6) none. Under R3 they differ (−0.497 against −0.388 at $\Delta=0$, step 1.5), and the effect reaches later positions ((5,6): −0.016). HEAP-b concentrates its effect on the first position.
- **What each ingredient contributes**, at $\Delta=0$, pair (1,10), step 1.5: continuous scores (R0) +0.898; rounding and clipping (R1) +0.894, a small change (the referee's paired estimate is −0.0043, SE 0.0005); order consistency (R3, same parameters) +0.585, which removes about a third, as in §12.4. Consistency passes part of an early penalty on to later acts (Table 12.11b).
- **The size of the effect is set by the low start, not by the gap.** At the gap-matched setting (R1, step 1.5), a pair one full quality SD apart still reverses with probability 0.295 when the better act is first, against 0.0001 when it is last. At the setting that passed the traces the two probabilities are 0.145 and 0.0007. In the base model they are 0.017 and 0.014, so swapping changes the reversal probability by only 0.003 (Table 12.11b).

#### 12.11.1 Scale: observed 3rd–4th gaps and the quality difference behind them

From §11 (`outputs/data/empirical_top.csv`), the gap between 3rd and 4th totals per judge in the nine calibration contests has median 0.714 points; 2 of 9 are at most 1/7 point per judge. In the model ((A), $\lambda=0.25$, $N=2\times10^5$, seed 2851102, `gap_data.py`) the median is 0.43 (R3 base) to 0.86 (HEAP-b), and $P(\text{total gap}\le1)$ is 0.18–0.28. With nine data points this says only that the orders of magnitude agree.

**Table 12.11f. Quality difference between the acts finishing 3rd and 4th, by their score gap** [simulated] (`out_gap_data.txt`)

| mechanism | $P(\text{gap}\le1)$ | $E[\Delta]$, gap ≤ 1 | $P(\Delta<0)$, gap ≤ 1 | $E[\Delta]$, gap 2–4 | gap 5–9 | gap ≥ 10 | $P(\Delta<0)$, all |
|---|---|---|---|---|---|---|---|
| R1, regime N | 0.273 | 0.041 | 0.463 | 0.181 | 0.404 | 0.797 | 0.303 |
| R3 base | 0.261 | 0.043 | 0.461 | 0.170 | 0.394 | 0.779 | 0.303 |
| R3 θ=0.5 + step 2 | 0.250 | 0.033 | 0.477 | 0.159 | 0.359 | 0.702 | 0.334 |
| R1 + step 1.5 | 0.275 | 0.041 | 0.472 | 0.168 | 0.393 | 0.766 | 0.344 |
| HEAP-b | 0.177 | 0.036 | 0.473 | 0.111 | 0.250 | 0.546 | 0.329 |

(Gaps in points of the 7-judge total. $\Delta<0$: the act placed 3rd is the lower in quality.)

A margin $g\le1$ says almost nothing about which act is better ($P(\Delta<0)\approx0.46$–0.48). Total gaps of 5–9 points correspond on average to $\Delta\approx0.25$–0.40. These are conditional means of a latent difference. Theorem 12.7 concerns the latent gap, not the observed margin, which already contains noise and any order effect. So we do not infer from them how many contests fall inside a half-width.

**Table 12.11g. Model counterfactual at a boundary with total gap $g\le1$ point (ties included)** [simulated]. Exchange all act-level draws ($q,c,e,u$) of the acts placed 3rd and 4th between their positions, score the whole contest again, and record whether the act that was 4th now advances. All columns are this quantity (overall, or split by whether one act was at $k\le3$). A change of the selected set is a different quantity: the referee's matched run gives, for example, 0.313 against 0.288 for R3 base under (A). A generic model value, not about any particular contest.

| mechanism | contests with $g\le1$ | P(former 4th advances) (SE) | same, if one of them was at $k\le3$ | same, otherwise |
|---|---|---|---|---|
| R1, regime N | 54,610 | 0.000 (0.000) | 0.000 | 0.000 |
| R3 base, regime N | 53,310 | 0.231 (0.002) | 0.249 | 0.209 |
| R1, regime A $\lambda=0.25$ | 54,661 | 0.255 (0.002) | 0.289 | 0.216 |
| R3 base, A | 52,242 | 0.287 (0.002) | 0.318 | 0.251 |
| R3 θ=0.5 + step 2, A | 49,946 | 0.321 (0.002) | 0.484 | 0.178 |
| R1 + step 1.5, A | 54,920 | 0.318 (0.002) | 0.492 | 0.211 |
| HEAP-b, A | 35,302 | 0.377 (0.003) | 0.400 | 0.348 |

These numbers measure *sensitivity* to the order, not a systematic advantage. When anything in the scoring depends on order (consistency, reaction to disclosed scores), re-ordering moves some integer scores by a point. At $g\le1$ the former 4th then advances in about a quarter of cases, even when, as in R3 base, the systematic difference between positions is small ($S_{\rm adv}$ of a few hundredths). The systematic part is what Tables 12.11b–c measure; a low start adds it mainly when one of the two acts is among the first three (0.48–0.49 against 0.18–0.21).

### 12.12 Style types and the sequence of types

*Types.* Each act has a type $g\in\{1,\dots,m\}$ (for example dialogue-centred or situation-centred comedy; we use neutral labels), i.i.d. and independent of quality. Four hypothetical sequence mechanisms, studied one at a time, apply to all judges alike:

- **(P) precision:** inside a run of equal types the judge's noise is an AR(1) chain, $e'_k=\rho e'_{k-1}+\sqrt{1-\rho^2}\,e_k$ if $g_k=g_{k-1}$, otherwise $e'_k=e_k$ ($e'_1=e_1$). Marginal noise is unchanged, but consecutive acts of the same type are compared more precisely.
- **(C) contrast:** $x'_k=x_k+\gamma(x_k-x_{\rm prev})$, where $x_{\rm prev}$ is the judge's raw perception of the most recent earlier act of the same type (no change if there is none).
- **(F) fatigue:** target shift $-\delta_F r_k$, where $r_k$ is the number of immediately preceding acts of the same type.
- **(V) novelty:** target shift $+\delta_V$ if $k\ge2$ and $g_k\ne g_{k-1}$.

Perceptions and shifts are built from the §12.2 draws (`style.py`).

**Proposition 12.8 [proved].** (a) If the pairs $(q_i,g_i)$ are i.i.d. across positions and each score depends only on the act's own perceptions, its own type and the multiset of all (perception, type) pairs, then Theorem 12.1 holds. A type-specific level or slope, including a preference for one style, creates no order effect. An order effect needs some violation of this permutation equivariance: dependence on neighbours' types, but also any position-specific term or dependence on non-local history.
(b) With $m$ equiprobable i.i.d. types, $P(r_k\ge j)=m^{-j}$ for $1\le j\le k-1$, so $E r_k=\sum_{j=1}^{k-1}m^{-j}$ (for $m=2$: 0, 0.5, 0.75, 0.875, …). The switch indicators $\mathbf 1[g_k\ne g_{k-1}]$, $k\ge2$, are i.i.d. Bernoulli$(1-1/m)$, and there is no switch at $k=1$.
(c) Under R0 and regime (N) with no other order dependence, take two acts of equal quality at positions 1 and $k\ge2$. Under (F) the act at 1 has the higher total with probability at least ½ (strictly more if $\delta_F>0$). Under (V) it has the higher total with probability at most ½. Under (V), positions $2,\dots,n$ are exchangeable. Novelty therefore singles out the first position. It is *not* equivalent to a low start on the first act alone, because the random bonuses also add variance to differences among later acts ($\mathrm{Var}(T_2-T_3)$ grows by $2J^2\delta_V^2p(1-p)$, $p=1-1/m$; referee's remark). Under (F) the expected shift $-\delta_F E r_k$ settles within three or four positions ($E r_k=0,0.5,0.75,0.875,\dots$ for $m=2$); this concerns shifts, not advancement.
*Proof.* (a) As for Theorem 12.1. (b) Given the past, $g_k$ is uniform, so it equals $g_{k-1}$ with probability $1/m$ independently of the past; runs are truncated at position 1. (c) $T_1-T_k$ is a symmetric noise term independent of the types (nonnegative $\delta_F,\delta_V$; strictness needs $P(r_k>0)>0$), plus $J\delta_Fr_k\ge0$ under (F) or minus $J\delta_V\mathbf 1[\text{switch at }k]\le0$ under (V). Under (V) the shifts at $k\ge2$ are i.i.d. by (b) and independent of qualities and noise. $\square$

(P) and (C) link neighbours' perceptions; we simulate them.

**Table 12.12a. Position effects with two equiprobable i.i.d. types** [simulated, $N=2\times10^5$, seed 2851103; SE of $\Pi(k)$ ≈ 0.001, of $D_{\rm adv}$ ≈ 0.0034] (`out_style_B2.txt`)

| mechanism | rule | $\Pi(1)$ | $\Pi(2)$ | $\Pi(10)$ | $D_{\rm adv}$ | exact top 3 |
|---|---|---|---|---|---|---|
| none | R1 | 0.299 | 0.303 | 0.299 | +0.000 | 0.529 |
| none | R3 | 0.295 | 0.299 | 0.302 | +0.021 | 0.528 |
| precision $\rho=0.9$ | R1 | 0.300 | 0.302 | 0.300 | +0.003 | 0.568 |
| precision $\rho=0.9$ | R3 | 0.296 | 0.299 | 0.303 | +0.022 | 0.567 |
| contrast $\gamma=0.25$ | R1 | 0.264 | 0.290 | 0.305 | +0.106 | 0.475 |
| contrast $\gamma=0.25$ | R3 | 0.262 | 0.289 | 0.306 | +0.112 | 0.474 |
| fatigue $\delta_F=0.5$ | R1 | 0.361 | 0.323 | 0.287 | −0.176 | 0.455 |
| fatigue $\delta_F=0.5$ | R3 | 0.332 | 0.308 | 0.297 | −0.088 | 0.514 |
| novelty $\delta_V=0.5$ | R1 | 0.263 | 0.306 | 0.303 | +0.105 | 0.507 |
| novelty $\delta_V=0.5$ | R3 | 0.270 | 0.302 | 0.307 | +0.095 | 0.522 |

**Table 12.12b. Same act, same position (k=7, quality 0.52), preceded by c acts of its own type versus a mixed sequence (c=0)** [simulated, $N=2\times10^5$, seed 2851103; differences from c=0 with paired SE ≤ 0.0017 (score), ≤ 0.0011 (advance), ≤ 0.0007 (tie)] (`out_style_B1.txt`)

| mechanism | rule | c | Δ mean score / judge | Δ P(advance) | Δ P(tied with an earlier own score) |
|---|---|---|---|---|---|
| fatigue $\delta_F=0.25$ | R1 | 1 / 2 / 3 | −0.248 / −0.497 / −0.747 | −0.087 / −0.160 / −0.219 | +0.014 / +0.023 / +0.027 |
| fatigue $\delta_F=0.25$ | R3 | 1 / 2 / 3 | −0.098 / −0.191 / −0.280 | −0.032 / −0.058 / −0.078 | −0.001 / −0.009 / −0.014 |
| novelty $\delta_V=0.25$ | R1 | 1 / 2 / 3 | −0.249 / −0.249 / −0.249 | −0.090 / −0.085 / −0.080 | +0.012 / +0.011 / +0.010 |
| novelty $\delta_V=0.25$ | R3 | 1 / 2 / 3 | −0.105 / −0.109 / −0.114 | −0.035 / −0.034 / −0.034 | +0.001 / +0.002 / +0.003 |
| precision $\rho=0.6$ | R1 | 1 / 2 / 3 | −0.001 / +0.000 / −0.000 | −0.001 / −0.001 / −0.001 | +0.016 / +0.023 / +0.026 |
| precision $\rho=0.6$ | R3 | 1 / 2 / 3 | +0.003 / +0.005 / +0.005 | +0.001 / +0.001 / +0.002 | +0.016 / +0.025 / +0.028 |
| precision $\rho=0.9$ | R3 | 1 / 2 / 3 | +0.005 / +0.012 / +0.017 | +0.001 / +0.002 / +0.004 | +0.028 / +0.052 / +0.071 |
| contrast $\gamma=0.25$ | R3 | 1 / 2 / 3 | +0.010 / +0.010 / +0.010 | +0.004 / +0.003 / +0.004 | −0.000 / +0.000 / −0.000 |

Findings:

- **Type alone is harmless for order; sequence is not.** With no sequence mechanism, positions are flat apart from the R3 effect of §12.4 (Proposition 12.8(a)). Novelty creates a first-position disadvantage (Π(1) 0.263 against about 0.30), singling out the first position (Proposition 12.8(c)). Fatigue creates a first-position *advantage* (Π(1) 0.361). Contrast favours later acts ($D_{\rm adv}=+0.11$ at $\gamma=0.25$), whose perceptions spread more. Precision leaves positions flat and *raises* accuracy (0.529 → 0.568 at $\rho=0.9$).
- **Fatigue and novelty move mean scores almost in proportion under R1** (−0.248, −0.497, −0.747 for $\delta_F=0.25$, $c=1,2,3$). This is a numerical finding: each score moves by an integer, and rounding acts independently of clipping (a target of 90.49 lowered by 0.25 keeps its score, 90.51 loses a point). Under R3 the move is 37–46% of that, because the score is constrained by the judge's own earlier scores. As with the low start (§12.4), order consistency absorbs a level shift.
- **Interaction with integer, irrevocable scoring.** Precision increases ties with the judge's earlier scores (+0.016 to +0.071 for c = 1–3). Consecutive same-type acts are perceived closer together, so integer scores coincide more often although the comparison is more precise. Under R1, fatigue and novelty also raise ties, by +0.01 to +0.03, because a lowered score moves into the crowded part of the scale. Under R3 ties change little.

#### 12.12.1 Could the data detect a sequence effect?

*Statistic* (as in the data summary of §11): the mean of $z$ over acts whose predecessor has the same known type, minus the mean over acts whose predecessor has a different known type. $z$ is the score standardised within judge and contest and averaged over judges. Simulated data sets: 21 contests × 10 acts, $J=7$, regime (A), $\lambda=0.25$; i.i.d. types with the shares of the data's broad scheme (four categories, 21.6% unknown, unknown pairs dropped; about 39 same and 77 different pairs, against 44 and 72 in the data) or of its two-type scheme (about 9 pairs). Two-sided 5% test, critical values from 2000 no-effect data sets ([−0.312, +0.301], broad). Seed 2851103 (`out_style_B3.txt`).

**Table 12.12c. Power to detect fatigue or novelty** [simulated, 2000 data sets per cell]

| effect (points per judge) | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 | 6.0 |
|---|---|---|---|---|---|---|---|
| fatigue, R1, broad scheme | 0.360 | 0.875 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| novelty, R1, broad scheme | 0.200 | 0.608 | 0.907 | 0.993 | 1.000 | 1.000 | 1.000 |
| fatigue, R3, broad scheme | 0.085 | 0.158 | 0.228 | 0.293 | 0.394 | 0.459 | 0.519 |
| novelty, R3, broad scheme | 0.072 | 0.122 | 0.197 | 0.259 | 0.358 | 0.423 | 0.498 |
| fatigue, R1, two-type scheme | 0.073 | 0.129 | 0.207 | 0.297 | 0.462 | 0.598 | 0.783 |
| fatigue, R3, two-type scheme | 0.052 | 0.059 | 0.059 | 0.061 | 0.067 | 0.070 | 0.069 |

These are powers for a synthetic design (equal contest sizes, seven judges, types independent of quality), not for the actual data. In the two-type scheme 42 of 2000 no-effect data sets lack a same-type or a different-type pair; the statistic is then undefined, dropped for the critical values and counted as non-rejection. The scoring rule matters more than the number of acts. Under R1, fatigue of about 1 point per judge or novelty of about 1.3 is detected with 80% probability (broad scheme). Under R3, the calibrated base, the statistic saturates (mean −0.32, power about 0.5 even at 6 points), because consistency hides level shifts. The two-type scheme is too sparse: power stays below 0.07 under R3 and reaches 0.78 under R1 only at 6 points per judge, the largest effect studied.

*Exploratory comparison with §11.* The data summary reports −0.236 for the broad scheme, 2001–2025, from 116 pairs. Its permutation reference that keeps types attached to acts and permutes positions has mean −0.118, range [−0.380, 0.142] (the referee: −0.121). It keeps type-level score differences, which our type-free model lacks, so −0.236 should be read against −0.118, not 0. Permuting types within years gives mean 0.010, range [−0.316, 0.332]. The two-type scheme gives −0.647 from 14 pairs. Reference ranges are not confidence intervals for an effect. Relative to them the data show no clear sequence pattern, which does not establish that there is none; the simulations show limited sensitivity under the stated models and give no bounds on real effects. The labels are coarse, from current descriptions, assigned without reading scores per the data summary (timing not verified by us or the referee).

### 12.13 Related work for 12.11–12.12

Damisch, Mussweiler and Plessner (2006, cited in §12.9) find both assimilation and contrast between consecutive performances, depending on whether similarity or difference is in focus; our same-type contrast (C) is an analogy, not their prediction. Comparison processes in social judgment: Mussweiler (*Psychological Review* 110 (2003) 472–489). Contrast effects outside contests: speed dating (Bhargava and Fisman, *Review of Economics and Statistics* 96 (2014) 444–457), financial markets (Hartzmark and Shue, *Journal of Finance* 73 (2018) 1567–1613). Simonsohn and Gino (*Psychological Science* 24 (2013) 219–224) study narrow bracketing in sequential admission-interview ratings, which they distinguish from contrast. Negatively autocorrelated sequential decisions, stronger after streaks and for similar cases, are reported by Chen, Moskowitz and Shue (*Quarterly Journal of Economics* 131 (2016) 1181–1242); their streaks are of outcomes, not of style labels. The calibration account (§12.9) predicts avoidance of both extremes early, not specifically a low start. Our mechanisms (P), (C), (F), (V) are crude parametric stand-ins inspired by these ideas, not tests of them. Records checked via Crossref; content statements follow titles and abstracts only.

### 12.14 Reproduction (12.11–12.13)

| command | output | seed | time |
|---|---|---|---|
| `python3 gap_swap.py 200000` | `out_gap_swap.txt`, `out_gap_swap.json` | 2851101 | 466 s |
| `python3 gap_theory.py` | `out_gap_theory.txt` | 7 (slopes) | 2 s |
| `python3 gap_tables.py` | `out_gap_tables.txt` | — | <1 s |
| `python3 gap_data.py 200000` | `out_gap_data.txt` | 2851102 | 10 s |
| `python3 style.py B1 200000` | `out_style_B1.txt` | 2851103 | 100 s |
| `python3 style.py B2 200000` | `out_style_B2.txt` | 2851103 | 28 s |
| `python3 style.py B3 2000` | `out_style_B3.txt` | 2851103 | 17 s |
| `python3 top3_exact.py` | `out_top3_exact.txt` | 2884 | 30 s |

The engine `m1order.py` gained rule R0 and two input hooks; re-running the §12 tables with the same seeds reproduced the published outputs line for line (`regress/`). Data read: `outputs/data/empirical_top.csv` and the style summary of §11 (`outputs/data/gapstyle_summary.md`; the per-act sequence table it is computed from is regenerated by `scripts/data/gapstyle.py` and is not published). Scripts and outputs are in `scripts/order/`; the referee report is `reviews/ANS-288-codex-gap-style.md`.

## 13. Related work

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
    - closed forms and the complete sets of optimal first labels for $n\le h+4$ (Theorems 3, 4, 4′, 4″) and for $n=m-1$ (Theorem 6.2);
    - the heap tree as the simultaneous optimiser (Conjecture A, proved for $n\le h+4$, $n=m-1$ and $m=n$);
    - the tie-minimising objective and the multi-judge model;
    - top-$K$ selection with irrevocable rank-only labels: the threshold $\binom nK+1$ (Theorem 8.3) and the clamping theorem (Theorem 8.2).
- **Online list labelling / order maintenance.** Itai–Konheim–Rodeh; Dietz; Dietz–Sleator; Bulánek–Koucký–Saks (lower bounds, arXiv:1112.5636); Bender et al., "Online List Labeling: Breaking the $\log^2 n$ Barrier" (arXiv:2203.02763). These works minimise relabelling cost, not the probability of order with zero relabelling.
- **Online sorting.** Aamand–Abrahamsen–Beretta–Kleist, "Online Sorting and Translational Packing of Convex Polygons" (arXiv:2112.03791). Abrahamsen et al., "Online sorting and online TSP: randomized, stochastic, and high-dimensional" (arXiv:2406.19257). Hu, "Nearly Optimal Bounds for Stochastic Online Sorting" (arXiv:2508.07823). Numbers are placed into array cells, the cost is the sum of differences between adjacent cells, and the results are asymptotic competitive bounds. The objective is different.
- **Sequential evaluation bias.** Wang–Pananjady (EC 2023, arXiv:2205.01607). The evaluator scores each candidate irrevocably as a function of its rank among those seen so far, parametrically $r_t/(t+1)$. The statistician then estimates the true ranking; they give a near-linear online estimator with matching information-theoretic lower bounds. In contrast, we optimise the evaluator's own choices on a finite integer scale, with exact optimal values.
  - Rounding their $r/(t+1)$ rule to $m$ labels gives a fully correct order for $n=10$ with probability only $0.0042$ ($m=21$) and $0.0146$ ($m=101$), with about three inverted pairs on average. The optimum is $0.198$ and $0.916$.
  - As far as we read (introduction and abstract), ties, bounded integer scales and the choice of the first score are not treated there.
- **Random BSTs.** The perfect-tree case $m=2^h-1$ is the height distribution of random BSTs (Devroye, J. ACM 1986, and references there).
  - The case $m=n$ is the question of the most probable BST shape, i.e. minimising $\prod_v|T_v|$. It is solved by Dobrow and Fill, "Multiway Trees of Maximum and Minimum Probability under the Random Permutation Model", Combinatorics, Probability and Computing 5 (1996) 351–371, Theorem 3: the complete, left-packed tree is optimal, uniquely up to child exchanges. This was read by the referee in the authors' full text; we have only bibliographic confirmation. See also Fill, Random Structures Algorithms 8 (1996) 1–25.
  - So $m=n$ is their problem, and our $m>n$ is a generalisation: maximise the probability that $\mathrm{BST}_n$ *embeds* in a tree of $m$ nodes, simultaneously for all $n$.
  - Mahmoud and Pittel, SIAM J. Algebraic Discrete Methods 5 (1984) 69–81, has a similar title. According to its publisher abstract (as reported by the referee), it concerns asymptotics of insertion depth, and we do not cite it for the finite extremal result.
- **Top-$K$ selection and coarse grading.** These works give the background for §§8–9. They study different models: none of them has a rank-only judge with irrevocable labels.
  - Dubey and Geanakoplos, "Grading exams: 100, 99, 98, … or A, B, C?" (Games and Economic Behavior, 2010; SSRN 2009), and Moldovanu, Sela and Shi, "Contests for status" (J. Political Economy 115, 2007), study coarse grading as an incentive device.
  - Harbaugh and Rasmusen, "Coarse grades: informing the public by withholding information" (AEJ: Microeconomics 10, 2018), study coarse grades as disclosure.
  - Misra, Goyal and Varshney (arXiv:0811.3617) study the optimal design of a quantiser before a function, such as a maximum, is computed. Our Proposition 9.5 is a small exact case of that kind of question.
  - We checked these titles against bibliographic records; we have not read the papers in full.
- **Birthday problem with unequal probabilities.** Proposition 9.1 is classical: Joag-Dev and Proschan, Amer. Math. Monthly 99 (1992); Clevenson and Watkins, Math. Magazine 64 (1991); Marshall, Olkin and Arnold, *Inequalities: Theory of Majorization and Its Applications*, §3.F.
- **Psychology.** Calibration accounts of serial-position effects: Unkelbach et al., OBHDP 119 (2012) 103–113; Unkelbach–Memmert, Curr. Dir. Psychol. Sci. 23 (2014) 195–201. Their "avoid extremes early" matches the central first score of objective B. Objective A predicts something different: a power-of-two position.

Searches covered arXiv cs.DS/math.CO/math.PR and general web search, and the referee made further targeted searches. Within them we found no prior treatment of:

- optimal strategies for general $m$ with exact success probabilities;
- the heap split as the strategy that is optimal for every $n$ at once;
- Theorems 3, 4, 4′, 4″ and 6.2;
- the multi-judge observation of Proposition 5;
- Theorems 8.2, 8.3 and 9.2(b) in the form stated (the rate in 9.2(b) is known from Dobrow and Fill).

This does not establish novelty.

---

## 14. Open problems

1. Prove Conjecture A (coefficientwise dominance of heap polynomials), or at least $V=L$.
2. Prove (D1)/(D2) of Proposition 6 for all $n\le 2h$, and control the unbalanced splits in general.
3. Prove optimality at $n=h+k$ for $k\ge5$. Theorem 6.3 gives the heap formula; what is missing is the sign of the residue polynomials and the control of unbalanced splits. Extend Theorem 6.2 to $n=m-2$, where a history can have two completions. Determine the exact rate of $V(n,\lfloor cn\rfloor)$ for $c>1$.
4. Find a proof of Conjecture A that is not a monotone one-node exchange (the remark in §6.3), for example block exchanges along dyadic blocks or an injection between vertex sequences.
5. Find the joint optimum of objectives A and B, and the lexicographic optimum "full order first, then identify the winner".
6. Extend the multi-judge model: optimal randomised first scores, and the trade-off between order preservation and fairness to the first act.
7. Formalise Theorems 3–4 and the reduction $V\le L$ in Lean.
8. Prove Conjecture 9.3 ($V(n,m)\ge n!\binom mn/m^n$). A heap lower bound that beats $n!\binom mn/m^n$ for all $m\ge n$ would suffice.
9. Find the exact random-order optimum for C1 in closed form, at least for $K=1$, and the exact optimal $K=3$ quantiser of §9.5.
10. Find a panel-aware notion of optimality. In §10.1, policies that are optimal for one judge differ sharply in a panel depending on the tie-breaking convention.
11. Decide for which $(n,m)$ beyond $n\le10$ the cardinal judge has fewer expected ties than the rank-only judge (§9.3).

## Verification: who checked what

| Item | Checked by | How |
|---|---|---|
| Theorems 1–4 | the referee (OpenAI Codex) | Formulas correct. Five proof repairs adopted: the oracle and supermartingale proof of $V\le L$; zero gaps in Theorem 2; Lemma 2.2 and the equality cases of Theorem 3; the sibling-pair parameter in Theorem 4; the restriction on min-plus use in Lemma X. One exception adopted: $(n,m)=(4,3)$ in Theorem 4. We checked each point ourselves and agree. |
| Theorem 4′ ($n=h+3$) | statement and proof by the referee | We reviewed it line by line and found no error. We also recomputed it: formula and complete optimal-split sets for $m\le254$; the auxiliary formulas for $h\le7$; the coefficient identities, including the polynomial inequalities, for $4\le h\le199$, which as polynomial or exponential-polynomial identities of bounded degree then hold for all $h$. |
| Theorem 4″ ($n=h+4$), Theorems 6.2–6.5, the remark on one-node exchanges | statements and proofs by the referee | We reviewed them line by line and found no error. Recomputed: the formula, heap attainment and complete optimal-label sets of Theorem 4″ for $3\le h\le8$ (504 cases); all 26 bases with their margins; the residue table; the identities used; the Newton coefficients of the three certificate polynomials; Theorem 6.2 for $m\le90$; the scores $20,48,45,80$; the layer scheme for $k\le5$. The asymptotic theorems rely on published height results for random BSTs. |
| §8: Lemma 8.1, Theorems 8.2–8.3, the $m=20$ tables | the referee; Theorem 8.2 and the C1 half of 8.3 are the referee's proofs | We reviewed the proofs line by line. Exhaustive full-state search agrees with the reduced DP for $n,m\le6$, $K\le3$ (0 mismatches). The referee recomputed all exact values of §8.3 and corrected two rounded entries. |
| §9: Proposition 9.1, Theorem 9.2, Proposition 9.5, Tables 9.1–9.2 | the referee; Prop. 9.5 and the remainder in 9.2(b) are the referee's | We reviewed the proofs line by line. The remainder claim was checked numerically for $n\le2\cdot10^5$, and $V(n,n)>n!/n^n$ exactly for $3\le n\le63$. The data summaries match the referee's independent audit, which also corrected the collision estimator. The $K=3$ optimum has a certified enclosure by the referee; we did not check its Hessian bound. |
| §10.1 panel simulation | the referee | The main table was reproduced independently. The clamped rows are the referee's only. |
| Lean | the coordinating agent | Theorems 1 and 2 recompiled; only the standard axioms are used. |
| Independent recomputations | the coordinating agent; the referee | The coordinating agent's adaptive DP, $m\le40$, including Theorem 4′ for $3\le m\le40$. The referee's adaptive DP, $m\le32$, $n\le m+1$, 560 cases. The referee's comparison of $L$ with the heap value for $0\le n,m\le200$. Our heap-versus-$L$ check for $n\le m\le150$. |
| Position effects for one judge | the referee | The noise-free heap-low enumeration reproduced exactly. The other single-judge tables, objective B, the quantile rule and the noisy simulations were not reproduced independently. |

## Reproducibility

The scripts for §§2–10 are in `scripts/theory/` of the repository (outputs in `outputs/theory/` and beside the scripts in the subfolders), those for §11 in `scripts/data/` (outputs in `outputs/data/`), and those for §12 in `scripts/order/` (outputs beside the scripts). The referee reports are in `reviews/`. Derived tables that list individual judges or acts are not distributed; they can be regenerated from the public score table with the scripts. Rational arithmetic is exact, except in the simulations of §§9.4 and 10, which use floating-point random numbers, and the numerical quantiser optimisation of §9.5 (floating point; certified bounds by the referee). The data summaries of §9.2 are computed from the public score table.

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
| `dyadic_test.py` | the inequalities (D1)/(D2) |
| `audit_codex_h3.py` | our audit of Theorem 4′ and of the referee's counterexample |
| `review283/audit_283.py`, `review283/check_bases.py` | our audit of Theorem 4″, Theorem 6.2, the exchange remark and the layer scheme |
| `band20/objAB.py`, `band20/objC.py`, `band20/brute_check_C.py` | §8.3 objectives A, B, C (exact) and the brute-force check of Lemma 8.1 |
| `band20/objC_forward.py`, `band20/worstC.py` | policies, cross-evaluation and position effects; the worst-case threshold |
| `band20/multijudgeC.py` | the panel simulation of §10.1 |
| `empirical/data_summary.py` | the data summaries of §9.2, from the public score table |
| `empirical/two_poles.py`, `empirical/mn_asymptotic.py`, `empirical/check_ans286.py` | Table 9.1 and the windows; the diagonal rate; checks of Prop. 9.5 and Theorem 9.2(b) |
| `empirical/intermediate.py`, `empirical/topk_quant.py` | §9.4 simulations; §9.5 quantisers |

Lean files are in `lean/`.
