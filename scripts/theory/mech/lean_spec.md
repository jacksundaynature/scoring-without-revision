# Lean specification: finite model M4 (four acts, drop one; order effect × strategic reporting)

Status: every number below was computed in exact rational arithmetic (`exact.py` → `out_exact.txt`, certificates `cert_exact_R{R}_e{tag}.json`). Each value is the optimum of a finite linear program. It is certified twice: by an exactly feasible mechanism (primal) and by an exactly feasible dual vector with the same objective. Model property only; no claim about any real contest.

## 0. What is to be proved (summary)

Main instance: base probabilities $3/4$ (strong) and $1/4$ (weak), contrast $\kappa=1/4$, fairness tolerance $\varepsilon=1/10$, manipulation tolerance $\delta=1/4$. Below, $R$ is the number of re-reviews allowed: $R=0$ means first pass only (budget $B=4$), $R=1$ means one re-review whose target may depend on the report ($B=5$; "general" class).

| value | meaning | $R=0$ | $R=1$ |
|---|---|---|---|
| $e_{00}$ | no order effect, no (I) | $59/128$ | $179/512$ |
| $e_{10}$ | order effect unknown in $\{0,\kappa\}$, no (I) | $893/1920$ | $179/512$ |
| $e_{01}$ | no order effect, (I) with $\delta$ | $173/256$ | $1147/2176$ |
| $e_{11}$ | both | $173/256$ | $N/D$ (below) |
| $e_{11}-e_{10}-e_{01}+e_{00}$ | interaction | $-1/240$ | $\approx0.018052>0$ |

- $N/D = 90442011295760902586273/165898096415751904632320 \approx 0.545166058260$.
- The interaction at $R=1$ is $50911718677408511050461/2820267639067782378749440 \approx 0.018052087671$.

Target theorems:

- **Thm A (R=1, general re-review).** The four values in the $R=1$ column hold, so the interaction is strictly positive. At $R=1$ the order effect costs nothing alone ($e_{10}=e_{00}$). Combined with (I), it costs $e_{11}-e_{01}\approx0.01805$.
- **Thm B (R=0).** The four values in the $R=0$ column hold, so the interaction is $-1/240<0$. In the class without re-review, the two constraints are substitutes in this instance.
- **Thm C (R=1, report-independent re-review; §9).** With the re-review assignment required not to depend on the report, the interaction is $32893/12925440>0$.

In words: Thm A and Thm B compare two mechanism classes literally. Passing from $R=0$ to $R=1$ changes the budget, access to an honest signal and permission to adapt at the same time, and isolates none of them. Thm C shows that a positive interaction already occurs without report-dependent targeting; allowing targeting raises it from about 0.0025 to about 0.0181. (An earlier version of this file said that the increment "appears only when an adaptive re-review is allowed". That is false in this model; see §9.)

All error values are errors under truthful reporting: the Bayes error with a uniform prior on θ, in the worst case over the context models of the family, with (F) and (I) imposed separately under each context model (not a prior mixture over context models).

## 1. Types

```
abbrev Pos    := Fin 4                 -- performance position = act (mechanisms are position-based)
abbrev Theta  := Fin 4                 -- position of the unique weak act; prior uniform 1/4
abbrev Bits   := Fin 4 → Bool          -- first-pass signals / reports (16 values)
inductive Ctx | none | contrast        -- order-effect model
```

Use `Fintype`/`DecidableEq` instances. `Bits` can be encoded as `Fin 16` (bit k of the index) for computation; the encoding must be fixed once and used in the certificate files (see §6).

## 2. Signal model (all values in ℚ)

- First-pass probability of bit `true` at position `k`, when the weak act is at `θ`:
  - no order effect: `p1 none θ k = if k = θ then 1/4 else 3/4`;
  - contrast with κ = 1/4. The predecessor of position `k>0` is `k-1`. A weak act after a strong one gets `−κ`, a strong act after the weak one gets `+κ`, and position 0 is unshifted:
    `p1 contrast θ k = if k = θ then (if k = 0 then 1/4 else 0) else (if k ≠ 0 ∧ k-1 = θ then 1 else 3/4)`.
- `P1 ctx θ s = ∏ k, (if s k then p1 ctx θ k else 1 - p1 ctx θ k)`.
- Honest re-review of position `c`, with no context, in both models: `Pb θ c b = if b then (if c = θ then 1/4 else 3/4) else (if c = θ then 3/4 else 1/4)`.

## 3. Mechanisms

