import M4.Basic
import M4.Duality

/-!
# Model M4c: two sequential honest re-reviews (`theory/mech4c.py`, `section_mech_c.md`)

First pass, judge, (F), (I) as in M4. After the report `r` the mechanism stops (`x r d`),
or re-reviews `c` (bit `b`) and stops (`y1 r c b d`), or re-reviews `c` then `c2`
(bits `b`, `b2`) and drops `d` (`y2 r c b c2 b2 d`). Under the contrast model the second
re-review carries a context of size `k2` from the first re-reviewed act
(setting (i): `k2 = 0`, setting (ii): `k2 = 1/4`); under `none` there is no effect.
Class A (fully adaptive) only.
-/

open Finset

namespace M4.C

/-- probability of bit `true` at the second re-review (of `c2`, after `c1`) -/
def q2 (k2 : ℚ) : Ctx → Theta → Pos → Pos → ℚ
  | .none, θ, _, c2 => if c2 = θ then 1/4 else 3/4
  | .contrast, θ, c1, c2 =>
      (if c2 = θ then 1/4 else 3/4) +
        (if c1 ≠ c2 then (if c1 = θ then k2 else if c2 = θ then -k2 else 0) else 0)

def Pb2 (k2 : ℚ) (ctx : Ctx) (θ : Theta) (c1 c2 : Pos) (b : Bool) : ℚ :=
  if b then q2 k2 ctx θ c1 c2 else 1 - q2 k2 ctx θ c1 c2

structure Mech where
  x : Bits → Pos → ℚ
  y1 : Bits → Pos → Bool → Pos → ℚ
  y2 : Bits → Pos → Bool → Pos → Bool → Pos → ℚ

/-- total mass of the branch (report `r`, first re-review `c`, bit `b`) -/
def br1 (M : Mech) (r : Bits) (c : Pos) (b : Bool) : ℚ :=
  ∑ d, M.y1 r c b d + ∑ c2, ∑ d, M.y2 r c b c2 false d

/-- normalisation and the two consistency families of `mech4c.build_c` (class A) -/
structure Valid (M : Mech) : Prop where
  x_nonneg : ∀ r d, 0 ≤ M.x r d
  y1_nonneg : ∀ r c b d, 0 ≤ M.y1 r c b d
  y2_nonneg : ∀ r c b c2 b2 d, 0 ≤ M.y2 r c b c2 b2 d
  norm : ∀ r, ∑ d, M.x r d + ∑ c, br1 M r c false = 1
  cons1 : ∀ r c, br1 M r c false = br1 M r c true
  cons2 : ∀ r c b c2, ∑ d, M.y2 r c b c2 false d = ∑ d, M.y2 r c b c2 true d

section
variable (k2 : ℚ)

/-- drop probability of `a` given report `r`, weak act at `θ`, order model `ctx` -/
def D (ctx : Ctx) (M : Mech) (θ : Theta) (a : Pos) (r : Bits) : ℚ :=
  M.x r a + ∑ c, ∑ b, Pb θ c b *
    (M.y1 r c b a + ∑ c2, ∑ b2, Pb2 k2 ctx θ c c2 b2 * M.y2 r c b c2 b2 a)

def Drop (ctx : Ctx) (M : Mech) (θ : Theta) (a : Pos) : ℚ :=
  ∑ s, P1 ctx θ s * D k2 ctx M θ a s

def Err (ctx : Ctx) (M : Mech) : ℚ := 1 - (1/4) * ∑ θ, Drop k2 ctx M θ θ

def Pass (ctx : Ctx) (M : Mech) (θ : Theta) (k : Pos) : ℚ := 1 - Drop k2 ctx M θ k

def FairF (ctx : Ctx) (ε : ℚ) (M : Mech) : Prop :=
  ∀ θ k θ' k', (k = θ ↔ k' = θ') → |Pass k2 ctx M θ k - Pass k2 ctx M θ' k'| ≤ ε

def Gain (ctx : Ctx) (M : Mech) (s : Bits) (a : Pos) (r' : Bits) : ℚ :=
  (1/4) * ∑ θ, P1 ctx θ s * (D k2 ctx M θ a r' - D k2 ctx M θ a s)

def IC (ctx : Ctx) (δ : ℚ) (M : Mech) : Prop :=
  ∀ s r' a, Gain k2 ctx M s a r' ≤ δ * Ps ctx s ∧ -Gain k2 ctx M s a r' ≤ δ * Ps ctx s

def Feasible (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (M : Mech) : Prop :=
  Valid M ∧ ∀ ctx ∈ Φ, FairF k2 ctx ε M ∧ ∀ d, δ = some d → IC k2 ctx d M

def MaxErr (Φ : Finset Ctx) (M : Mech) : ℚ :=
  if h : Φ.Nonempty then Φ.sup' h (fun c => Err k2 c M) else 0

def Attain (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) : Set ℚ :=
  {v | ∃ M, Feasible k2 Φ ε δ M ∧ MaxErr k2 Φ M = v}

end

theorem isLeast_of {k2 : ℚ} {Φ : Finset Ctx} {ε : ℚ} {δ : Option ℚ} {v : ℚ}
    (ach : ∃ M, Feasible k2 Φ ε δ M ∧ MaxErr k2 Φ M = v)
    (low : ∀ M, Feasible k2 Φ ε δ M → v ≤ MaxErr k2 Φ M) :
    IsLeast (Attain k2 Φ ε δ) v :=
  ⟨ach, by rintro _ ⟨M, hM, rfl⟩; exact low M hM⟩

/-- under `none` nothing depends on `k2` -/
theorem attain_none_indep (k2 k2' : ℚ) (ε : ℚ) (δ : Option ℚ) :
    Attain k2 {Ctx.none} ε δ = Attain k2' {Ctx.none} ε δ := by
  have hD : ∀ M θ a r, D k2 .none M θ a r = D k2' .none M θ a r := fun _ _ _ _ => rfl
  have key : ∀ k k' : ℚ, (∀ M θ a r, D k .none M θ a r = D k' .none M θ a r) →
      Attain k {Ctx.none} ε δ ⊆ Attain k' {Ctx.none} ε δ := by
    intro k k' h v ⟨M, ⟨hV, hF⟩, hv⟩
    refine ⟨M, ⟨hV, fun c hc => ?_⟩, ?_⟩
    · simp only [Finset.mem_singleton] at hc; subst hc
      obtain ⟨hf, hi⟩ := hF .none (by simp)
      refine ⟨fun θ k₁ θ' k₁' hk => ?_, fun d hd s r' a => ?_⟩
      · have := hf θ k₁ θ' k₁' hk
        simpa only [FairF, Pass, Drop, h] using this
      · have := hi d hd s r' a
        simpa only [Gain, h] using this
    · rw [← hv]; simp [MaxErr, Err, Drop, h]
  exact Set.Subset.antisymm (key k2 k2' hD) (key k2' k2 fun M θ a r => (hD M θ a r).symm)

theorem sum_ctx {β : Type*} [AddCommMonoid β] (f : Ctx → β) :
    ∑ c, f c = f .none + f .contrast := by
  rw [show (Finset.univ : Finset Ctx) = {.none, .contrast} from rfl]
  simp

end M4.C
