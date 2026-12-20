import M4.C.Basic

/-!
# Weak duality for M4c

As `M4.Duality`, but the drop probabilities depend on the order model (through the context of
the second re-review), so the coordinates are `Z (.inl (ctx, θ, a, i))`.
-/

open Finset

namespace M4.C

abbrev Idx := (Ctx × Theta × Pos × Fin 16) ⊕ Aux

def DropZ (c : Ctx) (Z : Idx → ℚ) (θ : Theta) (a : Pos) : ℚ :=
  ∑ i : Fin 16, P1 c θ (toBits i) * Z (.inl (c, θ, a, i))

def GainZ (c : Ctx) (Z : Idx → ℚ) (s : Fin 16) (a : Pos) (r : Fin 16) : ℚ :=
  (1/4) * ∑ θ, P1 c θ (toBits s) * (Z (.inl (c, θ, a, r)) - Z (.inl (c, θ, a, s)))

def rowVal : Row → (Idx → ℚ) → ℚ
  | .err c, Z => -(1/4) * ∑ θ, DropZ c Z θ θ - Z (.inr .t)
  | .flo c θ k, Z => DropZ c Z θ k + Z (.inr (.m c (decide (k = θ))))
  | .fhi c θ k, Z => -DropZ c Z θ k - Z (.inr (.m c (decide (k = θ))))
  | .ip c s a r, Z => GainZ c Z s a r
  | .im c s a r, Z => -GainZ c Z s a r

def Psi (rows : List (Row × ℚ)) (Z : Idx → ℚ) : ℚ :=
  (rows.map fun p => p.2 * rowVal p.1 Z).sum

def bas (k : Idx) : Idx → ℚ := fun j => if j = k then 1 else 0

def IsLin (f : (Idx → ℚ) → ℚ) : Prop := ∀ Z, f Z = ∑ k, f (bas k) * Z k

theorem isLin_proj (j : Idx) : IsLin (fun Z => Z j) := by
  intro Z; simp [bas]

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

/-! ## Column conditions -/

section col
variable (k2 : ℚ) (W : Ctx → Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ)
  (vC1 : Fin 16 → Pos → ℚ) (vC2 : Fin 16 → Pos → Bool → Pos → ℚ)

/-- coefficient of `y1 r c b a` contributed by the equality rows -/
def e1 (i : Fin 16) (c : Pos) (b : Bool) : ℚ := if b then -vC1 i c else vN i + vC1 i c

/-- coefficient of `y2 r c b c2 b2 a` contributed by the equality rows -/
def e2 (i : Fin 16) (c : Pos) (b : Bool) (c2 : Pos) (b2 : Bool) : ℚ :=
  if b2 then -vC2 i c b c2 else e1 vN vC1 i c b + vC2 i c b c2

/-- per-act part of the column combination -/
def G (M : Mech) (i : Fin 16) (a : Pos) : ℚ :=
  (∑ ctx, ∑ θ, W ctx θ a i + vN i) * M.x (toBits i) a
  + ∑ c, ∑ b, (∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b) * M.y1 (toBits i) c b a
  + ∑ c, ∑ b, ∑ c2, ∑ b2, (∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 k2 ctx θ c c2 b2
      + e2 vN vC1 vC2 i c b c2 b2) * M.y2 (toBits i) c b c2 b2 a

/-- per-act part of the equality combination -/
def E (M : Mech) (i : Fin 16) (a : Pos) : ℚ :=
  vN i * M.x (toBits i) a
  + ∑ c, ∑ b, e1 vN vC1 i c b * M.y1 (toBits i) c b a
  + ∑ c, ∑ b, ∑ c2, ∑ b2, e2 vN vC1 vC2 i c b c2 b2 * M.y2 (toBits i) c b c2 b2 a