```
structure Mech where
  x : Bits → Pos → ℚ                   -- P(no re-review, drop d | report r)
  y : Bits → Pos → Bool → Pos → ℚ      -- P(re-review c, drop d | report r, re-review bit b)
```

Constraints `Valid R M`:

1. `0 ≤ x r d`, `0 ≤ y r c b d`.
2. `∀ r, ∑ d, x r d + ∑ c, ∑ d, y r c false d = 1`.
3. `∀ r c, ∑ d, y r c false d = ∑ d, y r c true d`. This says the assignment `c` does not depend on the not-yet-seen bit.
4. If `R = 0`: `y = 0`.

For the lower bounds, state them over ℝ-valued mechanisms (`x y : … → ℝ`), or over any `LinearOrderedField`. This is stronger, and the weak-duality proof is field-agnostic.

Derived quantities, with `D` the drop probability given a report `r`:

```
D M θ a r  = x r a + ∑ c, ∑ b, Pb θ c b * y r c b a
Drop ctx M θ a = ∑ s, P1 ctx θ s * D M θ a s                 -- truthful reporting
Err ctx M  = 1 - (1/4) * ∑ θ, Drop ctx M θ θ
Pass ctx M θ k = 1 - Drop ctx M θ k
```

(F, ε): for all `θ k θ' k'` with `(k = θ ↔ k' = θ')`, `|Pass ctx M θ k - Pass ctx M θ' k'| ≤ ε`. The weak act's pass probability may not depend on its position, nor a strong act's on its own or the weak act's position, by more than ε. Because mechanisms are position-based, this is the same as "permuting the initial order changes no act's pass probability by more than ε, for fixed qualities".

(I, δ): δ-Bayesian incentive compatibility for every stake type. Let `Ps ctx s = (1/4) ∑ θ, P1 ctx θ s` and
`Gain ctx M s a r' = (1/4) ∑ θ, P1 ctx θ s * (D M θ a r' - D M θ a s)`.
Require, for all `s r' a`:
`Gain ctx M s a r' ≤ δ * Ps ctx s` (a judge who wants `a` dropped) and `-Gain ctx M s a r' ≤ δ * Ps ctx s` (a judge who wants `a` kept).
This is the interim gain multiplied by `P(s)`. The re-reviewer is honest, so the judge's only action is the first report.

Family version: for a finite family `Φ ⊆ Ctx`, `Feasible Φ ε δ R M := Valid R M ∧ ∀ ctx ∈ Φ, F ctx ε M ∧ I ctx δ M`. Drop (I) when δ = ⊤ (no constraint); (F) is always imposed with ε = 1/10. The objective is `MaxErr Φ M = max_{ctx ∈ Φ} Err ctx M`.

The four problems:

- `e00 = min { Err none M | Feasible {none} ε ⊤ R M }`
- `e10 = min { MaxErr {none, contrast} M | Feasible {none, contrast} ε ⊤ R M }`
- `e01` and `e11` are the same with δ = 1/4.

## 4. Theorem statements (per value v, per R)

```
theorem achieve_R1_e11 : ∃ M, Feasible {none, contrast} (1/10) (1/4) 1 M ∧ MaxErr {none, contrast} M = v11
theorem lower_R1_e11   : ∀ M : MechR, Feasible … M → v11 ≤ MaxErr {none, contrast} M
theorem interaction_R1 : v11 - v10 - v01 + v00 = 50911718677408511050461/2820267639067782378749440 ∧ 0 < that
```

The other seven values are analogous. `interaction_R0` gives `-1/240`.

## 5. Proof plan

**Generic weak duality (prove once).** Write the problem as `min cᵀz` subject to `A_ub z ≤ b_ub`, `A_eq z = b_eq`, `z ≥ 0`. The variable vector is `z = (x, y, t, mS_ctx, mW_ctx)`, where `t ≥ Err ctx` for every ctx and `mS`, `mW` are the bands of (F). Then for any `u ≤ 0` and any `v` with `A_ubᵀu + A_eqᵀv ≤ c` (componentwise) we have `cᵀz ≥ b_ubᵀu + b_eqᵀv`.

The LP encodes (F) through the band variables: `m ≤ Pass ≤ m + ε`. This is equivalent to the pairwise form in §3: pairwise implies take `m = min`, and the band implies the pairwise form. Prove this equivalence once.

Encoding of the LP rows. The tags in the JSON files follow `mech4.build`.

