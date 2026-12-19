import Mathlib

/-!
# Theorem 1 (worst case): no relabelling, adversarial order

State of the game: the multiset of sizes of the free-label gaps.
A round: the adversary chooses a gap (by placing the next item's true value between
the two neighbouring items); the judge must give the item a free label inside that gap,
which splits a gap of `g` free labels into gaps of `a` and `g - 1 - a` free labels
(`a < g`).  If the chosen gap is empty the judge cannot keep the strict order.
`Win s n` : the judge can survive `n` more items whatever the adversary does.

Main result: with `m` labels, the judge can keep the strict order of `n` items against
every arrival order iff `n ≤ log₂ (m + 1)`.
-/

def Win : Multiset ℕ → ℕ → Prop
  | _, 0 => True
  | s, n+1 => ∀ g ∈ s, ∃ a < g, Win (a ::ₘ (g - 1 - a) ::ₘ s.erase g) n

lemma two_pow_le_iff (n y : ℕ) : 2 ^ n ≤ y + 1 ↔ n ≤ Nat.log 2 (y + 1) :=
  (Nat.le_log_iff_pow_le (by norm_num) (by omega)).symm

theorem win_iff : ∀ n (s : Multiset ℕ), Win s n ↔ ∀ g ∈ s, n ≤ Nat.log 2 (g + 1) := by
  intro n
  induction n with
  | zero => intro s; simp [Win]
  | succ n ih =>
    intro s
    simp only [Win]
    constructor
    · intro h g hg
      obtain ⟨a, hag, hw⟩ := h g hg
      have hall := (ih _).mp hw
      have h1 : n ≤ Nat.log 2 (a + 1) := hall a (by simp)
      have h2 : n ≤ Nat.log 2 (g - 1 - a + 1) := hall (g - 1 - a) (by simp)
      rw [← two_pow_le_iff] at h1 h2 ⊢
      rw [pow_succ]
      omega
    · intro h g hg
      have hg1 := h g hg
      rw [← two_pow_le_iff, pow_succ] at hg1
      have hpos : 1 ≤ 2 ^ n := Nat.one_le_two_pow
      refine ⟨(g - 1) / 2, by omega, ?_⟩
      rw [ih]
      intro x hx
      simp only [Multiset.mem_cons] at hx
      rcases hx with rfl | rfl | hx
      · rw [← two_pow_le_iff]; omega
      · rw [← two_pow_le_iff]; omega
      · have := h x (Multiset.mem_of_mem_erase hx)
        omega

/-- Theorem 1: with labels `1..m` the strict order of `n` items can be guaranteed
against every arrival order iff `n ≤ ⌊log₂(m+1)⌋`. -/
theorem worst_case (m n : ℕ) : Win {m} n ↔ n ≤ Nat.log 2 (m + 1) := by
  rw [win_iff]; simp

#print axioms worst_case