set_option maxHeartbeats 4000000 in
theorem eq_part (M : Mech) (i : Fin 16) :
    vN i * (∑ d, M.x (toBits i) d + ∑ c, br1 M (toBits i) c false)
    + ∑ c, vC1 i c * (br1 M (toBits i) c false - br1 M (toBits i) c true)
    + ∑ c, ∑ b, ∑ c2, vC2 i c b c2 *
        (∑ d, M.y2 (toBits i) c b c2 false d - ∑ d, M.y2 (toBits i) c b c2 true d)
    = ∑ a, E vN vC1 vC2 M i a := by
  simp only [E, e1, e2, br1, Fin.sum_univ_four, Fintype.sum_bool, if_true, Bool.false_eq_true,
    if_false]
  ring

set_option maxHeartbeats 4000000 in
theorem act_part (M : Mech) (i : Fin 16) (a : Pos) :
    ∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) + E vN vC1 vC2 M i a
    = G k2 W vN vC1 vC2 M i a := by
  simp only [G, E, D, sum_ctx, Fin.sum_univ_four, Fintype.sum_bool]
  ring

theorem G_nonpos (M : Mech) (hM : Valid M) (i : Fin 16) (a : Pos)
    (hx : ∑ ctx, ∑ θ, W ctx θ a i + vN i ≤ 0)
    (hy1 : ∀ c b, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b ≤ 0)
    (hy2 : ∀ c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 k2 ctx θ c c2 b2
      + e2 vN vC1 vC2 i c b c2 b2 ≤ 0) :
    G k2 W vN vC1 vC2 M i a ≤ 0 := by
  unfold G
  have h1 := mul_nonpos_iff.mpr (Or.inr ⟨hx, hM.x_nonneg (toBits i) a⟩)
  have h2 : ∑ c, ∑ b, (∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b)
      * M.y1 (toBits i) c b a ≤ 0 :=
    Finset.sum_nonpos fun c _ => Finset.sum_nonpos fun b _ =>
      mul_nonpos_iff.mpr (Or.inr ⟨hy1 c b, hM.y1_nonneg _ c b a⟩)
  have h3 : ∑ c, ∑ b, ∑ c2, ∑ b2, (∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 k2 ctx θ c c2 b2
      + e2 vN vC1 vC2 i c b c2 b2) * M.y2 (toBits i) c b c2 b2 a ≤ 0 :=
    Finset.sum_nonpos fun c _ => Finset.sum_nonpos fun b _ => Finset.sum_nonpos fun c2 _ =>
      Finset.sum_nonpos fun b2 _ =>
        mul_nonpos_iff.mpr (Or.inr ⟨hy2 c b c2 b2, hM.y2_nonneg _ c b c2 b2 a⟩)
  linarith

