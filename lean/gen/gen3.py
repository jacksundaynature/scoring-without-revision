"""Generate Lean certificate files M4/C/Cert/<ns>{Data,Lower,Achieve}.lean for model M4c (class A)
from ../theory/out_c_cert_A_*.json.

Usage (from gen/): python3 gen3.py THEORY_DIR OUT_DIR [names...]
Names: A00 A01 Ai10 Ai11 Aii10 Aii11.
Everything is re-checked in exact arithmetic here (primal feasibility and objective; dual column
conditions and value) before writing, and re-checked again by the Lean kernel.
"""
import json, ast, sys, os
from fractions import Fraction as Fr

sys.argv, _args = sys.argv[:1] + ["", ""], sys.argv
from gen import code, bits, P1, lit, vec, row_lean  # noqa: E402
sys.argv = _args

THEORY, OUT = sys.argv[1], sys.argv[2]
CTXS = (0, 1)
CTXN = {0: ".none", 1: ".contrast"}

def Pb(th, c, b):
    p = Fr(1, 4) if c == th else Fr(3, 4)
    return p if b else 1 - p

def q2(k2, ctx, th, c1, c2):
    p = Fr(1, 4) if c2 == th else Fr(3, 4)
    if ctx == 1 and c1 != c2:
        if c1 == th: p += k2
        elif c2 == th: p -= k2
    return p

def Pb2(k2, ctx, th, c1, c2, b):
    p = q2(k2, ctx, th, c1, c2)
    return p if b else 1 - p

def Ps(ctx, i): return sum(P1(ctx, th, i) for th in range(4)) / 4

R16, F4, B2 = range(16), range(4), (0, 1)

