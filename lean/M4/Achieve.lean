import M4.Basic

/-!
# Achievability: concrete mechanisms given by tables on `Fin 16`

`ofTables xt yt` is the mechanism whose entries at report `r` are read from row `ofBits r`.
`feasible_of_tables` reduces feasibility to the decidable check `TablesOK`, and
`Err_ofTables` computes the error from the tables.
-/

open Finset

namespace M4

def ofTables (xt : Fin 16 → Pos → ℚ) (yt : Fin 16 → Pos → Bool → Pos → ℚ) : Mech where
  x r d := xt (ofBits r) d
  y r c b d := yt (ofBits r) c b d

section
variable (xt : Fin 16 → Pos → ℚ) (yt : Fin 16 → Pos → Bool → Pos → ℚ)

def Dt (θ : Theta) (a : Pos) (i : Fin 16) : ℚ := xt i a + ∑ c, ∑ b, Pb θ c b * yt i c b a

def Dropt (ctx : Ctx) (θ : Theta) (a : Pos) : ℚ :=
  ∑ i : Fin 16, P1 ctx θ (toBits i) * Dt xt yt θ a i

def Errt (ctx : Ctx) : ℚ := 1 - (1/4) * ∑ θ, Dropt xt yt ctx θ θ

def Passt (ctx : Ctx) (θ : Theta) (k : Pos) : ℚ := 1 - Dropt xt yt ctx θ k

def Gaint (ctx : Ctx) (s : Fin 16) (a : Pos) (r : Fin 16) : ℚ :=
  (1/4) * ∑ θ, P1 ctx θ (toBits s) * (Dt xt yt θ a r - Dt xt yt θ a s)

def ICt (ctx : Ctx) : Option ℚ → Prop
  | none => True
  | some d => ∀ s r a, Gaint xt yt ctx s a r ≤ d * Ps ctx (toBits s) ∧
      -Gaint xt yt ctx s a r ≤ d * Ps ctx (toBits s)

instance (ctx : Ctx) (δ : Option ℚ) : Decidable (ICt xt yt ctx δ) := by
  cases δ <;> unfold ICt <;> infer_instance

def TablesOK (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ) : Prop :=
  (∀ i d, 0 ≤ xt i d) ∧ (∀ i c b d, 0 ≤ yt i c b d) ∧
  (∀ i, ∑ d, xt i d + ∑ c, ∑ d, yt i c false d = 1) ∧
  (∀ i c, ∑ d, yt i c false d = ∑ d, yt i c true d) ∧
  (R = 0 → ∀ i c b d, yt i c b d = 0) ∧
  (∀ ctx ∈ Φ, (∀ θ k θ' k', (k = θ ↔ k' = θ') →
      |Passt xt yt ctx θ k - Passt xt yt ctx θ' k'| ≤ ε) ∧ ICt xt yt ctx δ)

instance (Φ ε δ R) : Decidable (TablesOK xt yt Φ ε δ R) := by
  unfold TablesOK; infer_instance

theorem D_ofTables (θ : Theta) (a : Pos) (i : Fin 16) :
    D (ofTables xt yt) θ a (toBits i) = Dt xt yt θ a i := by
  simp [D, ofTables, Dt, ofBits_toBits]

theorem Drop_ofTables (ctx : Ctx) (θ : Theta) (a : Pos) :
    Drop ctx (ofTables xt yt) θ a = Dropt xt yt ctx θ a := by
  unfold Drop Dropt; rw [sum_bits]; simp only [D_ofTables]

theorem Err_ofTables (ctx : Ctx) : Err ctx (ofTables xt yt) = Errt xt yt ctx := by
  simp only [Err, Errt, Drop_ofTables]

theorem feasible_of_tables (Φ : Finset Ctx) (ε : ℚ) (δ : Option ℚ) (R : ℕ)
    (h : TablesOK xt yt Φ ε δ R) : Feasible Φ ε δ R (ofTables xt yt) := by
  obtain ⟨hx, hy, hn, hc, hz, hΦ⟩ := h
  refine ⟨⟨fun r d => hx _ d, fun r c b d => hy _ c b d, fun r => hn _, fun r c => hc _ c,
    fun h0 r c b d => hz h0 _ c b d⟩, fun ctx hctx => ⟨?_, ?_⟩⟩
  · intro θ k θ' k' hk
    simpa only [Pass, Drop_ofTables, Passt] using (hΦ ctx hctx).1 θ k θ' k' hk
  · intro d hd s r' a
    have hI := (hΦ ctx hctx).2
    rw [hd] at hI
    rw [← toBits_ofBits s, ← toBits_ofBits r']
    have := hI (ofBits s) (ofBits r') a
    simpa only [Gain, Gaint, D_ofTables] using this
end

theorem forall_mem_single {P : Ctx → Prop} (h : P .none) : ∀ c ∈ ({Ctx.none} : Finset Ctx), P c := by
  intro c hc; simp only [Finset.mem_singleton] at hc; subst hc; exact h

theorem forall_mem_pair {P : Ctx → Prop} (h0 : P .none) (h1 : P .contrast) :
    ∀ c ∈ ({Ctx.none, Ctx.contrast} : Finset Ctx), P c := by
  intro c hc; simp only [Finset.mem_insert, Finset.mem_singleton] at hc
  rcases hc with rfl | rfl <;> assumption

theorem maxErr_single (c : Ctx) (M : Mech) : MaxErr {c} M = Err c M := by
  simp [MaxErr]

theorem maxErr_pair (M : Mech) :
    MaxErr {Ctx.none, Ctx.contrast} M = max (Err .none M) (Err .contrast M) := by
  simp [MaxErr, Finset.sup'_insert]

end M4
