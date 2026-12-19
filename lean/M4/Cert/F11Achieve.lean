import M4.Cert.F11Data

set_option Elab.async false

namespace M4.F11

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

theorem tI_0_0 : ∀ r a, Gaint xt yt .none 0 a r ≤ 1/4 * Ps .none (toBits 0) ∧
    -Gaint xt yt .none 0 a r ≤ 1/4 * Ps .none (toBits 0) := by decide +kernel

theorem tI_0_1 : ∀ r a, Gaint xt yt .none 1 a r ≤ 1/4 * Ps .none (toBits 1) ∧
    -Gaint xt yt .none 1 a r ≤ 1/4 * Ps .none (toBits 1) := by decide +kernel

theorem tI_0_2 : ∀ r a, Gaint xt yt .none 2 a r ≤ 1/4 * Ps .none (toBits 2) ∧
    -Gaint xt yt .none 2 a r ≤ 1/4 * Ps .none (toBits 2) := by decide +kernel

theorem tI_0_3 : ∀ r a, Gaint xt yt .none 3 a r ≤ 1/4 * Ps .none (toBits 3) ∧
    -Gaint xt yt .none 3 a r ≤ 1/4 * Ps .none (toBits 3) := by decide +kernel

theorem tI_0_4 : ∀ r a, Gaint xt yt .none 4 a r ≤ 1/4 * Ps .none (toBits 4) ∧
    -Gaint xt yt .none 4 a r ≤ 1/4 * Ps .none (toBits 4) := by decide +kernel

theorem tI_0_5 : ∀ r a, Gaint xt yt .none 5 a r ≤ 1/4 * Ps .none (toBits 5) ∧
    -Gaint xt yt .none 5 a r ≤ 1/4 * Ps .none (toBits 5) := by decide +kernel

theorem tI_0_6 : ∀ r a, Gaint xt yt .none 6 a r ≤ 1/4 * Ps .none (toBits 6) ∧
    -Gaint xt yt .none 6 a r ≤ 1/4 * Ps .none (toBits 6) := by decide +kernel

theorem tI_0_7 : ∀ r a, Gaint xt yt .none 7 a r ≤ 1/4 * Ps .none (toBits 7) ∧
    -Gaint xt yt .none 7 a r ≤ 1/4 * Ps .none (toBits 7) := by decide +kernel

theorem tI_0_8 : ∀ r a, Gaint xt yt .none 8 a r ≤ 1/4 * Ps .none (toBits 8) ∧
    -Gaint xt yt .none 8 a r ≤ 1/4 * Ps .none (toBits 8) := by decide +kernel

theorem tI_0_9 : ∀ r a, Gaint xt yt .none 9 a r ≤ 1/4 * Ps .none (toBits 9) ∧
    -Gaint xt yt .none 9 a r ≤ 1/4 * Ps .none (toBits 9) := by decide +kernel

theorem tI_0_10 : ∀ r a, Gaint xt yt .none 10 a r ≤ 1/4 * Ps .none (toBits 10) ∧
    -Gaint xt yt .none 10 a r ≤ 1/4 * Ps .none (toBits 10) := by decide +kernel

theorem tI_0_11 : ∀ r a, Gaint xt yt .none 11 a r ≤ 1/4 * Ps .none (toBits 11) ∧
    -Gaint xt yt .none 11 a r ≤ 1/4 * Ps .none (toBits 11) := by decide +kernel

theorem tI_0_12 : ∀ r a, Gaint xt yt .none 12 a r ≤ 1/4 * Ps .none (toBits 12) ∧
    -Gaint xt yt .none 12 a r ≤ 1/4 * Ps .none (toBits 12) := by decide +kernel

theorem tI_0_13 : ∀ r a, Gaint xt yt .none 13 a r ≤ 1/4 * Ps .none (toBits 13) ∧
    -Gaint xt yt .none 13 a r ≤ 1/4 * Ps .none (toBits 13) := by decide +kernel

