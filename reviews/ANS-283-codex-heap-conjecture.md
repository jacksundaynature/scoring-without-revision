# REQ-283: Heap optimality, the fourth layer, and asymptotics

## 1. Summary

**Conjecture A remains open.** This report proves the complete fourth layer, an additional infinite strip next to the diagonal, and a general formula scheme for fixed layers of the heap.

| Target | Status | Result |
|---|---|---|
| General Conjecture A; unrestricted \(V=L\) | **OPEN** | Neither proved nor refuted. The alternatives covering all \(n\le 2h(m)\), or all horizons with bounded \(r\), also remain open. |
| Additional general case | **PROVED** | The heap attains \(V=L\) whenever \(n=m-1\). In particular, \(V(m-1,m)=mL(m,m)\). |
| Monotone one-node transfers across the root | **REFUTED as a general proof strategy** | At \((n,m)=(6,7)\), root-success numerators for unordered splits are \([20,48,45,80]\). The split \((1,5)\) cannot make a nondecreasing one-node move toward the heap. This is **not** a counterexample to Conjecture A. |
| Layer \(n=h+4\) | **PROVED**, with explicitly identified finite computational bases | Exact deficit and all optimal first labels are given below. Consequently, heap optimality and \(V=L\) hold for every \(n\le h(m)+4\). |
| Fixed \(k\): formulas at \(n=h+k\) | **PROVED for the heap** | The factorial-scaled heap deficit is affine in \(r\), with coefficients polynomial in \(h\), plus a periodic correction modulo \(2^{k-1}\). This does not establish optimality for \(k\ge5\). |
| Search for counterexamples | **NUMERICAL only** | No counterexample found. The full square was extended to \(0\le n,m\le320\), with additional root-product searches near \(m=2n\) and near the diagonal, reaching \(m=2063\). |
| Asymptotics | **PROVED**, using established BST-height results | The heap has the same polynomial threshold exponent as the perfect-tree strategy. For fixed \(c\ge1\), its success probability with \(m=\lfloor cn\rfloor\) is \(\exp(-\Theta_c(n))\). |

No novelty claim is made.

## 2. Statements and proofs

### 2.1 Notation and integer normalization

Write
\[
p_m(n)=[z^n]P_m(z)
      =\Pr(\operatorname{BST}_n\subseteq H_m),
\qquad
C(n,m)=n!L(n,m).
\]

For a fixed tree \(T\), put
\[
c_T(n)=n!\Pr(\operatorname{BST}_n\subseteq T).
\]

These are integers. A useful interpretation is that \(c_T(n)\) counts sequences of \(n\) distinct vertices of \(T\) in which every vertex appears after its ancestors. Equivalently, it counts linear extensions of all ancestor-closed subsets of size \(n\).

Indeed, if \(T\) has children \(A,B\), then
\[
c_T(n)=
\sum_{j=0}^{n-1}
\binom{n-1}{j}c_A(j)c_B(n-1-j).
\tag{2.1}
\]
The binomial coefficient chooses the interleaving of the two child histories. Dividing by \(n!\) gives the stated generating-function recursion.

The relaxation satisfies the corresponding integer recurrence
\[
C(n,m)=
\max_{a+b=m-1}
\sum_{j=0}^{n-1}
\binom{n-1}{j}C(j,a)C(n-1-j,b).
\tag{2.2}
\]
Here \(C(0,m)=1\), and \(C(n,m)=0\) for \(n>m\).

All numerical work below uses these integer counts, or exact `Fraction` arithmetic.

### 2.2 An additional infinite strip: \(n=m-1\)

**Theorem 1.** For every \(m\ge1\),
\[
\boxed{V(m-1,m)=L(m-1,m)=mL(m,m).}
\tag{2.3}
\]
The heap attains this value. For \(m\ge2\), the optimal first labels are exactly the heap labels.

**Proof.**

First, for every fixed tree \(T\) of size \(m\),
\[
c_T(m-1)=c_T(m).
\tag{2.4}
\]
An admissible history of length \(m-1\) has exactly one remaining vertex, and appending that vertex is its unique completion. Conversely, deleting the last vertex of a complete history gives an admissible history of length \(m-1\).

We next prove the relaxation identity
\[
C(m-1,m)=C(m,m)
\tag{2.5}
\]
by induction on \(m\). The case \(m=1\) is immediate.

Fix a root split \(a+b=m-1\). At horizon \(m-1\), only two terms can survive in (2.2): the two children together leave exactly one label unused. By induction, their total is
\[
\begin{aligned}
&\binom{m-2}{a-1}C(a,a)C(b,b)
+\binom{m-2}{a}C(a,a)C(b,b)\\
&\qquad=
\binom{m-1}{a}C(a,a)C(b,b).
\end{aligned}
\tag{2.6}
\]
Terms with invalid indices are omitted. The expression on the right is precisely the root score at horizon \(m\).