theorem dual_bound (M : Mech) (hM : Valid M)
    (hx : ∀ i a, ∑ ctx, ∑ θ, W ctx θ a i + vN i ≤ 0)
    (hy1 : ∀ i a c b, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b ≤ 0)
    (hy2 : ∀ i a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 k2 ctx θ c c2 b2
      + e2 vN vC1 vC2 i c b c2 b2 ≤ 0) :
    ∑ ctx, ∑ θ, ∑ a, ∑ i, W ctx θ a i * D k2 ctx M θ a (toBits i) ≤ -∑ i, vN i := by
  have per : ∀ i, ∑ a, ∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) + vN i ≤ 0 := by
    intro i
    have he := eq_part vN vC1 vC2 M i
    rw [hM.norm] at he
    have h0 : ∑ c, vC1 i c * (br1 M (toBits i) c false - br1 M (toBits i) c true) = 0 :=
      Finset.sum_eq_zero fun c _ => by rw [hM.cons1]; ring
    have h0' : ∑ c, ∑ b, ∑ c2, vC2 i c b c2 *
        (∑ d, M.y2 (toBits i) c b c2 false d - ∑ d, M.y2 (toBits i) c b c2 true d) = 0 :=
      Finset.sum_eq_zero fun c _ => Finset.sum_eq_zero fun b _ =>
        Finset.sum_eq_zero fun c2 _ => by rw [hM.cons2]; ring
    rw [h0, h0'] at he
    have hG : ∑ a, (∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i)
        + E vN vC1 vC2 M i a) ≤ 0 :=
      Finset.sum_nonpos fun a _ => by
        rw [act_part]
        exact G_nonpos k2 W vN vC1 vC2 M hM i a (hx i a) (hy1 i a) (hy2 i a)
    rw [Finset.sum_add_distrib] at hG
    linarith
  have hsum : ∑ ctx, ∑ θ, ∑ a, ∑ i, W ctx θ a i * D k2 ctx M θ a (toBits i)
      = ∑ i, ∑ a, ∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) := by
    calc ∑ ctx, ∑ θ, ∑ a, ∑ i, W ctx θ a i * D k2 ctx M θ a (toBits i)
        = ∑ ctx, ∑ θ, ∑ i, ∑ a, W ctx θ a i * D k2 ctx M θ a (toBits i) :=
          Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ ctx, ∑ i, ∑ θ, ∑ a, W ctx θ a i * D k2 ctx M θ a (toBits i) :=
          Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ i, ∑ ctx, ∑ θ, ∑ a, W ctx θ a i * D k2 ctx M θ a (toBits i) := Finset.sum_comm
      _ = ∑ i, ∑ ctx, ∑ a, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) :=
          Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ i, ∑ a, ∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) :=
          Finset.sum_congr rfl fun _ _ => Finset.sum_comm
  have h2 : ∑ i, (∑ a, ∑ ctx, ∑ θ, W ctx θ a i * D k2 ctx M θ a (toBits i) + vN i) ≤ 0 :=
    Finset.sum_nonpos fun i _ => per i
  rw [Finset.sum_add_distrib] at h2
  linarith

end col

/-! ## Semantics of the rows -/

section sem
variable (k2 : ℚ)

def mFloor (ctx : Ctx) (M : Mech) (w : Bool) : ℚ :=
  (univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = w)).inf'
    (by cases w
        · exact ⟨(0, 1), by simp⟩
        · exact ⟨(0, 0), by simp⟩)
    (fun p => Pass k2 ctx M p.1 p.2)

def zOf (M : Mech) (Φ : Finset Ctx) : Idx → ℚ
  | .inl (c, θ, a, i) => D k2 c M θ a (toBits i)
  | .inr .t => MaxErr k2 Φ M
  | .inr (.m c w) => mFloor k2 c M w

theorem DropZ_zOf (c : Ctx) (M : Mech) (Φ : Finset Ctx) (θ : Theta) (a : Pos) :
    DropZ c (zOf k2 M Φ) θ a = Drop k2 c M θ a := by
  unfold DropZ Drop; rw [sum_bits]; rfl

theorem GainZ_zOf (c : Ctx) (M : Mech) (Φ : Finset Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) :
    GainZ c (zOf k2 M Φ) s a r = Gain k2 c M (toBits s) a (toBits r) := rfl

theorem err_le_maxErr {Φ : Finset Ctx} {c : Ctx} (hc : c ∈ Φ) (M : Mech) :
    Err k2 c M ≤ MaxErr k2 Φ M := by
  unfold MaxErr
  rw [dif_pos ⟨c, hc⟩]
  exact Finset.le_sup' (fun c => Err k2 c M) hc

