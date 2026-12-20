"""Scoring formats with a fixed budget of 70 scorings, under a contrast effect, with re-review.

First round: the calibrated engine m1order.py (calib_base.json, rule R3), J judges score the n = 10 acts in
running order.  Contrast (AMR-2026-007 §12.12 mechanism C, here relative to the act seen immediately before,
without types): x'_jk = x_jk + gamma * (x_jk - x_j,k-1) for k >= 2, raw perceptions on the right-hand side.

Re-review: each re-reviewing judge perceives a re-reviewed act again, with new individual noise:
    x2_ji = q_i + tau * c2_i + sigma * e2_ji,
    c2_i = c_i  ("review": the same performance is looked at again)  or  a new draw ("reperform").
    (With tau = 0, as in the calibrated base, the two are identical.)
Context in re-review: the contrast is taken against the raw perception of the item the judge saw immediately
before: for the first re-reviewed act, the last act of the first round (raw first-round perception); after
that, the previous re-reviewed act (raw re-perception).  Re-review scores are absolute (rule R1 of the engine:
the judge's own level and slope, rounded and clipped to 80..99), on a separate sheet.

Variant NORM (environment MECH_NORM=1): every contrasted perception is divided by sqrt((1+gamma)^2 + gamma^2),
so that its variance equals that of a raw perception when the two perceptions involved are independent with
equal variance (the contrast then reorders without spreading the scale).  Default: no division, as in §12.12.

Formats (budget 70 scorings):
  F1  base: 7 judges x 10 acts, top 3 by total.
  F2  5 x 10 = 50, then the acts at provisional places 2-5 are re-reviewed by the 5 judges (20 scorings), in
      running order.  The provisional first advances; of the four re-reviewed acts, the two with the larger
      sum of first-round and re-review scores advance.
  F3  as F2, but the re-review takes place only if the provisional 3rd-4th gap (integer totals) is <= h;
      otherwise the provisional top 3 advance (50 scorings used).
  F4  as F3 with the trigger gap <= h + 1/2 + b*L, L ~ standard Laplace, drawn after the first round
      (the threshold is centred between the integers h and h+1, so that b -> 0 gives F3).
  F5  as F2, re-review order balanced: judges 1, 3, 5 in running order, judges 2, 4 in reverse.
  F6  the construction of Theorem 5 of the theory section (scripts/theory/mech/): 7 judges, each scores every
      act once (70 scorings) in its own uniformly random viewing order, independent of the running order and of
      all reports (the contrast acts along each judge's viewing order); the selected set S (|S| = 3) is drawn
      with probability proportional to exp(beta * u(S)), u(S) = sum of the totals of S,
      beta = ln(1+delta) * J / (4 L B), J = 7, B = 70, L = 9.5 (half the range of the scale 80..99).
      delta = inf: the set with the largest u (top 3 by total; ties by u) -- random viewing orders without the
      exponential mechanism.
Ties: totals plus 0.5*u, u ~ U[0,1) per act (as in the engine).
"""
import json, os
import numpy as np
import m1order as E

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = json.load(open(os.path.join(HERE, "calib_base.json")))
Lo, Hi = BASE["Lo"], BASE["Hi"]
NORM = os.environ.get("MECH_NORM", "0") == "1"


def cfac(gamma):
    return np.sqrt((1 + gamma) ** 2 + gamma ** 2) if NORM else 1.0


def params(J, tau=0.0):
    p = dict(BASE); p["J"] = J; p["tau"] = tau
    return p


