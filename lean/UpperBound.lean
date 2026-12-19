import Mathlib

/-!
# Theorem 2 (universal upper bound) for online order-preserving labelling

`L n m` is the "clairvoyant" value: the best probability that `n` items arriving in
uniformly random order receive strictly order-preserving labels from a set of `m`
labels, when the judge is additionally told how many items fall into each gap.
It satisfies `L 0 m = 1` and
`L (n+1) m = (max_{a < m} ∑_{j ≤ n} L j a * L (n-j) (m-1-a)) / (n+1)`
(the first item gets the label with `a` free labels below it; the number of the
remaining `n` items below it is uniform on `0..n`).
Every (adaptive) judge's success probability is at most `L n m`.

Main result: for `m ≥ 1`, `L n m ≤ 1 - (2^n - 1 - m) / n!`.
-/

def L : ℕ → ℕ → ℚ
  | 0, _ => 1
  | n+1, m => (Finset.range m).fold max 0
      (fun a => ∑ j : Fin (n+1), L j a * L (n - j) (m - 1 - a)) / (n+1)
termination_by n _ => n
decreasing_by
  all_goals
    have := j.isLt
    omega

lemma L_zero (m : ℕ) : L 0 m = 1 := by rw [L]

lemma L_succ (n m : ℕ) : L (n+1) m = (Finset.range m).fold max 0
    (fun a => ∑ j ∈ Finset.range (n+1), L j a * L (n - j) (m - 1 - a)) / (n+1) := by
  rw [L]
  congr 2
  funext a
  exact Fin.sum_univ_eq_sum_range (fun j => L j a * L (n - j) (m - 1 - a)) (n+1)

lemma L_succ_zero (n : ℕ) : L (n+1) 0 = 0 := by
  rw [L_succ]; simp

lemma L_bounds : ∀ n m, 0 ≤ L n m ∧ L n m ≤ 1 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro m
    cases n with
    | zero => simp [L_zero]
    | succ n =>
      have hterm : ∀ a, ∀ j ∈ Finset.range (n+1),
          0 ≤ L j a * L (n - j) (m - 1 - a) ∧ L j a * L (n - j) (m - 1 - a) ≤ 1 := by
        intro a j hj
        have hj' : j < n + 1 := Finset.mem_range.mp hj
        obtain ⟨h1, h2⟩ := ih j (by omega) a
        obtain ⟨h3, h4⟩ := ih (n - j) (by omega) (m - 1 - a)
        exact ⟨mul_nonneg h1 h3, by nlinarith⟩
      have hsum : ∀ a, 0 ≤ ∑ j ∈ Finset.range (n+1), L j a * L (n - j) (m - 1 - a) ∧
          ∑ j ∈ Finset.range (n+1), L j a * L (n - j) (m - 1 - a) ≤ (n+1 : ℚ) := by
        intro a
        refine ⟨Finset.sum_nonneg (fun j hj => (hterm a j hj).1), ?_⟩
        calc ∑ j ∈ Finset.range (n+1), L j a * L (n - j) (m - 1 - a)
            ≤ ∑ j ∈ Finset.range (n+1), (1 : ℚ) := Finset.sum_le_sum (fun j hj => (hterm a j hj).2)
          _ = (n+1 : ℚ) := by simp
      rw [L_succ]
      have hpos : (0 : ℚ) < (n : ℚ) + 1 := by positivity
      set F := (Finset.range m).fold max 0
        (fun a => ∑ j ∈ Finset.range (n+1), L j a * L (n - j) (m - 1 - a)) with hF
      have hF0 : 0 ≤ F := (Finset.le_fold_max 0).mpr (Or.inl le_rfl)
      have hF1 : F ≤ (n : ℚ) + 1 := by
        refine (Finset.fold_max_le _).mpr ⟨by positivity, fun a _ => ?_⟩
        exact_mod_cast (hsum a).2
      exact ⟨div_nonneg hF0 hpos.le, (div_le_one hpos).mpr hF1⟩

