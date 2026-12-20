import M4.Transfer
import M4.ThmD

/-!
# All fifteen optimal values over an arbitrary linearly ordered field

For the main instance (`mainModel K`), the values of Theorems A–D are the optimal values also
for `K`-valued mechanisms, for every linearly ordered field `K` (for example `ℝ`).
Values and parameters are written as casts of the rational numbers.
-/

namespace M4.T

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem r0_e00_K :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((59/128 : ℚ)) : K) :=
  isLeastK (decomp_r0_base.1).1 (certOK2_of_certOK_r0 R0e00.certOK)

theorem r0_e10_K :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((893/1920 : ℚ)) : K) :=
  isLeastK (decomp_r0_base.2.1).1 (certOK2_of_certOK_r0 R0e10.certOK)

theorem r0_e01_K :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) :=
  isLeastK (decomp_r0_base.2.2.1).1 (certOK2_of_certOK_r0 R0e01.certOK)

theorem r0_eC0_K :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) :=
  isLeastK R0eC0.achieve (R0eC0.certOK)

theorem r0_e11_K :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) :=
  isLeastK (decomp_r0_base.2.2.2.2).1 (certOK2_of_certOK_r0 R0e11.certOK)

theorem fixed_e00_K :
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((403/1024 : ℚ)) : K) :=
  isLeastK (decomp_fixed_base.1).1 (certOK2_of_certOKF F00.certOK)

theorem fixed_e10_K :
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((403/1024 : ℚ)) : K) :=
  isLeastK (decomp_fixed_base.2.1).1 (certOK2_of_certOKF F10.certOK)

theorem fixed_e01_K :
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((5939/10880 : ℚ)) : K) :=
  isLeastK (decomp_fixed_base.2.2.1).1 (certOK2_of_certOKF F01.certOK)

theorem fixed_eC0_K :
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((5939/10880 : ℚ)) : K) :=
  isLeastK FC0.achieve (FC0.certOK)

theorem fixed_e11_K :
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1417685/2585088 : ℚ)) : K) :=
  isLeastK (decomp_fixed_base.2.2.2.2).1 (certOK2_of_certOKF F11.certOK)

theorem general_e00_K :
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((179/512 : ℚ)) : K) :=
  isLeastK (decomp_general_base.1).1 (certOK2_of_certOK_general R1e00.certOK)

theorem general_e10_K :
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((179/512 : ℚ)) : K) :=
  isLeastK (decomp_general_base.2.1).1 (certOK2_of_certOK_general R1e10.certOK)

theorem general_e01_K :
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1147/2176 : ℚ)) : K) :=
  isLeastK (decomp_general_base.2.2.1).1 (certOK2_of_certOK_general R1e01.certOK)

theorem general_eC0_K :
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1147/2176 : ℚ)) : K) :=
  isLeastK R1eC0.achieve (R1eC0.certOK)

theorem general_e11_K :
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((90442011295760902586273/165898096415751904632320 : ℚ)) : K) :=
  isLeastK (decomp_general_base.2.2.2.2).1 (certOK2_of_certOK_general R1e11.certOK)

/-- Theorems A–D over any linearly ordered field (the fifteen values). -/
theorem allValuesK :
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((59/128 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((893/1920 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .r0 {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((173/256 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((403/1024 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((403/1024 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((5939/10880 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((5939/10880 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .fixed {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1417685/2585088 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((179/512 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) none)) (((179/512 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1147/2176 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((1147/2176 : ℚ)) : K) ∧
    IsLeast (P.AttainC (mainModel K) .general {Ctx.none, Ctx.contrast} {Ctx.none, Ctx.contrast} ((1/10 : ℚ) : K)
      (Option.map (fun q : ℚ => (q : K)) (some (1/4)))) (((90442011295760902586273/165898096415751904632320 : ℚ)) : K) :=
  ⟨r0_e00_K, r0_e10_K, r0_e01_K, r0_eC0_K, r0_e11_K, fixed_e00_K, fixed_e10_K, fixed_e01_K, fixed_eC0_K, fixed_e11_K, general_e00_K, general_e10_K, general_e01_K, general_eC0_K, general_e11_K⟩

end M4.T
