import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Lattice.Fold

/-!
# Finite model M4: four acts, drop one; order effect × strategic reporting

Definitions follow `lean_spec.md` (§1–§3).

Scope and caveats (model property only; no claim about any real contest):
* One strategic judge. The utility is the drop/keep event of one act, and the stake type is
  unknown to the designer. (I) holds for all 8 stake types at once. Honest types report
  truthfully, and the error is computed under truthful reporting.
* The re-reviewer is honest and context-free. Hence the only order effect is in the first pass.
* Order-effect uncertainty: the designer does not know whether the contrast effect is present.
  The error is the worse of the two models, and (F) and (I) must hold in both.
* The values depend on (κ, ε, δ, base probabilities); only the main instance
  (3/4, 1/4, κ = 1/4, ε = 1/10, δ = 1/4) is treated.
-/

open Finset

namespace M4

/-- performance position = act (mechanisms are position-based) -/
abbrev Pos := Fin 4
/-- position of the unique weak act; prior uniform 1/4 -/
abbrev Theta := Fin 4
/-- first-pass signals / reports -/
abbrev Bits := Fin 4 → Bool

/-- order-effect model -/
inductive Ctx
  | none
  | contrast
  deriving DecidableEq, Repr

instance : Fintype Ctx where
  elems := {.none, .contrast}
  complete := fun c => by cases c <;> simp

/-! ## Signal model (§2) -/

/-- first-pass probability of bit `true` at position `k` when the weak act is at `θ` -/
def p1 : Ctx → Theta → Pos → ℚ
  | .none, θ, k => if k = θ then 1/4 else 3/4
  | .contrast, θ, k =>
      if k = θ then (if k = 0 then 1/4 else 0) else (if k ≠ 0 ∧ k - 1 = θ then 1 else 3/4)

/-- probability of the first-pass signal vector `s` -/
def P1 (ctx : Ctx) (θ : Theta) (s : Bits) : ℚ :=
  ∏ k, (if s k then p1 ctx θ k else 1 - p1 ctx θ k)

/-- honest, context-free re-review of position `c` -/
def Pb (θ : Theta) (c : Pos) (b : Bool) : ℚ :=
  if b then (if c = θ then 1/4 else 3/4) else (if c = θ then 3/4 else 1/4)

/-! ## Mechanisms (§3) -/

/-- `x r d` = P(no re-review, drop `d` | report `r`);
`y r c b d` = P(re-review `c`, drop `d` | report `r`, re-review bit `b`). -/
structure Mech where
  x : Bits → Pos → ℚ
  y : Bits → Pos → Bool → Pos → ℚ

/-- constraints 1–4 of §3 -/
structure Valid (R : ℕ) (M : Mech) : Prop where
  x_nonneg : ∀ r d, 0 ≤ M.x r d
  y_nonneg : ∀ r c b d, 0 ≤ M.y r c b d
  norm : ∀ r, ∑ d, M.x r d + ∑ c, ∑ d, M.y r c false d = 1
  cons : ∀ r c, ∑ d, M.y r c false d = ∑ d, M.y r c true d
  zero : R = 0 → ∀ r c b d, M.y r c b d = 0

/-- drop probability of `a` given report `r` (weak act at `θ`) -/
def D (M : Mech) (θ : Theta) (a : Pos) (r : Bits) : ℚ :=
  M.x r a + ∑ c, ∑ b, Pb θ c b * M.y r c b a

/-- drop probability of `a` under truthful reporting -/
def Drop (ctx : Ctx) (M : Mech) (θ : Theta) (a : Pos) : ℚ :=
  ∑ s, P1 ctx θ s * D M θ a s

def Err (ctx : Ctx) (M : Mech) : ℚ := 1 - (1/4) * ∑ θ, Drop ctx M θ θ

def Pass (ctx : Ctx) (M : Mech) (θ : Theta) (k : Pos) : ℚ := 1 - Drop ctx M θ k

