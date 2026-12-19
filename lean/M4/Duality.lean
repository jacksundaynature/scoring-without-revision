import M4.Basic

/-!
# Weak duality for the M4 linear programs (lower bounds)

The LP of `lean_spec.md` §5 is encoded through "row" functionals evaluated on a vector
`Z : Idx → ℚ` whose coordinates are the drop probabilities `D M θ a r` (with `r` encoded by
`Fin 16`), the error bound `t`, and the band floors `m` of (F).

`lower_of_cert` turns a finite, decidable certificate check (`CertOK`) into the statement
"every feasible mechanism has worst-case error at least `val`".
-/

open Finset

namespace M4

/-- auxiliary LP variables: `t` (error bound) and the band floors `m ctx weak` of (F) -/
inductive Aux
  | t
  | m (c : Ctx) (weak : Bool)
  deriving DecidableEq

instance : Fintype Aux where
  elems := {.t, .m .none false, .m .none true, .m .contrast false, .m .contrast true}
  complete := fun a => by
    rcases a with _ | ⟨c, w⟩
    · simp
    · cases c <;> cases w <;> simp

abbrev Idx := (Theta × Pos × Fin 16) ⊕ Aux

/-- LP rows (inequalities `rowVal ≤ rowRhs`), tags as in `lean_spec.md` §5 -/
inductive Row
  | err (c : Ctx)
  | flo (c : Ctx) (θ k : Fin 4)
  | fhi (c : Ctx) (θ k : Fin 4)
  | ip (c : Ctx) (s : Fin 16) (a : Fin 4) (r : Fin 16)
  | im (c : Ctx) (s : Fin 16) (a : Fin 4) (r : Fin 16)

def DropZ (c : Ctx) (Z : Idx → ℚ) (θ : Theta) (a : Pos) : ℚ :=
  ∑ i : Fin 16, P1 c θ (toBits i) * Z (.inl (θ, a, i))

def GainZ (c : Ctx) (Z : Idx → ℚ) (s : Fin 16) (a : Pos) (r : Fin 16) : ℚ :=
  (1/4) * ∑ θ, P1 c θ (toBits s) * (Z (.inl (θ, a, r)) - Z (.inl (θ, a, s)))

def rowVal : Row → (Idx → ℚ) → ℚ
  | .err c, Z => -(1/4) * ∑ θ, DropZ c Z θ θ - Z (.inr .t)
  | .flo c θ k, Z => DropZ c Z θ k + Z (.inr (.m c (decide (k = θ))))
  | .fhi c θ k, Z => -DropZ c Z θ k - Z (.inr (.m c (decide (k = θ))))
  | .ip c s a r, Z => GainZ c Z s a r
  | .im c s a r, Z => -GainZ c Z s a r

def rowRhs (ε δ : ℚ) : Row → ℚ
  | .err _ => -1
  | .flo .. => 1
  | .fhi .. => ε - 1
  | .ip c s _ _ => δ * Ps c (toBits s)
  | .im c s _ _ => δ * Ps c (toBits s)

/-- the row belongs to the LP of family `Φ` (with (I) iff `hasI`) -/
def rowOK (Φ : Finset Ctx) (hasI : Bool) : Row → Prop
  | .err c => c ∈ Φ
  | .flo c _ _ => c ∈ Φ
  | .fhi c _ _ => c ∈ Φ
  | .ip c _ _ _ => hasI = true ∧ c ∈ Φ
  | .im c _ _ _ => hasI = true ∧ c ∈ Φ

instance (Φ : Finset Ctx) (hasI : Bool) (r : Row) : Decidable (rowOK Φ hasI r) := by
  cases r <;> unfold rowOK <;> infer_instance

/-- the dual combination `∑ u_row * rowVal row` -/
def Psi (rows : List (Row × ℚ)) (Z : Idx → ℚ) : ℚ :=
  (rows.map fun p => p.2 * rowVal p.1 Z).sum

def bas (k : Idx) : Idx → ℚ := fun j => if j = k then 1 else 0

/-! ## Linearity -/

def IsLin (f : (Idx → ℚ) → ℚ) : Prop := ∀ Z, f Z = ∑ k, f (bas k) * Z k

