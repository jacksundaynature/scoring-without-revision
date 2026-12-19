#!/usr/bin/env python3
"""Rewriting t judges in the calibrated model (base set, R3, n = 10, scores 80..99).

For J in {7, 9}: N contests (common random numbers), honest scores from m1order.simulate.  Judges 1..t are
rewritten (judges are exchangeable in the model) by one of three fixed rewrites:
  (a) push : the act of true rank 4 gets 99, every other act 80;
  (b) rand : every score independently 80 or 99 with probability 1/2;
  (c) swap : the true top 3 get 80, every other act 99.
Rules: sum, trimmed sums (k = 1..(J-1)/2 - 1), median ((J-1)/2 trimmed), Borda (average ranks),
Copeland (draws 1/2), Kemeny (exact; dynamic programme over subsets for contests whose majority relation is
not a strict linear order).  Ties at the cut are broken by a uniform random key shared by the rules, except
Kemeny: among optimal orders the dynamic programme keeps the first maximiser in act-index order (argmax), and the
key is not used (ANS-294 (10); documentation only, no change to the computation).
Output: P(selected top 3 = true top 3) and P(selected top 3 differs from the same contest with t = 0), with SEs.
The rewrites are fixed strategies, not the worst case for each rule.
usage: python3 sim.py N SEED > out/sim.txt
"""
import sys, time, json, itertools
import numpy as np
import m1order as M

N_ACT, K = 10, 3


def rules_for(J):
    names = ["sum"] + [f"trim{k}" for k in range(1, (J - 1) // 2)] + ["median", "borda", "copeland", "kemeny"]
    return names


def agg(S, name, J, chunk=10000):
    """S (N, J, n) -> key (N, n), larger = better (computed in chunks to stay small in memory)."""
    return np.concatenate([agg1(S[i:i + chunk], name, J) for i in range(0, len(S), chunk)])


def agg1(S, name, J):
    if name == "sum":
        return S.sum(1)
    if name.startswith("trim") or name == "median":
        k = (J - 1) // 2 if name == "median" else int(name[4:])
        s = np.sort(S, axis=1)
        return s[:, k:J - k, :].sum(1)
    if name == "borda":
        lt = (S[:, :, None, :] < S[:, :, :, None]).sum(-1)          # (N,J,a): #b with s_b < s_a
        eq = (S[:, :, None, :] == S[:, :, :, None]).sum(-1) - 1
        return (lt + 0.5 * eq).sum(1)
    W = (S[:, :, :, None] > S[:, :, None, :]).sum(1)                 # W[N,a,b] = #judges a above b
    if name == "copeland":
        mg = W - W.transpose(0, 2, 1)
        return ((mg > 0) + 0.5 * (mg == 0)).sum(-1) - 0.5           # minus the diagonal draw
    if name == "kemeny":
        return kemeny_key(W)
    raise KeyError(name)


def kemeny_key(W):
    """returns a key whose top 3 is the top 3 of one Kemeny-optimal order (exact)."""
    N, n, _ = W.shape
    mg = W - W.transpose(0, 2, 1)
    cop = (mg > 0).sum(-1)
    strict_linear = (np.sort(cop, axis=1) == np.arange(n)[None, :]).all(1)
    key = cop.astype(float).copy()                                    # linear majority order: Kemeny = it
    allbad = np.nonzero(~strict_linear)[0]
    for c0 in range(0, len(allbad), 1000):
        bad = allbad[c0:c0 + 1000]
        Wb = W[bad].astype(np.float64)
        full = (1 << n) - 1
        bits = ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.float64)
        cs = np.einsum('sb,nab->nsa', 1 - bits, Wb)                 # (nb, 2^n, n)
        best = np.full((len(bad), 1 << n), -np.inf); best[:, 0] = 0.0
        arg = np.zeros((len(bad), 1 << n), np.int64)
        for S in range(1, 1 << n):
            ins = np.nonzero(bits[S])[0]
            cand = best[:, S ^ (1 << ins)] + cs[:, S, ins]
            j = cand.argmax(1)
            best[:, S] = cand[np.arange(len(bad)), j]; arg[:, S] = ins[j]
        # peel acts from the bottom until 3 remain
        S = np.full(len(bad), full)
        kb = np.zeros((len(bad), n))
        for r in range(n - K):
            a = arg[np.arange(len(bad)), S]
            kb[np.arange(len(bad)), a] = -1 - r                          # lower = removed earlier (worse)
            S = S ^ (1 << a)
        top = ((S[:, None] >> np.arange(n)[None, :]) & 1).astype(bool)
        kb[top] = 10.0
        key[bad] = kb
    return key


def top3(key, u):
    k = key + 1e-6 * u
    idx = np.argsort(-k, axis=1)[:, :K]
    sel = np.zeros(key.shape, bool)
    np.put_along_axis(sel, idx, True, axis=1)
    return sel


def attack(S, q, t, kind, rng):
    S2 = S.copy()
    if t == 0: return S2
    N, J, n = S.shape
    rank = np.argsort(np.argsort(-q, axis=1), axis=1)                # 0 = best
    if kind == "push":
        tgt = rank == 3
        S2[:, :t, :] = np.where(tgt[:, None, :], 99, 80)
    elif kind == "rand":
        S2[:, :t, :] = np.where(rng.random((N, t, n)) < 0.5, 80, 99)
    elif kind == "swap":
        S2[:, :t, :] = np.where((rank < 3)[:, None, :], 80, 99)
    return S2


def main(N, seed):
    t0 = time.time()
    base = json.load(open("calib_base.json"))
    print(f"# sim: base set (rule {base['rule']}), n=10, scores 80..99, N={N}, seed {seed}; SE in parentheses")
    res = {}
    for J in (7, 9):
        p = dict(M.DEFAULT); p.update(base); p["J"] = J; p["n"] = N_ACT
        R = M.draw(N, N_ACT, J, seed + J)
        S = M.simulate(p, R)["S"]
        q = R["q"]; u = R["u"]
        true = np.zeros(q.shape, bool)
        np.put_along_axis(true, np.argsort(-q, axis=1)[:, :K], True, axis=1)
        names = rules_for(J)
        sel0 = {nm: top3(agg(S, nm, J), u) for nm in names}
        print(f"\n## J = {J}  (rules {names})")
        print("| attack | t | rule | P(top 3 correct) | P(top 3 changed by the rewrite) |")
        print("|---|---|---|---|---|")
        for nm in names:
            c = (sel0[nm] == true).all(1)
            print(f"| none | 0 | {nm} | {c.mean():.4f} ({c.std()/np.sqrt(N):.4f}) | 0 |")
            res[(J, "none", 0, nm)] = (c.mean(), 0.0)
        rng = np.random.default_rng(seed + 100 + J)
        for kind in ("push", "rand", "swap"):
            for t in (1, 2, 3):
                S2 = attack(S, q, t, kind, rng)
                for nm in names:
                    s = top3(agg(S2, nm, J), u)
                    c = (s == true).all(1); ch = (s != sel0[nm]).any(1)
                    print(f"| {kind} | {t} | {nm} | {c.mean():.4f} ({c.std()/np.sqrt(N):.4f}) | "
                          f"{ch.mean():.4f} ({ch.std()/np.sqrt(N):.4f}) |", flush=True)
                    res[(J, kind, t, nm)] = (c.mean(), ch.mean())
        print(f"(J={J} done, {time.time()-t0:.0f}s)", flush=True)
    json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open("out/sim.json", "w"), indent=0)
    print(f"elapsed {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
