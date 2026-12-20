import M4.Decomp

/-!
# Parametrised model over a linearly ordered field

`M4.P` repeats the definitions of `M4.Basic` / `M4.Decomp` with
* the field `ℚ` replaced by any linearly ordered field `K`, and
* the signal model replaced by an arbitrary `Model K`: first-pass probabilities `p1` (for each
  order-effect model, weak-act position and position) and honest re-review probabilities `pb`.

`lower_of_certK` is weak duality in this generality: any `K`-valued certificate satisfying the
(propositional) column conditions gives a lower bound for every `ε`, `δ`, class and model.
No hypothesis on the model (not even `0 ≤ p1 ≤ 1`) is needed for weak duality.
-/

open Finset

set_option linter.unusedSectionVars false

namespace M4.P

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

structure Model (K : Type*) where
  /-- first-pass probability of bit `true` at position `k`, weak act at `θ`, model `ctx` -/
  p1 : Ctx → Theta → Pos → K
  /-- honest re-review: probability of bit `true` at position `c`, weak act at `θ` -/
  pb : Theta → Pos → K

structure Mech (K : Type*) where
  x : Bits → Pos → K
  y : Bits → Pos → Bool → Pos → K

section defs
variable (m : Model K)

def P1 (ctx : Ctx) (θ : Theta) (s : Bits) : K :=
  ∏ k, (if s k then m.p1 ctx θ k else 1 - m.p1 ctx θ k)

def Pb (θ : Theta) (c : Pos) (b : Bool) : K := if b then m.pb θ c else 1 - m.pb θ c

structure Valid (R : ℕ) (M : Mech K) : Prop where
  x_nonneg : ∀ r d, 0 ≤ M.x r d
  y_nonneg : ∀ r c b d, 0 ≤ M.y r c b d
  norm : ∀ r, ∑ d, M.x r d + ∑ c, ∑ d, M.y r c false d = 1
  cons : ∀ r c, ∑ d, M.y r c false d = ∑ d, M.y r c true d
  zero : R = 0 → ∀ r c b d, M.y r c b d = 0

def D (M : Mech K) (θ : Theta) (a : Pos) (r : Bits) : K :=
  M.x r a + ∑ c, ∑ b, Pb m θ c b * M.y r c b a

def Drop (ctx : Ctx) (M : Mech K) (θ : Theta) (a : Pos) : K :=
  ∑ s, P1 m ctx θ s * D m M θ a s

def Err (ctx : Ctx) (M : Mech K) : K := 1 - (1/4) * ∑ θ, Drop m ctx M θ θ

def Pass (ctx : Ctx) (M : Mech K) (θ : Theta) (k : Pos) : K := 1 - Drop m ctx M θ k

def FairF (ctx : Ctx) (ε : K) (M : Mech K) : Prop :=
  ∀ θ k θ' k', (k = θ ↔ k' = θ') → |Pass m ctx M θ k - Pass m ctx M θ' k'| ≤ ε

def Ps (ctx : Ctx) (s : Bits) : K := (1/4) * ∑ θ, P1 m ctx θ s

