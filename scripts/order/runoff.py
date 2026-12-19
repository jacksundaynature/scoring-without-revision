"""Section 12.15: selection rules for the last finalist place -- total score (T) versus a vote when the
3rd-4th margin is small (V_d).

Online scoring is the engine of m1order.py (unchanged).  All selection rules are applied afterwards:
  T        the three largest totals T_i + 0.5 u_i advance (u_i act-level, random tie-break).
  V_d      places 1-2 by totals; if T(3rd) - T(4th) <= d (integer points), the last place is decided by a
           vote of the J judges (J odd, simple majority); otherwise as T.  d = inf: always vote.
           Vote models (each judge, for the 3rd and 4th by totals):
             a-perc  the act with the higher own score; equal scores -> the higher own perception
             a-rand  the act with the higher own score; equal scores -> coin (act-level uniform w)
             b       the act with the higher own perception after all acts (no position penalty, no
                     rounding, no consistency constraint)
             b-mem   as b with memory noise: perception + omega * m, m ~ N(0,1) per judge and act, omega=0.5
  C_d      as V_d, but all acts ranked 3rd or lower with total within d of the 3rd are candidates; each
           judge votes for one candidate (c-a: highest own score, equal scores -> higher perception;
           c-b: highest perception); plurality, ties between candidates broken by totals.
Extra random arrays (memory noise m, coin w) come from default_rng(seed + 7) and are attached to acts.

Metrics: exact top-3, P(true 3rd advances), expected loss = sum of the true top-3 qualities minus the sum
of the qualities selected, Pi(k), D_adv; vote frequency, overturn frequency (vote selects the act ranked
4th, or for C_d any act other than the 3rd), share of 1-vote majorities among votes (pair models);
order sensitivity: (s34) exchange all act-level draws of the acts ranked 3rd and 4th by totals between
their positions, rescore the contest, apply the same rule, and record whether the selected set of acts
changes (also given margin <= 1, and whether the former 4th now advances); (srand) the same for two
positions chosen uniformly at random.
usage: python3 runoff.py [N] [seed]
"""
import sys, json, time
import numpy as np
import m1order as M

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2851501
DS = [0, 1, 2, 3, 5, 7, 10, np.inf]
OMEGA = 0.5
BATCH = min(25000, N)
A0 = dict(disc="A", lam=0.25)
STEP = dict(eta_shape="step", eta_len=3)
MECH = [("R1", "base", dict(rule="R1")),
        ("R3 base", "base", dict(rule="R3")),
        ("R1 + step 1.5", "anchor", dict(rule="R1", eta=1.5, **STEP)),
        ("R3 theta=0.5 + step 2", "anchor", dict(rule="R3", theta=0.5, eta=2.0, **STEP)),
        ("HEAP-b", "base", dict(rule="HEAP", tie="block"))]


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


ACT2 = ("q", "c", "u")          # act-level arrays (N, n)
ACT3 = ("e", "v", "mem", "w")   # act-level arrays (N, J, n)


def swap(R, i, j):
    R2 = dict(R); r = np.arange(len(i))
    for k in ACT2:
        v = R[k].copy(); a, b = v[r, i].copy(), v[r, j].copy(); v[r, i], v[r, j] = b, a; R2[k] = v
    for k in ACT3:
        v = R[k].copy(); a, b = v[r, :, i].copy(), v[r, :, j].copy(); v[r, :, i], v[r, :, j] = b, a; R2[k] = v
    return R2


def methods():
    out = [("T", None, None)]
    for d in DS:
        for vm in ("a-perc", "a-rand", "b", "b-mem"):
            out.append((f"V{d} {vm}", d, vm))
        for vm in ("c-a", "c-b"):
            out.append((f"C{d} {vm}", d, vm))
    return out


def select(S, X, R, d, vm):
    """Return adv (N,n) bool and info dict."""
    Nn, J, n = S.shape
    T = S.sum(1); Tt = T + 0.5 * R["u"]
    order = np.argsort(-Tt, axis=1)
    r = np.arange(Nn)
    adv = np.zeros((Nn, n), bool)
    np.put_along_axis(adv, order[:, :2], True, axis=1)
    i3, i4 = order[:, 2], order[:, 3]
    gap = T[r, i3] - T[r, i4]
    info = dict(vote=np.zeros(Nn, bool), over=np.zeros(Nn, bool), one=np.zeros(Nn, bool), gap=gap)
    if d is None:
        adv[r, i3] = True
        return adv, info
    vote = gap <= d
    if vm.startswith("c"):
        cand = (T[r, i3][:, None] - T <= d) & vote[:, None]
        rk = np.argsort(order, axis=1)                    # rank 0..n-1 of each position
        cand &= rk >= 2
        if vm == "c-a":
            key = S * 1000.0 + X                           # own score first, perception breaks ties
        else:
            key = X
        key = np.where(cand[:, None, :], key, -np.inf)
        choice = key.argmax(-1)                            # (N, J)
        votes = np.zeros((Nn, n))
        for j in range(J):
            np.add.at(votes, (r, choice[:, j]), 1)
        score = np.where(cand, votes * 1e4 + Tt, -np.inf)
        win = np.where(vote, score.argmax(1), i3)
        adv[r, win] = True
        info.update(vote=vote, over=vote & (win != i3))
        return adv, info
    s3, s4 = S[r, :, i3], S[r, :, i4]                    # (N, J)
    x3, x4 = X[r, :, i3], X[r, :, i4]
    if vm == "a-perc":
        pref3 = (s3 > s4) | ((s3 == s4) & (x3 > x4))
    elif vm == "a-rand":
        w3, w4 = R["w"][r, :, i3], R["w"][r, :, i4]
        pref3 = (s3 > s4) | ((s3 == s4) & (w3 > w4))
    elif vm == "b":
        pref3 = x3 > x4
    else:
        m3, m4 = R["mem"][r, :, i3], R["mem"][r, :, i4]
        pref3 = x3 + OMEGA * m3 > x4 + OMEGA * m4
    n3 = pref3.sum(1)
    win3 = n3 * 2 > J
    win = np.where(vote & ~win3, i4, i3)
    adv[r, win] = True
    info.update(vote=vote, over=vote & ~win3, one=vote & (np.abs(2 * n3 - J) == 1))
    return adv, info


