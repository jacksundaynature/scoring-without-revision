import M4.Decomp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination

/-!
# Structural statements that use no numerical certificate (finite version of Proposition 2)

* `feasibleC_mono`, `minimum_mono`: shrinking the families `Φ` (error and (F)) and `Ψ` (I)
  keeps feasibility and does not raise the worst-case error, so the minimum can only go up
  when the families grow (for nonempty `Φ`).
* `robustness_nonneg`, `belief_nonneg`: Proposition 2 (a).
* `ic_of_one_le`: for `δ ≥ 1`, (I) holds for every valid mechanism (`Gain ≤ Ps` follows from
  `Valid`), so `belief_zero_of_one_le`: the belief term is 0 (Proposition 2 (b)).
These hold for every class, every `ε`, and every `δ`.
-/

open Finset

namespace M4

theorem maxErr_mono {Φ Φ' : Finset Ctx} (h : Φ ⊆ Φ') (hΦ : Φ.Nonempty) (M : Mech) :
    MaxErr Φ M ≤ MaxErr Φ' M := by
  unfold MaxErr
  rw [dif_pos hΦ]
  apply Finset.sup'_le
  intro c hc
  have := err_le_maxErr (h hc) M
  unfold MaxErr at this
  exact this

theorem feasibleC_mono {k : Cls} {Φ Φ' Ψ Ψ' : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {M : Mech}
    (hΦ : Φ ⊆ Φ') (hΨ : Ψ ⊆ Ψ') (h : FeasibleC k Φ' Ψ' ε δ M) : FeasibleC k Φ Ψ ε δ M :=
  ⟨⟨h.1.1, fun c hc => h.1.2.1 c (hΦ hc), fun c hc => h.1.2.2 c (hΨ hc)⟩, h.2⟩

/-- monotonicity of the optimum in the two families -/
theorem minimum_mono {k : Cls} {Φ Φ' Ψ Ψ' : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {v v' : ℚ}
    (hΦ : Φ ⊆ Φ') (hΨ : Ψ ⊆ Ψ') (hne : Φ.Nonempty)
    (hv : IsLeast (AttainC k Φ Ψ ε δ) v) (hv' : IsLeast (AttainC k Φ' Ψ' ε δ) v') : v ≤ v' := by
  obtain ⟨M, hM, rfl⟩ := hv'.1
  calc v ≤ MaxErr Φ M := hv.2 ⟨M, feasibleC_mono hΦ hΨ hM, rfl⟩
    _ ≤ MaxErr Φ' M := maxErr_mono hΦ hne M

/-- Proposition 2 (a), robustness term: `E(𝒞, {c0}) - E({c0}, {c0}) ≥ 0` -/
theorem robustness_nonneg {k : Cls} {C : Finset Ctx} (hC : Ctx.none ∈ C) {ε : ℚ}
    {δ : Option ℚ} {v01 vC : ℚ}
    (h01 : IsLeast (AttainC k {Ctx.none} {Ctx.none} ε δ) v01)
    (hCv : IsLeast (AttainC k C {Ctx.none} ε δ) vC) : 0 ≤ vC - v01 := by
  have := minimum_mono (by simpa using hC) (subset_refl _) (singleton_nonempty _) h01 hCv
  linarith

/-- Proposition 2 (a), belief term: `E(𝒞, 𝒞) - E(𝒞, {c0}) ≥ 0` -/
theorem belief_nonneg {k : Cls} {C : Finset Ctx} (hC : Ctx.none ∈ C) {ε : ℚ}
    {δ : Option ℚ} {vC v11 : ℚ}
    (hCv : IsLeast (AttainC k C {Ctx.none} ε δ) vC)
    (h11 : IsLeast (AttainC k C C ε δ) v11) : 0 ≤ v11 - vC := by
  have := minimum_mono (subset_refl _) (by simpa using hC) ⟨_, hC⟩ hCv h11
  linarith

/-! ## (I) is automatic for δ ≥ 1 -/

theorem p1_mem : ∀ c θ k, 0 ≤ p1 c θ k ∧ p1 c θ k ≤ 1 := by decide +kernel

theorem P1_nonneg (c : Ctx) (θ : Theta) (s : Bits) : 0 ≤ P1 c θ s := by
  unfold P1
  apply Finset.prod_nonneg
  intro k _
  have := p1_mem c θ k
  split_ifs <;> linarith

theorem Pb_nonneg (θ : Theta) (c : Pos) (b : Bool) : 0 ≤ Pb θ c b := by
  cases b <;> simp only [Pb, if_true, Bool.false_eq_true, if_false] <;> split_ifs <;> norm_num

theorem Pb_sum (θ : Theta) (c : Pos) : Pb θ c true + Pb θ c false = 1 := by
  simp only [Pb, if_true, Bool.false_eq_true, if_false]; split_ifs <;> norm_num

theorem D_nonneg {R : ℕ} {M : Mech} (hM : Valid R M) (θ : Theta) (a : Pos) (r : Bits) :
    0 ≤ D M θ a r := by
  unfold D
  exact add_nonneg (hM.x_nonneg r a) (Finset.sum_nonneg fun c _ => Finset.sum_nonneg fun b _ =>
    mul_nonneg (Pb_nonneg θ c b) (hM.y_nonneg r c b a))

theorem sum_D {R : ℕ} {M : Mech} (hM : Valid R M) (θ : Theta) (r : Bits) :
    ∑ a, D M θ a r = 1 := by
  have hn := hM.norm r
  have h0 := hM.cons r 0
  have h1 := hM.cons r 1
  have h2 := hM.cons r 2
  have h3 := hM.cons r 3
  have p0 := Pb_sum θ 0
  have p1' := Pb_sum θ 1
  have p2 := Pb_sum θ 2
  have p3 := Pb_sum θ 3
  simp only [D, Fin.sum_univ_four, Fintype.sum_bool] at hn h0 h1 h2 h3 ⊢
  linear_combination hn - Pb θ 0 true * h0 - Pb θ 1 true * h1 - Pb θ 2 true * h2
    - Pb θ 3 true * h3
    + (M.y r 0 false 0 + M.y r 0 false 1 + M.y r 0 false 2 + M.y r 0 false 3) * p0
    + (M.y r 1 false 0 + M.y r 1 false 1 + M.y r 1 false 2 + M.y r 1 false 3) * p1'
    + (M.y r 2 false 0 + M.y r 2 false 1 + M.y r 2 false 2 + M.y r 2 false 3) * p2
    + (M.y r 3 false 0 + M.y r 3 false 1 + M.y r 3 false 2 + M.y r 3 false 3) * p3

theorem D_le_one {R : ℕ} {M : Mech} (hM : Valid R M) (θ : Theta) (a : Pos) (r : Bits) :
    D M θ a r ≤ 1 := by
  rw [← sum_D hM θ r]
  exact Finset.single_le_sum (fun a' _ => D_nonneg hM θ a' r) (mem_univ a)

theorem Ps_nonneg (c : Ctx) (s : Bits) : 0 ≤ Ps c s := by
  unfold Ps
  exact mul_nonneg (by norm_num) (Finset.sum_nonneg fun θ _ => P1_nonneg c θ s)

theorem abs_gain_le {R : ℕ} {M : Mech} (hM : Valid R M) (c : Ctx) (s : Bits) (a : Pos)
    (r' : Bits) : Gain c M s a r' ≤ Ps c s ∧ -Gain c M s a r' ≤ Ps c s := by
  unfold Gain Ps
  have hb : ∀ θ, -1 ≤ D M θ a r' - D M θ a s ∧ D M θ a r' - D M θ a s ≤ 1 := fun θ => by
    have := D_nonneg hM θ a r'; have := D_nonneg hM θ a s
    have := D_le_one hM θ a r'; have := D_le_one hM θ a s
    constructor <;> linarith
  have h1 : ∑ θ, P1 c θ s * (D M θ a r' - D M θ a s) ≤ ∑ θ, P1 c θ s :=
    Finset.sum_le_sum fun θ _ => by
      have := P1_nonneg c θ s
      nlinarith [(hb θ).2]
  have h2 : -∑ θ, P1 c θ s ≤ ∑ θ, P1 c θ s * (D M θ a r' - D M θ a s) := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_le_sum fun θ _ => by
      have := P1_nonneg c θ s
      nlinarith [(hb θ).1]
  constructor <;> linarith

/-- (I, δ) holds automatically for `δ ≥ 1` -/
theorem ic_of_one_le {R : ℕ} {M : Mech} (hM : Valid R M) (c : Ctx) {δ : ℚ} (hδ : 1 ≤ δ) :
    IC c δ M := by
  intro s r' a
  have h := abs_gain_le hM c s a r'
  have hp := Ps_nonneg c s
  have : Ps c s ≤ δ * Ps c s := by nlinarith
  exact ⟨h.1.trans this, h.2.trans this⟩

/-- for `δ ≥ 1` the family on which (I) is imposed does not matter -/
theorem attainC_IC_irrelevant (k : Cls) (Φ Ψ Ψ' : Finset Ctx) (ε : ℚ) {δ : ℚ} (hδ : 1 ≤ δ) :
    AttainC k Φ Ψ ε (some δ) = AttainC k Φ Ψ' ε (some δ) := by
  have key : ∀ Ψ Ψ' : Finset Ctx, ∀ M, FeasibleC k Φ Ψ ε (some δ) M →
      FeasibleC k Φ Ψ' ε (some δ) M := by
    intro Ψ Ψ' M ⟨⟨hV, hF, _⟩, hfix⟩
    refine ⟨⟨hV, hF, fun c _ d hd => ?_⟩, hfix⟩
    cases hd
    exact ic_of_one_le hV c hδ
  ext v
  exact ⟨fun ⟨M, hM, h⟩ => ⟨M, key _ _ M hM, h⟩, fun ⟨M, hM, h⟩ => ⟨M, key _ _ M hM, h⟩⟩

/-- Proposition 2 (b): for `δ ≥ 1` the belief term `E(𝒞, 𝒞) - E(𝒞, {c0})` is zero -/
theorem belief_zero_of_one_le {k : Cls} {C : Finset Ctx} {ε δ : ℚ} (hδ : 1 ≤ δ) {vC v11 : ℚ}
    (hCv : IsLeast (AttainC k C {Ctx.none} ε (some δ)) vC)
    (h11 : IsLeast (AttainC k C C ε (some δ)) v11) : v11 - vC = 0 := by
  rw [attainC_IC_irrelevant k C {Ctx.none} C ε hδ] at hCv
  rw [hCv.unique h11]; ring

/-- Proposition 2 (b), second case: for `𝒞 = {c0}` the belief term is zero -/
theorem belief_zero_of_single {k : Cls} {ε : ℚ} {δ : Option ℚ} {vC v11 : ℚ}
    (hCv : IsLeast (AttainC k {Ctx.none} {Ctx.none} ε δ) vC)
    (h11 : IsLeast (AttainC k {Ctx.none} {Ctx.none} ε δ) v11) : v11 - vC = 0 := by
  rw [hCv.unique h11]; ring

end M4