theorem row_sound {Φ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {M : Mech}
    (hF : Feasible k2 Φ ε δ M) (row : Row) (hrow : rowOK Φ δ.isSome row) :
    rowVal row (zOf k2 M Φ) ≤ rowRhs ε (δ.getD 0) row := by
  cases row with
  | err c =>
    have h := err_le_maxErr k2 (show c ∈ Φ from hrow) M
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf k2 M Φ (.inr .t) = MaxErr k2 Φ M := rfl
    rw [this]; unfold Err at h; linarith
  | flo c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf k2 M Φ (.inr (.m c (decide (k = θ)))) = mFloor k2 c M (decide (k = θ)) := rfl
    rw [this]
    have h : mFloor k2 c M (decide (k = θ)) ≤ Pass k2 c M θ k :=
      Finset.inf'_le (fun p : Theta × Pos => Pass k2 c M p.1 p.2) (b := (θ, k)) (by simp)
    unfold Pass at h; linarith
  | fhi c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf k2 M Φ (.inr (.m c (decide (k = θ)))) = mFloor k2 c M (decide (k = θ)) := rfl
    rw [this]
    obtain ⟨p, hp, hpeq⟩ := Finset.exists_mem_eq_inf'
      (s := univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = decide (k = θ)))
      (by cases hw : decide (k = θ)
          · exact ⟨(0, 1), by simp⟩
          · exact ⟨(0, 0), by simp⟩)
      (fun p => Pass k2 c M p.1 p.2)
    have hm : mFloor k2 c M (decide (k = θ)) = Pass k2 c M p.1 p.2 := hpeq
    have hiff : (k = θ ↔ p.2 = p.1) := by
      simp only [mem_filter, mem_univ, true_and] at hp
      constructor
      · intro h; have := hp; simp_all
      · intro h; have := hp; simp_all
    have hfair := (hF.2 c hrow).1 θ k p.1 p.2 hiff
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

end sem

def CertOK (k2 : ℚ) (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (rows : List (Row × ℚ))
    (W : Ctx → Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC1 : Fin 16 → Pos → ℚ)
    (vC2 : Fin 16 → Pos → Bool → Pos → ℚ) (val : ℚ) : Prop :=
  (∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK Φ δ.isSome p.1) ∧
  (∀ c θ a i, Psi rows (bas (.inl (c, θ, a, i))) = W c θ a i) ∧
  (∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0) ∧
  (∀ i a, ∑ ctx, ∑ θ, W ctx θ a i + vN i ≤ 0) ∧
  (∀ i a c b, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b ≤ 0) ∧
  (∀ i a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 k2 ctx θ c c2 b2
      + e2 vN vC1 vC2 i c b c2 b2 ≤ 0) ∧
  val = (rows.map fun p => p.2 * rowRhs ε (δ.getD 0) p.1).sum + ∑ i, vN i

theorem lower_of_cert (k2 : ℚ) (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (rows : List (Row × ℚ))
    (W : Ctx → Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC1 : Fin 16 → Pos → ℚ)
    (vC2 : Fin 16 → Pos → Bool → Pos → ℚ) (val : ℚ)
    (h : CertOK k2 Φ ε δ rows W vN vC1 vC2 val) :
    ∀ M, Feasible k2 Φ ε δ M → val ≤ MaxErr k2 Φ M := by
  intro M hF
  obtain ⟨hrows, hW, hA, hx, hy1, hy2, hval⟩ := h
  set Z := zOf k2 M Φ with hZ
  have h1 := rows_bound ε (δ.getD 0) Z rows
    (fun p hp => ⟨(hrows p hp).1, row_sound k2 hF p.1 (hrows p hp).2⟩)
  have h2 := isLin_Psi rows Z
  have h3 : ∑ k, Psi rows (bas k) * Z k
      = ∑ ctx, ∑ θ, ∑ a, ∑ i, W ctx θ a i * D k2 ctx M θ a (toBits i) + MaxErr k2 Φ M := by
    rw [Fintype.sum_sum_type]
    congr 1
    · rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun c _ => ?_
      rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun θ _ => ?_
      rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun a _ => ?_
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hW]; rfl
    · simp only [hA, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq', mem_univ, if_true]
      rfl
  have h4 := dual_bound k2 W vN vC1 vC2 M hF.1 hx hy1 hy2
  linarith

end M4.C
