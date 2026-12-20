import M4.C.Cert.CA00Lower
import M4.C.Cert.CA00Achieve
import M4.C.Cert.CA01Lower
import M4.C.Cert.CA01Achieve
import M4.C.Cert.CAi10Lower
import M4.C.Cert.CAi10Achieve
import M4.C.Cert.CAi11Lower
import M4.C.Cert.CAi11Achieve
import M4.C.Cert.CAii10Lower
import M4.C.Cert.CAii10Achieve
import M4.C.Cert.CAii11Lower
import M4.C.Cert.CAii11Achieve

/-!
# M4c (two sequential re-reviews), class A: the four values and the second difference

Setting (i): no context at the second re-review (`k2 = 0`).
Setting (ii): contrast context `k2 = 1/4` at the second re-review under the contrast model.
`e00`, `e01` use the `none` model only and do not depend on `k2` (`attain_none_indep`).
-/

namespace M4.C

theorem e00_c (k2 : ℚ) : IsLeast (Attain k2 {Ctx.none} (1/10) none) (1333/4096) := by
  rw [attain_none_indep k2 0]; exact isLeast_of CA00.achieve CA00.lower

theorem e01_c (k2 : ℚ) : IsLeast (Attain k2 {Ctx.none} (1/10) (some (1/4))) (1753/4096) := by
  rw [attain_none_indep k2 0]; exact isLeast_of CA01.achieve CA01.lower

theorem e10_c_i : IsLeast (Attain 0 {Ctx.none, Ctx.contrast} (1/10) none) (1333/4096) :=
  isLeast_of CAi10.achieve CAi10.lower

theorem e11_c_i :
    IsLeast (Attain 0 {Ctx.none, Ctx.contrast} (1/10) (some (1/4))) (64402921/142837760) :=
  isLeast_of CAi11.achieve CAi11.lower

theorem e10_c_ii : IsLeast (Attain (1/4) {Ctx.none, Ctx.contrast} (1/10) none) (1333/4096) :=
  isLeast_of CAii10.achieve CAii10.lower

theorem e11_c_ii :
    IsLeast (Attain (1/4) {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (157823284515963616041303585727/364686882375745010464029081600) :=
  isLeast_of CAii11.achieve CAii11.lower

/-- Setting (i): the four values and the (positive) second difference. -/
theorem thmC2_i :
    IsLeast (Attain 0 {Ctx.none} (1/10) none) (1333/4096) ∧
    IsLeast (Attain 0 {Ctx.none, Ctx.contrast} (1/10) none) (1333/4096) ∧
    IsLeast (Attain 0 {Ctx.none} (1/10) (some (1/4))) (1753/4096) ∧
    IsLeast (Attain 0 {Ctx.none, Ctx.contrast} (1/10) (some (1/4))) (64402921/142837760) ∧
    (64402921/142837760 : ℚ) - 1333/4096 - 1753/4096 + 1333/4096 = 6542857/285675520 ∧
    (0 : ℚ) < 6542857/285675520 :=
  ⟨e00_c 0, e10_c_i, e01_c 0, e11_c_i, by norm_num, by norm_num⟩

/-- Setting (ii): the four values and the (positive) second difference. -/
theorem thmC2_ii :
    IsLeast (Attain (1/4) {Ctx.none} (1/10) none) (1333/4096) ∧
    IsLeast (Attain (1/4) {Ctx.none, Ctx.contrast} (1/10) none) (1333/4096) ∧
    IsLeast (Attain (1/4) {Ctx.none} (1/10) (some (1/4))) (1753/4096) ∧
    IsLeast (Attain (1/4) {Ctx.none, Ctx.contrast} (1/10) (some (1/4)))
      (157823284515963616041303585727/364686882375745010464029081600) ∧
    (157823284515963616041303585727/364686882375745010464029081600 : ℚ)
      - 1333/4096 - 1753/4096 + 1333/4096
      = 1745133928883292959408326927/364686882375745010464029081600 ∧
    (0 : ℚ) < 1745133928883292959408326927/364686882375745010464029081600 :=
  ⟨e00_c _, e10_c_ii, e01_c _, e11_c_ii, by norm_num, by norm_num⟩

/-- The context at the second re-review lowers both `e11` and the second difference. -/
theorem thmC2_compare :
    (157823284515963616041303585727/364686882375745010464029081600 : ℚ) < 64402921/142837760 ∧
    (1745133928883292959408326927/364686882375745010464029081600 : ℚ) < 6542857/285675520 := by
  constructor <;> norm_num

end M4.C
