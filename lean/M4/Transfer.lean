import M4.Param
import Mathlib.Data.Rat.BigOperators

/-!
# From `ℚ` to any linearly ordered field

`mainModel K` is the main instance (base probabilities 3/4, 1/4, contrast κ = 1/4) as a
`P.Model K`. The `ℚ` definitions of `M4.Basic` are the case `K = ℚ` of `M4.P` up to the casts
(`D_cast`, `Err_cast`, `maxErr_cast`, …). A `ℚ`-feasible mechanism stays feasible after the cast
(`feasibleC_cast`), and a `ℚ` certificate checked by `decide` is a `K` certificate
(`certK_of_certOK2`). Hence `isLeastK`: every optimal value proved over `ℚ` with a certificate is
also the optimal value over `K`-valued mechanisms.
-/

open Finset

set_option linter.unusedSectionVars false
set_option linter.unnecessarySeqFocus false

namespace M4.T

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

variable (K) in
def mainModel : P.Model K where
  p1 c θ k := ((M4.p1 c θ k : ℚ) : K)
  pb θ c := (((if c = θ then 1/4 else 3/4 : ℚ)) : K)

theorem Pb_cast (θ : Theta) (c : Pos) (b : Bool) :
    P.Pb (mainModel K) θ c b = ((M4.Pb θ c b : ℚ) : K) := by
  cases b <;> simp only [P.Pb, M4.Pb, mainModel, if_true, Bool.false_eq_true, if_false] <;>
    split_ifs <;> push_cast <;> norm_num

theorem P1_cast (c : Ctx) (θ : Theta) (s : Bits) :
    P.P1 (mainModel K) c θ s = ((M4.P1 c θ s : ℚ) : K) := by
  simp only [P.P1, M4.P1, mainModel, Rat.cast_prod]
  refine Finset.prod_congr rfl fun k _ => ?_
  split_ifs <;> push_cast <;> rfl

def castM (M : M4.Mech) : P.Mech K where
  x r d := (M.x r d : K)
  y r c b d := (M.y r c b d : K)

theorem D_cast (M : M4.Mech) (θ : Theta) (a : Pos) (r : Bits) :
    P.D (mainModel K) (castM M) θ a r = ((M4.D M θ a r : ℚ) : K) := by
  simp [P.D, M4.D, castM, Pb_cast]

theorem Drop_cast (c : Ctx) (M : M4.Mech) (θ : Theta) (a : Pos) :
    P.Drop (mainModel K) c (castM M) θ a = ((M4.Drop c M θ a : ℚ) : K) := by
  simp [P.Drop, M4.Drop, D_cast, P1_cast]

theorem Err_cast (c : Ctx) (M : M4.Mech) :
    P.Err (mainModel K) c (castM M) = ((M4.Err c M : ℚ) : K) := by
  simp [P.Err, M4.Err, Drop_cast]

theorem Pass_cast (c : Ctx) (M : M4.Mech) (θ : Theta) (k : Pos) :
    P.Pass (mainModel K) c (castM M) θ k = ((M4.Pass c M θ k : ℚ) : K) := by
  simp [P.Pass, M4.Pass, Drop_cast]

theorem Ps_cast (c : Ctx) (s : Bits) : P.Ps (mainModel K) c s = ((M4.Ps c s : ℚ) : K) := by
  simp [P.Ps, M4.Ps, P1_cast]

theorem Gain_cast (c : Ctx) (M : M4.Mech) (s : Bits) (a : Pos) (r : Bits) :
    P.Gain (mainModel K) c (castM M) s a r = ((M4.Gain c M s a r : ℚ) : K) := by
  simp [P.Gain, M4.Gain, D_cast, P1_cast]

theorem maxErr_cast (Φ : Finset Ctx) (M : M4.Mech) :
    P.MaxErr (mainModel K) Φ (castM M) = ((M4.MaxErr Φ M : ℚ) : K) := by
  unfold P.MaxErr M4.MaxErr
  by_cases h : Φ.Nonempty
  · rw [dif_pos h, dif_pos h, Finset.apply_sup'_eq_sup'_comp h (fun q : ℚ => (q : K))
      (fun a b => Rat.cast_max a b)]
    simp [Err_cast]
  · rw [dif_neg h, dif_neg h]; simp