def gen(name):
    st = {"A00": ("e00", None), "A01": ("e01", None), "Ai10": ("i_e10", "i"), "Ai11": ("i_e11", "i"),
          "Aii10": ("ii_e10", "ii"), "Aii11": ("ii_e11", "ii")}[name]
    src = f"out_c_cert_A_{st[0]}.json"
    k2 = Fr(1, 4) if st[1] == "ii" else Fr(0)
    k2l = "(1/4)" if st[1] == "ii" else "0"
    two = st[1] is not None
    hasI = st[0].endswith("1")
    ctxs = (0, 1) if two else (0,)
    fam = "{Ctx.none, Ctx.contrast}" if two else "{Ctx.none}"
    delta = "(some (1/4))" if hasI else "none"
    d = json.load(open(os.path.join(THEORY, src)))
    assert d["lower_equals_upper"]
    val = Fr(d["value"])
    # ---- primal
    xt = {(i, a): Fr(0) for i in R16 for a in F4}
    y1 = {(i, c, b, a): Fr(0) for i in R16 for c in F4 for b in B2 for a in F4}
    y2 = {(i, c, b, c2, b2, a): Fr(0) for i in R16 for c in F4 for b in B2 for c2 in F4 for b2 in B2 for a in F4}
    for nm, v in d["primal"]:
        n = ast.literal_eval(nm)
        if n[0] == "x": xt[(code(n[1]), n[2])] = Fr(v)
        elif n[0] == "y1": y1[(code(n[1]),) + tuple(n[2:])] = Fr(v)
        elif n[0] == "y2": y2[(code(n[1]),) + tuple(n[2:])] = Fr(v)
    assert all(v >= 0 for v in list(xt.values()) + list(y1.values()) + list(y2.values()))
    def br1(i, c, b): return sum(y1[(i, c, b, a)] for a in F4) + sum(y2[(i, c, b, c2, 0, a)] for c2 in F4 for a in F4)
    for i in R16:
        assert sum(xt[(i, a)] for a in F4) + sum(br1(i, c, 0) for c in F4) == 1
        for c in F4:
            assert br1(i, c, 0) == br1(i, c, 1)
            for b in B2:
                for c2 in F4:
                    assert sum(y2[(i, c, b, c2, 0, a)] for a in F4) == sum(y2[(i, c, b, c2, 1, a)] for a in F4)
    T = {}
    for ctx in CTXS:
        for th in F4:
            for a in F4:
                for i in R16:
                    T[(ctx, th, a, i)] = xt[(i, a)] + sum(Pb(th, c, b) * (y1[(i, c, b, a)] + sum(
                        Pb2(k2, ctx, th, c, c2, b2) * y2[(i, c, b, c2, b2, a)] for c2 in F4 for b2 in B2))
                        for c in F4 for b in B2)
    def drop(ctx, th, a): return sum(P1(ctx, th, i) * T[(ctx, th, a, i)] for i in R16)
    errs = [1 - Fr(1, 4) * sum(drop(ctx, th, th) for th in F4) for ctx in ctxs]
    assert max(errs) == val, (errs, val)
    for ctx in ctxs:
        P = {(th, k): 1 - drop(ctx, th, k) for th in F4 for k in F4}
        for (th, k) in P:
            for (t2, k2_) in P:
                if (k == th) == (k2_ == t2): assert abs(P[(th, k)] - P[(t2, k2_)]) <= Fr(1, 10)
        if hasI:
            for s in R16:
                for r in R16:
                    for a in F4:
                        g = Fr(1, 4) * sum(P1(ctx, th, s) * (T[(ctx, th, a, r)] - T[(ctx, th, a, s)]) for th in F4)
                        assert abs(g) <= Fr(1, 4) * Ps(ctx, s)
    # ---- dual
    rows = [(ast.literal_eval(t), Fr(v)) for t, v in d["dual_ub"]]
    vN = [Fr(0)] * 16
    vC1 = {(i, c): Fr(0) for i in R16 for c in F4}
    vC2 = {(i, c, b, c2): Fr(0) for i in R16 for c in F4 for b in B2 for c2 in F4}
    for t, v in d["dual_eq"]:
        t = ast.literal_eval(t)
        if t[0] == "norm": vN[code(t[1])] = Fr(v)
        elif t[0] == "cons1": vC1[(code(t[1]), t[2])] = Fr(v)
        elif t[0] == "cons2": vC2[(code(t[1]), t[2], t[3], t[4])] = Fr(v)
        else: raise ValueError(t)
    W = {}
    def add(c, th, a, i, v): W[(c, th, a, i)] = W.get((c, th, a, i), 0) + v
    for t, u in rows:
        assert u <= 0
        k = t[0]
        if k == "err":
            for th in F4:
                for i in R16: add(t[1], th, th, i, -u * Fr(1, 4) * P1(t[1], th, i))
        elif k in ("F_lo", "F_hi"):
            sg = 1 if k == "F_lo" else -1
            for i in R16: add(t[1], t[2], t[3], i, sg * u * P1(t[1], t[2], i))
        else:
            c, s, a, r = t[1], code(t[2]), t[3], code(t[4])
            sg = 1 if k == "I+" else -1
            for th in F4:
                g = sg * u * Fr(1, 4) * P1(c, th, s)
                add(c, th, a, r, g); add(c, th, a, s, -g)
    def Wg(c, th, a, i): return W.get((c, th, a, i), Fr(0))
    def e1(i, c, b): return -vC1[(i, c)] if b else vN[i] + vC1[(i, c)]
    def e2(i, c, b, c2, b2): return -vC2[(i, c, b, c2)] if b2 else e1(i, c, b) + vC2[(i, c, b, c2)]
    for i in R16:
        for a in F4:
            assert sum(Wg(c, th, a, i) for c in CTXS for th in F4) + vN[i] <= 0
            for c in F4:
                for b in B2:
                    assert sum(Wg(x, th, a, i) * Pb(th, c, b) for x in CTXS for th in F4) + e1(i, c, b) <= 0
                    for c2 in F4:
                        for b2 in B2:
                            assert sum(Wg(x, th, a, i) * Pb(th, c, b) * Pb2(k2, x, th, c, c2, b2)
                                       for x in CTXS for th in F4) + e2(i, c, b, c2, b2) <= 0, (i, a, c, b, c2, b2)
    def rhs(t):
        k = t[0]
        if k == "err": return Fr(-1)
        if k == "F_lo": return Fr(1)
        if k == "F_hi": return Fr(1, 10) - 1
        return Fr(1, 4) * Ps(t[1], code(t[2]))
    assert sum(u * rhs(t) for t, u in rows) + sum(vN) == val
    # ---- write
    ns = f"C{name}"
    def vnest(f, dims, idx=()):
        if not dims:
            return lit(f(*idx))
        subs = [vnest(f, dims[1:], idx + (j,)) for j in dims[0]]
        if all(s == "0" for s in subs): return "0"
        return vec(subs)
    def ctxfun(f, dims, ty):
        return (f"fun\n  | .none => {vnest(lambda *a: f(0, *a), dims)}\n"
                f"  | .contrast => {vnest(lambda *a: f(1, *a), dims)}")
    data = f"import M4.C.Achieve\n\n/-! Certificate data for M4c, class A, {st[0].replace('_', ' ')} " \
           f"(generated by gen/gen3.py from {src}). -/\n\nnamespace M4.C.{ns}\n\n"
    data += f"def val : ℚ := {lit(val)}\n\n"
    data += "def xt : Fin 16 → Pos → ℚ :=\n  " + vnest(lambda i, a: xt[(i, a)], [R16, F4]) + "\n\n"
    data += "def y1t : Fin 16 → Pos → Bool → Pos → ℚ := fun i c b d =>\n  (if b then y1T else y1F) i c d\nwhere\n"
    data += "  y1F : Fin 16 → Pos → Pos → ℚ :=\n    " + vnest(lambda i, c, a: y1[(i, c, 0, a)], [R16, F4, F4]) + "\n"
    data += "  y1T : Fin 16 → Pos → Pos → ℚ :=\n    " + vnest(lambda i, c, a: y1[(i, c, 1, a)], [R16, F4, F4]) + "\n\n"
    for b in B2:
        for b2 in B2:
            data += f"def y2t{b}{b2} : Fin 16 → Pos → Pos → Pos → ℚ :=\n  " + \
                vnest(lambda i, c, c2, a: y2[(i, c, b, c2, b2, a)], [R16, F4, F4, F4]) + "\n\n"
    data += ("def y2t : Fin 16 → Pos → Bool → Pos → Bool → Pos → ℚ := fun i c b c2 b2 d =>\n"
             "  (if b then (if b2 then y2t11 else y2t10) else (if b2 then y2t01 else y2t00)) i c c2 d\n\n")
    data += "def T : Ctx → Theta → Pos → Fin 16 → ℚ := " + ctxfun(lambda c, th, a, i: T[(c, th, a, i)], [F4, F4, R16], "") + "\n\n"
    data += "def rows : List (Row × ℚ) :=\n  [" + ",\n   ".join(f"({row_lean(t)}, {lit(u)})" for t, u in rows) + "]\n\n"
    data += "def W : Ctx → Theta → Pos → Fin 16 → ℚ := " + ctxfun(lambda c, th, a, i: Wg(c, th, a, i), [F4, F4, R16], "") + "\n\n"
    data += "def vN : Fin 16 → ℚ := " + vec([lit(x) for x in vN]) + "\n\n"
    data += "def vC1 : Fin 16 → Pos → ℚ :=\n  " + vnest(lambda i, c: vC1[(i, c)], [R16, F4]) + "\n\n"
    for b in B2:
        data += f"def vC2{b} : Fin 16 → Pos → Pos → ℚ :=\n  " + vnest(lambda i, c, c2: vC2[(i, c, b, c2)], [R16, F4, F4]) + "\n\n"
    data += "def vC2 : Fin 16 → Pos → Bool → Pos → ℚ := fun i c b c2 => (if b then vC21 else vC20) i c c2\n\n"
    data += f"end M4.C.{ns}\n"
    os.makedirs(os.path.join(OUT, "M4", "C", "Cert"), exist_ok=True)
    open(os.path.join(OUT, "M4", "C", "Cert", f"{ns}Data.lean"), "w").write(data)
    # ---- Lower
    cw = []
    for ci in CTXS:
        for th in F4:
            for a in F4:
                cw.append(f"theorem cW_{ci}_{th}_{a} : ∀ i, Psi rows (bas (.inl ({CTXN[ci]}, {th}, {a}, i))) = "
                          f"W {CTXN[ci]} {th} {a} i := by decide +kernel\n")
    def wth(ci, th):
        return (f"(forall_fin4 (fun a => ∀ i, Psi rows (bas (.inl ({CTXN[ci]}, {th}, a, i))) = W {CTXN[ci]} {th} a i) "
                + " ".join(f"cW_{ci}_{th}_{a}" for a in F4) + ")")
    def wc(ci):
        return (f"(forall_fin4 (fun θ => ∀ a i, Psi rows (bas (.inl ({CTXN[ci]}, θ, a, i))) = W {CTXN[ci]} θ a i)\n      "
                + "\n      ".join(wth(ci, th) for th in F4) + ")")
    cy2 = "\n".join(f"theorem cy2_{i} : ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a {i} * Pb θ c b * Pb2 {k2l} ctx θ c c2 b2\n"
                    f"    + e2 vN vC1 vC2 {i} c b c2 b2 ≤ 0 := by decide +kernel\n" for i in R16)
    lo = f"""import M4.C.Cert.{ns}Data

set_option Elab.async false

namespace M4.C.{ns}

theorem cRows : ∀ p ∈ rows, p.2 ≤ 0 ∧ rowOK {fam} {'true' if hasI else 'false'} p.1 := by decide +kernel

{''.join(cw)}
theorem cW : ∀ c θ a i, Psi rows (bas (.inl (c, θ, a, i))) = W c θ a i :=
  forall_ctx (fun c => ∀ θ a i, Psi rows (bas (.inl (c, θ, a, i))) = W c θ a i)
    {wc(0)}
    {wc(1)}

theorem cAux : ∀ x : Aux, Psi rows (bas (.inr x)) = if x = .t then 1 else 0 := by decide +kernel

theorem cx : ∀ i a, ∑ ctx, ∑ θ, W ctx θ a i + vN i ≤ 0 := by decide +kernel

theorem cy1 : ∀ i a c b, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b + e1 vN vC1 i c b ≤ 0 := by decide +kernel

{cy2}
theorem cy2 : ∀ i a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 {k2l} ctx θ c c2 b2
    + e2 vN vC1 vC2 i c b c2 b2 ≤ 0 :=
  forall_fin16 (fun i => ∀ a c b c2 b2, ∑ ctx, ∑ θ, W ctx θ a i * Pb θ c b * Pb2 {k2l} ctx θ c c2 b2
    + e2 vN vC1 vC2 i c b c2 b2 ≤ 0) {' '.join(f'cy2_{i}' for i in R16)}

theorem cVal : val = (rows.map fun p => p.2 * rowRhs (1/10) (Option.getD {delta} 0) p.1).sum + ∑ i, vN i := by
  decide +kernel

theorem certOK : CertOK {k2l} {fam} (1/10) {delta} rows W vN vC1 vC2 val :=
  ⟨cRows, cW, cAux, cx, cy1, cy2, cVal⟩

/-- Lower bound (weak duality): every feasible M4c mechanism has worst-case error at least
`{lit(val)}`. -/
theorem lower : ∀ M, Feasible {k2l} {fam} (1/10) {delta} M → ({lit(val)} : ℚ) ≤ MaxErr {k2l} {fam} M :=
  lower_of_cert _ _ _ _ rows W vN vC1 vC2 _ certOK

end M4.C.{ns}
"""
    open(os.path.join(OUT, "M4", "C", "Cert", f"{ns}Lower.lean"), "w").write(lo)
    # ---- Achieve
    parts = []
    for ci in CTXS:
        for th in F4:
            parts.append(f"theorem tT_{ci}_{th} : ∀ a i, Dt {k2l} xt y1t y2t {CTXN[ci]} {th} a i = T {CTXN[ci]} {th} a i := by\n  decide +kernel\n")
    tTall = ("forall_ctx (fun c => ∀ θ a i, Dt " + k2l + " xt y1t y2t c θ a i = T c θ a i)\n    " +
             "\n    ".join(f"(forall_fin4 (fun θ => ∀ a i, Dt {k2l} xt y1t y2t {CTXN[ci]} θ a i = T {CTXN[ci]} θ a i) "
                            + " ".join(f"tT_{ci}_{th}" for th in F4) + ")" for ci in CTXS))
    for ci in ctxs:
        c = CTXN[ci]
        for th in F4:
            parts.append(f"theorem tF_{ci}_{th} : ∀ k θ' k', (k = ({th} : Fin 4) ↔ k' = θ') →\n"
                         f"    |PassT T {c} {th} k - PassT T {c} θ' k'| ≤ 1/10 := by decide +kernel\n")
        if hasI:
            for s in R16:
                parts.append(f"theorem tI_{ci}_{s} : ∀ r a, GainT T {c} {s} a r ≤ 1/4 * Ps {c} (toBits {s}) ∧\n"
                             f"    -GainT T {c} {s} a r ≤ 1/4 * Ps {c} (toBits {s}) := by decide +kernel\n")
    def ctxproof(ci):
        c = CTXN[ci]
        F = (f"(forall_fin4 (fun θ => ∀ k θ' k', (k = θ ↔ k' = θ') → |PassT T {c} θ k - PassT T {c} θ' k'| ≤ 1/10) "
             + " ".join(f"tF_{ci}_{th}" for th in F4) + ")")
        if hasI:
            I = (f"(forall_fin16 (fun s => ∀ r a, GainT T {c} s a r ≤ 1/4 * Ps {c} (toBits s) ∧ "
                 f"-GainT T {c} s a r ≤ 1/4 * Ps {c} (toBits s)) " + " ".join(f"tI_{ci}_{s}" for s in R16) + ")")
        else:
            I = "trivial"
        return f"⟨{F},\n      {I}⟩"
    if two:
        ctxall = f"forall_mem_pair (P := fun c => _)\n    {ctxproof(0)}\n    {ctxproof(1)}"
        errl = "max (ErrT T .none) (ErrT T .contrast)"
        rwl = f"rw [maxErr_pair, Err_ofTables tT, Err_ofTables tT]"
    else:
        ctxall = f"forall_mem_single (P := fun c => _) {ctxproof(0)}"
        errl = "ErrT T .none"
        rwl = f"rw [maxErr_single, Err_ofTables tT]"
    pj = "\n".join(parts)
    ach = f"""import M4.C.Cert.{ns}Data

set_option Elab.async false

namespace M4.C.{ns}

theorem tX : ∀ i d, 0 ≤ xt i d := by decide +kernel
theorem tY1 : ∀ i c b d, 0 ≤ y1t i c b d := by decide +kernel
{''.join(f"theorem tY2_{i} : ∀ c b c2 b2 d, 0 ≤ y2t {i} c b c2 b2 d := by decide +kernel{chr(10)}" for i in R16)}theorem tY2 : ∀ i c b c2 b2 d, 0 ≤ y2t i c b c2 b2 d :=
  forall_fin16 (fun i => ∀ c b c2 b2 d, 0 ≤ y2t i c b c2 b2 d) {' '.join(f'tY2_{i}' for i in R16)}
theorem tN : ∀ i, ∑ d, xt i d + ∑ c, br1t y1t y2t i c false = 1 := by decide +kernel
theorem tC1 : ∀ i c, br1t y1t y2t i c false = br1t y1t y2t i c true := by decide +kernel
theorem tC2 : ∀ i c b c2, ∑ d, y2t i c b c2 false d = ∑ d, y2t i c b c2 true d := by decide +kernel

{pj}
theorem tT : ∀ c θ a i, Dt {k2l} xt y1t y2t c θ a i = T c θ a i :=
  {tTall}

theorem errt : {errl} = ({lit(val)} : ℚ) := by
  decide +kernel

/-- Achievability: the tabulated M4c mechanism is feasible and has worst-case error `{lit(val)}`. -/
theorem achieve : ∃ M, Feasible {k2l} {fam} (1/10) {delta} M ∧ MaxErr {k2l} {fam} M = ({lit(val)} : ℚ) :=
  ⟨ofTables xt y1t y2t, feasible_of_tables _ _ _ tT tX tY1 tY2 tN tC1 tC2
    ({ctxall}), by
    {rwl}; exact errt⟩

end M4.C.{ns}
"""
    open(os.path.join(OUT, "M4", "C", "Cert", f"{ns}Achieve.lean"), "w").write(ach)
    print(ns, "value", val, "rows", len(rows), "data bytes", len(data))

if __name__ == "__main__":
    for w in (sys.argv[3:] or ["A00", "A01", "Ai10", "Ai11", "Aii10", "Aii11"]):
        gen(w)
