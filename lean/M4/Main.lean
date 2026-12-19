import M4.ThmA
import M4.ThmB
import M4.ThmC

/-! Theorems A, B (and C in `M4.ThmC`). A and B together: within this model, the interaction is positive with one adaptive
re-review (R = 1) and negative without it (R = 0). -/

namespace M4

theorem interaction_sign :
    (0 : ℚ) < 90442011295760902586273/165898096415751904632320 - 179/512 - 1147/2176 + 179/512 ∧
    (173/256 : ℚ) - 893/1920 - 173/256 + 59/128 < 0 := by
  norm_num

end M4
