import M4.C.Cert.CAii11Data

set_option Elab.async false

namespace M4.C.CAii11

theorem tX : ∀ i d, 0 ≤ xt i d := by decide +kernel
theorem tY1 : ∀ i c b d, 0 ≤ y1t i c b d := by decide +kernel
theorem tY2_0 : ∀ c b c2 b2 d, 0 ≤ y2t 0 c b c2 b2 d := by decide +kernel
theorem tY2_1 : ∀ c b c2 b2 d, 0 ≤ y2t 1 c b c2 b2 d := by decide +kernel
theorem tY2_2 : ∀ c b c2 b2 d, 0 ≤ y2t 2 c b c2 b2 d := by decide +kernel
theorem tY2_3 : ∀ c b c2 b2 d, 0 ≤ y2t 3 c b c2 b2 d := by decide +kernel
theorem tY2_4 : ∀ c b c2 b2 d, 0 ≤ y2t 4 c b c2 b2 d := by decide +kernel
theorem tY2_5 : ∀ c b c2 b2 d, 0 ≤ y2t 5 c b c2 b2 d := by decide +kernel
theorem tY2_6 : ∀ c b c2 b2 d, 0 ≤ y2t 6 c b c2 b2 d := by decide +kernel
theorem tY2_7 : ∀ c b c2 b2 d, 0 ≤ y2t 7 c b c2 b2 d := by decide +kernel
theorem tY2_8 : ∀ c b c2 b2 d, 0 ≤ y2t 8 c b c2 b2 d := by decide +kernel
theorem tY2_9 : ∀ c b c2 b2 d, 0 ≤ y2t 9 c b c2 b2 d := by decide +kernel
theorem tY2_10 : ∀ c b c2 b2 d, 0 ≤ y2t 10 c b c2 b2 d := by decide +kernel
theorem tY2_11 : ∀ c b c2 b2 d, 0 ≤ y2t 11 c b c2 b2 d := by decide +kernel
theorem tY2_12 : ∀ c b c2 b2 d, 0 ≤ y2t 12 c b c2 b2 d := by decide +kernel
theorem tY2_13 : ∀ c b c2 b2 d, 0 ≤ y2t 13 c b c2 b2 d := by decide +kernel
theorem tY2_14 : ∀ c b c2 b2 d, 0 ≤ y2t 14 c b c2 b2 d := by decide +kernel
theorem tY2_15 : ∀ c b c2 b2 d, 0 ≤ y2t 15 c b c2 b2 d := by decide +kernel
theorem tY2 : ∀ i c b c2 b2 d, 0 ≤ y2t i c b c2 b2 d :=
  forall_fin16 (fun i => ∀ c b c2 b2 d, 0 ≤ y2t i c b c2 b2 d) tY2_0 tY2_1 tY2_2 tY2_3 tY2_4 tY2_5 tY2_6 tY2_7 tY2_8 tY2_9 tY2_10 tY2_11 tY2_12 tY2_13 tY2_14 tY2_15
theorem tN : ∀ i, ∑ d, xt i d + ∑ c, br1t y1t y2t i c false = 1 := by decide +kernel
theorem tC1 : ∀ i c, br1t y1t y2t i c false = br1t y1t y2t i c true := by decide +kernel
theorem tC2 : ∀ i c b c2, ∑ d, y2t i c b c2 false d = ∑ d, y2t i c b c2 true d := by decide +kernel

theorem tT_0_0 : ∀ a i, Dt (1/4) xt y1t y2t .none 0 a i = T .none 0 a i := by
  decide +kernel

theorem tT_0_1 : ∀ a i, Dt (1/4) xt y1t y2t .none 1 a i = T .none 1 a i := by
  decide +kernel

theorem tT_0_2 : ∀ a i, Dt (1/4) xt y1t y2t .none 2 a i = T .none 2 a i := by
  decide +kernel

theorem tT_0_3 : ∀ a i, Dt (1/4) xt y1t y2t .none 3 a i = T .none 3 a i := by
  decide +kernel

