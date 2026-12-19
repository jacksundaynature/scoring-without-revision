import M4.Basic

/-! Optimal values: `IsLeast (Attain …) v` packages achievability and the lower bound. -/

namespace M4

/-- the set of attainable worst-case errors -/
def Attain (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) : Set ℚ :=
  {v | ∃ M, Feasible Φ ε δ R M ∧ MaxErr Φ M = v}

theorem isLeast_of {Φ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {R : ℕ} {v : ℚ}
    (ach : ∃ M, Feasible Φ ε δ R M ∧ MaxErr Φ M = v)
    (low : ∀ M, Feasible Φ ε δ R M → v ≤ MaxErr Φ M) :
    IsLeast (Attain Φ ε δ R) v :=
  ⟨ach, by rintro _ ⟨M, hM, rfl⟩; exact low M hM⟩

end M4