theorem isLin_proj (j : Idx) : IsLin (fun Z => Z j) := by
  intro Z
  simp [bas]

theorem isLin_zero : IsLin (fun _ => 0) := by
  intro Z; simp

theorem IsLin.add {f g : (Idx → ℚ) → ℚ} (hf : IsLin f) (hg : IsLin g) :
    IsLin (fun Z => f Z + g Z) := by
  intro Z
  show f Z + g Z = ∑ k, (f (bas k) + g (bas k)) * Z k
  rw [hf Z, hg Z, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.const_mul {f : (Idx → ℚ) → ℚ} (hf : IsLin f) (c : ℚ) :
    IsLin (fun Z => c * f Z) := by
  intro Z
  show c * f Z = ∑ k, (c * f (bas k)) * Z k
  rw [hf Z, Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.neg {f : (Idx → ℚ) → ℚ} (hf : IsLin f) : IsLin (fun Z => -f Z) := by
  intro Z
  show -f Z = ∑ k, (-f (bas k)) * Z k
  rw [hf Z, ← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.sub {f g : (Idx → ℚ) → ℚ} (hf : IsLin f) (hg : IsLin g) :
    IsLin (fun Z => f Z - g Z) := by
  intro Z
  show f Z - g Z = ∑ k, (f (bas k) - g (bas k)) * Z k
  rw [hf Z, hg Z, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem isLin_sum {ι : Type*} (s : Finset ι) (f : ι → (Idx → ℚ) → ℚ) (h : ∀ i, IsLin (f i)) :
    IsLin (fun Z => ∑ i ∈ s, f i Z) := by
  intro Z
  show ∑ i ∈ s, f i Z = ∑ k, (∑ i ∈ s, f i (bas k)) * Z k
  rw [Finset.sum_congr rfl (fun j _ => h j Z), Finset.sum_comm]
  simp [Finset.sum_mul]

theorem isLin_DropZ (c : Ctx) (θ : Theta) (a : Pos) : IsLin (fun Z => DropZ c Z θ a) :=
  isLin_sum _ _ fun _ => (isLin_proj _).const_mul _

theorem isLin_GainZ (c : Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) :
    IsLin (fun Z => GainZ c Z s a r) :=
  (isLin_sum _ _ fun _ => ((isLin_proj _).sub (isLin_proj _)).const_mul _).const_mul _

theorem isLin_rowVal (row : Row) : IsLin (rowVal row) := by
  cases row with
  | err c => exact ((isLin_sum _ _ fun θ => isLin_DropZ c θ θ).const_mul _).sub (isLin_proj _)
  | flo c θ k => exact (isLin_DropZ c θ k).add (isLin_proj _)
  | fhi c θ k => exact (isLin_DropZ c θ k).neg.sub (isLin_proj _)
  | ip c s a r => exact isLin_GainZ c s a r
  | im c s a r => exact (isLin_GainZ c s a r).neg

theorem isLin_Psi (rows : List (Row × ℚ)) : IsLin (Psi rows) := by
  induction rows with
  | nil => exact isLin_zero
  | cons p rows ih =>
    have : Psi (p :: rows) = fun Z => p.2 * rowVal p.1 Z + Psi rows Z := by
      funext Z; simp [Psi]
    rw [this]
    exact ((isLin_rowVal p.1).const_mul p.2).add ih

/-! ## The algebraic core: column conditions give a bound on `∑ W * D` -/

theorem dual_D_bound (R : ℕ) (M : Mech) (hM : Valid R M) (W : Theta → Pos → Fin 16 → ℚ)
    (vN : Fin 16 → ℚ) (vC : Fin 16 → Pos → ℚ)
    (hx : ∀ i a, ∑ θ, W θ a i + vN i ≤ 0)
    (hy : R = 0 ∨ ∀ i c b a,
      ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c) ≤ 0) :
    ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i) ≤ -∑ i, vN i := by
  have per : ∀ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) + vN i ≤ 0 := by
    intro i
    set r := toBits i
    have hn := hM.norm r
    have hc := hM.cons r
    have key : ∑ θ, ∑ a, W θ a i * D M θ a r + vN i * (∑ d, M.x r d + ∑ c, ∑ d, M.y r c false d)
        + ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d)
        = ∑ a, (∑ θ, W θ a i + vN i) * M.x r a
          + ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb θ c b
              + (if b then -vC i c else vN i + vC i c)) * M.y r c b a := by
      simp only [D, Fin.sum_univ_four, Fintype.sum_bool, if_true, Bool.false_eq_true, if_false]
      ring
    have hc0 : ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d) = 0 := by
      apply Finset.sum_eq_zero; intro c _; rw [hc c]; ring
    rw [hn, hc0] at key
    have hX : ∑ a, (∑ θ, W θ a i + vN i) * M.x r a ≤ 0 :=
      Finset.sum_nonpos fun a _ =>
        mul_nonpos_iff.mpr (Or.inr ⟨hx i a, hM.x_nonneg r a⟩)
    have hY : ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb θ c b
              + (if b then -vC i c else vN i + vC i c)) * M.y r c b a ≤ 0 := by
      rcases hy with h0 | hy
      · apply le_of_eq
        apply Finset.sum_eq_zero; intro a _
        apply Finset.sum_eq_zero; intro c _
        apply Finset.sum_eq_zero; intro b _
        rw [hM.zero h0]; ring
      · exact Finset.sum_nonpos fun a _ => Finset.sum_nonpos fun c _ =>
          Finset.sum_nonpos fun b _ =>
            mul_nonpos_iff.mpr (Or.inr ⟨hy i c b a, hM.y_nonneg r c b a⟩)
    linarith
  have hsum : ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i)
      = ∑ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) := by
    calc ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i)
        = ∑ θ, ∑ i, ∑ a, W θ a i * D M θ a (toBits i) :=
          Finset.sum_congr rfl fun θ _ => Finset.sum_comm
      _ = ∑ i, ∑ θ, ∑ a, W θ a i * D M θ a (toBits i) := Finset.sum_comm
  have h2 : ∑ i, (∑ θ, ∑ a, W θ a i * D M θ a (toBits i) + vN i) ≤ 0 :=
    Finset.sum_nonpos fun i _ => per i
  rw [Finset.sum_add_distrib] at h2
  linarith

