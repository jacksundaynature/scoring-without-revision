import M4.Opt
import M4.Cert.R1e00Lower
import M4.Cert.R1e00Achieve
import M4.Cert.R1e10Lower
import M4.Cert.R1e10Achieve
import M4.Cert.R1e01Lower
import M4.Cert.R1e01Achieve
import M4.Cert.R1e11Lower
import M4.Cert.R1e11Achieve

/-!
# Theorem A (R = 1: one adaptive re-review)

The four optimal values of the R = 1 column of `lean_spec.md` §0. The order effect alone costs
nothing (`e10 = e00`), and the interaction `e11 - e10 - e01 + e00` is strictly positive.
-/

namespace M4

theorem e00_R1 : IsLeast (Attain {Ctx.none} (1/10) none 1) (179/512) :=
  isLeast_of R1e00.achieve R1e00.lower

theorem e10_R1 : IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 1) (179/512) :=
  isLeast_of R1e10.achieve R1e10.lower

theorem e01_R1 : IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 1) (1147/2176) :=
  isLeast_of R1e01.achieve R1e01.lower

theorem e11_R1 : IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1)
    (90442011295760902586273/165898096415751904632320) :=
  isLeast_of R1e11.achieve R1e11.lower

theorem interaction_R1 :
    (90442011295760902586273/165898096415751904632320 : ℚ) - 179/512 - 1147/2176 + 179/512
      = 50911718677408511050461/2820267639067782378749440 ∧
    (0 : ℚ) < 50911718677408511050461/2820267639067782378749440 := by
  norm_num

/-- **Theorem A.** -/
theorem thmA :
    IsLeast (Attain {Ctx.none} (1/10) none 1) (179/512) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 1) (179/512) ∧
    IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 1) (1147/2176) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 1)
      (90442011295760902586273/165898096415751904632320) ∧
    (90442011295760902586273/165898096415751904632320 : ℚ) - 179/512 - 1147/2176 + 179/512
      = 50911718677408511050461/2820267639067782378749440 ∧
    (0 : ℚ) < 50911718677408511050461/2820267639067782378749440 :=
  ⟨e00_R1, e10_R1, e01_R1, e11_R1, interaction_R1.1, interaction_R1.2⟩

end M4