| tag | row |
|---|---|
| `("norm", r)` | constraint 2 |
| `("cons", r, c)` | constraint 3 (bit 0 minus bit 1) |
| `("err", i)` | `−(1/4) ∑θ Drop θ θ − t ≤ −1` for model i |
| `("F_lo", i, θ, k)` | `Drop θ k + m ≤ 1` |
| `("F_hi", i, θ, k)` | `−Drop θ k − m ≤ ε − 1` |
| `("I+", i, s, a, r')` | `Gain ≤ δ Ps` |
| `("I-", i, s, a, r')` | `−Gain ≤ δ Ps` |

Model index `i`: 0 = none, 1 = contrast. Positions `0..3`. Bits are written as Python tuples `(s0, s1, s2, s3)` of 0/1.

**Achievability.** Take the rational mechanism in `cert_exact_R{R}_e{tag}.json`, field `"primal"`. Unlisted variables are 0. Check `Valid`, `F` and `I` by evaluation, and compute `MaxErr` exactly.

**Lower bound.** Take the dual vector in the same file (fields `"dual_ub"` and `"dual_eq"`; unlisted rows are 0). Check `u ≤ 0` and the column inequalities `A_ubᵀu + A_eqᵀv ≤ c` by evaluation. Then apply weak duality. Only rows with nonzero dual enter the column check.

The certificate files store values as exact fractions (`"p/q"`). A conversion script into Lean literals (`(p : ℚ) / q`), or integer-scaled arrays, is straightforward. The certificate is unique only up to the choice of optimal vertex; any exactly feasible pair with equal objectives suffices.

## 6. Sizes and whether `decide` is plausible

Each Lean check is a finite sum of rational products. The table gives the number of LP rows and the nonzeros that must be evaluated (`out_sizes.txt`, and the `nnz…` fields in the JSON files).

| instance | variables | rows (≤ + =) | nonzeros on primal support (achievability) | nonzeros in rows with nonzero dual (lower bound) | largest denominator (primal / dual) |
|---|---|---|---|---|---|
| R=0 e00 | 67 | 33+16 | 263 | 129 | 1920 / 1024 |
| R=0 e10 | 69 | 66+16 | 437 | 171 | 3840 / 15360 |
| R=0 e01 | 67 | 1953+16 | 4513 | 163 | 46080 / 1024 |
| R=0 e11 | 69 | 3906+16 | 8602 | 161 | 42370560 / 1024 |
| R=1 e00 | 579 | 33+80 | 441 | 1409 | 138240 / 4096 |
| R=1 e10 | 581 | 66+80 | 622 | 1409 | 10240 / 4096 |
| R=1 e01 | 579 | 1953+80 | 7490 | 1751 | ≈1.8e27 / 174080 |
| R=1 e11 | 581 | 3906+80 | 18639 | 2312 | ≈1.4e28 / ≈3.6e22 |

Each nonzero coefficient is itself a product of at most five model probabilities, so the work is a few times the nonzero count.

Estimates (not tested):

- **Lower bounds (dual checks).** At most 2,312 nonzeros. These should be within reach of kernel `decide`, provided the arithmetic is integer-scaled (`Int`/`Nat` literals; the kernel uses GMP for `Nat` add/mul/div/mod/gcd). Kernel reduction of `Rat` arithmetic is less predictable. If `decide` times out, `norm_num [Finset.sum_…]` on the expanded sums, or `native_decide`, are fallbacks; note that `native_decide` trusts the compiler.
- **Achievability (primal checks).** Up to 18,639 nonzeros with denominators near $10^{28}$ for R=1 e11. Plausible for `decide` on integer-scaled data, but heavy. `native_decide` is the safe fallback. Recommended order: the four R=0 instances first (≤ 8,602 nonzeros, small denominators), then R=1 e00/e10, then R=1 e01/e11.
- **Number of `Bits` values.** 16, so all universally quantified finite statements (`∀ s r' a`) expand to at most $16\cdot16\cdot4\cdot2 = 2048$ instances per model.

## 7. Scope and caveats (to be carried into the Lean docstrings)

- One strategic judge. The utility is the drop/keep event of one act, and the stake type is unknown to the designer. (I) holds for all 8 stake types at once. Honest types report truthfully, and the error is computed under truthful reporting.
- The re-reviewer is honest and context-free. Hence the only order effect is in the first pass.
- Order-effect uncertainty: the designer does not know whether the contrast effect is present. The error is the worse of the two models, and (F) and (I) must hold in both.
- The values depend on (κ, ε, δ, base probabilities). Other parameter choices give other signs. In the floating-point exploration of the minimax version (`scan2.py`, `scan3.py`, outputs `out_scan2.txt`, `out_scan3.txt`), a symmetric family {−κ, 0, +κ} gave negative interactions, a low-start effect gave small interactions of either sign, and with R = 0 the interaction was ≤ 0 in every case tried. With a known (not uncertain) order effect (`scan.py`), positive interactions also occurred at R = 0. They were large only for contrast, which there lowered the error, so the interaction measured a lost benefit rather than an added limit. Only the instance above is certified exactly.