Thus every root split has the same factorial-scaled score at the two horizons. Taking maxima proves (2.5), and also shows that the optimal root splits coincide.

The known diagonal theorem says that the heap attains \(L(m,m)\), with the heap root splits as the only optimal splits up to reflection. This is the binary specialization of Dobrow–Fill’s complete-tree theorem. [Dobrow–Fill, Theorem 3](https://people.carleton.edu/~rdobrow/Papers/multiway.pdf)

By (2.4), the heap consequently attains \(L(m-1,m)\). Combining this with \(p_m(m-1)\le V(m-1,m)\le L(m-1,m)\) proves the result. ∎

### 2.3 A precise obstruction to one-node exchange proofs

**Proposition 2.** A proof that transforms every root split into the heap split by one-node transfers across the root, while never decreasing any success coefficient, cannot work in that unrestricted form—even if intermediate child trees need not be heaps.

**Proof.**

For \(m=7,n=6\), the relaxed root-success numerators, in units of \(1/6!\), are
\[
\begin{array}{c|rrrr}
(a,b)&(0,6)&(1,5)&(2,4)&(3,3)\\ \hline
6!\times\text{root success}&20&48&45&80.
\end{array}
\tag{2.7}
\]

These are exact evaluations of (2.2), reproduced by:

```text
nice -n 15 python3 scheme_check.py > scheme_check.out
```

Starting at \((1,5)\), either one-node transfer gives \((0,6)\) or \((2,4)\), and both decrease the coefficient corresponding to \(n=6\). Nevertheless, the heap split \((3,3)\) is better.

The entries are relaxed maxima for the indicated root capacities. Replacing the children by other trees cannot raise the \((2,4)\) value above \(45/6!\). Thus allowing non-heap intermediate children does not remove this obstruction. ∎

This leaves open transformations that move a whole block, change several parts of the tree simultaneously, or use a global injection.

### 2.4 Exact solution of the fourth layer

Retain the earlier definitions
\[
C_h=\frac{(h+1)(h+2)}2-3,
\]
\[
\alpha_h=
\frac{3h^4+26h^3+45h^2-74h-288}{24},
\qquad
\beta_h=(h-1)(h+6),
\]
\[
\psi(r)=2\left\lfloor\frac r4\right\rfloor+
\mathbf1_{\{r\equiv3\pmod4\}},
\]
and write
\[
E_h^{(3)}
=\alpha_h+(h+2)(h+3)+\frac{\beta_h}{2}+6,
\]
\[
D_h^{(3)}(r)
=2^hE_h^{(3)}
-\alpha_hr-\beta_h\left\lfloor\frac r2\right\rfloor-12\psi(r).
\]

Define the additional periodic function
\[
\theta(r)=10\left\lfloor\frac r8\right\rfloor+\vartheta_{r\bmod8},
\qquad
(\vartheta_0,\ldots,\vartheta_7)=(0,0,0,0,1,3,5,7).
\tag{2.8}
\]

For \(h\ge3\), put
\[
\lambda_h=130+\sum_{t=4}^{h}(t+3)\alpha_t,
\qquad
\mu_h=108+\sum_{t=4}^{h}(t+3)\beta_t,
\tag{2.9}
\]
\[
\nu_h=6h^2+42h-88,
\tag{2.10}
\]
\[
\eta_h=
\lambda_h+\frac{\mu_h+\nu_h}{2}+50+2E_{h+1}^{(3)}.
\tag{2.11}
\]

Empty sums in (2.9) are zero. These are explicit polynomials in \(h\): their degrees are respectively \(6,4,2,6\).

Finally, define
\[
\boxed{
\mathcal D_h(r)=
2^h\eta_h-\lambda_hr
-\mu_h\left\lfloor\frac r2\right\rfloor
-\nu_h\psi(r)-40\theta(r).
}
\tag{2.12}
\]

**Theorem 3.** Let
\[
h\ge3,\qquad m=2^h-1+r,\qquad 0\le r<2^h.
\]
Then
\[
\boxed{
V(h+4,m)=L(h+4,m)=p_m(h+4)
=1-\frac{\mathcal D_h(r)}{(h+4)!}.
}
\tag{2.13}
\]

For \(h\ge4\), put \(p=2^{h-1}\). A first label \(\ell=a+1\), with \(b=m-1-a\), is optimal exactly when
\[
\boxed{
p-1\le a,b\le2p-1,
\qquad
a-(p-1)\equiv0\pmod8
\quad\text{or}\quad
b-(p-1)\equiv0\pmod8.
}
\tag{2.14}
\]

For \(h=3\), the optimal first labels are exactly the heap labels.

The smaller cases are:

- \(m=0\): success is impossible at the specified horizon; there is no first label.
- \(h=1\), so \(m=1,2\): success is impossible and every first label is optimal.
- \(h=2\), so \(n=6\): for \(m=3,4,5\), success is impossible and every first label is optimal; for \(m=6\), the value is \(20/6!=1/36\), with optimal labels \(3,4\).

#### Proof: finite bases

The induction uses the following finite bases:
\[
(n,m)=(6,3),\ldots,(6,6),\quad
(7,7),\ldots,(7,14),\quad
(8,15),\ldots,(8,30).
\tag{2.15}
\]

They were checked by the complete recurrence (2.2). The table records the maximum root numerator and its gap above the largest strictly smaller numerator.

| \(n\) | \(m\) | Maximum numerator | Gap | Optimal labels |
|---:|---:|---:|---:|---|
| 6 | 3 | 0 | — | 1, 2, 3 |
| 6 | 4 | 0 | — | 1, 2, 3, 4 |
| 6 | 5 | 0 | — | 1, 2, 3, 4, 5 |
| 6 | 6 | 20 | 5 | 3, 4 |
| 7 | 7 | 80 | 32 | 4 |
| 7 | 8 | 210 | 42 | 4, 5 |
| 7 | 9 | 448 | 88 | 4, 6 |
| 7 | 10 | 670 | 52 | 4, 7 |
| 7 | 11 | 1040 | 144 | 4, 8 |
| 7 | 12 | 1250 | 92 | 5, 8 |
| 7 | 13 | 1568 | 128 | 6, 8 |
| 7 | 14 | 1870 | 195 | 7, 8 |
| 8 | 15 | 11360 | 2106 | 8 |
| 8 | 16 | 12239 | 1823 | 8, 9 |
| 8 | 17 | 13436 | 318 | 8, 10 |
| 8 | 18 | 14491 | 176 | 8, 11 |
| 8 | 19 | 15904 | 392 | 8, 12 |
| 8 | 20 | 16863 | 80 | 8, 13 |
| 8 | 21 | 18140 | 160 | 8, 14 |
| 8 | 22 | 19275 | 240 | 8, 15 |
| 8 | 23 | 20768 | 320 | 8, 16 |
| 8 | 24 | 21647 | 240 | 9, 16 |
| 8 | 25 | 22844 | 160 | 10, 16 |
| 8 | 26 | 23899 | 80 | 11, 16 |
| 8 | 27 | 25312 | 392 | 12, 16 |
| 8 | 28 | 26271 | 216 | 13, 16 |
| 8 | 29 | 27548 | 358 | 14, 16 |
| 8 | 30 | 28683 | 902 | 15, 16 |

Command:

```text
nice -n 15 python3 certificates.py > certificates.out
```

The output reports **462 ordered root comparisons** for these bases. Independently, enumerating **46,234 permutations** reproduced **279 heap and relaxation values**, covering \(0\le n\le8\), \(0\le m\le30\).

These finite calculations are the computer-assisted part of the proof. The induction below establishes every larger height.

The endpoint identity
\[
\mathcal D_h(2^h)=2^{h+1}E_{h+1}^{(3)}
=D_{h+1}^{(3)}(0)
\tag{2.16}
\]
follows immediately from (2.8)–(2.12). Thus the fourth-layer formula agrees with the known third layer at the next perfect-tree capacity.

#### Proof: the central-window formula

Assume \(h\ge5\) and the theorem at smaller heights. Set
\[
p=2^{h-1},\qquad q=p/2,\qquad N=h+4,
\]
\[
F(a)=(h+3)!\,A_N(a),\qquad Z=p\eta_h,
\qquad f(y)=F(p-1+y).
\]

For \(0\le y\le p\), the preceding layers and the induction hypothesis give
\[
\boxed{
f(y)=Z-\lambda_hy
-\mu_h\left\lfloor\frac y2\right\rfloor
-\nu_h\psi(y)-40\theta(y).
}
\tag{2.17}
\]

To verify this directly, write
\[
T_j(y)=(2^j-y)C_j+3\cdot2^j-2\left\lfloor y/2\right\rfloor.
\]
The four nonzero layer contributions to \(F(p-1+y)\) are
\[
\begin{aligned}
&(h+3)(h+2)(h+1)(p-y),\\
&(h+3)(h+2)T_{h-1}(y),\\
&(h+3)D_{h-1}^{(3)}(y),\\
&\mathcal D_{h-1}(y).
\end{aligned}
\]
Their coefficients combine using
\[
\lambda_h-\lambda_{h-1}=(h+3)\alpha_h,
\]
\[
\mu_h-\mu_{h-1}=(h+3)\beta_h,
\qquad
\nu_h-\nu_{h-1}=12(h+3),
\]
and
\[
\eta_h-\eta_{h-1}
=(h+3)\bigl((h+2)(h+1)+(h+2)(C_{h-1}+3)+E_{h-1}^{(3)}\bigr).
\tag{2.18}
\]

For \(p\le y\le3p-1\), the earlier layers instead give
\[
\boxed{
f(y)=2pE_{h+1}^{(3)}
-\alpha_{h+1}(y-p)
-\beta_{h+1}\left\lfloor\frac{y-p}{2}\right\rfloor
-12\psi(y-p).
}
\tag{2.19}
\]
The two formulas agree at \(y=p\).

#### Proof: central minimization and equality

Suppose both root capacities belong to \([p-1,2p-1]\). Write
\[
a=p-1+x,\qquad b=p-1+y,\qquad x+y=r.
\]
Cross terms vanish because
\[
h(a)+h(b)\ge2h-2\ge N-2.
\]

Define
\[
G_h(r)=\mu_h\left\lfloor\frac r2\right\rfloor+\nu_h\psi(r)+40\theta(r).
\]
Then
\[
(h+3)!\Delta_N(a,b)-\mathcal D_h(r)
=G_h(x+y)-G_h(x)-G_h(y).
\tag{2.20}
\]

Each constituent has a constant increment under translation by \(8\), so this difference depends only on \(x,y\bmod8\). It is zero when either residue is zero.

For nonzero residues, first take \(\mu_3=108,\nu_3=92\). The matrix of differences, with rows and columns \(1,\ldots,7\), is
\[
\begin{pmatrix}
108&92&240&80&188&172&320\\
92&224&212&160&252&384&212\\
240&212&308&240&480&292&228\\
80&160&240&320&240&160&80\\
188&252&480&240&268&172&240\\
172&384&292&160&172&224&132\\
320&212&228&80&240&132&148
\end{pmatrix}.
\tag{2.21}
\]

All entries are positive. Also, both \(\lfloor r/2\rfloor\) and \(\psi(r)\) are superadditive. For \(\psi\), this follows by checking the residues modulo \(4\). Since \(\mu_h\ge108\) and \(\nu_h\ge92\), the differences cannot decrease as these coefficients increase.

Consequently, (2.20) is nonnegative, with equality precisely when
\[
x\equiv0\pmod8\quad\text{or}\quad y\equiv0\pmod8.
\tag{2.22}
\]

#### Proof: exclusion of a large child

Suppose neither child is below \(p-1\), but one exceeds \(2p-1\). Write
\[
a=p-1+x,\qquad b=2p-1+t,\qquad t\ge1.
\]
The split with offsets \(x+t,p\) is central and has the same total capacity.

Every downward step in (2.17) is at least \(\lambda_h\). Every downward step in (2.19) is at most
\[
M_h^{(3)}=\alpha_{h+1}+\beta_{h+1}+12.
\]
Therefore
\[
f(x)+f(p+t)-f(x+t)-f(p)
\ge(\lambda_h-M_h^{(3)})t>0.
\tag{2.23}
\]

The strict inequality holds for all \(h\ge4\). A polynomial certificate is supplied below. Cross terms vanish for both splits, so this excludes the case.

#### Proof: exclusion of a moderately small child

Suppose
\[
a=p-1-u,\qquad1\le u\le q,
\qquad b=p-1+r+u.
\]
Here \(h(a)=h-2\).

Use the exact first four layers at height \(h-2\), and monotonicity in capacity for the last term. This gives
\[
\begin{aligned}
F(a)\ge{}&
(h+3)(h+2)(h+1)h\,u\\
&+(h+3)(h+2)(h+1)T_{h-2}(q-u)\\
&+(h+3)(h+2)D_{h-2}^{(3)}(q-u)\\
&+(h+3)\mathcal D_{h-2}(q-u)
+\mathcal D_{h-1}(0).
\end{aligned}
\tag{2.24}
\]

At \(u=0\), the right side equals \(Z\), using the endpoint identities. The floor, \(\psi\), and \(\theta\) functions are nondecreasing. Hence
\[
F(a)\ge Z+R_hu,
\tag{2.25}
\]
where
\[
R_h=(h+3)\bigl(
(h+2)(h+1)h
+(h+2)(h+1)C_{h-2}
+(h+2)\alpha_{h-2}
+\lambda_{h-2}
\bigr).
\tag{2.26}
\]

Across both formulas for \(f\), every downward step is at most
\[
M_h=\lambda_h+\mu_h+\nu_h+120.
\tag{2.27}
\]
The bound \(120\) comes from the largest one-step increment \(3\) of \(\theta\).

For every \(h\ge5\),
\[
R_h>M_h.
\tag{2.28}
\]
It follows that
\[
F(a)+F(b)
\ge Z+f(r)+(R_h-M_h)u>\mathcal D_h(r).
\tag{2.29}
\]
For \(r\le p\), \(Z+f(r)=\mathcal D_h(r)\); for \(r>p\), the large-child comparison proves \(Z+f(r)>\mathcal D_h(r)\).

Additivity is legitimate here:
\[
h(a)+h(b)\ge2h-3\ge h+2=N-2
\qquad(h\ge5).
\]

#### Proof: exclusion of a still smaller child

If \(a\le q-2\), use the unconditional bound
\[
(h+3)!\Delta_N(a,b)\ge F(a)\ge F(q-1)\ge Z+R_hq.
\tag{2.30}
\]

For \(h\ge6\),
\[
R_h>2\eta_h.
\tag{2.31}
\]
Since \(Z=2q\eta_h\), the right side of (2.30) is greater than \(2Z=\mathcal D_h(0)\), and therefore greater than \(\mathcal D_h(r)\).

At \(h=5\), use the exact value at \(q-1=7\):
\[
8!A_9(7)=156160>139072=\mathcal D_5(0).
\tag{2.32}
\]
For example, the sum defining \(A_9(7)\) is
\[
\frac13+\frac23+\frac89+\frac{62}{63}+1=\frac{244}{63}.
\]
Thus the same strict exclusion holds.

#### Proof: polynomial certificates

The inequalities used above are finite polynomial identities followed by positivity, rather than extrapolations from a range.

For a polynomial \(Q\) of degree at most \(d\),
\[
Q(h_0+x)=\sum_{j=0}^{d}\Delta^jQ(h_0)\binom{x}{j}.
\tag{2.33}
\]
For integer \(x\ge0\), positive Newton coefficients imply \(Q(h_0+x)>0\).

The exact coefficient lists are:

| Polynomial \(Q(h)\) | \(h_0\) | Newton coefficients |
|---|---:|---|
| \(\lambda_h-M_h^{(3)}\), degree \(\le6\) | 4 | \(590,1648,1934,1344,574,140,15\) |
| \(R_h-M_h\), degree \(\le7\) | 5 | \(3227,13110,20403,19164,11681,4550,1035,105\) |
| \(R_h-2\eta_h\), degree \(\le7\) | 6 | \(6257,24413,33597,28053,15347,5415,1125,105\) |

They are produced by:

```text
nice -n 15 python3 layer4.py > layer4.out
```

The degree bounds follow from (2.9)–(2.11) and (2.26). Thus each listed identity is determined by finitely many exact evaluations, and (2.33) proves the required inequalities for every larger integer height.

#### Proof: attainment and adaptive optimality

The cases above exhaust all root splits, up to reflection.

The heap split is central and has one offset equal to \(0\) or \(p\). For \(h\ge4\), \(p\) is divisible by \(8\), so the heap satisfies the equality condition.

For every central split satisfying (2.22), choose heap children. By induction and the preceding layers, they attain every child value needed in the root convolution. Thus all the listed optimal root splits attain \(L\) by fixed-tree strategies.

Since \(V\le L\), the value and complete equality set follow for \(V\) as well. ∎

**Corollary.**
\[
\boxed{
p_m(n)=V(n,m)=L(n,m)
\quad\text{for every }n\le h(m)+4.
}
\tag{2.34}
\]

For example, at \(h=6,m=101,r=38\), the program prints
\[
\mathcal D_6(38)=305810,
\]
hence
\[
V(10,101)=1-\frac{305810}{10!}
=\frac{332299}{362880}.
\]
The complete optimal-label set is
\[
\{38,40,46,48,54,56,62,64\}.
\]

### 2.5 A theorem scheme for every fixed heap layer

The polynomial-plus-periodic pattern holds for every fixed layer of the heap, independently of Conjecture A.

Define
\[
\widehat B_{h,k}(r)
=(h+k)!\left(1-p_{2^h-1+r}(h+k)\right),
\qquad 0\le r\le2^h.
\]

**Theorem 4.** Fix \(k\ge1\), and put \(d_k=2^{k-1}\). There exist rational polynomials \(U_k(h),W_k(h)\), and \(Q_{k,s}(h)\) for \(0\le s<d_k\), such that
\[
\boxed{
\widehat B_{h,k}(r)
=2^hU_k(h)+rW_k(h)+Q_{k,r\bmod d_k}(h)
}
\tag{2.35}
\]
for every integer \(h\ge k-1\) and \(0\le r\le2^h\).

They can be chosen with
\[
Q_{k,0}=0,\qquad
\deg U_k,\deg W_k\le2k-2,
\tag{2.36}
\]
and, for \(k\ge2\),
\[
\deg Q_{k,s}\le2k-4.
\tag{2.37}
\]
For \(k=1\), the periodic correction is zero.

**Proof.**

At the initial height \(h=k-1\), the interval \(0\le r\le2^h\) has length \(d_k\). Let
\[
b(r)=\widehat B_{k-1,k}(r).
\]
Set
\[
U_k(k-1)=\frac{b(0)}{d_k},
\qquad
W_k(k-1)=\frac{b(d_k)-b(0)}{d_k},
\]
\[
Q_{k,s}(k-1)=b(s)-b(0)-sW_k(k-1).
\tag{2.38}
\]
This gives (2.35) at the initial height, including both endpoints.

For \(h\ge k\), the heap children have heights at least \(h-1\). Their deficit cross terms vanish because
\[
2(h-1)\ge(h+k)-2.
\]
Consequently, for root offsets \(x,y\), the factorial-scaled deficit is
\[
\sum_{i=1}^{k}
\frac{(h+k-1)!}{(h+i-1)!}
\left(\widehat B_{h-1,i}(x)+\widehat B_{h-1,i}(y)\right).
\tag{2.39}
\]

The heap has one offset equal to \(0\) or \(2^{h-1}\). The latter is divisible by every \(d_i\), \(i\le k\). Substitution into (2.39) yields the recurrence
\[
\begin{aligned}
&\bigl(U_k(h),W_k(h),Q_{k,s}(h)\bigr)\\
&\quad=
\sum_{i=1}^{k}
\frac{(h+k-1)!}{(h+i-1)!}
\bigl(
U_i(h-1),W_i(h-1),
Q_{i,s\bmod d_i}(h-1)
\bigr).
\end{aligned}
\tag{2.40}
\]

For \(k=1\), this gives \(U_1=1,W_1=-1,Q_{1,0}=0\).

For general \(k\), isolate the \(i=k\) term in (2.40). The first difference of \(U_k\) or \(W_k\) is a polynomial of degree at most
\[
\max_{i<k}\bigl((k-i)+(2i-2)\bigr)=2k-3.
\]
Discrete summation gives degree at most \(2k-2\).

Likewise, the first difference of a periodic coefficient has degree at most \(2k-5\), giving degree at most \(2k-4\). For \(k=2\), that first difference is zero. This proves the polynomial representation and degree bounds. ∎

This provides a finite algorithm for deriving the exact heap formula at any fixed \(k\): compute the seed (2.38), then perform polynomial discrete summation in (2.40).

It also reduces the **central-split comparisons** at fixed \(k\) to finitely many polynomial inequalities. Under the usual induction hypothesis that the relevant child values equal their heap values, the excess deficit of central offsets \(x,y\) is
\[
Q_{k,x\bmod d_k}(h)+Q_{k,y\bmod d_k}(h)
-Q_{k,(x+y)\bmod d_k}(h).
\tag{2.41}
\]
There are only \(d_k^2\) residue pairs.

What remains unproved is that these polynomials are always nonnegative for every \(k\), together with a uniform exclusion of unbalanced splits. The formula scheme alone does not establish general optimality.

### 2.6 Asymptotics: the heap has the perfect-tree exponent

Let \(\mathcal H_n\) denote the height of a random BST, counting vertices on a longest root-to-leaf path, and put
\[
q_h(n)=\Pr(\mathcal H_n\le h).
\]

The heap contains the perfect tree of height \(h=h(m)\) and is contained in the perfect tree of height \(h+1\). Therefore
\[
\boxed{
q_h(n)\le p_m(n)\le q_{h+1}(n).
}
\tag{2.42}
\]

This elementary sandwich already prevents an improvement in the polynomial threshold exponent.

Use the established BST-height estimate
\[
\mathcal H_n
=\alpha\ln n-\beta\ln\ln n+O_{\mathbb P}(1),
\tag{2.43}
\]
where \(\alpha>2\) solves
\[
\alpha\ln(2e/\alpha)=1,
\qquad
\beta=\frac{3\alpha}{2\alpha-2}.
\]
Reed’s expectation and bounded-variance results imply (2.43); the statements and constants are also recorded in the published discussion by Eberl–Haslbeck–Nipkow. This height theorem is an external input, not reproved here. [BST-height results, §4.3](https://link.springer.com/article/10.1007/s10817-020-09545-0)

**Theorem 5.** Set
\[
c_*=\alpha\ln2,\qquad \gamma=\beta\ln2.
\]

For \(m_n=\lfloor n^c\rfloor\), with fixed \(c>0\),
\[
\boxed{
p_{m_n}(n)\longrightarrow
\begin{cases}
0,&c<c_*,\\
1,&c\ge c_*.
\end{cases}
}
\tag{2.44}
\]

More precisely, suppose
\[
\log_2(m_n+1)
=\alpha\ln n-\beta\ln\ln n+t_n.
\]
Then
\[
t_n\to+\infty\implies p_{m_n}(n)\to1,
\qquad
t_n\to-\infty\implies p_{m_n}(n)\to0.
\tag{2.45}
\]

Thus the transition scale is
\[
\frac{n^{c_*}}{(\ln n)^\gamma},
\]
up to the bounded-height transition window.

**Proof.**

The difference between \(h(m_n)\) and \(\log_2(m_n+1)\) is bounded. Apply the tightness statement (2.43) to both sides of (2.42). This proves (2.45).

For \(m_n=\lfloor n^c\rfloor\),
\[
h(m_n)=\frac{c}{\ln2}\ln n+O(1).
\]
For \(c\ne c_*\), its difference from the centering in (2.43) has the sign of \(c-c_*\) and magnitude proportional to \(\ln n\). At \(c=c_*\), the difference is
\[
\beta\ln\ln n+O(1)\to+\infty.
\]
This proves (2.44). ∎

The exponent \(c_*\) is the exact version of the exponent printed as \(2.988\) in the sparse secretary-ranking theorem. The heap does not improve this exponent. [Assadi–Balkanski–Paes Leme, §4, Theorem 3](https://arxiv.org/pdf/1811.06444)

There is also a finite statement about constants. Fix \(n\) and a target success probability \(\rho>0\). Let \(k\) be the smallest height for which \(q_k(n)\ge\rho\). The smallest heap capacity attaining \(\rho\) lies between
\[
2^{k-1}\quad\text{and}\quad2^k-1.
\tag{2.46}
\]
Indeed, capacity at most \(2^{k-1}-1\) cannot beat \(q_{k-1}(n)\), while the perfect tree with \(2^k-1\) nodes attains the target. Hence the heap’s saving over the smallest adequate perfect tree is less than a factor of two in label capacity.

These are statements about the heap. Its upper bounds do not become upper bounds for unrestricted \(V\) without further optimality results.

### 2.7 Linear capacity: exponential decay

**Theorem 6.** For every fixed \(c\ge1\),
\[
\boxed{
p_{\lfloor cn\rfloor}(n)=\exp(-\Theta_c(n)).
}
\tag{2.47}
\]
For \(0<c<1\), the probability is eventually zero.

**Proof: lower bound.**

Choose the usual left-packed orientation, so that \(H_n\subseteq H_m\) whenever \(m\ge n\).

There are fewer than \(4^n\) ordered binary-tree shapes with \(n\) vertices. The most probable shape therefore has probability at least \(4^{-n}\). By the known diagonal optimality theorem, the heap is such a shape. Thus
\[
p_m(n)\ge p_n(n)\ge4^{-n}\qquad(m\ge n).
\tag{2.48}
\]

**Proof: upper bound.**

Choose an integer \(K\ge2\) so large that
\[
2^K\ge4(c+1)(K+1).
\tag{2.49}
\]
Let \(m=\lfloor cn\rfloor\), \(h=h(m)\), and \(H=h+1\). It suffices to bound the probability that the random BST has height at most \(H\).

For sufficiently large \(n\), \(H\ge K\). Cut the random BST at depth
\[
d=H-K,
\]
where the root has depth zero. There are at most \(2^d-1\) vertices above the cut and at most \(2^d\) subtrees below it.

Condition on the top structure and the sizes of the subtrees at the cut. Their shapes are independent random BSTs of the specified sizes.

If any cut subtree has more than \(2^K-1\) vertices, height at most \(H\) is impossible. Otherwise, let \(s\) be the number of cut subtrees containing at least \(K+1\) vertices. Counting vertices gives
\[
n\le(2^d-1)+K2^d+(2^K-1-K)s.
\tag{2.50}
\]
Also,
\[
2^H\le2(m+1)\le2(c+1)n,
\]
so (2.49) implies
\[
(K+1)2^d\le n/2.
\]
Consequently,
\[
s\ge\frac{n}{2^{K+1}}.
\tag{2.51}
\]

A random BST with at least \(K+1\) vertices has probability at most
\[
1-\varepsilon_K,\qquad
\varepsilon_K=\frac{2^K}{(K+1)!},
\tag{2.52}
\]
of fitting in the perfect tree of height \(K\). This follows from the exact first-layer formula and monotonicity in the number of inserted vertices.

Conditional independence now gives
\[
\Pr(\mathcal H_n\le H)
\le(1-\varepsilon_K)^s
\le\exp\!\left(-\frac{n}{2(K+1)!}\right).
\tag{2.53}
\]
Together with (2.48), this proves (2.47).

For \(c<1\), eventually \(m<n\), so success is impossible. ∎

This determines the exponential order for linear capacity. It does not identify an exact rate constant or assert that a normalized logarithmic limit exists for every \(c\).

## 3. Computations: ranges, commands, and limitations

### 3.1 Full-square verification

Command:

```text
nice -n 15 python3 search.py full 320 > full320.out
```

Output:

```text
positive_cases: 51360
unordered_root_comparisons: 5499760
violations: 0
elapsed_seconds 50.173
max_rss_bytes 22921216
```

For every \(1\le n\le m\le320\), every unordered root split was compared with the heap split using exact integer coefficients.

Because this range contains all child subproblems, induction proves the **finite computational result**
\[
p_m(n)=L(n,m)=V(n,m)
\qquad(0\le n,m\le320).
\]
The cases \(n=0\) and \(n>m\) follow from the boundary values.

### 3.2 Searches with \(m\approx2n\)

Command:

```text
nice -n 15 python3 search.py middle 640 > middle640.out
```

For every listed capacity, the search covered
\[
\lfloor m/2\rfloor-12\le n\le\lfloor m/2\rfloor+12.
\]

Capacities:

```text
240, 255, 256, 257, 258, 259, 263, 271, 280, 320,
360, 400, 440, 480, 511, 512, 513, 514, 515, 519,
520, 527, 560, 600, 640
```

Output:

```text
cases: 625
unordered_root_comparisons: 128500
violations: 0
elapsed_seconds 13.348
max_rss_bytes 42401792
```

These are checks of the requested coefficient inequality for heap-child products. Outside the full square, they do not by themselves establish equality with the relaxation.

### 3.3 Near-diagonal searches around powers of two

Command:

```text
nice -n 15 python3 search.py top 2063 --D 12 > top2063.out
```

The search covered
\[
n=m-d,\qquad0\le d\le12,
\]
at every capacity
\[
m=2^j+e,\qquad
j\in\{8,9,10,11\},\quad
e\in\{-1,0,1,2,3,7,15\}.
\]

Output:

```text
cases: 364
unordered_root_comparisons: 175552
violations: 0
elapsed_seconds 55.54
max_rss_bytes 50675712
```

Only the upper coefficient band is needed: if \(n=m-d\), a contributing child pair leaves a total of \(d\) unused labels. This makes exact checks at these capacities inexpensive.

Again, this is numerical evidence for the root-product inequality at the listed points, not a proof covering the intervening capacities or all their subproblems.

### 3.4 Fourth-layer and formula-scheme verification

Commands:

```text
python3 explore.py > explore.out
nice -n 15 python3 layer4.py > layer4.out
nice -n 15 python3 certificates.py > certificates.out
nice -n 15 python3 scheme_check.py > scheme_check.out
python3 search.py local 40 > local40.out
```

Principal outputs:

| Check | Output |
|---|---|
| Fourth-layer heap formula, \(3\le h\le9\), including available endpoints | `1023 PASS` |
| Fourth-layer root inequalities and complete equality sets, \(7\le m\le1022\) | `261620 PASS` |
| Additional relaxation verification at heights \(3,4,5\) | `1932 PASS` |
| Independent permutation enumeration | `46234 permutations; 279 heap/L values PASS` |
| Fixed-layer scheme, \(1\le k\le7\), \(k-1\le h\le10\), capacities \(\le2047\) | `14265 PASS` |
| Relaxation last-step identity, \(1\le m\le40\) | `PASS` |
| One-node-transfer witness, \(n=6,m=7\) | `[20, 48, 45, 80]` |

The proof of Theorem 3 requires only the finite bases (2.15), the residue certificate, and the polynomial identities. The larger checks are additional validation.

### 3.5 Resources and blocked operations

All programs use the Python standard library. Computations were run sequentially.

The three extended searches each finished in under one minute; their recorded peak resident memory was at most **50,675,712 bytes**. The requested time and memory budgets were respected.

Two environment limitations occurred:

- `nice` reported `setpriority: Operation not permitted`; it nevertheless launched Python, and the computations completed. No priority-setting workaround was attempted.
- The initial attempt to install an address-space resource limit failed before the search began. That optional resource-limit operation was abandoned. Subsequent searches used a runtime RSS guard and recorded peak memory.

All created programs and scratch outputs remained in the working folder. No answer file was written.

### 3.6 Literature scope

The literature checks were made on **2026-12-19 JST**. They included targeted searches concerning complete trees, coefficientwise dominance, BST containment, and maximum-probability shapes, together with inspection of:

- Dobrow–Fill’s complete-tree theorem;
- the sparse secretary-ranking section of Assadi–Balkanski–Paes Leme;
- published statements of the BST-height estimates.

Several attempted full-text URLs were unavailable; the original Reed full text was not inspected. The height input used above is explicitly documented in the accessible published source cited in §2.6.

This was not an exhaustive literature search and establishes no novelty claim.

## 4. What I would try next

1. **Use block exchanges instead of one-node transfers.** Proposition 2 shows a concrete obstruction to monotone unit transfers. Exchanges respecting dyadic blocks are more consistent with the residue structure of the solved layers.

2. **Apply Theorem 4 to \(k=5\).** It produces finitely many residue polynomials modulo \(16\). Their signs can be studied exactly before attempting the unbalanced-split argument. This is a finite algebraic task for each fixed layer.

3. **Seek a uniform invariant for those residue polynomials.** The central comparison is precisely (2.41). A proof of its nonnegativity for every \(k\), combined with uniform control of unbalanced splits, would address the general conjecture.

4. **Extend the near-diagonal argument to \(m-n=2\).** At \(m-n=1\), every partial history has one completion. With two vertices left, the number of completions depends on whether those vertices are comparable. That identifies the additional statistic which a proof must control.

5. **Investigate injections between partial linear extensions.** The interpretation in §2.1 removes rational weights: coefficientwise dominance asks for inequalities between integer counts of admissible prefixes. An injection that preserves prefix length would prove the fixed-tree assertion, but none is supplied here.

The remaining central issue is simultaneous optimality over all horizons. The proved additions are the full fourth layer, the strip \(n=m-1\), the fixed-layer heap formula scheme, and the stated heap asymptotics.