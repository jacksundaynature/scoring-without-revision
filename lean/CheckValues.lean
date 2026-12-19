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


-- sanity: compare with the Python DP (V(4,7)=2/3, V(5,7)=1/3, V(4,5)=1/3, V(6,7)=1/9)
#eval (L 4 7, L 5 7, L 4 5, L 6 7)