## 8. Optional: the decomposition (added after the first report)

Let `E(Φ_err, Φ_IC)` denote the problem in which the error is the worst case over `Φ_err`, (F) is imposed under every model in `Φ_err`, and (I) only under the models in `Φ_IC`. Same LP; the I-rows of the other model are omitted (`mech4.build(..., ic_models=[0])`). Exact values (`exact_channel.py` → `out_exact_channel.txt`, certificates `cert_exact_R{R}_eC0.json`):

- `E({none, contrast}, {none}) = 173/256` at R=0.
- `E({none, contrast}, {none}) = 1147/2176` at R=1.

Hence at R=1 the whole overlap is the "belief term": `e11 − E({none, contrast}, {none}) = e11 − e01 > 0`. Target theorem: `belief_term_R1 : v11 - 1147/2176 = v11 - v01 ∧ 0 < v11 - v01`.

## 9. Third theorem: report-independent re-review (added after referee report REQ-297)

**Mechanism class.** Same as §3 with $R=1$, plus

5. `∀ r r' c, ∑ d, y r c false d = ∑ d, y r' c false d`.

That is, the probability $p_c(r)=\sum_d y(r,c,\mathrm{false},d)$ of re-reviewing position `c` does not depend on the report `r`. By constraint 2, the probability of no re-review, $\sum_d x(r,d)$, is then also report-independent. The drop decision `d` may still depend on `r` and on the re-review bit `b`. In the LP (`fixed_rr.py`) constraint 5 is written as 60 equalities against the report `r0 = (0,0,0,0)`, with tag `("fixed", r, c)`: `∑ d, y r c false d − ∑ d, y r0 c false d = 0` for the 15 reports `r ≠ r0` and the 4 positions `c`.

**Exact values** (`fixed_rr.py` → `out_fixed_rr.txt`; certificates `cert_fixed_F_e{00,10,01,11,C0}.json`; each primal and dual checked exactly, with equal objectives):

| value | report-independent, $R=1$ |
|---|---|
| $e_{00}$ | $403/1024$ |
| $e_{10}$ | $403/1024$ |
| $e_{01}$ | $5939/10880$ |
| $E(\{none,contrast\},\{none\})$ | $5939/10880$ |
| $e_{11}$ | $1417685/2585088$ |
| $e_{11}-e_{10}-e_{01}+e_{00}$ | $32893/12925440\approx0.002544826327$ |

These values agree with an independent recomputation reported by the referee.

**Target theorem.**

```
theorem interaction_R1_fixed :
  w11 - w10 - w01 + w00 = 32893/12925440 ∧ 0 < 32893/12925440
-- with w00 = w10 = 403/1024, w01 = 5939/10880, w11 = 1417685/2585088,
-- each proved by an `achieve_*` / `lower_*` pair as in §4 over the class Valid R=1 ∧ constraint 5.
theorem belief_term_R1_fixed : w11 - 5939/10880 = w11 - w01 ∧ 0 < w11 - w01
```

The proof plan of §5 applies unchanged. The only new row tag is `("fixed", r, c)`, an equality row whose dual variable is free in sign.

**Sizes** (fields of the JSON files):

| instance | variables | rows (≤ + =) | nonzeros in rows with nonzero dual | largest denominator (primal / dual) |
|---|---|---|---|---|
| fixed e00 | 579 | 33+140 | 1889 | 9378222080 / 4096 |
| fixed e10 | 581 | 66+140 | 1889 | 64664939520 / 4096 |
| fixed e01 | 579 | 1953+140 | 2249 | ≈9.7e41 / 174080 |
| fixed e11 | 581 | 3906+140 | 2411 | ≈6.7e19 / 58595328 |
| fixed C0 | 581 | 1986+140 | 2249 | ≈6.3e36 / 174080 |

The primal denominators of e01 and C0 are larger than in §6 because the vertex returned by the solver is a different one; any exactly feasible primal with the same objective would do, and a vertex with smaller denominators may exist. In the e11 certificate, 29 incentive rows have nonzero dual, 19 of them under the contrast model.