def metrics(adv, R):
    """Sums and counts (combined over batches)."""
    tr = np.argsort(np.argsort(-R["q"], axis=1), axis=1) + 1
    top = tr <= 3
    loss = (R["q"] * top).sum(1) - (R["q"] * adv).sum(1)
    out = dict(exact=((adv == top).all(1).sum(), len(adv)), p3=(adv[tr == 3].sum(), len(adv)),
               loss=(loss.sum(), len(adv)), pi1=(adv[:, 0].sum(), len(adv)), pi10=(adv[:, -1].sum(), len(adv)))
    for r_ in (3, 4):
        for k in (0, 9):
            m = tr[:, k] == r_
            out[f"P{r_}_{k}"] = (adv[m, k].sum(), m.sum())
    return out


def run_batch(p, J, seed, acc):
    Nb = BATCH
    R = M.draw(Nb, 10, J, seed)
    g = np.random.default_rng(seed + 7)
    R["mem"] = g.standard_normal((Nb, J, 10)); R["w"] = g.random((Nb, J, 10))
    o = M.simulate(p, R); S, X = o["S"], o["X"]
    Tt = S.sum(1) + 0.5 * R["u"]
    order = np.argsort(-Tt, axis=1); i3, i4 = order[:, 2], order[:, 3]
    r = np.arange(Nb); gap = S.sum(1)[r, i3] - S.sum(1)[r, i4]
    small = gap <= 1
    Rs = swap(R, i3, i4); os_ = M.simulate(p, Rs)
    ii = g.integers(0, 10, Nb); jj = (ii + g.integers(1, 10, Nb)) % 10
    Rr = swap(R, ii, jj); or_ = M.simulate(p, Rr)
    for lab, d, vm in methods():
        adv, info = select(S, X, R, d, vm)
        m = metrics(adv, R)
        a2, _ = select(os_["S"], os_["X"], Rs, d, vm)
        a2b = a2.copy(); a2b[r, i3], a2b[r, i4] = a2[r, i4], a2[r, i3]      # back to act identity
        ch = (a2b != adv).any(1)
        a3, _ = select(or_["S"], or_["X"], Rr, d, vm)
        a3b = a3.copy(); a3b[r, ii], a3b[r, jj] = a3[r, jj], a3[r, ii]
        m.update(s34=(ch.sum(), Nb), s34_g1=(ch[small].sum(), small.sum()), f4_g1=(a2[r, i3][small].sum(), small.sum()),
                 srand=((a3b != adv).any(1).sum(), Nb), vote=(info["vote"].sum(), Nb), over=(info["over"].sum(), Nb),
                 one=(info["one"].sum(), info["vote"].sum()), g1=(small.sum(), Nb))
        a = acc.setdefault(lab, {})
        for k, (x, n) in m.items():
            x0, n0 = a.get(k, (0.0, 0)); a[k] = (x0 + float(x), n0 + int(n))


def run_config(p, J, seed):
    acc = {}
    for b in range(N // BATCH):
        run_batch(p, J, seed + 1000 * b, acc)
    res = {}
    for lab, a in acc.items():
        v = {k: x / max(n, 1) for k, (x, n) in a.items()}
        v["dadv"] = (v["P3_9"] - v["P3_0"] + v["P4_9"] - v["P4_0"]) / 2
        v["n_g1"] = a["s34_g1"][1]; v["n_vote"] = a["one"][1]
        res[lab] = v
    return res


if __name__ == "__main__":
    t0 = time.time()
    allres = {}
    for J in (7, 9):
        for reg in ("N", "A"):
            for lab, base, kw in MECH:
                p = load(base); p.update(kw); p["J"] = J
                if reg == "A": p.update(A0)
                key = f"J={J} | {reg} | {lab}"
                allres[key] = run_config(p, J, SEED)
                rT = allres[key]["T"]
                print(f"{key}: T exact {rT['exact']:.4f}, s34 {rT['s34']:.4f}; elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump(allres, open("out_runoff.json", "w"))
    print(f"N = {N} contests per configuration, seed {SEED}; elapsed {time.time()-t0:.0f}s")