theorem tT_1_0 : ∀ a i, Dt (1/4) xt y1t y2t .contrast 0 a i = T .contrast 0 a i := by
  decide +kernel

theorem tT_1_1 : ∀ a i, Dt (1/4) xt y1t y2t .contrast 1 a i = T .contrast 1 a i := by
  decide +kernel

theorem tT_1_2 : ∀ a i, Dt (1/4) xt y1t y2t .contrast 2 a i = T .contrast 2 a i := by
  decide +kernel

theorem tT_1_3 : ∀ a i, Dt (1/4) xt y1t y2t .contrast 3 a i = T .contrast 3 a i := by
  decide +kernel

theorem tF_0_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |PassT T .none 0 k - PassT T .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |PassT T .none 1 k - PassT T .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |PassT T .none 2 k - PassT T .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |PassT T .none 3 k - PassT T .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tI_0_0 : ∀ r a, GainT T .none 0 a r ≤ 1/4 * Ps .none (toBits 0) ∧
    -GainT T .none 0 a r ≤ 1/4 * Ps .none (toBits 0) := by decide +kernel

theorem tI_0_1 : ∀ r a, GainT T .none 1 a r ≤ 1/4 * Ps .none (toBits 1) ∧
    -GainT T .none 1 a r ≤ 1/4 * Ps .none (toBits 1) := by decide +kernel

theorem tI_0_2 : ∀ r a, GainT T .none 2 a r ≤ 1/4 * Ps .none (toBits 2) ∧
    -GainT T .none 2 a r ≤ 1/4 * Ps .none (toBits 2) := by decide +kernel

theorem tI_0_3 : ∀ r a, GainT T .none 3 a r ≤ 1/4 * Ps .none (toBits 3) ∧
    -GainT T .none 3 a r ≤ 1/4 * Ps .none (toBits 3) := by decide +kernel

theorem tI_0_4 : ∀ r a, GainT T .none 4 a r ≤ 1/4 * Ps .none (toBits 4) ∧
    -GainT T .none 4 a r ≤ 1/4 * Ps .none (toBits 4) := by decide +kernel

theorem tI_0_5 : ∀ r a, GainT T .none 5 a r ≤ 1/4 * Ps .none (toBits 5) ∧
    -GainT T .none 5 a r ≤ 1/4 * Ps .none (toBits 5) := by decide +kernel

theorem tI_0_6 : ∀ r a, GainT T .none 6 a r ≤ 1/4 * Ps .none (toBits 6) ∧
    -GainT T .none 6 a r ≤ 1/4 * Ps .none (toBits 6) := by decide +kernel

theorem tI_0_7 : ∀ r a, GainT T .none 7 a r ≤ 1/4 * Ps .none (toBits 7) ∧
    -GainT T .none 7 a r ≤ 1/4 * Ps .none (toBits 7) := by decide +kernel

theorem tI_0_8 : ∀ r a, GainT T .none 8 a r ≤ 1/4 * Ps .none (toBits 8) ∧
    -GainT T .none 8 a r ≤ 1/4 * Ps .none (toBits 8) := by decide +kernel

theorem tI_0_9 : ∀ r a, GainT T .none 9 a r ≤ 1/4 * Ps .none (toBits 9) ∧
    -GainT T .none 9 a r ≤ 1/4 * Ps .none (toBits 9) := by decide +kernel

theorem tI_0_10 : ∀ r a, GainT T .none 10 a r ≤ 1/4 * Ps .none (toBits 10) ∧
    -GainT T .none 10 a r ≤ 1/4 * Ps .none (toBits 10) := by decide +kernel

theorem tI_0_11 : ∀ r a, GainT T .none 11 a r ≤ 1/4 * Ps .none (toBits 11) ∧
    -GainT T .none 11 a r ≤ 1/4 * Ps .none (toBits 11) := by decide +kernel

theorem tI_0_12 : ∀ r a, GainT T .none 12 a r ≤ 1/4 * Ps .none (toBits 12) ∧
    -GainT T .none 12 a r ≤ 1/4 * Ps .none (toBits 12) := by decide +kernel

