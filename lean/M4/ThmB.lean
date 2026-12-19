import M4.Opt
import M4.Cert.R0e00Lower
import M4.Cert.R0e00Achieve
import M4.Cert.R0e10Lower
import M4.Cert.R0e10Achieve
import M4.Cert.R0e01Lower
import M4.Cert.R0e01Achieve
import M4.Cert.R0e11Lower
import M4.Cert.R0e11Achieve

/-!
# Theorem B (R = 0: first pass only)

The four optimal values of the R = 0 column of `lean_spec.md` §0, and the interaction
`e11 - e10 - e01 + e00 = -1/240 < 0`.
-/

namespace M4

theorem e00_R0 : IsLeast (Attain {Ctx.none} (1/10) none 0) (59/128) :=
  isLeast_of R0e00.achieve R0e00.lower

theorem e10_R0 : IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 0) (893/1920) :=
  isLeast_of R0e10.achieve R0e10.lower

theorem e01_R0 : IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 0) (173/256) :=
  isLeast_of R0e01.achieve R0e01.lower

theorem e11_R0 : IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 0) (173/256) :=
  isLeast_of R0e11.achieve R0e11.lower

theorem interaction_R0 :
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 = -1/240 ∧ (-1/240 : ℚ) < 0 := by
  norm_num

/-- **Theorem B.** -/
theorem thmB :
    IsLeast (Attain {Ctx.none} (1/10) none 0) (59/128) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) none 0) (893/1920) ∧
    IsLeast (Attain {Ctx.none} (1/10) (some (1/4)) 0) (173/256) ∧
    IsLeast (Attain {Ctx.none, Ctx.contrast} (1/10) (some (1/4)) 0) (173/256) ∧
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 = -1/240 :=
  ⟨e00_R0, e10_R0, e01_R0, e11_R0, interaction_R0.1⟩

end M4
