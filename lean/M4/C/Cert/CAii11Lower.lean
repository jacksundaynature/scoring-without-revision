import M4.C.Cert.CAii11Data

set_option Elab.async false

namespace M4.C.CAii11

theorem cRows : ∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK {Ctx.none, Ctx.contrast} true p.1 := by decide +kernel

theorem cW_0_0_0 : ∀ i, Psi rows (bas (.inl (.none, 0, 0, i))) = W .none 0 0 i := by decide +kernel
theorem cW_0_0_1 : ∀ i, Psi rows (bas (.inl (.none, 0, 1, i))) = W .none 0 1 i := by decide +kernel
theorem cW_0_0_2 : ∀ i, Psi rows (bas (.inl (.none, 0, 2, i))) = W .none 0 2 i := by decide +kernel
theorem cW_0_0_3 : ∀ i, Psi rows (bas (.inl (.none, 0, 3, i))) = W .none 0 3 i := by decide +kernel
theorem cW_0_1_0 : ∀ i, Psi rows (bas (.inl (.none, 1, 0, i))) = W .none 1 0 i := by decide +kernel
theorem cW_0_1_1 : ∀ i, Psi rows (bas (.inl (.none, 1, 1, i))) = W .none 1 1 i := by decide +kernel
theorem cW_0_1_2 : ∀ i, Psi rows (bas (.inl (.none, 1, 2, i))) = W .none 1 2 i := by decide +kernel
theorem cW_0_1_3 : ∀ i, Psi rows (bas (.inl (.none, 1, 3, i))) = W .none 1 3 i := by decide +kernel
theorem cW_0_2_0 : ∀ i, Psi rows (bas (.inl (.none, 2, 0, i))) = W .none 2 0 i := by decide +kernel
theorem cW_0_2_1 : ∀ i, Psi rows (bas (.inl (.none, 2, 1, i))) = W .none 2 1 i := by decide +kernel
theorem cW_0_2_2 : ∀ i, Psi rows (bas (.inl (.none, 2, 2, i))) = W .none 2 2 i := by decide +kernel
theorem cW_0_2_3 : ∀ i, Psi rows (bas (.inl (.none, 2, 3, i))) = W .none 2 3 i := by decide +kernel
theorem cW_0_3_0 : ∀ i, Psi rows (bas (.inl (.none, 3, 0, i))) = W .none 3 0 i := by decide +kernel
theorem cW_0_3_1 : ∀ i, Psi rows (bas (.inl (.none, 3, 1, i))) = W .none 3 1 i := by decide +kernel
theorem cW_0_3_2 : ∀ i, Psi rows (bas (.inl (.none, 3, 2, i))) = W .none 3 2 i := by decide +kernel
theorem cW_0_3_3 : ∀ i, Psi rows (bas (.inl (.none, 3, 3, i))) = W .none 3 3 i := by decide +kernel
theorem cW_1_0_0 : ∀ i, Psi rows (bas (.inl (.contrast, 0, 0, i))) = W .contrast 0 0 i := by decide +kernel
theorem cW_1_0_1 : ∀ i, Psi rows (bas (.inl (.contrast, 0, 1, i))) = W .contrast 0 1 i := by decide +kernel
theorem cW_1_0_2 : ∀ i, Psi rows (bas (.inl (.contrast, 0, 2, i))) = W .contrast 0 2 i := by decide +kernel
theorem cW_1_0_3 : ∀ i, Psi rows (bas (.inl (.contrast, 0, 3, i))) = W .contrast 0 3 i := by decide +kernel
theorem cW_1_1_0 : ∀ i, Psi rows (bas (.inl (.contrast, 1, 0, i))) = W .contrast 1 0 i := by decide +kernel
theorem cW_1_1_1 : ∀ i, Psi rows (bas (.inl (.contrast, 1, 1, i))) = W .contrast 1 1 i := by decide +kernel
theorem cW_1_1_2 : ∀ i, Psi rows (bas (.inl (.contrast, 1, 2, i))) = W .contrast 1 2 i := by decide +kernel
theorem cW_1_1_3 : ∀ i, Psi rows (bas (.inl (.contrast, 1, 3, i))) = W .contrast 1 3 i := by decide +kernel
theorem cW_1_2_0 : ∀ i, Psi rows (bas (.inl (.contrast, 2, 0, i))) = W .contrast 2 0 i := by decide +kernel
theorem cW_1_2_1 : ∀ i, Psi rows (bas (.inl (.contrast, 2, 1, i))) = W .contrast 2 1 i := by decide +kernel
theorem cW_1_2_2 : ∀ i, Psi rows (bas (.inl (.contrast, 2, 2, i))) = W .contrast 2 2 i := by decide +kernel
theorem cW_1_2_3 : ∀ i, Psi rows (bas (.inl (.contrast, 2, 3, i))) = W .contrast 2 3 i := by decide +kernel
theorem cW_1_3_0 : ∀ i, Psi rows (bas (.inl (.contrast, 3, 0, i))) = W .contrast 3 0 i := by decide +kernel
theorem cW_1_3_1 : ∀ i, Psi rows (bas (.inl (.contrast, 3, 1, i))) = W .contrast 3 1 i := by decide +kernel
theorem cW_1_3_2 : ∀ i, Psi rows (bas (.inl (.contrast, 3, 2, i))) = W .contrast 3 2 i := by decide +kernel
theorem cW_1_3_3 : ∀ i, Psi rows (bas (.inl (.contrast, 3, 3, i))) = W .contrast 3 3 i := by decide +kernel