theorem tI_0_13 : ∀ r a, GainT T .none 13 a r ≤ 1/4 * Ps .none (toBits 13) ∧
    -GainT T .none 13 a r ≤ 1/4 * Ps .none (toBits 13) := by decide +kernel

theorem tI_0_14 : ∀ r a, GainT T .none 14 a r ≤ 1/4 * Ps .none (toBits 14) ∧
    -GainT T .none 14 a r ≤ 1/4 * Ps .none (toBits 14) := by decide +kernel

theorem tI_0_15 : ∀ r a, GainT T .none 15 a r ≤ 1/4 * Ps .none (toBits 15) ∧
    -GainT T .none 15 a r ≤ 1/4 * Ps .none (toBits 15) := by decide +kernel

theorem tF_1_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 0 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 1 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 2 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 3 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tI_1_0 : ∀ r a, GainT T .contrast 0 a r ≤ 1/4 * Ps .contrast (toBits 0) ∧
    -GainT T .contrast 0 a r ≤ 1/4 * Ps .contrast (toBits 0) := by decide +kernel

theorem tI_1_1 : ∀ r a, GainT T .contrast 1 a r ≤ 1/4 * Ps .contrast (toBits 1) ∧
    -GainT T .contrast 1 a r ≤ 1/4 * Ps .contrast (toBits 1) := by decide +kernel

theorem tI_1_2 : ∀ r a, GainT T .contrast 2 a r ≤ 1/4 * Ps .contrast (toBits 2) ∧
    -GainT T .contrast 2 a r ≤ 1/4 * Ps .contrast (toBits 2) := by decide +kernel

theorem tI_1_3 : ∀ r a, GainT T .contrast 3 a r ≤ 1/4 * Ps .contrast (toBits 3) ∧
    -GainT T .contrast 3 a r ≤ 1/4 * Ps .contrast (toBits 3) := by decide +kernel

theorem tI_1_4 : ∀ r a, GainT T .contrast 4 a r ≤ 1/4 * Ps .contrast (toBits 4) ∧
    -GainT T .contrast 4 a r ≤ 1/4 * Ps .contrast (toBits 4) := by decide +kernel

theorem tI_1_5 : ∀ r a, GainT T .contrast 5 a r ≤ 1/4 * Ps .contrast (toBits 5) ∧
    -GainT T .contrast 5 a r ≤ 1/4 * Ps .contrast (toBits 5) := by decide +kernel

theorem tI_1_6 : ∀ r a, GainT T .contrast 6 a r ≤ 1/4 * Ps .contrast (toBits 6) ∧
    -GainT T .contrast 6 a r ≤ 1/4 * Ps .contrast (toBits 6) := by decide +kernel

theorem tI_1_7 : ∀ r a, GainT T .contrast 7 a r ≤ 1/4 * Ps .contrast (toBits 7) ∧
    -GainT T .contrast 7 a r ≤ 1/4 * Ps .contrast (toBits 7) := by decide +kernel

theorem tI_1_8 : ∀ r a, GainT T .contrast 8 a r ≤ 1/4 * Ps .contrast (toBits 8) ∧
    -GainT T .contrast 8 a r ≤ 1/4 * Ps .contrast (toBits 8) := by decide +kernel

theorem tI_1_9 : ∀ r a, GainT T .contrast 9 a r ≤ 1/4 * Ps .contrast (toBits 9) ∧
    -GainT T .contrast 9 a r ≤ 1/4 * Ps .contrast (toBits 9) := by decide +kernel

theorem tI_1_10 : ∀ r a, GainT T .contrast 10 a r ≤ 1/4 * Ps .contrast (toBits 10) ∧
    -GainT T .contrast 10 a r ≤ 1/4 * Ps .contrast (toBits 10) := by decide +kernel

theorem tI_1_11 : ∀ r a, GainT T .contrast 11 a r ≤ 1/4 * Ps .contrast (toBits 11) ∧
    -GainT T .contrast 11 a r ≤ 1/4 * Ps .contrast (toBits 11) := by decide +kernel

