import M4.Cert.F10Data

set_option Elab.async false

namespace M4.F10

theorem tX : ∀ i d, 0 ≤ xt i d := by decide +kernel
theorem tY : ∀ i c b d, 0 ≤ yt i c b d := by decide +kernel
theorem tN : ∀ i, ∑ d, xt i d + ∑ c, ∑ d, yt i c false d = 1 := by decide +kernel
theorem tFix : ∀ i c, ∑ d, yt i c false d = ∑ d, yt 0 c false d := by decide +kernel
theorem tC : ∀ i c, ∑ d, yt i c false d = ∑ d, yt i c true d := by decide +kernel

theorem tF_0_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .none 0 k - Passt xt yt .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .none 1 k - Passt xt yt .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .none 2 k - Passt xt yt .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_0_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .none 3 k - Passt xt yt .none θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 0 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 1 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 2 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 3 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tablesOK : TablesOK xt yt {Ctx.none, Ctx.contrast} (1/10) none 1 :=
  ⟨tX, tY, tN, tC, fun h => absurd h (by decide),
    forall_mem_pair (P := fun c => _)
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |Passt xt yt .none θ k - Passt xt yt .none θ' k'| ≤ 1/10) tF_0_0 tF_0_1 tF_0_2 tF_0_3),
      trivial⟩
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |Passt xt yt .contrast θ k - Passt xt yt .contrast θ' k'| ≤ 1/10) tF_1_0 tF_1_1 tF_1_2 tF_1_3),
      trivial⟩⟩

theorem errt : max (Errt xt yt .none) (Errt xt yt .contrast) = (403/1024 : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated mechanism is report-independent, feasible and has worst-case error `403/1024`. -/
theorem achieve : ∃ M, FeasibleF {Ctx.none, Ctx.contrast} (1/10) none M ∧ MaxErr {Ctx.none, Ctx.contrast} M = (403/1024 : ℚ) :=
  ⟨ofTables xt yt, ⟨feasible_of_tables xt yt _ _ _ _ tablesOK, fixedRR_ofTables xt yt tFix⟩, by
    rw [maxErr_pair, Err_ofTables, Err_ofTables]; exact errt⟩

end M4.F10