theorem tI_0_14 : ∀ r a, Gaint xt yt .none 14 a r ≤ 1/4 * Ps .none (toBits 14) ∧
    -Gaint xt yt .none 14 a r ≤ 1/4 * Ps .none (toBits 14) := by decide +kernel

theorem tI_0_15 : ∀ r a, Gaint xt yt .none 15 a r ≤ 1/4 * Ps .none (toBits 15) ∧
    -Gaint xt yt .none 15 a r ≤ 1/4 * Ps .none (toBits 15) := by decide +kernel

theorem tF_1_0 : ∀ k θ' k', (k = (0 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 0 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_1 : ∀ k θ' k', (k = (1 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 1 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_2 : ∀ k θ' k', (k = (2 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 2 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tF_1_3 : ∀ k θ' k', (k = (3 : Fin 4) ↔ k' = θ') →
    |Passt xt yt .contrast 3 k - Passt xt yt .contrast θ' k'| ≤ 1/10 := by decide +kernel

theorem tI_1_0 : ∀ r a, Gaint xt yt .contrast 0 a r ≤ 1/4 * Ps .contrast (toBits 0) ∧
    -Gaint xt yt .contrast 0 a r ≤ 1/4 * Ps .contrast (toBits 0) := by decide +kernel

theorem tI_1_1 : ∀ r a, Gaint xt yt .contrast 1 a r ≤ 1/4 * Ps .contrast (toBits 1) ∧
    -Gaint xt yt .contrast 1 a r ≤ 1/4 * Ps .contrast (toBits 1) := by decide +kernel

theorem tI_1_2 : ∀ r a, Gaint xt yt .contrast 2 a r ≤ 1/4 * Ps .contrast (toBits 2) ∧
    -Gaint xt yt .contrast 2 a r ≤ 1/4 * Ps .contrast (toBits 2) := by decide +kernel

theorem tI_1_3 : ∀ r a, Gaint xt yt .contrast 3 a r ≤ 1/4 * Ps .contrast (toBits 3) ∧
    -Gaint xt yt .contrast 3 a r ≤ 1/4 * Ps .contrast (toBits 3) := by decide +kernel

theorem tI_1_4 : ∀ r a, Gaint xt yt .contrast 4 a r ≤ 1/4 * Ps .contrast (toBits 4) ∧
    -Gaint xt yt .contrast 4 a r ≤ 1/4 * Ps .contrast (toBits 4) := by decide +kernel

theorem tI_1_5 : ∀ r a, Gaint xt yt .contrast 5 a r ≤ 1/4 * Ps .contrast (toBits 5) ∧
    -Gaint xt yt .contrast 5 a r ≤ 1/4 * Ps .contrast (toBits 5) := by decide +kernel

theorem tI_1_6 : ∀ r a, Gaint xt yt .contrast 6 a r ≤ 1/4 * Ps .contrast (toBits 6) ∧
    -Gaint xt yt .contrast 6 a r ≤ 1/4 * Ps .contrast (toBits 6) := by decide +kernel

theorem tI_1_7 : ∀ r a, Gaint xt yt .contrast 7 a r ≤ 1/4 * Ps .contrast (toBits 7) ∧
    -Gaint xt yt .contrast 7 a r ≤ 1/4 * Ps .contrast (toBits 7) := by decide +kernel

theorem tI_1_8 : ∀ r a, Gaint xt yt .contrast 8 a r ≤ 1/4 * Ps .contrast (toBits 8) ∧
    -Gaint xt yt .contrast 8 a r ≤ 1/4 * Ps .contrast (toBits 8) := by decide +kernel

theorem tI_1_9 : ∀ r a, Gaint xt yt .contrast 9 a r ≤ 1/4 * Ps .contrast (toBits 9) ∧
    -Gaint xt yt .contrast 9 a r ≤ 1/4 * Ps .contrast (toBits 9) := by decide +kernel

theorem tI_1_10 : ∀ r a, Gaint xt yt .contrast 10 a r ≤ 1/4 * Ps .contrast (toBits 10) ∧
    -Gaint xt yt .contrast 10 a r ≤ 1/4 * Ps .contrast (toBits 10) := by decide +kernel

theorem tI_1_11 : ∀ r a, Gaint xt yt .contrast 11 a r ≤ 1/4 * Ps .contrast (toBits 11) ∧
    -Gaint xt yt .contrast 11 a r ≤ 1/4 * Ps .contrast (toBits 11) := by decide +kernel

theorem tI_1_12 : ∀ r a, Gaint xt yt .contrast 12 a r ≤ 1/4 * Ps .contrast (toBits 12) ∧
    -Gaint xt yt .contrast 12 a r ≤ 1/4 * Ps .contrast (toBits 12) := by decide +kernel

theorem tI_1_13 : ∀ r a, Gaint xt yt .contrast 13 a r ≤ 1/4 * Ps .contrast (toBits 13) ∧
    -Gaint xt yt .contrast 13 a r ≤ 1/4 * Ps .contrast (toBits 13) := by decide +kernel

theorem tI_1_14 : ∀ r a, Gaint xt yt .contrast 14 a r ≤ 1/4 * Ps .contrast (toBits 14) ∧
    -Gaint xt yt .contrast 14 a r ≤ 1/4 * Ps .contrast (toBits 14) := by decide +kernel

theorem tI_1_15 : ∀ r a, Gaint xt yt .contrast 15 a r ≤ 1/4 * Ps .contrast (toBits 15) ∧
    -Gaint xt yt .contrast 15 a r ≤ 1/4 * Ps .contrast (toBits 15) := by decide +kernel

theorem tablesOK : TablesOK xt yt {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1 :=
  ⟨tX, tY, tN, tC, fun h => absurd h (by decide),
    forall_mem_pair (P := fun c => _)
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |Passt xt yt .none θ k - Passt xt yt .none θ' k'| ≤ 1/10) tF_0_0 tF_0_1 tF_0_2 tF_0_3),
      (forall_fin16 (fun s => ∀ r a, Gaint xt yt .none s a r ≤ 1/4 * Ps .none (toBits s) ∧ -Gaint xt yt .none s a r ≤ 1/4 * Ps .none (toBits s)) tI_0_0 tI_0_1 tI_0_2 tI_0_3 tI_0_4 tI_0_5 tI_0_6 tI_0_7 tI_0_8 tI_0_9 tI_0_10 tI_0_11 tI_0_12 tI_0_13 tI_0_14 tI_0_15)⟩
    ⟨(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |Passt xt yt .contrast θ k - Passt xt yt .contrast θ' k'| ≤ 1/10) tF_1_0 tF_1_1 tF_1_2 tF_1_3),
      (forall_fin16 (fun s => ∀ r a, Gaint xt yt .contrast s a r ≤ 1/4 * Ps .contrast (toBits s) ∧ -Gaint xt yt .contrast s a r ≤ 1/4 * Ps .contrast (toBits s)) tI_1_0 tI_1_1 tI_1_2 tI_1_3 tI_1_4 tI_1_5 tI_1_6 tI_1_7 tI_1_8 tI_1_9 tI_1_10 tI_1_11 tI_1_12 tI_1_13 tI_1_14 tI_1_15)⟩⟩

theorem errt : max (Errt xt yt .none) (Errt xt yt .contrast) = (1417685/2585088 : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated mechanism is report-independent, feasible and has worst-case error `1417685/2585088`. -/
theorem achieve : ∃ M, FeasibleF {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) M ∧ MaxErr {Ctx.none, Ctx.contrast} M = (1417685/2585088 : ℚ) :=
  ⟨ofTables xt yt, ⟨feasible_of_tables xt yt _ _ _ _ tablesOK, fixedRR_ofTables xt yt tFix⟩, by
    rw [maxErr_pair, Err_ofTables, Err_ofTables]; exact errt⟩

end M4.F11
