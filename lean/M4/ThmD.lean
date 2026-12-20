import M4.Decomp
import M4.ThmA
import M4.ThmB
import M4.ThmC
import M4.Cert.R0eC0Lower
import M4.Cert.R0eC0Achieve
import M4.Cert.FC0Lower
import M4.Cert.FC0Achieve
import M4.Cert.R1eC0Lower
import M4.Cert.R1eC0Achieve

/-!
# Theorem D: the decomposition `e11 - e01 = robustness term + belief term` in three classes

`E(Φ, Ψ)` is `IsLeast (AttainC k Φ Ψ (1/10) δ)`; with `𝒞 = {none, contrast}`:
`e00 = E({none}, ·)` with δ = ⊤, `e10 = E(𝒞, ·)` with δ = ⊤, `e01 = E({none}, {none})`,
`E(𝒞, {none})`, `e11 = E(𝒞, 𝒞)`, δ = 1/4.
robustness term = `E(𝒞, {none}) - e01`, belief term = `e11 - E(𝒞, {none})`
(`section_mech.md`, Definition (decomposition) and Proposition 2 (c)).
In all three classes the robustness term is 0. In the two R = 1 classes the belief term equals
the second difference and is positive; at R = 0 the belief term is 0 and the second difference
is `-1/240`.
-/

namespace M4

theorem decomp_r0_base :
    IsLeast (AttainC .r0 {Ctx.none} {Ctx.none} (1/10) none) (59/128) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (893/1920) ∧
    IsLeast (AttainC .r0 {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (173/256) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (173/256) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (173/256) := by
  refine ⟨?_, ?_, ?_, isLeastC_of R0eC0.achieve R0eC0.lower, ?_⟩ <;> rw [attainC_r0]
  exacts [e00_R0, e10_R0, e01_R0, e11_R0]

/-- **Theorem D**, class `r0`: the five values, robustness term, belief term. -/
theorem thmD_r0 :
    IsLeast (AttainC .r0 {Ctx.none} {Ctx.none} (1/10) none) (59/128) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (893/1920) ∧
    IsLeast (AttainC .r0 {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (173/256) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (173/256) ∧
    IsLeast (AttainC .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (173/256) ∧
    (173/256 : ℚ) - 173/256 = 0 ∧ (173/256 : ℚ) - 173/256 = 0 ∧
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 = ((173/256 : ℚ) - 173/256) + (((173/256 : ℚ) - 173/256) - ((893/1920 : ℚ) - 59/128)) ∧
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 = -1/240 :=
  ⟨decomp_r0_base.1, decomp_r0_base.2.1, decomp_r0_base.2.2.1, decomp_r0_base.2.2.2.1,
   decomp_r0_base.2.2.2.2, by norm_num⟩

theorem decomp_fixed_base :
    IsLeast (AttainC .fixed {Ctx.none} {Ctx.none} (1/10) none) (403/1024) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (403/1024) ∧
    IsLeast (AttainC .fixed {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (1417685/2585088) := by
  refine ⟨?_, ?_, ?_, isLeastC_of FC0.achieve FC0.lower, ?_⟩ <;> rw [attainC_fixed]
  exacts [w00, w10, w01, w11]

/-- **Theorem D**, class `fixed`: the five values, robustness term, belief term. -/
theorem thmD_fixed :
    IsLeast (AttainC .fixed {Ctx.none} {Ctx.none} (1/10) none) (403/1024) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (403/1024) ∧
    IsLeast (AttainC .fixed {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainC .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (1417685/2585088) ∧
    (5939/10880 : ℚ) - 5939/10880 = 0 ∧ (1417685/2585088 : ℚ) - 5939/10880 = (1417685/2585088 : ℚ) - 403/1024 - 5939/10880 + 403/1024 ∧
    0 < (1417685/2585088 : ℚ) - 5939/10880 :=
  ⟨decomp_fixed_base.1, decomp_fixed_base.2.1, decomp_fixed_base.2.2.1, decomp_fixed_base.2.2.2.1,
   decomp_fixed_base.2.2.2.2, by norm_num⟩

theorem decomp_general_base :
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (90442011295760902586273/165898096415751904632320) := by
  refine ⟨?_, ?_, ?_, isLeastC_of R1eC0.achieve R1eC0.lower, ?_⟩ <;> rw [attainC_general]
  exacts [e00_R1, e10_R1, e01_R1, e11_R1]

/-- **Theorem D**, class `general`: the five values, robustness term, belief term. -/
theorem thmD_general :
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) none) (179/512) ∧
    IsLeast (AttainC .general {Ctx.none} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none} (1/10) (some (1/4))) (1147/2176) ∧
    IsLeast (AttainC .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (90442011295760902586273/165898096415751904632320) ∧
    (1147/2176 : ℚ) - 1147/2176 = 0 ∧ (90442011295760902586273/165898096415751904632320 : ℚ) - 1147/2176 = (90442011295760902586273/165898096415751904632320 : ℚ) - 179/512 - 1147/2176 + 179/512 ∧
    0 < (90442011295760902586273/165898096415751904632320 : ℚ) - 1147/2176 :=
  ⟨decomp_general_base.1, decomp_general_base.2.1, decomp_general_base.2.2.1, decomp_general_base.2.2.2.1,
   decomp_general_base.2.2.2.2, by norm_num⟩

end M4