def first_round(R, J, gamma, tau, view=None):
    """R: engine draws with J7 judges; uses judges 0..J-1. Returns scores, raw X, levels, slopes, s0.
    view: None (all judges view in running order) or (B,J,n) viewing orders: view[b,j,t] = act seen t-th.
    Under regime N the judges do not interact, so each judge's sequence can be simulated in its own order."""
    p = params(J, tau)
    q, c = R["q"], R["c"]
    e = R["e"][:, :J, :]
    Xraw = (q + tau * c)[:, None, :] + p["sigma"] * e
    if view is not None:                                        # into viewing order
        Xraw = np.take_along_axis(Xraw, view, 2)
    X = Xraw.copy()
    X[:, :, 1:] = (Xraw[:, :, 1:] + gamma * (Xraw[:, :, 1:] - Xraw[:, :, :-1])) / cfac(gamma)
    RR = dict(R); RR["e"] = e; RR["b"] = R["b"][:, :J]; RR["nu"] = R["nu"][:, :J]; RR["X"] = X
    out = E.simulate(p, RR)
    if view is not None:                                        # back to act order
        inv = np.argsort(view, 2)
        out["S"] = np.take_along_axis(out["S"], inv, 2)
        Xraw = np.take_along_axis(Xraw, inv, 2)
    lev = p["mu"] + p["zeta_sd"] * R["zeta"][:, None] + p["beta"] * RR["b"]
    kap = p["kappa"] * np.exp(p["omega"] * RR["nu"])
    s0 = np.sqrt(1 + tau ** 2 + p["sigma"] ** 2 + p["delta"] ** 2)
    return dict(S=out["S"], Xraw=Xraw, lev=lev, kap=kap, s0=s0, sigma=p["sigma"])


def top_order(tot, u):
    return np.argsort(-(tot + 0.5 * u), axis=1)


def run_format(fmt, S1, FR, q, c, u, rr, gamma, tau, mode, h=None, b=None, manip=None, forced=None, delta=None,
               rset=(2, 5)):
    """Outcome of one format for a batch.

    S1 (B,J,n) first-round scores as reported; FR first-round extras (Xraw, lev, kap, s0, sigma), batch-aligned;
    rr: re-review draws e2 (B,J,n), c2 (B,n), lap (B,);
    manip: None or dict(j=judge, target=(B,) act index, D=int) -- the judge adds D to the target and subtracts D
           from the other re-reviewed acts in re-review;  (sim2) or dict(js=[(judge, sign), ...], target, D):
           several judges, sign -1 = the judge wants the target not to advance (-D on it, +D on the others);
    fmt "G" (sim2): general re-review format: the acts at provisional places rset = (lo, hi) are re-reviewed by the
           5 judges; the places before lo advance; of the re-reviewed acts the 3 - (lo - 1) with the largest sums
           advance.  Trigger: always if h is None, else provisional 3rd-4th gap <= h + 1/2 + b * Laplace.
    forced: None or dict(order=(B,n), gap=(B,)) -- the trigger and the re-review set are computed from these
            (the honest provisional order and gap) instead of the reported scores; everything else (the provisional
            first among the other acts, the top 3 without re-review, the final sums) uses the reported scores.
    Returns adv (B,n) bool, trig (B,) bool, members (B,4) act indices (valid where trig)."""
    B, J, n = S1.shape
    tot = S1.sum(1)
    order = top_order(tot, u)
    adv = np.zeros((B, n), bool)
    if fmt == "F6":
        from itertools import combinations
        sets = np.array(list(combinations(range(n), 3)))           # (120,3)
        us = tot[:, sets].sum(-1).astype(float)                    # (B,120)
        if np.isinf(delta):
            key = us + 1e-6 * rr["gum"]                            # ties among sets broken at random
        else:
            beta = np.log1p(delta) * 7 / (4 * 9.5 * 70)
            key = beta * us + rr["gum"]                            # Gumbel-max sampling
        pick = sets[key.argmax(1)]
        np.put_along_axis(adv, pick, True, axis=1)
        return adv, np.zeros(B, bool), None
    if fmt == "F1":
        np.put_along_axis(adv, order[:, :3], True, axis=1)
        return adv, np.zeros(B, bool), None
    srt = np.take_along_axis(tot, order, axis=1)
    gap = srt[:, 2] - srt[:, 3] if forced is None else forced["gap"]
    morder = order if forced is None else forced["order"]
    if fmt in ("F2", "F5"):
        trig = np.ones(B, bool)
    elif fmt == "F3":
        trig = gap <= h
    elif fmt == "F4":
        trig = gap <= h + 0.5 + b * rr["lap"]
    elif fmt == "G":
        trig = np.ones(B, bool) if h is None else gap <= h + 0.5 + b * rr["lap"]
    else:
        raise ValueError(fmt)
    lo, hi = rset if fmt == "G" else (2, 5)
    nr, nauto = hi - lo + 1, lo - 1
    mem = np.sort(morder[:, lo - 1:hi], axis=1)                 # re-reviewed acts, running order
    if forced is None:
        first = order[:, :nauto]
    else:                                                       # best reported totals among the non-members
        key = tot + 0.5 * u
        np.put_along_axis(key, mem, -np.inf, axis=1)
        first = np.argsort(-key, 1)[:, :nauto]
    # re-review perceptions
    cc = c if mode == "review" else rr["c2"]
    qm = np.take_along_axis(q, mem, 1); cm = np.take_along_axis(cc, mem, 1)
    e2m = np.take_along_axis(rr["e2"], np.broadcast_to(mem[:, None, :], (B, J, nr)), 2)
    x2 = (qm + tau * cm)[:, None, :] + FR["sigma"] * e2m        # (B,J,4) raw, running order
    rev = np.zeros(J, bool)
    if fmt == "F5":
        rev[1::2] = True
    seq = np.where(rev[None, :, None], x2[:, :, ::-1], x2)       # in each judge's viewing order
    prev = np.concatenate([FR["Xraw"][:, :, n - 1:n], seq[:, :, :-1]], axis=2)
    seqc = (seq + gamma * (seq - prev)) / cfac(gamma)
    xc = np.where(rev[None, :, None], seqc[:, :, ::-1], seqc)    # back to running order of members
    t = FR["lev"][:, :, None] + FR["kap"][:, :, None] * xc / FR["s0"]
    s2 = np.clip(np.rint(t), Lo, Hi)
    if manip is not None:
        D = manip["D"]
        ist = mem == manip["target"][:, None]
        for j, sg in manip.get("js", [(manip.get("j"), 1)]):
            s2[:, j, :] = np.clip(s2[:, j, :] + sg * np.where(ist, D, -D), Lo, Hi)
    fin = np.take_along_axis(tot, mem, 1) + s2.sum(1) + 0.5 * np.take_along_axis(u, mem, 1)
    best2 = np.take_along_axis(mem, np.argsort(-fin, 1)[:, :3 - nauto], 1)
    adv_r = np.zeros((B, n), bool)
    np.put_along_axis(adv_r, first, True, axis=1)
    np.put_along_axis(adv_r, best2, True, axis=1)
    adv_n = np.zeros((B, n), bool)
    np.put_along_axis(adv_n, order[:, :3], True, axis=1)
    adv = np.where(trig[:, None], adv_r, adv_n)
    return adv, trig, mem


