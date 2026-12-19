import M4.Cert.F00Data

set_option Elab.async false

namespace M4.F00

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

theorem tablesOK : TablesOK xt yt {Ctx.none} (1/10) none 1 :=
  ⟨tX, tY, tN, tC, fun h => absurd h (by decide),
    forall_mem_single (P := fun c => _) ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |Passt xt yt .none θ k - Passt xt yt .none θ' k'| ≤ 1/10) tF_0_0 tF_0_1 tF_0_2 tF_0_3),
      trivial⟩⟩

theorem errt : Errt xt yt .none = (403/1024 : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated mechanism is report-independent, feasible and has worst-case error `403/1024`. -/
theorem achieve : ∃ M, FeasibleF {Ctx.none} (1/10) none M ∧ MaxErr {Ctx.none} M = (403/1024 : ℚ) :=
  ⟨ofTables xt yt, ⟨feasible_of_tables xt yt _ _ _ _ tablesOK, fixedRR_ofTables xt yt tFix⟩, by
    rw [maxErr_single, Err_ofTables]; exact errt⟩

end M4.F00