theorem feasibleC_cast {k : Cls} {Φ Ψ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {M : M4.Mech}
    (h : M4.FeasibleC k Φ Ψ ε δ M) :
    P.FeasibleC (mainModel K) k Φ Ψ (ε : K) (δ.map (fun q : ℚ => (q : K))) (castM M) := by
  obtain ⟨⟨hV, hF, hI⟩, hfix⟩ := h
  refine ⟨⟨⟨fun r d => ?_, fun r c b d => ?_, fun r => ?_, fun r c => ?_, fun h0 r c b d => ?_⟩,
    fun c hc => ?_, fun c hc d hd => ?_⟩, fun hk r r' c => ?_⟩
  · exact Rat.cast_nonneg.mpr (hV.x_nonneg r d)
  · exact Rat.cast_nonneg.mpr (hV.y_nonneg r c b d)
  · have := hV.norm r; simp only [castM]; exact_mod_cast this
  · have := hV.cons r c; simp only [castM]; exact_mod_cast this
  · simp [castM, hV.zero h0 r c b d]
  · intro θ k θ' k' hk
    rw [Pass_cast, Pass_cast, ← Rat.cast_sub, ← Rat.cast_abs]
    exact_mod_cast hF c hc θ k θ' k' hk
  · cases δ with
    | none => cases hd
    | some q =>
      simp only [Option.map_some, Option.some.injEq] at hd
      subst hd
      intro s r' a
      have := hI c hc q rfl s r' a
      rw [Gain_cast, Ps_cast]
      exact ⟨by exact_mod_cast this.1, by exact_mod_cast this.2⟩
  · have := hfix hk r r' c; simp only [castM]; exact_mod_cast this

/-! ## Certificates -/

def castRows (rows : List (Row × ℚ)) : List (Row × K) := rows.map fun p => (p.1, (p.2 : K))

theorem rowVal_cast (row : Row) (Z : Idx → ℚ) :
    P.rowVal (mainModel K) row (fun j => ((Z j : ℚ) : K)) = ((M4.rowVal row Z : ℚ) : K) := by
  cases row <;> simp [P.rowVal, M4.rowVal, P.DropZ, M4.DropZ, P.GainZ, M4.GainZ, P1_cast]

theorem bas_cast (k : Idx) : (P.bas k : Idx → K) = fun j => ((M4.bas k j : ℚ) : K) := by
  funext j; simp only [P.bas, M4.bas]; split_ifs <;> simp

theorem Psi_cast (rows : List (Row × ℚ)) (k : Idx) :
    P.Psi (mainModel K) (castRows rows) (P.bas k) = ((M4.Psi rows (M4.bas k) : ℚ) : K) := by
  rw [bas_cast]
  induction rows with
  | nil => simp [P.Psi, M4.Psi, castRows]
  | cons p rows ih =>
    simp only [P.Psi, M4.Psi, castRows, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih, rowVal_cast]; push_cast; ring

theorem rowRhs_cast (ε δ : ℚ) (row : Row) :
    P.rowRhs (mainModel K) (ε : K) (δ : K) row = ((M4.rowRhs ε δ row : ℚ) : K) := by
  cases row <;> simp [P.rowRhs, M4.rowRhs, Ps_cast]

theorem certK_of_certOK2 {k : Cls} {Φ Ψ : Finset Ctx} {ε : ℚ} {δ : Option ℚ}
    {rows : List (Row × ℚ)} {W : Theta → Pos → Fin 16 → ℚ} {vN : Fin 16 → ℚ}
    {vC vF : Fin 16 → Pos → ℚ} {val : ℚ} (h : CertOK2 k Φ Ψ ε δ rows W vN vC vF val) :
    P.CertK (mainModel K) k Φ Ψ (ε : K) (δ.map (fun q : ℚ => (q : K))) (castRows rows)
      (fun θ a i => (W θ a i : K)) (fun i => (vN i : K)) (fun i c => (vC i c : K))
      (fun i c => (vF i c : K)) (val : K) := by
  obtain ⟨hrows, hW, hA, hx, hy, hF0, hz, hval⟩ := h
  have hsome : (δ.map (fun q : ℚ => (q : K))).isSome = δ.isSome := by cases δ <;> rfl
  have hget : (δ.map (fun q : ℚ => (q : K))).getD 0 = ((δ.getD 0 : ℚ) : K) := by
    cases δ <;> simp
  refine ⟨fun p hp => ?_, fun θ a i => ?_, fun x => ?_, fun i a => ?_, ?_, fun c => ?_, ?_, ?_⟩
  · simp only [castRows, List.mem_map] at hp
    obtain ⟨q, hq, rfl⟩ := hp
    rw [hsome]
    exact ⟨Rat.cast_nonpos.mpr (hrows q hq).1, (hrows q hq).2⟩
  · rw [Psi_cast, hW]
  · rw [Psi_cast, hA]; split_ifs <;> simp
  · show ∑ θ, (W θ a i : K) + (vN i : K) ≤ 0
    exact_mod_cast hx i a
  · rcases hy with h | h
    · exact Or.inl h
    · refine Or.inr fun i c b a => ?_
      have := h i c b a
      simp only [Pb_cast]
      cases b <;> simp only [if_true, Bool.false_eq_true, if_false] at this ⊢ <;>
        exact_mod_cast this
  · show ∑ i, (vF i c : K) = 0
    exact_mod_cast hF0 c
  · rcases hz with h | h
    · exact Or.inl h
    · exact Or.inr fun i c => by simp [h i c]
  · rw [hval, hget]
    push_cast
    congr 1
    simp only [castRows, List.map_map]
    congr 1
    apply List.map_congr_left
    intro p _
    simp [rowRhs_cast]

/-- every optimal value certified over `ℚ` is the optimal value over `K` -/
theorem isLeastK {k : Cls} {Φ Ψ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {v : ℚ}
    (ach : ∃ M, M4.FeasibleC k Φ Ψ ε δ M ∧ M4.MaxErr Φ M = v)
    {rows : List (Row × ℚ)} {W : Theta → Pos → Fin 16 → ℚ} {vN : Fin 16 → ℚ}
    {vC vF : Fin 16 → Pos → ℚ} (h : CertOK2 k Φ Ψ ε δ rows W vN vC vF v) :
    IsLeast (P.AttainC (mainModel K) k Φ Ψ (ε : K) (δ.map (fun q : ℚ => (q : K)))) (v : K) := by
  obtain ⟨M, hM, hv⟩ := ach
  refine ⟨⟨castM M, feasibleC_cast hM, by rw [maxErr_cast, hv]⟩, ?_⟩
  rintro _ ⟨M', hM', rfl⟩
  exact P.lower_of_certK _ _ _ _ _ _ _ _ _ _ _ _ (certK_of_certOK2 h) M' hM'

/-! ## Old-style certificates are `CertOK2` certificates -/

theorem rowOK2_of_rowOK {Φ : Finset Ctx} {hasI : Bool} {r : Row} (h : rowOK Φ hasI r) :
    rowOK2 Φ Φ hasI r := by
  cases r <;> exact h

theorem certOK2_of_certOK_r0 {Φ ε δ rows W vN vC val}
    (h : CertOK Φ ε δ 0 rows W vN vC val) : CertOK2 .r0 Φ Φ ε δ rows W vN vC 0 val :=
  ⟨fun p hp => ⟨(h.1 p hp).1, rowOK2_of_rowOK (h.1 p hp).2⟩, h.2.1, h.2.2.1, h.2.2.2.1,
   Or.inl rfl, fun c => by simp, Or.inr fun _ _ => rfl, h.2.2.2.2.2⟩

theorem certOK2_of_certOK_general {Φ ε δ rows W vN vC val}
    (h : CertOK Φ ε δ 1 rows W vN vC val) : CertOK2 .general Φ Φ ε δ rows W vN vC 0 val :=
  ⟨fun p hp => ⟨(h.1 p hp).1, rowOK2_of_rowOK (h.1 p hp).2⟩, h.2.1, h.2.2.1, h.2.2.2.1,
   Or.inr fun i c b a => by
     rcases h.2.2.2.2.1 with h0 | hy
     · cases h0
     · simpa using hy i c b a,
   fun c => by simp, Or.inr fun _ _ => rfl, h.2.2.2.2.2⟩

theorem certOK2_of_certOKF {Φ ε δ rows W vN vC vF val}
    (h : CertOKF Φ ε δ rows W vN vC vF val) : CertOK2 .fixed Φ Φ ε δ rows W vN vC vF val :=
  ⟨fun p hp => ⟨(h.1 p hp).1, rowOK2_of_rowOK (h.1 p hp).2⟩, h.2.1, h.2.2.1, h.2.2.2.1,
   Or.inr h.2.2.2.2.1, h.2.2.2.2.2.1, Or.inl rfl, h.2.2.2.2.2.2⟩

end M4.T
