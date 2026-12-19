import M4.Cert.F00Lower
import M4.Cert.F00Achieve
import M4.Cert.F10Lower
import M4.Cert.F10Achieve
import M4.Cert.F01Lower
import M4.Cert.F01Achieve
import M4.Cert.F11Lower
import M4.Cert.F11Achieve

/-!
# Theorem C (R = 1, report-independent re-review; `lean_spec.md` §9)

Within the class `Valid 1 ∧ FixedRR`, the four optimal values are
`w00 = w10 = 403/1024`, `w01 = 5939/10880`, `w11 = 1417685/2585088`, and the interaction
`w11 - w10 - w01 + w00 = 32893/12925440` is strictly positive.
-/

namespace M4

theorem w00 : IsLeast (AttainF {Ctx.none} (1/10) none) (403/1024) :=
  isLeastF_of F00.achieve F00.lower

theorem w10 : IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) none) (403/1024) :=
  isLeastF_of F10.achieve F10.lower

theorem w01 : IsLeast (AttainF {Ctx.none} (1/10) (some (1/4))) (5939/10880) :=
  isLeastF_of F01.achieve F01.lower

theorem w11 : IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) (some (1/4))) (1417685/2585088) :=
  isLeastF_of F11.achieve F11.lower

theorem interaction_R1_fixed :
    (1417685/2585088 : ℚ) - 403/1024 - 5939/10880 + 403/1024 = 32893/12925440 ∧
    (0 : ℚ) < 32893/12925440 := by
  norm_num

theorem belief_term_R1_fixed : (0 : ℚ) < 1417685/2585088 - 5939/10880 := by
  norm_num

/-- **Theorem C.** -/
theorem thmC :
    IsLeast (AttainF {Ctx.none} (1/10) none) (403/1024) ∧
    IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) none) (403/1024) ∧
    IsLeast (AttainF {Ctx.none} (1/10) (some (1/4))) (5939/10880) ∧
    IsLeast (AttainF {Ctx.none, Ctx.contrast} (1/10) (some (1/4))) (1417685/2585088) ∧
    (1417685/2585088 : ℚ) - 403/1024 - 5939/10880 + 403/1024 = 32893/12925440 ∧
    (0 : ℚ) < 32893/12925440 :=
  ⟨w00, w10, w01, w11, interaction_R1_fixed.1, interaction_R1_fixed.2⟩

end M4
