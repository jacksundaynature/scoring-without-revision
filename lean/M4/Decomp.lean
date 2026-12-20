import M4.Fixed

/-!
# Separate families for (F)/error and (I); three mechanism classes

`Feasible2 Φ Ψ ε δ R M`: the error is the worst case over `Φ` and (F) holds under every model
in `Φ`; (I) holds under every model in `Ψ` (`section_mech.md`, definition of `E(𝒞_err, 𝒞_IC)`).
`Feasible Φ ε δ R` is the case `Ψ = Φ` (`feasible_iff_feasible2`).

Classes: `r0` (no re-review), `fixed` (R = 1, report-independent re-review, `FixedRR`),
`general` (R = 1).
-/

open Finset

namespace M4

def Feasible2 (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (M : Mech) : Prop :=
  Valid R M ∧ (∀ c ∈ Φ, FairF c ε M) ∧ ∀ c ∈ Ψ, ∀ d, δ = some d → IC c d M

theorem feasible_iff_feasible2 (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) (M : Mech) :
    Feasible Φ ε δ R M ↔ Feasible2 Φ Φ ε δ R M :=
  ⟨fun ⟨h, h'⟩ => ⟨h, fun c hc => (h' c hc).1, fun c hc => (h' c hc).2⟩,
   fun ⟨h, h1, h2⟩ => ⟨h, fun c hc => ⟨h1 c hc, h2 c hc⟩⟩⟩

inductive Cls
  | r0
  | fixed
  | general
  deriving DecidableEq

def Cls.R : Cls → ℕ
  | .r0 => 0
  | .fixed => 1
  | .general => 1

def FeasibleC (k : Cls) (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (M : Mech) : Prop :=
  Feasible2 Φ Ψ ε δ k.R M ∧ (k = .fixed → FixedRR M)

/-- attainable worst-case errors `E(Φ, Ψ)` in class `k` -/
def AttainC (k : Cls) (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) : Set ℚ :=
  {v | ∃ M, FeasibleC k Φ Ψ ε δ M ∧ MaxErr Φ M = v}

theorem attainC_r0 (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) :
    AttainC .r0 Φ Φ ε δ = Attain Φ ε δ 0 := by
  ext v; simp [AttainC, Attain, FeasibleC, feasible_iff_feasible2, Cls.R]

theorem attainC_general (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) :
    AttainC .general Φ Φ ε δ = Attain Φ ε δ 1 := by
  ext v; simp [AttainC, Attain, FeasibleC, feasible_iff_feasible2, Cls.R]

theorem attainC_fixed (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) :
    AttainC .fixed Φ Φ ε δ = AttainF Φ ε δ := by
  ext v; simp [AttainC, AttainF, FeasibleC, FeasibleF, feasible_iff_feasible2, Cls.R]

theorem isLeastC_of {k : Cls} {Φ Ψ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {v : ℚ}
    (ach : ∃ M, FeasibleC k Φ Ψ ε δ M ∧ MaxErr Φ M = v)
    (low : ∀ M, FeasibleC k Φ Ψ ε δ M → v ≤ MaxErr Φ M) :
    IsLeast (AttainC k Φ Ψ ε δ) v :=
  ⟨ach, by rintro _ ⟨M, hM, rfl⟩; exact low M hM⟩

/-! ## Lower bounds with separate families -/

def rowOK2 (Φ Ψ : Finset Ctx) (hasI : Bool) : Row → Prop
  | .err c => c ∈ Φ
  | .flo c _ _ => c ∈ Φ
  | .fhi c _ _ => c ∈ Φ
  | .ip c _ _ _ => hasI = true ∧ c ∈ Ψ
  | .im c _ _ _ => hasI = true ∧ c ∈ Ψ

instance (Φ Ψ : Finset Ctx) (hasI : Bool) (r : Row) : Decidable (rowOK2 Φ Ψ hasI r) := by
  cases r <;> unfold rowOK2 <;> infer_instance

theorem row_sound2 {Φ Ψ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {R : ℕ} {M : Mech}
    (hF : Feasible2 Φ Ψ ε δ R M) (row : Row) (hrow : rowOK2 Φ Ψ δ.isSome row) :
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

/-- certificate check for class `k` with separate families; `vF` is the dual of the
`("fixed", r, c)` rows (required to vanish outside the class `fixed`) -/
def CertOK2 (k : Cls) (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (rows : List (Row × ℚ))
    (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ) (vC vF : Fin 16 → Pos → ℚ) (val : ℚ) :
    Prop :=
  (∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK2 Φ Ψ δ.isSome p.1) ∧
  (∀ θ a i, Psi rows (bas (.inl (θ, a, i))) = W θ a i) ∧
  (∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0) ∧
  (∀ i a, ∑ θ, W θ a i + vN i ≤ 0) ∧
  (k = .r0 ∨ ∀ i c b a,
    ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c + vF i c) ≤ 0) ∧
  (∀ c, ∑ i, vF i c = 0) ∧
  (k = .fixed ∨ ∀ i c, vF i c = 0) ∧
  val = (rows.map fun p => p.2 * rowRhs ε (δ.getD 0) p.1).sum + ∑ i, vN i

theorem lower_of_cert2 (k : Cls) (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ)
    (rows : List (Row × ℚ)) (W : Theta → Pos → Fin 16 → ℚ) (vN : Fin 16 → ℚ)
    (vC vF : Fin 16 → Pos → ℚ) (val : ℚ) (h : CertOK2 k Φ Ψ ε δ rows W vN vC vF val) :
    ∀ M, FeasibleC k Φ Ψ ε δ M → val ≤ MaxErr Φ M := by
  intro M ⟨hF, hfix⟩
  obtain ⟨hrows, hW, hA, hx, hy, hF0, hz, hval⟩ := h
  set Z := zOf M Φ with hZ
  have h1 := rows_bound ε (δ.getD 0) Z rows
    (fun p hp => ⟨(hrows p hp).1, row_sound2 hF p.1 (hrows p hp).2⟩)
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
  have h4 : ∑ θ, ∑ a, ∑ i, W θ a i * D M θ a (toBits i) ≤ -∑ i, vN i := by
    cases k with
    | r0 => exact dual_D_bound 0 M hF.1 W vN vC hx (Or.inl rfl)
    | general =>
      rcases hy with hy | hy
      · cases hy
      rcases hz with hz | hz
      · cases hz
      refine dual_D_bound 1 M hF.1 W vN vC hx (Or.inr fun i c b a => ?_)
      simpa [hz] using hy i c b a
    | fixed =>
      rcases hy with hy | hy
      · cases hy
      exact dual_D_bound_fix M hF.1 (hfix rfl) W vN vC vF hF0 hx hy
  linarith

/-! ## Achievability with separate families -/

section
variable (xt : Fin 16 → Pos → ℚ) (yt : Fin 16 → Pos → Bool → Pos → ℚ)

def TablesOK2 (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) : Prop :=
  (∀ i d, 0 ≤ xt i d) ∧ (∀ i c b d, 0 ≤ yt i c b d) ∧
  (∀ i, ∑ d, xt i d + ∑ c, ∑ d, yt i c false d = 1) ∧
  (∀ i c, ∑ d, yt i c false d = ∑ d, yt i c true d) ∧
  (R = 0 → ∀ i c b d, yt i c b d = 0) ∧
  (∀ ctx ∈ Φ, ∀ θ k θ' k', (k = θ ↔ k' = θ') →
      |Passt xt yt ctx θ k - Passt xt yt ctx θ' k'| ≤ ε) ∧
  (∀ ctx ∈ Ψ, ICt xt yt ctx δ)

theorem feasible2_of_tables (Φ Ψ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ)
    (h : TablesOK2 xt yt Φ Ψ ε δ R) : Feasible2 Φ Ψ ε δ R (ofTables xt yt) := by
  obtain ⟨hx, hy, hn, hc, hz, hΦ, hΨ⟩ := h
  refine ⟨⟨fun r d => hx _ d, fun r c b d => hy _ c b d, fun r => hn _, fun r c => hc _ c,
    fun h0 r c b d => hz h0 _ c b d⟩, fun ctx hctx => ?_, fun ctx hctx => ?_⟩
  · intro θ k θ' k' hk
    simpa only [Pass, Drop_ofTables, Passt] using hΦ ctx hctx θ k θ' k' hk
  · intro d hd s r' a
    have hI := hΨ ctx hctx
    rw [hd] at hI
    rw [← toBits_ofBits s, ← toBits_ofBits r']
    have := hI (ofBits s) (ofBits r') a
    simpa only [Gain, Gaint, D_ofTables] using this
end

end M4
