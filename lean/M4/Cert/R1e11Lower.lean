import M4.Cert.R1e11Data

set_option Elab.async false

namespace M4.R1e11

theorem cRows : ∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK {Ctx.none, Ctx.contrast} true p.1 := by decide +kernel

theorem cW_0_0 : ∀ i, Psi rows (bas (.inl (0, 0, i))) = W 0 0 i := by decide +kernel

theorem cW_0_1 : ∀ i, Psi rows (bas (.inl (0, 1, i))) = W 0 1 i := by decide +kernel

theorem cW_0_2 : ∀ i, Psi rows (bas (.inl (0, 2, i))) = W 0 2 i := by decide +kernel

theorem cW_0_3 : ∀ i, Psi rows (bas (.inl (0, 3, i))) = W 0 3 i := by decide +kernel

theorem cW_1_0 : ∀ i, Psi rows (bas (.inl (1, 0, i))) = W 1 0 i := by decide +kernel

theorem cW_1_1 : ∀ i, Psi rows (bas (.inl (1, 1, i))) = W 1 1 i := by decide +kernel

theorem cW_1_2 : ∀ i, Psi rows (bas (.inl (1, 2, i))) = W 1 2 i := by decide +kernel

theorem cW_1_3 : ∀ i, Psi rows (bas (.inl (1, 3, i))) = W 1 3 i := by decide +kernel

theorem cW_2_0 : ∀ i, Psi rows (bas (.inl (2, 0, i))) = W 2 0 i := by decide +kernel

theorem cW_2_1 : ∀ i, Psi rows (bas (.inl (2, 1, i))) = W 2 1 i := by decide +kernel

theorem cW_2_2 : ∀ i, Psi rows (bas (.inl (2, 2, i))) = W 2 2 i := by decide +kernel

theorem cW_2_3 : ∀ i, Psi rows (bas (.inl (2, 3, i))) = W 2 3 i := by decide +kernel

theorem cW_3_0 : ∀ i, Psi rows (bas (.inl (3, 0, i))) = W 3 0 i := by decide +kernel

theorem cW_3_1 : ∀ i, Psi rows (bas (.inl (3, 1, i))) = W 3 1 i := by decide +kernel

theorem cW_3_2 : ∀ i, Psi rows (bas (.inl (3, 2, i))) = W 3 2 i := by decide +kernel

theorem cW_3_3 : ∀ i, Psi rows (bas (.inl (3, 3, i))) = W 3 3 i := by decide +kernel

theorem cAux : ∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0 := by decide +kernel

theorem cx : ∀ i a, ∑ θ, W θ a i + vN i ≤ 0 := by decide +kernel

theorem cy : ∀ i c b a, ∑ θ, W θ a i * Pb θ c b + (if b then -vC i c else vN i + vC i c) ≤ 0 := by
  decide +kernel

theorem cVal : val = (rows.map fun p => p.2 * rowRhs (1/10) (Option.getD (some (1/4)) 0) p.1).sum + ∑ i, vN i := by
  decide +kernel

theorem certOK : CertOK {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1 rows W vN vC val :=
  ⟨cRows,
   forall_fin4 (fun θ => ∀ a i, Psi rows (bas (.inl (θ, a, i))) = W θ a i)
     (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (0, a, i))) = W 0 a i) cW_0_0 cW_0_1 cW_0_2 cW_0_3)
     (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (1, a, i))) = W 1 a i) cW_1_0 cW_1_1 cW_1_2 cW_1_3)
     (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (2, a, i))) = W 2 a i) cW_2_0 cW_2_1 cW_2_2 cW_2_3)
     (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (3, a, i))) = W 3 a i) cW_3_0 cW_3_1 cW_3_2 cW_3_3),
   cAux, cx, Or.inr cy, cVal⟩

/-- Lower bound (weak duality with the dual certificate): every feasible mechanism has
worst-case error at least `90442011295760902586273/165898096415751904632320`. -/
theorem lower : ∀ M, Feasible {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1 M → (90442011295760902586273/165898096415751904632320 : ℚ) ≤ MaxErr {Ctx.none, Ctx.contrast} M :=
  lower_of_cert _ _ _ _ rows W vN vC _ certOK

end M4.R1e11