def Gain (ctx : Ctx) (M : Mech K) (s : Bits) (a : Pos) (r' : Bits) : K :=
  (1/4) * ∑ θ, P1 m ctx θ s * (D m M θ a r' - D m M θ a s)

def IC (ctx : Ctx) (δ : K) (M : Mech K) : Prop :=
  ∀ s r' a, Gain m ctx M s a r' ≤ δ * Ps m ctx s ∧ -Gain m ctx M s a r' ≤ δ * Ps m ctx s

def FixedRR (M : Mech K) : Prop :=
  ∀ r r' c, ∑ d, M.y r c false d = ∑ d, M.y r' c false d

def Feasible2 (Φ Ψ : Finset Ctx) (ε : K) (δ : Option K) (R : ℕ) (M : Mech K) : Prop :=
  Valid R M ∧ (∀ c ∈ Φ, FairF m c ε M) ∧ ∀ c ∈ Ψ, ∀ d, δ = some d → IC m c d M

def FeasibleC (k : Cls) (Φ Ψ : Finset Ctx) (ε : K) (δ : Option K) (M : Mech K) : Prop :=
  Feasible2 m Φ Ψ ε δ k.R M ∧ (k = .fixed → FixedRR M)

def MaxErr (Φ : Finset Ctx) (M : Mech K) : K :=
  if h : Φ.Nonempty then Φ.sup' h (fun c => Err m c M) else 0

def AttainC (k : Cls) (Φ Ψ : Finset Ctx) (ε : K) (δ : Option K) : Set K :=
  {v | ∃ M, FeasibleC m k Φ Ψ ε δ M ∧ MaxErr m Φ M = v}

/-! ## LP rows over `K` -/

def DropZ (c : Ctx) (Z : Idx → K) (θ : Theta) (a : Pos) : K :=
  ∑ i : Fin 16, P1 m c θ (toBits i) * Z (.inl (θ, a, i))

def GainZ (c : Ctx) (Z : Idx → K) (s : Fin 16) (a : Pos) (r : Fin 16) : K :=
  (1/4) * ∑ θ, P1 m c θ (toBits s) * (Z (.inl (θ, a, r)) - Z (.inl (θ, a, s)))

def rowVal : Row → (Idx → K) → K
  | .err c, Z => -(1/4) * ∑ θ, DropZ m c Z θ θ - Z (.inr .t)
  | .flo c θ k, Z => DropZ m c Z θ k + Z (.inr (.m c (decide (k = θ))))
  | .fhi c θ k, Z => -DropZ m c Z θ k - Z (.inr (.m c (decide (k = θ))))
  | .ip c s a r, Z => GainZ m c Z s a r
  | .im c s a r, Z => -GainZ m c Z s a r

def rowRhs (ε δ : K) : Row → K
  | .err _ => -1
  | .flo .. => 1
  | .fhi .. => ε - 1
  | .ip c s _ _ => δ * Ps m c (toBits s)
  | .im c s _ _ => δ * Ps m c (toBits s)

def Psi (rows : List (Row × K)) (Z : Idx → K) : K :=
  (rows.map fun p => p.2 * rowVal m p.1 Z).sum

end defs

def bas (k : Idx) : Idx → K := fun j => if j = k then 1 else 0

/-! ## Linearity -/

def IsLin (f : (Idx → K) → K) : Prop := ∀ Z, f Z = ∑ k, f (bas k) * Z k

theorem isLin_proj (j : Idx) : IsLin (K := K) (fun Z => Z j) := by
  intro Z; simp [bas]

theorem isLin_zero : IsLin (K := K) (fun _ => 0) := by
  intro Z; simp

theorem IsLin.add {f g : (Idx → K) → K} (hf : IsLin f) (hg : IsLin g) :
    IsLin (fun Z => f Z + g Z) := by
  intro Z
  show f Z + g Z = ∑ k, (f (bas k) + g (bas k)) * Z k
  rw [hf Z, hg Z, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.const_mul {f : (Idx → K) → K} (hf : IsLin f) (c : K) :
    IsLin (fun Z => c * f Z) := by
  intro Z
  show c * f Z = ∑ k, (c * f (bas k)) * Z k
  rw [hf Z, Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.neg {f : (Idx → K) → K} (hf : IsLin f) : IsLin (fun Z => -f Z) := by
  intro Z
  show -f Z = ∑ k, (-f (bas k)) * Z k
  rw [hf Z, ← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem IsLin.sub {f g : (Idx → K) → K} (hf : IsLin f) (hg : IsLin g) :
    IsLin (fun Z => f Z - g Z) := by
  intro Z
  show f Z - g Z = ∑ k, (f (bas k) - g (bas k)) * Z k
  rw [hf Z, hg Z, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem isLin_sum {ι : Type*} (s : Finset ι) (f : ι → (Idx → K) → K) (h : ∀ i, IsLin (f i)) :
    IsLin (fun Z => ∑ i ∈ s, f i Z) := by
  intro Z
  show ∑ i ∈ s, f i Z = ∑ k, (∑ i ∈ s, f i (bas k)) * Z k
  rw [Finset.sum_congr rfl (fun j _ => h j Z), Finset.sum_comm]
  simp [Finset.sum_mul]

section lin
variable (m : Model K)

theorem isLin_DropZ (c : Ctx) (θ : Theta) (a : Pos) : IsLin (fun Z => DropZ m c Z θ a) :=
  isLin_sum _ _ fun _ => (isLin_proj _).const_mul _

theorem isLin_GainZ (c : Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) :
    IsLin (fun Z => GainZ m c Z s a r) :=
  (isLin_sum _ _ fun _ => ((isLin_proj _).sub (isLin_proj _)).const_mul _).const_mul _

theorem isLin_rowVal (row : Row) : IsLin (rowVal m row) := by
  cases row with
  | err c => exact ((isLin_sum _ _ fun θ => isLin_DropZ m c θ θ).const_mul _).sub (isLin_proj _)
  | flo c θ k => exact (isLin_DropZ m c θ k).add (isLin_proj _)
  | fhi c θ k => exact (isLin_DropZ m c θ k).neg.sub (isLin_proj _)
  | ip c s a r => exact isLin_GainZ m c s a r
  | im c s a r => exact (isLin_GainZ m c s a r).neg

theorem isLin_Psi (rows : List (Row × K)) : IsLin (Psi m rows) := by
  induction rows with
  | nil => exact isLin_zero
  | cons p rows ih =>
    have : Psi m (p :: rows) = fun Z => p.2 * rowVal m p.1 Z + Psi m rows Z := by
      funext Z; simp [Psi]
    rw [this]
    exact ((isLin_rowVal m p.1).const_mul p.2).add ih

end lin

/-! ## Column conditions -/

theorem dual_bound (m : Model K) (k : Cls) (M : Mech K) (hM : Valid k.R M)
    (hfix : k = .fixed → FixedRR M) (W : Theta → Pos → Fin 16 → K) (vN : Fin 16 → K)
    (vC vF : Fin 16 → Pos → K) (hF0 : ∀ c, ∑ i, vF i c = 0) (hz : k = .fixed ∨ ∀ i c, vF i c = 0)
    (hx : ∀ i a, ∑ θ, W θ a i + vN i ≤ 0)
    (hy : k = .r0 ∨ ∀ i c b a,
      ∑ θ, W θ a i * Pb m θ c b + (if b then -vC i c else vN i + vC i c + vF i c) ≤ 0) :
    ∑ θ, ∑ a, ∑ i, W θ a i * D m M θ a (toBits i) ≤ -∑ i, vN i := by
  have per : ∀ i, ∑ θ, ∑ a, W θ a i * D m M θ a (toBits i) + vN i
      + ∑ c, vF i c * ∑ d, M.y (toBits i) c false d ≤ 0 := by
    intro i
    set r := toBits i
    have hn := hM.norm r
    have hc := hM.cons r
    have key : ∑ θ, ∑ a, W θ a i * D m M θ a r
        + vN i * (∑ d, M.x r d + ∑ c, ∑ d, M.y r c false d)
        + ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d)
        + ∑ c, vF i c * ∑ d, M.y r c false d
        = ∑ a, (∑ θ, W θ a i + vN i) * M.x r a
          + ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb m θ c b
              + (if b then -vC i c else vN i + vC i c + vF i c)) * M.y r c b a := by
      simp only [D, Fin.sum_univ_four, Fintype.sum_bool, if_true, Bool.false_eq_true, if_false]
      ring
    have hc0 : ∑ c, vC i c * (∑ d, M.y r c false d - ∑ d, M.y r c true d) = 0 := by
      apply Finset.sum_eq_zero; intro c _; rw [hc c]; ring
    rw [hn, hc0] at key
    have hX : ∑ a, (∑ θ, W θ a i + vN i) * M.x r a ≤ 0 :=
      Finset.sum_nonpos fun a _ =>
        mul_nonpos_iff.mpr (Or.inr ⟨hx i a, hM.x_nonneg r a⟩)
    have hY : ∑ a, ∑ c, ∑ b, (∑ θ, W θ a i * Pb m θ c b
              + (if b then -vC i c else vN i + vC i c + vF i c)) * M.y r c b a ≤ 0 := by
      rcases hy with h0 | hy
      · subst h0
        apply le_of_eq
        apply Finset.sum_eq_zero; intro a _
        apply Finset.sum_eq_zero; intro c _
        apply Finset.sum_eq_zero; intro b _
        rw [hM.zero rfl]; ring
      · exact Finset.sum_nonpos fun a _ => Finset.sum_nonpos fun c _ =>
          Finset.sum_nonpos fun b _ =>
            mul_nonpos_iff.mpr (Or.inr ⟨hy i c b a, hM.y_nonneg r c b a⟩)
    linarith
  have hfix0 : ∑ i, ∑ c, vF i c * ∑ d, M.y (toBits i) c false d = 0 := by
    rcases hz with hk | hz
    · have : ∀ i c, ∑ d, M.y (toBits i) c false d = ∑ d, M.y (toBits 0) c false d :=
        fun i c => hfix hk _ _ c
      simp only [this]
      rw [Finset.sum_comm]
      apply Finset.sum_eq_zero; intro c _
      rw [← Finset.sum_mul, hF0 c, zero_mul]
    · simp [hz]
  have hsum : ∑ θ, ∑ a, ∑ i, W θ a i * D m M θ a (toBits i)
      = ∑ i, ∑ θ, ∑ a, W θ a i * D m M θ a (toBits i) := by
    calc ∑ θ, ∑ a, ∑ i, W θ a i * D m M θ a (toBits i)
        = ∑ θ, ∑ i, ∑ a, W θ a i * D m M θ a (toBits i) :=
          Finset.sum_congr rfl fun θ _ => Finset.sum_comm
      _ = ∑ i, ∑ θ, ∑ a, W θ a i * D m M θ a (toBits i) := Finset.sum_comm
  have h2 : ∑ i, (∑ θ, ∑ a, W θ a i * D m M θ a (toBits i) + vN i
      + ∑ c, vF i c * ∑ d, M.y (toBits i) c false d) ≤ 0 :=
    Finset.sum_nonpos fun i _ => per i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hfix0] at h2
  linarith

/-! ## Semantics of the rows -/

section sem
variable (m : Model K)

def mFloor (ctx : Ctx) (M : Mech K) (w : Bool) : K :=
  (univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = w)).inf'
    (by cases w
        · exact ⟨(0, 1), by simp⟩
        · exact ⟨(0, 0), by simp⟩)
    (fun p => Pass m ctx M p.1 p.2)

def zOf (M : Mech K) (Φ : Finset Ctx) : Idx → K
  | .inl (θ, a, i) => D m M θ a (toBits i)
  | .inr .t => MaxErr m Φ M
  | .inr (.m c w) => mFloor m c M w

theorem DropZ_zOf (c : Ctx) (M : Mech K) (Φ : Finset Ctx) (θ : Theta) (a : Pos) :
    DropZ m c (zOf m M Φ) θ a = Drop m c M θ a := by
  unfold DropZ Drop; rw [sum_bits]; rfl

theorem GainZ_zOf (c : Ctx) (M : Mech K) (Φ : Finset Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) :
    GainZ m c (zOf m M Φ) s a r = Gain m c M (toBits s) a (toBits r) := rfl

theorem err_le_maxErr {Φ : Finset Ctx} {c : Ctx} (hc : c ∈ Φ) (M : Mech K) :
    Err m c M ≤ MaxErr m Φ M := by
  unfold MaxErr
  rw [dif_pos ⟨c, hc⟩]
  exact Finset.le_sup' (fun c => Err m c M) hc

theorem row_sound {Φ Ψ : Finset Ctx} {ε : K} {δ : Option K} {R : ℕ} {M : Mech K}
    (hF : Feasible2 m Φ Ψ ε δ R M) (row : Row) (hrow : rowOK2 Φ Ψ δ.isSome row) :
    rowVal m row (zOf m M Φ) ≤ rowRhs m ε (δ.getD 0) row := by
  cases row with
  | err c =>
    have h := err_le_maxErr m (show c ∈ Φ from hrow) M
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf m M Φ (.inr .t) = MaxErr m Φ M := rfl
    rw [this]; unfold Err at h; linarith
  | flo c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf m M Φ (.inr (.m c (decide (k = θ)))) = mFloor m c M (decide (k = θ)) := rfl
    rw [this]
    have h : mFloor m c M (decide (k = θ)) ≤ Pass m c M θ k :=
      Finset.inf'_le (fun p : Theta × Pos => Pass m c M p.1 p.2) (b := (θ, k)) (by simp)
    unfold Pass at h; linarith
  | fhi c θ k =>
    simp only [rowVal, rowRhs, DropZ_zOf]
    have : zOf m M Φ (.inr (.m c (decide (k = θ)))) = mFloor m c M (decide (k = θ)) := rfl
    rw [this]
    obtain ⟨p, hp, hpeq⟩ := Finset.exists_mem_eq_inf'
      (s := univ.filter (fun p : Theta × Pos => decide (p.2 = p.1) = decide (k = θ)))
      (by cases hw : decide (k = θ)
          · exact ⟨(0, 1), by simp⟩
          · exact ⟨(0, 0), by simp⟩)
      (fun p => Pass m c M p.1 p.2)
    have hm : mFloor m c M (decide (k = θ)) = Pass m c M p.1 p.2 := hpeq
    have hiff : (k = θ ↔ p.2 = p.1) := by
      simp only [mem_filter, mem_univ, true_and] at hp
      constructor
      · intro h; have := hp; simp_all
      · intro h; have := hp; simp_all
    have hfair := hF.2.1 c hrow θ k p.1 p.2 hiff
    have := (abs_le.mp hfair).2
    unfold Pass at this hm; linarith
  | ip c s a r =>
    obtain ⟨hI, hc⟩ := hrow
    obtain ⟨d, hd⟩ := Option.isSome_iff_exists.mp hI
    simp only [rowVal, rowRhs, GainZ_zOf, hd, Option.getD_some]
    exact (hF.2.2 c hc d hd (toBits s) (toBits r) a).1
  | im c s a r =>
    obtain ⟨hI, hc⟩ := hrow
    obtain ⟨d, hd⟩ := Option.isSome_iff_exists.mp hI
    simp only [rowVal, rowRhs, GainZ_zOf, hd, Option.getD_some]
    exact (hF.2.2 c hc d hd (toBits s) (toBits r) a).2

theorem rows_bound (ε δ : K) (Z : Idx → K) (rows : List (Row × K))
    (h : ∀ p ∈ rows, p.2 ≤ 0 ∧ rowVal m p.1 Z ≤ rowRhs m ε δ p.1) :
    (rows.map fun p => p.2 * rowRhs m ε δ p.1).sum ≤ Psi m rows Z := by
  induction rows with
  | nil => simp [Psi]
  | cons p rows ih =>
    simp only [Psi, List.map_cons, List.sum_cons] at ih ⊢
    have hp := h p (by simp)
    have := ih (fun q hq => h q (by simp [hq]))
    have : p.2 * rowRhs m ε δ p.1 ≤ p.2 * rowVal m p.1 Z :=
      mul_le_mul_of_nonpos_left hp.2 hp.1
    linarith

/-- certificate conditions over `K` (propositional; no decidability needed) -/
def CertK (k : Cls) (Φ Ψ : Finset Ctx) (ε : K) (δ : Option K) (rows : List (Row × K))
    (W : Theta → Pos → Fin 16 → K) (vN : Fin 16 → K) (vC vF : Fin 16 → Pos → K) (val : K) :
    Prop :=
  (∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK2 Φ Ψ δ.isSome p.1) ∧
  (∀ θ a i, Psi m rows (bas (.inl (θ, a, i))) = W θ a i) ∧
  (∀ x : Aux, Psi m rows (bas (.inr x)) = if x = .t then 1 else 0) ∧
  (∀ i a, ∑ θ, W θ a i + vN i ≤ 0) ∧
  (k = .r0 ∨ ∀ i c b a,
    ∑ θ, W θ a i * Pb m θ c b + (if b then -vC i c else vN i + vC i c + vF i c) ≤ 0) ∧
  (∀ c, ∑ i, vF i c = 0) ∧
  (k = .fixed ∨ ∀ i c, vF i c = 0) ∧
  val = (rows.map fun p => p.2 * rowRhs m ε (δ.getD 0) p.1).sum + ∑ i, vN i

/-- **Weak duality**, for every linearly ordered field, model, class, families, `ε`, `δ`. -/
theorem lower_of_certK (k : Cls) (Φ Ψ : Finset Ctx) (ε : K) (δ : Option K)
    (rows : List (Row × K)) (W : Theta → Pos → Fin 16 → K) (vN : Fin 16 → K)
    (vC vF : Fin 16 → Pos → K) (val : K) (h : CertK m k Φ Ψ ε δ rows W vN vC vF val) :
    ∀ M, FeasibleC m k Φ Ψ ε δ M → val ≤ MaxErr m Φ M := by
  intro M ⟨hF, hfix⟩
  obtain ⟨hrows, hW, hA, hx, hy, hF0, hz, hval⟩ := h
  set Z := zOf m M Φ with hZ
  have h1 := rows_bound m ε (δ.getD 0) Z rows
    (fun p hp => ⟨(hrows p hp).1, row_sound m hF p.1 (hrows p hp).2⟩)
  have h2 := isLin_Psi m rows Z
  have h3 : ∑ k, Psi m rows (bas k) * Z k
      = ∑ θ, ∑ a, ∑ i, W θ a i * D m M θ a (toBits i) + MaxErr m Φ M := by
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
  have h4 := dual_bound m k M hF.1 hfix W vN vC vF hF0 hz hx hy
  linarith

end sem

end M4.P