/-- `2^(k+2) ≤ (k+2)! + 2`. -/
lemma two_pow_le_fact (k : ℕ) : 2 ^ (k+2) ≤ (k+2).factorial + 2 := by
  induction k with
  | zero => simp [Nat.factorial]
  | succ k ih =>
    have hf : (k+3).factorial = (k+3) * (k+2).factorial := Nat.factorial_succ (k+2)
    have h2 : k + 2 ≤ (k+2).factorial := Nat.self_le_factorial _
    rw [show k + 1 + 2 = k + 3 by ring, hf, pow_succ]
    nlinarith

theorem L_upper : ∀ n m, 1 ≤ m → L n m ≤ 1 - ((2:ℚ)^n - 1 - m) / (n.factorial : ℚ) := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro m hm
    have hmq : (1 : ℚ) ≤ m := by exact_mod_cast hm
    match n, ih with
    | 0, _ => simp [L_zero] <;> linarith
    | 1, _ =>
      have := (L_bounds 1 m).2
      simp <;> linarith
    | k+2, ih =>
      -- notation: n' = k+1, the value is F / (k+2)
      have hfk : ((k+2).factorial : ℚ) = (k+2) * ((k+1).factorial : ℚ) := by
        rw [Nat.factorial_succ (k+1)]; push_cast; ring
      have hf1 : (0 : ℚ) < ((k+1).factorial : ℚ) := by exact_mod_cast Nat.factorial_pos _
      have hP : ((2:ℚ)^(k+2)) ≤ ((k+2).factorial : ℚ) + 2 := by exact_mod_cast two_pow_le_fact k
      rw [hfk] at hP
      have hP1 : ((2:ℚ)^(k+1)) * 2 = (2:ℚ)^(k+2) := by ring
      have hk : (0 : ℚ) ≤ k := by positivity
      -- target bound for each summand-sum
      set T : ℚ := ((k:ℚ) + 2) - ((2:ℚ)^(k+2) - 1 - m) / ((k+1).factorial : ℚ) with hT
      have key : ∀ a ∈ Finset.range m,
          ∑ j ∈ Finset.range (k+2), L j a * L (k+1 - j) (m - 1 - a) ≤ T := by
        intro a ha
        have ha' : a < m := Finset.mem_range.mp ha
        set b := m - 1 - a with hb
        have hab : (a : ℚ) + b = m - 1 := by
          have : a + b = m - 1 := by omega
          have h2 : ((a + b : ℕ) : ℚ) = ((m - 1 : ℕ) : ℚ) := by rw [this]
          push_cast at h2
          rw [h2, Nat.cast_sub hm]; simp
        -- decompose the sum: first term j=0, middle j=1..k, last term j=k+1
        have hdec : ∑ j ∈ Finset.range (k+2), L j a * L (k+1 - j) b
            = L (k+1) b + (∑ j ∈ Finset.range k, L (j+1) a * L (k - j) b) + L (k+1) a := by
          rw [Finset.sum_range_succ', Finset.sum_range_succ]
          have : ∀ j ∈ Finset.range k, L (j+1) a * L (k + 1 - (j+1)) b = L (j+1) a * L (k - j) b := by
            intro j _; rw [show k + 1 - (j+1) = k - j by omega]
          rw [Finset.sum_congr rfl this]
          simp [L_zero]
          ring
        rw [hdec]
        have hmid_le : ∑ j ∈ Finset.range k, L (j+1) a * L (k - j) b ≤ k := by
          calc ∑ j ∈ Finset.range k, L (j+1) a * L (k - j) b ≤ ∑ j ∈ Finset.range k, (1:ℚ) := by
                apply Finset.sum_le_sum; intro j _
                have h1 := L_bounds (j+1) a; have h2 := L_bounds (k-j) b
                nlinarith [h1.1, h1.2, h2.1, h2.2]
            _ = k := by simp
        have hTdiv : ∀ x : ℚ, x / ((k+1).factorial : ℚ) * ((k+1).factorial : ℚ) = x := by
          intro x; field_simp
        rcases Nat.eq_zero_or_pos a with h0 | hapos
        · -- a = 0: every term with j ≥ 1 vanishes
          subst h0
          have hmid0 : ∑ j ∈ Finset.range k, L (j+1) 0 * L (k - j) b = 0 := by
            apply Finset.sum_eq_zero; intro j _; simp [L_succ_zero]
          rw [hmid0, L_succ_zero]
          rcases Nat.eq_zero_or_pos b with hb0 | hbpos
          · -- m = 1
            rw [hb0, L_succ_zero]
            have hm1 : (m : ℚ) = 1 := by
              have : m = 1 := by omega
              rw [this]; simp
            rw [hT, hm1]
            have : ((2:ℚ)^(k+2) - 1 - 1) / ((k+1).factorial : ℚ) ≤ (k:ℚ) + 2 := by
              rw [div_le_iff₀ hf1]; nlinarith
            linarith
          · have hy := ih (k+1) (by omega) b hbpos
            have hbq : (b : ℚ) = m - 1 := by
              have h' := hab; simp only [Nat.cast_zero, zero_add] at h'; linarith
            rw [hbq] at hy
            -- need: 1 - (2^(k+1) - m)/(k+1)! ≤ k+2 - (2^(k+2)-1-m)/(k+1)!
            have : ((2:ℚ)^(k+2) - 1 - m) / ((k+1).factorial : ℚ)
                - ((2:ℚ)^(k+1) - 1 - (m - 1)) / ((k+1).factorial : ℚ) ≤ (k:ℚ) + 1 := by
              rw [← sub_div, div_le_iff₀ hf1]
              nlinarith
            rw [hT]; linarith
        · rcases Nat.eq_zero_or_pos b with hb0 | hbpos
          · -- b = 0: every term with j ≤ k vanishes
            have hmid0 : ∑ j ∈ Finset.range k, L (j+1) a * L (k - j) b = 0 := by
              apply Finset.sum_eq_zero; intro j hj
              have hj' : j < k := Finset.mem_range.mp hj
              rw [hb0, show k - j = (k - j - 1) + 1 by omega, L_succ_zero]; simp
            rw [hmid0, hb0, L_succ_zero]
            have hx := ih (k+1) (by omega) a hapos
            have haq : (a : ℚ) = m - 1 := by
              have : (b:ℚ) = 0 := by exact_mod_cast hb0
              linarith
            rw [haq] at hx
            have : ((2:ℚ)^(k+2) - 1 - m) / ((k+1).factorial : ℚ)
                - ((2:ℚ)^(k+1) - 1 - (m - 1)) / ((k+1).factorial : ℚ) ≤ (k:ℚ) + 1 := by
              rw [← sub_div, div_le_iff₀ hf1]
              nlinarith
            rw [hT]; linarith
          · have hx := ih (k+1) (by omega) a hapos
            have hy := ih (k+1) (by omega) b hbpos
            have : ((2:ℚ)^(k+1) - 1 - a) / ((k+1).factorial : ℚ)
                + ((2:ℚ)^(k+1) - 1 - b) / ((k+1).factorial : ℚ)
                = ((2:ℚ)^(k+2) - 1 - m) / ((k+1).factorial : ℚ) := by
              rw [← add_div]; congr 1; linarith
            rw [hT]; linarith
      -- assemble
      rw [L_succ]
      have hpos : (0 : ℚ) < ((k+1 : ℕ) : ℚ) + 1 := by positivity
      have hT0 : 0 ≤ T := by
        rw [hT]
        have : ((2:ℚ)^(k+2) - 1 - m) / ((k+1).factorial : ℚ) ≤ (k:ℚ) + 2 := by
          rw [div_le_iff₀ hf1]; nlinarith
        linarith
      have hF : (Finset.range m).fold max 0
          (fun a => ∑ j ∈ Finset.range (k+1+1), L j a * L (k+1 - j) (m - 1 - a)) ≤ T :=
        (Finset.fold_max_le _).mpr ⟨hT0, key⟩
      rw [div_le_iff₀ hpos]
      have hgoal : T = ((((k+1 : ℕ) : ℚ) + 1)) *
          (1 - ((2:ℚ)^(k+2) - 1 - m) / ((k+2).factorial : ℚ)) := by
        rw [hT, hfk]; push_cast; field_simp; ring
      calc _ ≤ T := hF
        _ = _ := by rw [hgoal]; ring

#print axioms L_upper
