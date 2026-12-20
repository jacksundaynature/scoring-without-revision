import M4.C.Duality
import M4.Achieve

/-!
# Achievability in M4c: tabulated mechanisms

The drop probabilities of the tabulated mechanism are first identified with a table `T`
(`hT`, checked by evaluation); (F), (I) and the error are then checked on `T`.
-/

open Finset

namespace M4.C

def ofTables (xt : Fin 16 → Pos → ℚ) (y1t : Fin 16 → Pos → Bool → Pos → ℚ)
    (y2t : Fin 16 → Pos → Bool → Pos → Bool → Pos → ℚ) : Mech where
  x r d := xt (ofBits r) d
  y1 r c b d := y1t (ofBits r) c b d
  y2 r c b c2 b2 d := y2t (ofBits r) c b c2 b2 d

section
variable (k2 : ℚ) (xt : Fin 16 → Pos → ℚ) (y1t : Fin 16 → Pos → Bool → Pos → ℚ)
  (y2t : Fin 16 → Pos → Bool → Pos → Bool → Pos → ℚ) (T : Ctx → Theta → Pos → Fin 16 → ℚ)

def Dt (ctx : Ctx) (θ : Theta) (a : Pos) (i : Fin 16) : ℚ :=
  xt i a + ∑ c, ∑ b, Pb θ c b *
    (y1t i c b a + ∑ c2, ∑ b2, Pb2 k2 ctx θ c c2 b2 * y2t i c b c2 b2 a)

def br1t (i : Fin 16) (c : Pos) (b : Bool) : ℚ :=
  ∑ d, y1t i c b d + ∑ c2, ∑ d, y2t i c b c2 false d

def DropT (ctx : Ctx) (θ : Theta) (a : Pos) : ℚ := ∑ i : Fin 16, P1 ctx θ (toBits i) * T ctx θ a i

def PassT (ctx : Ctx) (θ : Theta) (k : Pos) : ℚ := 1 - DropT T ctx θ k

def ErrT (ctx : Ctx) : ℚ := 1 - (1/4) * ∑ θ, DropT T ctx θ θ

def GainT (ctx : Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) : ℚ :=
  (1/4) * ∑ θ, P1 ctx θ (toBits s) * (T ctx θ a r - T ctx θ a s)

/-- (I) on the table -/
def ICt' (ctx : Ctx) : Option ℚ → Prop
  | none => True
  | some d => ∀ s r a, GainT T ctx s a r ≤ d * Ps ctx (toBits s) ∧
      -GainT T ctx s a r ≤ d * Ps ctx (toBits s)

theorem D_ofTables (ctx : Ctx) (θ : Theta) (a : Pos) (i : Fin 16) :
    D k2 ctx (ofTables xt y1t y2t) θ a (toBits i) = Dt k2 xt y1t y2t ctx θ a i := by
  simp [D, ofTables, Dt, ofBits_toBits]

variable {k2 xt y1t y2t T}

theorem Drop_ofTables (hT : ∀ ctx θ a i, Dt k2 xt y1t y2t ctx θ a i = T ctx θ a i)
    (ctx : Ctx) (θ : Theta) (a : Pos) :
    Drop k2 ctx (ofTables xt y1t y2t) θ a = DropT T ctx θ a := by
  unfold Drop DropT; rw [sum_bits]; simp only [D_ofTables, hT]

theorem Err_ofTables (hT : ∀ ctx θ a i, Dt k2 xt y1t y2t ctx θ a i = T ctx θ a i) (ctx : Ctx) :
    Err k2 ctx (ofTables xt y1t y2t) = ErrT T ctx := by
  simp only [Err, ErrT, Drop_ofTables hT]

theorem feasible_of_tables (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ)
    (hT : ∀ ctx θ a i, Dt k2 xt y1t y2t ctx θ a i = T ctx θ a i)
    (hx : ∀ i d, 0 ≤ xt i d) (hy1 : ∀ i c b d, 0 ≤ y1t i c b d)
    (hy2 : ∀ i c b c2 b2 d, 0 ≤ y2t i c b c2 b2 d)
    (hn : ∀ i, ∑ d, xt i d + ∑ c, br1t y1t y2t i c false = 1)
    (hc1 : ∀ i c, br1t y1t y2t i c false = br1t y1t y2t i c true)
    (hc2 : ∀ i c b c2, ∑ d, y2t i c b c2 false d = ∑ d, y2t i c b c2 true d)
    (hΦ : ∀ ctx ∈ Φ, (∀ θ k θ' k', (k = θ ↔ k' = θ') →
        |PassT T ctx θ k - PassT T ctx θ' k'| ≤ ε) ∧ ICt' T ctx δ) :
    Feasible k2 Φ ε δ (ofTables xt y1t y2t) := by
  refine ⟨⟨fun r d => hx _ d, fun r c b d => hy1 _ c b d, fun r c b c2 b2 d => hy2 _ c b c2 b2 d,
    fun r => hn _, fun r c => hc1 _ c, fun r c b c2 => hc2 _ c b c2⟩, fun ctx hctx => ⟨?_, ?_⟩⟩
  · intro θ k θ' k' hk
    simpa only [Pass, Drop_ofTables hT, PassT] using (hΦ ctx hctx).1 θ k θ' k' hk
  · intro d hd s r' a
    have hI := (hΦ ctx hctx).2
    rw [hd] at hI
    simp only [ICt'] at hI
    rw [← toBits_ofBits s, ← toBits_ofBits r']
    have := hI (ofBits s) (ofBits r') a
    simpa only [Gain, GainT, D_ofTables, hT] using this
end

theorem forall_ctx (p : Ctx → Prop) (h0 : p .none) (h1 : p .contrast) : ∀ c, p c := by
  intro c; cases c <;> assumption

end M4.C

namespace M4.C

theorem maxErr_single (k2 : ℚ) (c : Ctx) (M : Mech) : MaxErr k2 {c} M = Err k2 c M := by
  simp [MaxErr]

theorem maxErr_pair (k2 : ℚ) (M : Mech) :
    MaxErr k2 {Ctx.none, Ctx.contrast} M = max (Err k2 .none M) (Err k2 .contrast M) := by
  simp [MaxErr, Finset.sup'_insert]

end M4.C