theorem cW : ∀ c θ a i, Psi rows (bas (.inl (c, θ, a, i))) = W c θ a i :=
  forall_ctx (fun c => ∀ θ a i, Psi rows (bas (.inl (c, θ, a, i))) = W c θ a i)
    (forall_fin4 (fun θ => ∀ a i, Psi rows (bas (.inl (.none, θ, a, i))) = W .none θ a i)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.none, 0, a, i))) = W .none 0 a i) cW_0_0_0 cW_0_0_1 cW_0_0_2 cW_0_0_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.none, 1, a, i))) = W .none 1 a i) cW_0_1_0 cW_0_1_1 cW_0_1_2 cW_0_1_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.none, 2, a, i))) = W .none 2 a i) cW_0_2_0 cW_0_2_1 cW_0_2_2 cW_0_2_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.none, 3, a, i))) = W .none 3 a i) cW_0_3_0 cW_0_3_1 cW_0_3_2 cW_0_3_3))
    (forall_fin4 (fun θ => ∀ a i, Psi rows (bas (.inl (.contrast, θ, a, i))) = W .contrast θ a i)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.contrast, 0, a, i))) = W .contrast 0 a i) cW_1_0_0 cW_1_0_1 cW_1_0_2 cW_1_0_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.contrast, 1, a, i))) = W .contrast 1 a i) cW_1_1_0 cW_1_1_1 cW_1_1_2 cW_1_1_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.contrast, 2, a, i))) = W .contrast 2 a i) cW_1_2_0 cW_1_2_1 cW_1_2_2 cW_1_2_3)
      (forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl (.contrast, 3, a, i))) = W .contrast 3 a i) cW_1_3_0 cW_1_3_1 cW_1_3_2 cW_1_3_3))

theorem cAux : ∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0 := by decide +kernel

theorem cx : ∀ i a, ∑ ctx, ∑ θ, W ctx θ a i + vN i ≤ 0 := by decide +kernel

theorem cy1 : ∀ i a c b, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b ≤ 0 := by decide +kernel

theorem cy2_0 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 0 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 0 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_1 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 1 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 1 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_2 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 2 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 2 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_3 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 3 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 3 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_4 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 4 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 4 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_5 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 5 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 5 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_6 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 6 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 6 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_7 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 7 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 7 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_8 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 8 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 8 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_9 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 9 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 9 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_10 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 10 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 10 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_11 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 11 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 11 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_12 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 12 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 12 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_13 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 13 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 13 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_14 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 14 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 14 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2_15 : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a 15 * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 15 c b c2 b2 ≤ 0 := by decide +kernel

theorem cy2 : ∀ i a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 i c b c2 b2 ≤ 0 :=
  forall_fin16 (fun i => ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 (1/4) ctx θ c c2 b2
    + e2 vN vC1 vC2 i c b c2 b2 ≤ 0) cy2_0 cy2_1 cy2_2 cy2_3 cy2_4 cy2_5 cy2_6 cy2_7 cy2_8 cy2_9 cy2_10 cy2_11 cy2_12 cy2_13 cy2_14 cy2_15

theorem cVal : val = (rows.map fun p => p.2 * rowRhs (1/10) (Option.getD (some (1/4)) 0) p.1).sum + ∑ i, vN i := by
  decide +kernel

theorem certOK : CertOK (1/4) {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) rows W vN vC1 vC2 val :=
  ⟨cRows, cW, cAux, cx, cy1, cy2, cVal⟩

/-- Lower bound (weak duality): every feasible M4c mechanism has worst-case error at least
`157823284515963616041303585727/364686882375745010464029081600`. -/
theorem lower : ∀ M, Feasible (1/4) {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) M → (157823284515963616041303585727/364686882375745010464029081600 : ℚ) ≤ MaxErr (1/4) {Ctx.none, Ctx.contrast} M :=
  lower_of_cert _ _ _ _ rows W vN vC1 vC2 _ certOK

end M4.C.CAii11