/-! ## Semantics of the rows -/

/-- band floor of (F): the smallest pass probability in the group (`weak` = weak act) -/
def mFloor (ctx : Ctx) (M : Mech) (w : Bool) : ℚ :=
  (univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = w)).inf'
    (by cases w
        · exact ⟨(0, 1), by simp⟩
        · exact ⟨(0, 0), by simp⟩)
    (fun p => Pass ctx M p.1 p.2)

def zOf (M : Mech) (Φ : Finset Ctx) : Idx → ℚ
  | .inl (θ, a, i) => D M θ a (toBits i)
  | .inr .t => MaxErr Φ M
  | .inr (.m c w) => mFloor c M w

theorem DropZ_zOf (c : Ctx) (M : Mech) (Φ : Finset Ctx) (θ : Theta) (a : Pos) :
    DropZ c (zOf M Φ) θ a = Drop c M θ a := by
  unfold DropZ Drop; rw [sum_bits]; rfl

theorem GainZ_zOf (c : Ctx) (M : Mech) (Φ : Finset Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) :
    GainZ c (zOf M Φ) s a r = Gain c M (toBits s) a (toBits r) := rfl

theorem err_le_maxErr {Φ : Finset Ctx} {c : Ctx} (hc : c ∈ Φ) (M : Mech) :
    Err c M ≤ MaxErr Φ M := by
  unfold MaxErr
  rw [dif_pos ⟨c, hc⟩]
  exact Finset.le_sup' (fun c => Err c M) hc