theorem tI_1_12 : ∀ r a, GainT T .contrast 12 a r ≤ 1/4 * Ps .contrast (toBits 12) ∧
    -GainT T .contrast 12 a r ≤ 1/4 * Ps .contrast (toBits 12) := by decide +kernel

theorem tI_1_13 : ∀ r a, GainT T .contrast 13 a r ≤ 1/4 * Ps .contrast (toBits 13) ∧
    -GainT T .contrast 13 a r ≤ 1/4 * Ps .contrast (toBits 13) := by decide +kernel

theorem tI_1_14 : ∀ r a, GainT T .contrast 14 a r ≤ 1/4 * Ps .contrast (toBits 14) ∧
    -GainT T .contrast 14 a r ≤ 1/4 * Ps .contrast (toBits 14) := by decide +kernel

theorem tI_1_15 : ∀ r a, GainT T .contrast 15 a r ≤ 1/4 * Ps .contrast (toBits 15) ∧
    -GainT T .contrast 15 a r ≤ 1/4 * Ps .contrast (toBits 15) := by decide +kernel

theorem tT : ∀ c θ a i, Dt (1/4) xt y1t y2t c θ a i = T c θ a i :=
  forall_ctx (fun c => ∀ θ a i, Dt (1/4) xt y1t y2t c θ a i = T c θ a i)
    (forall_fin4 (fun θ => ∀ a i, Dt (1/4) xt y1t y2t .none θ a i = T .none θ a i) tT_0_0 tT_0_1 tT_0_2 tT_0_3)
    (forall_fin4 (fun θ => ∀ a i, Dt (1/4) xt y1t y2t .contrast θ a i = T .contrast θ a i) tT_1_0 tT_1_1 tT_1_2 tT_1_3)

theorem errt : max (ErrT T .none) (ErrT T .contrast) = (157823284515963616041303585727/364686882375745010464029081600 : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated M4c mechanism is feasible and has worst-case error `157823284515963616041303585727/364686882375745010464029081600`. -/
theorem achieve : ∃ M, Feasible (1/4) {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) M ∧ MaxErr (1/4) {Ctx.none, Ctx.contrast} M = (157823284515963616041303585727/364686882375745010464029081600 : ℚ) :=
  ⟨ofTables xt y1t y2t, feasible_of_tables _ _ _ tT tX tY1 tY2 tN tC1 tC2
    (forall_mem_pair (P := fun c => _)
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |PassT T .none θ k - PassT T .none θ' k'| ≤ 1/10) tF_0_0 tF_0_1 tF_0_2 tF_0_3),
      (forall_fin16 (fun s => ∀ r a, GainT T .none s a r ≤ 1/4 * Ps .none (toBits s) ∧ -GainT T .none s a r ≤ 1/4 * Ps .none (toBits s)) tI_0_0 tI_0_1 tI_0_2 tI_0_3 tI_0_4 tI_0_5 tI_0_6 tI_0_7 tI_0_8 tI_0_9 tI_0_10 tI_0_11 tI_0_12 tI_0_13 tI_0_14 tI_0_15)⟩
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |PassT T .contrast θ k - PassT T .contrast θ' k'| ≤ 1/10) tF_1_0 tF_1_1 tF_1_2 tF_1_3),
      (forall_fin16 (fun s => ∀ r a, GainT T .contrast s a r ≤ 1/4 * Ps .contrast (toBits s) ∧ -GainT T .contrast s a r ≤ 1/4 * Ps .contrast (toBits s)) tI_1_0 tI_1_1 tI_1_2 tI_1_3 tI_1_4 tI_1_5 tI_1_6 tI_1_7 tI_1_8 tI_1_9 tI_1_10 tI_1_11 tI_1_12 tI_1_13 tI_1_14 tI_1_15)⟩), by
    rw [maxErr_pair, Err_ofTables tT, Err_ofTables tT]; exact errt⟩

end M4.C.CAii11