/-- (F, ε) -/
def FairF (ctx : Ctx) (ε : ℚ) (M : Mech) : Prop :=
  ∀ θ k θ' k', (k = θ ↔ k' = θ') → |Pass ctx M θ k - Pass ctx M θ' k'| ≤ ε

def Ps (ctx : Ctx) (s : Bits) : ℚ := (1/4) * ∑ θ, P1 ctx θ s

def Gain (ctx : Ctx) (M : Mech) (s : Bits) (a : Pos) (r' : Bits) : ℚ :=
  (1/4) * ∑ θ, P1 ctx θ s * (D M θ a r' - D M θ a s)

/-- (I, δ): δ-Bayesian incentive compatibility for every stake type (multiplied by `P(s)`) -/
def IC (ctx : Ctx) (δ : ℚ) (M : Mech) : Prop :=
  ∀ s r' a, Gain ctx M s a r' ≤ δ * Ps ctx s ∧ -Gain ctx M s a r' ≤ δ * Ps ctx s

/-- `δ = none` stands for δ = ⊤ (no (I) constraint). (F) is imposed with the given `ε`. -/
def Feasible (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (M : Mech) : Prop :=
  Valid R M ∧ ∀ ctx ∈ Φ, FairF ctx ε M ∧ ∀ d, δ = some d → IC ctx d M

/-- worst-case error over the family (0 for the empty family) -/
def MaxErr (Φ : Finset Ctx) (M : Mech) : ℚ :=
  if h : Φ.Nonempty then Φ.sup' h (fun c => Err c M) else 0

/-! ## Encoding of `Bits` by `Fin 16` (bit `k` of the index is the signal at position `k`) -/

def toBits (i : Fin 16) : Bits := fun k => Nat.testBit i.val k.val

def ofBits (s : Bits) : Fin 16 :=
  ⟨(if s 0 then 1 else 0) + (if s 1 then 2 else 0) + (if s 2 then 4 else 0) +
    (if s 3 then 8 else 0), by split_ifs <;> omega⟩

theorem ofBits_toBits : ∀ i : Fin 16, ofBits (toBits i) = i := by decide

theorem toBits_ofBits (s : Bits) : toBits (ofBits s) = s := by
  funext k
  cases h0 : s 0 <;> cases h1 : s 1 <;> cases h2 : s 2 <;> cases h3 : s 3 <;>
    fin_cases k <;> simp [toBits, ofBits, h0, h1, h2, h3] <;> decide

def bitsEquiv : Fin 16 ≃ Bits where
  toFun := toBits
  invFun := ofBits
  left_inv := ofBits_toBits
  right_inv := toBits_ofBits

theorem sum_bits {β : Type*} [AddCommMonoid β] (f : Bits → β) :
    ∑ s, f s = ∑ i : Fin 16, f (toBits i) :=
  (Equiv.sum_comp bitsEquiv f).symm

theorem forall_bits (p : Bits → Prop) : (∀ s, p s) ↔ ∀ i : Fin 16, p (toBits i) := by
  constructor
  · intro h i; exact h _
  · intro h s; rw [← toBits_ofBits s]; exact h _

/-! ## Splitting finite checks -/

theorem forall_fin4 (p : Fin 4 → Prop) (h0 : p 0) (h1 : p 1) (h2 : p 2) (h3 : p 3) : ∀ i, p i := by
  intro i; fin_cases i <;> assumption

theorem forall_fin16 (p : Fin 16 → Prop) (h0 : p 0) (h1 : p 1) (h2 : p 2) (h3 : p 3) (h4 : p 4)
    (h5 : p 5) (h6 : p 6) (h7 : p 7) (h8 : p 8) (h9 : p 9) (h10 : p 10) (h11 : p 11) (h12 : p 12)
    (h13 : p 13) (h14 : p 14) (h15 : p 15) : ∀ i, p i := by
  intro i; fin_cases i <;> assumption

end M4