theorem row_sound {Φ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {R : ℕ} {M : Mech}
    (hF : Feasible Φ ε δ R M) (row : Row) (hrow : rowOK Φ δ.isSome row) :
    rowVal row (zOf M Φ) ≤ rowRhs ε (δ.getD 0) row := by
  cases row with
  | err c =>
    have h := err_le_maxErr (show c ∈ Φ from hrow) M
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf M Φ (.inr .t) = MaxErr Φ M := rfl
    rw [this]; unfold Err at h; linarith
  | flo c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf M Φ (.inr (.m c (decide (k = θ)))) = mFloor c M (decide (k = θ)) := rfl
    rw [this]
    have h : mFloor c M (decide (k = θ)) ≤ Pass c M θ k :=
      Finset.inf'_le (fun p : Theta × Pos => Pass c M p.1 p.2) (b := (θ, k)) (by simp)
    unfold Pass at h; linarith
  | fhi c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf M Φ (.inr (.m c (decide (k = θ)))) = mFloor c M (decide (k = θ)) := rfl
    rw [this]
    obtain ⟨p, hp, hpeq⟩ := Finset.exists_mem_eq_inf'
      (s := univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = decide (k = θ)))
      (by cases hw : decide (k = θ)
          · exact ⟨(0, 1), by simp⟩
          · exact ⟨(0, 0), by simp⟩)
      (fun p => Pass c M p.1 p.2)
    have hm : mFloor c M (decide (k = θ)) = Pass c M p.1 p.2 := hpeq
    have hiff : (k = θ ↔ p.2 = p.1) := by
      simp only [mem_filter, mem_univ, true_and] at hp
      constructor
      · intro h; have := hp; simp_all
      · intro h; have := hp; simp_all
    have hfair := ((hF.2 c hrow).1 θ k p.1 p.2 hiff)
    have := (abs_le.mp hfair).2
    unfold Pass at this hm; linarith
  | ip c s a r =>
    obtain ⟨hI, hc⟩ := hrow
    obtain ⟨d, hd⟩ := Option.isSome_iff_exists.mp hI
    simp only [rowVal, rowRhs, GainZ_zOf, hd, Option.getD_some]
    exact ((hF.2 c hc).2 d hd (toBits s) (toBits r) a).1
  | im c s a r =>
    obtain ⟨hI, hc⟩ := hrow
    obtain ⟨d, hd⟩ := Option.isSome_iff_exists.mp hI
    simp only [rowVal, rowRhs, GainZ_zOf, hd, Option.getD_some]
    exact ((hF.2 c hc).2 d hd (toBits s) (toBits r) a).2

theorem rows_bound (ε δ : ℚ) (Z : Idx → ℚ) (rows : List (Row × ℚ))
    (h : ∀ p ∈ rows, p.2 ≤ 0 ∧ rowVal p.1 Z ≤ rowRhs ε δ p.1) :
    (rows.map fun p => p.2 * rowRhs ε δ p.1).sum ≤ Psi rows Z := by
  induction rows with
  | nil => simp [Psi]
  | cons p rows ih =>
    simp only [Psi, List.map_cons, List.sum_cons] at ih ⊢
    have hp := h p (by simp)
    have := ih (fun q hq => h q (by simp [hq]))
    have : p.2 * rowRhs ε δ p.1 ≤ p.2 * rowVal p.1 Z :=
      mul_le_mul_of_nonpos_left hp.2 hp.1
    linarith

/-! ## Certificate check and the lower-bound theorem -/



def CertOK (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (rows : List (Row × ℚ))
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC : Fin 16 → Pos → ℚ) (val : ℚ) : Prop :=
  (∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK Φ δ.isSome p.1) ∧
  (∀ θ a i, Psi rows (bas (.inl (θ, a, i))) = W θ a i) ∧
  (∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0) ∧
  (∀ i a, ∑ θ, W θ a i + vN i ≤ 0) ∧
  (R = 0 ∨ ∀ i c b a, ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c) ≤ 0) ∧
  val = (rows.map fun p => p.2 * rowRhs ε (δ.getD 0) p.1).sum + ∑ i, vN i

instance (Φ ε δ R rows W vN vC val) : Decidable (CertOK Φ ε δ R rows W vN vC val) := by
  unfold CertOK; infer_instance

theorem lower_of_cert (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (rows : List (Row × ℚ))
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC : Fin 16 → Pos → ℚ) (val : ℚ)
    (h : CertOK Φ ε δ R rows W vN vC val) :
    ∀ M, Feasible Φ ε δ R M → val ≤ MaxErr Φ M := by
  intro M hF
  obtain ⟨hrows, hW, hA, hx, hy, hval⟩ := h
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
  have h4 := dual_D_bound R M hF.1 W vN vC hx hy
  linarith

end M4
