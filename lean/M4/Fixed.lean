import M4.Duality
import M4.Achieve
import M4.Opt

/-!
# Report-independent re-review (`lean_spec.md` §9)

Class: `Valid 1 M` plus constraint 5, `FixedRR M`: the probability of re-reviewing position `c`
does not depend on the report. Lower bounds use the extra free-sign dual `vF` of the rows
`("fixed", r, c)`; it enters only through the `y r c false` columns and must satisfy
`∑ i, vF i c = 0` (the LP writes the constraint against report `r0 = 0`).
-/

open Finset

namespace M4

/-- constraint 5 of §9 -/
def FixedRR (M : Mech) : Prop :=
  ∀ r r' c, ∑ d, M.y r c false d = ∑ d, M.y r' c false d

/-- feasibility in the report-independent class (R = 1) -/
def FeasibleF (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (M : Mech) : Prop :=
  Feasible Φ ε δ 1 M ∧ FixedRR M

def AttainF (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) : Set ℚ :=
  {v | ∃ M, FeasibleF Φ ε δ M ∧ MaxErr Φ M = v}

theorem isLeastF_of {Φ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {v : ℚ}
    (ach : ∃ M, FeasibleF Φ ε δ M ∧ MaxErr Φ M = v)
    (low : ∀ M, FeasibleF Φ ε δ M → v ≤ MaxErr Φ M) :
    IsLeast (AttainF Φ ε δ) v :=
  ⟨ach, by rintro _ ⟨M, hM, rfl⟩; exact low M hM⟩

theorem dual_D_bound_fix (M : Mech) (hM : Valid 1 M) (hfix : FixedRR M)
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC vF : Fin 16 → Pos → ℚ)
    (hF0 : ∀ c, ∑ i, vF i c = 0)
    (hx : ∀ i a, ∑ θ, W θ a i + vN i ≤ 0)
    (hy : ∀ i c b a,
      ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c + vF i c) ≤ 0) :
    ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i) ≤ -∑ i, vN i := by
  have per : ∀ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) + vN i
      + ∑ c, vF i c * ∑ d, M.y (toBits i) c false d ≤ 0 := by
    intro i
    set r := toBits i
    have hn := hM.norm r
    have hc := hM.cons r
    have key : ∑ θ, ∑ a, W θ a i * D M θ a r + vN i * (∑ d, M.x r d + ∑ c, ∑ d, M.y r c false d)
        + ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d)
        + ∑ c, vF i c * ∑ d, M.y r c false d
        = ∑ a, (∑ θ, W θ a i + vN i) * M.x r a
          + ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb θ c b
              + (if b then -vC i c else vN i + vC i c + vF i c)) * M.y r c b a := by
      simp only [D, Fin.sum_univ_four, Fintype.sum_bool, if_true, Bool.false_eq_true, if_false]
      ring
    have hc0 : ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d) = 0 := by
      apply Finset.sum_eq_zero; intro c _; rw [hc c]; ring
    rw [hn, hc0] at key
    have hX : ∑ a, (∑ θ, W θ a i + vN i) * M.x r a ≤ 0 :=
      Finset.sum_nonpos fun a _ =>
        mul_nonpos_iff.mpr (Or.inr ⟨hx i a, hM.x_nonneg r a⟩)
    have hY : ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb θ c b
              + (if b then -vC i c else vN i + vC i c + vF i c)) * M.y r c b a ≤ 0 :=
      Finset.sum_nonpos fun a _ => Finset.sum_nonpos fun c _ =>
        Finset.sum_nonpos fun b _ =>
          mul_nonpos_iff.mpr (Or.inr ⟨hy i c b a, hM.y_nonneg r c b a⟩)
    linarith
  have hfix0 : ∑ i, ∑ c, vF i c * ∑ d, M.y (toBits i) c false d = 0 := by
    have : ∀ i c, ∑ d, M.y (toBits i) c false d = ∑ d, M.y (toBits 0) c false d :=
      fun i c => hfix _ _ c
    simp only [this]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero; intro c _
    rw [← Finset.sum_mul, hF0 c, zero_mul]
  have hsum : ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i)
      = ∑ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) := by
    calc ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i)
        = ∑ θ, ∑ i, ∑ a, W θ a i * D M θ a (toBits i) :=
          Finset.sum_congr rfl fun θ _ => Finset.sum_comm
      _ = ∑ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) := Finset.sum_comm
  have h2 : ∑ i, (∑ θ, ∑ a, W θ a i * D M θ a (toBits i) + vN i
      + ∑ c, vF i c * ∑ d, M.y (toBits i) c false d) ≤ 0 :=
    Finset.sum_nonpos fun i _ => per i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hfix0] at h2
  linarith

def CertOKF (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (rows : List (Row × ℚ))
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC vF : Fin 16 → Pos → ℚ) (val : ℚ) :
    Prop :=
  (∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK Φ δ.isSome p.1) ∧
  (∀ θ a i, Psi rows (bas (.inl (θ, a, i))) = W θ a i) ∧
  (∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0) ∧
  (∀ i a, ∑ θ, W θ a i + vN i ≤ 0) ∧
  (∀ i c b a, ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c + vF i c) ≤ 0) ∧
  (∀ c, ∑ i, vF i c = 0) ∧
  val = (rows.map fun p => p.2 * rowRhs ε (δ.getD 0) p.1).sum + ∑ i, vN i

theorem lower_of_certF (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (rows : List (Row × ℚ))
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC vF : Fin 16 → Pos → ℚ) (val : ℚ)
    (h : CertOKF Φ ε δ rows W vN vC vF val) :
    ∀ M, FeasibleF Φ ε δ M → val ≤ MaxErr Φ M := by
  intro M ⟨hF, hfix⟩
  obtain ⟨hrows, hW, hA, hx, hy, hF0, hval⟩ := h
  set Z := zOf M Φ with hZ
  have h1 := rows_bound ε (δ.getD 0) Z rows
    (fun p hp => ⟨(hrows p hp).1, row_sound hF p.1 (hrows p hp).2⟩)
  have h2 := isLin_Psi rows Z
  have h3 : ∑ k, Psi rows (bas k) * Z k
      = ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i) + MaxErr Φ M := by
    rw [Fintype.sum_sum_type]
    congr 1
    · rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun θ _ => ?_
      rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun a _ => ?_
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hW]; rfl
    · simp only [hA, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq', mem_univ, if_true]
      rfl
  have h4 := dual_D_bound_fix M hF.1 hfix W vN vC vF hF0 hx hy
  linarith

/-! ## Achievability in the report-independent class -/

theorem fixedRR_ofTables (xt : Fin 16 → Pos → ℚ) (yt : Fin 16 → Pos → Bool → Pos → ℚ)
    (h : ∀ i c, ∑ d, yt i c false d = ∑ d, yt 0 c false d) : FixedRR (ofTables xt yt) := by
  intro r r' c
  show ∑ d, yt (ofBits r) c false d = ∑ d, yt (ofBits r') c false d
  rw [h, h (ofBits r')]

end M4
