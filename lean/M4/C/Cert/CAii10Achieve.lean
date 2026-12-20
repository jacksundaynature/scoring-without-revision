import M4.C.Cert.CAii10Data

set_option Elab.async false

namespace M4.C.CAii10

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

theorem tF_1_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 0 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 1 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 2 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |PassT T .contrast 3 k - PassT T .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tT : ∀ c θ a i, Dt (1/4) xt y1t y2t c θ a i = T c θ a i :=
  forall_ctx (fun c => ∀ θ a i, Dt (1/4) xt y1t y2t c θ a i = T c θ a i)
    (forall_fin4 (fun θ => ∀ a i, Dt (1/4) xt y1t y2t .none θ a i = T .none θ a i) tT_0_0 tT_0_1 tT_0_2 tT_0_3)
    (forall_fin4 (fun θ => ∀ a i, Dt (1/4) xt y1t y2t .contrast θ a i = T .contrast θ a i) tT_1_0 tT_1_1 tT_1_2 tT_1_3)

theorem errt : max (ErrT T .none) (ErrT T .contrast) = (1333/4096 : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated M4c mechanism is feasible and has worst-case error `1333/4096`. -/
theorem achieve : ∃ M, Feasible (1/4) {Ctx.none, Ctx.contrast} (1/10) none M ∧ MaxErr (1/4) {Ctx.none, Ctx.contrast} M = (1333/4096 : ℚ) :=
  ⟨ofTables xt y1t y2t, feasible_of_tables _ _ _ tT tX tY1 tY2 tN tC1 tC2
    (forall_mem_pair (P := fun c => _)
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |PassT T .none θ k - PassT T .none θ' k'| ≤ 1/10) tF_0_0 tF_0_1 tF_0_2 tF_0_3),
      trivial⟩
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |PassT T .contrast θ k - PassT T .contrast θ' k'| ≤ 1/10) tF_1_0 tF_1_1 tF_1_2 tF_1_3),
      trivial⟩), by
    rw [maxErr_pair, Err_ofTables tT, Err_ofTables tT]; exact errt⟩

end M4.C.CAii10