def rr_draws(rng, B, J, n, gseed=None):
    d = dict(e2=rng.standard_normal((B, J, n)), c2=rng.standard_normal((B, n)), lap=rng.laplace(size=B))
    if gseed is not None:                                       # separate stream: the draws above are unchanged
        d["gum"] = np.random.default_rng(gseed).gumbel(size=(B, 120))
    return d


def views(seed, B, J, n):
    """Independent uniformly random viewing orders (B,J,n), separate stream."""
    return np.argsort(np.random.default_rng(seed).random((B, J, n)), 2)


FORMATS = {   # name: (format, judges, extra)
    "F1": ("F1", 7, {}),
    "F2": ("F2", 5, {}),
    "F3": ("F3", 5, {}),
    "F4": ("F4", 5, {}),
    "F5": ("F5", 5, {}),
    "F6": ("F6", 7, {}),
}


def f6_prob(tot, T, delta):
    """Exact P(T in S) under the exponential mechanism of F6 (finite delta). tot (B,n), T (B,)."""
    from itertools import combinations
    n = tot.shape[1]
    sets = np.array(list(combinations(range(n), 3)))
    beta = np.log1p(delta) * 7 / (4 * 9.5 * 70)
    lw = beta * tot[:, sets].sum(-1).astype(float)
    w = np.exp(lw - lw.max(1, keepdims=True))
    inS = (sets[None, :, :] == T[:, None, None]).any(-1)
    return (w * inS).sum(1) / w.sum(1)
