"""Sequential panel scoring with irrevocable integer scores: simulation engine.

Model (all quantities per simulated contest; n acts, J judges, positions = running order):
  true quality      q_i ~ N(0,1) i.i.d. (drawn directly by position, so the running order is uniform)
  common noise      c_i ~ N(0, tau^2)            (shared by all judges: "the day's performance")
  field level       d   ~ N(0, delta^2)          (shared by all acts and judges; matters only with learning)
  perception        x_ij = q_i + c_i + d + sigma * e_ij,  e_ij ~ N(0,1)
  judge level       b_j ~ N(0, beta^2) points;  judge slope kappa_j = kappa * exp(omega * nu_j)
  contest level     zeta ~ N(0, zeta_sd^2) points
  scale             integers Lo..Hi (default 80..99)

Target ("absolute yardstick") of judge j for the act at position k (k = 1..n):
  z    = (x - mhat_k) / s0,   s0 = sqrt(1 + tau^2 + sigma^2 + delta^2)
  t    = mu + zeta + b_j + o_jk + g_jk * kappa_j * (1 - alpha/k) * z - pen_k
  pen_k = eta/k (eta_shape "inv", default) or eta for k <= eta_len and 0 after (eta_shape "step")
  mhat_k = 0 (no learning) or  sum_{l<k} x_l / (lam0 + k - 1)  (learning the field level)
  o_jk, g_jk = level / spread corrections under disclosure (A); 0 and 1 otherwise.

Scoring rules:
  R1   absolute: s = clip(round(t), Lo, Hi)                    (ignores own earlier scores)
  R3   consistent: s = round(t) projected onto the integers that keep the judge's own scores
       ordered like its perceptions: strictly against earlier acts perceived more than theta
       away, weakly against those within theta; if no integer satisfies the strict
       constraints only the weak ones are kept (a tie with the neighbour nearer to t).
       theta = 0: always strict when possible; theta = infinity: weak order only.
  HEAP rank-only heap-low rule of the paper on Lo..Hi (perceptions used only through ranks;
       an act falling into an empty gap is tied with the neighbour nearer in perception)
  MID  rank-only midpoint rule.
  R0   continuous: s = t (no rounding or clipping; used to separate the effect of rounding).
  Callers may supply R["X"] (perceptions) and R["tadd"] (additive target shifts by position).

Disclosure of the other judges' scores:
  N     none.
  A     after each act all scores are shown; judge j then uses o_jk = -lam * mean_{l<k}(s_jl - sbar_l)
        and (if spread=True) g_jk = (mean_i sd_i / sd_j)^lam computed on earlier acts (k >= 3).
  BSEQ  judges score the current act in a fixed seat order and see the earlier seats' scores:
        t' = (1-lam) t + lam * mean(earlier seats' scores on this act).
  BSIM  first-round private integer targets are shown to all, then t' = (1-lam) t + lam * mean_{i!=j}
        (own target unrounded: a hybrid); BSIMI uses the own integer target as well.
  BBAYES (affine-inversion heuristic, not exact Bayesian updating) sequential seats; judge j inverts the previous seat's score to the sum of the earlier
        signals (levels/slopes common knowledge) and reports the standardised posterior mean.

Revision after the last act (each judge, own perceptions only, full-information target t_fin with
alpha = eta = 0 and mhat = mean of all n perceptions with the same prior weight):
  V0 none; V1 rescore all; VK1/VK2 move each score at most 1/2 points toward round(t_fin);
  V2 change one act (the one farthest from round(t_fin)); V3 only acts tied with another act of the
  same judge may move, by at most 1 point, toward round(t_fin).
"""
import numpy as np

DEFAULT = dict(n=10, J=7, Lo=80, Hi=99, mu=91.8, kappa=2.7, beta=0.9, omega=0.2, sigma=0.9,
               tau=0.0, delta=0.0, zeta_sd=0.6, rule="R3", theta=0.0, alpha=0.0, eta=0.0,
               learn=False, lam0=2.0, disc="N", lam=0.0, spread=False, rev="V0")


def draw(N, n, J, seed):
    """All random inputs, always drawn in the same sequence (common random numbers)."""
    rng = np.random.default_rng(seed)
    return dict(q=rng.standard_normal((N, n)), c=rng.standard_normal((N, n)),
                e=rng.standard_normal((N, J, n)), b=rng.standard_normal((N, J)),
                nu=rng.standard_normal((N, J)), zeta=rng.standard_normal(N),
                d=rng.standard_normal(N), u=rng.random((N, n)),
                v=rng.random((N, J, n)))          # drawn last: earlier draws are unchanged by its addition


def _bounds(Xp, Sp, x, Lo, Hi):
    """Scores of the nearest earlier acts below / above in perception (virtual Lo-1 / Hi+1)."""
    if Xp.shape[-1] == 0:
        sh = x.shape
        return (np.full(sh, Lo - 1), np.full(sh, Hi + 1), np.full(sh, -np.inf), np.full(sh, np.inf))
    below = Xp < x[..., None]
    lower = np.where(below, Sp, Lo - 1).max(-1)
    upper = np.where(below, Hi + 1, Sp).min(-1)
    xlo = np.where(below, Xp, -np.inf).max(-1)
    xup = np.where(below, np.inf, Xp).min(-1)
    return lower, upper, xlo, xup


def _interval(Xp, Sp, x, theta, Lo, Hi):
    """Admissible integer interval for rule R3 with perception threshold theta.

    Earlier acts perceived lower by more than theta must get a strictly lower score, those
    within theta a weakly lower (higher) score.  If no integer satisfies the strict
    constraints, only the weak ones are kept (the act is tied with a neighbour)."""
    if Xp.shape[-1] == 0:
        return np.full(x.shape, Lo), np.full(x.shape, Hi)
    xe = x[..., None]
    bS = Xp < xe - theta
    bW = (Xp < xe) & ~bS
    aS = Xp > xe + theta
    aW = (Xp > xe) & ~aS
    lS = np.where(bS, Sp, Lo - 1).max(-1); lW = np.where(bW, Sp, Lo - 1).max(-1)
    uS = np.where(aS, Sp, Hi + 1).min(-1); uW = np.where(aW, Sp, Hi + 1).min(-1)
    lo_b = np.maximum(np.maximum(lS + 1, lW), Lo)
    hi_b = np.minimum(np.minimum(uS - 1, uW), Hi)
    full = lo_b > hi_b
    lo_b = np.where(full, np.maximum(np.maximum(lS, lW), Lo), lo_b)
    hi_b = np.where(full, np.minimum(np.minimum(uS, uW), Hi), hi_b)
    return lo_b, hi_b


def _heap_low(g):
    g = np.maximum(g, 1)
    H = np.floor(np.log2(g + 1)).astype(np.int64)
    return np.maximum(2 ** (H - 1) - 1, g - 2 ** H)


def _rank_only(rule, x, lower, upper, xlo, xup, Lo, Hi, Sp=None, tie_rule="dist"):
    """Rank-only placement inside the gap (lower, upper) of free labels.
    Empty gap: tie_rule "block" = join the neighbouring score block with fewer earlier acts
    (lower block if equal; the rule of the paper), "dist" = join the neighbour nearer in
    perception (uses perception distances, so not rank-only).  Virtual ends are never joined."""
    g = upper - lower - 1
    if rule == "HEAP":
        pos = lower + 1 + _heap_low(g)
    else:
        pos = lower + 1 + (np.maximum(g, 1) - 1) // 2
    if tie_rule == "block" and Sp is not None and Sp.shape[-1] > 0:
        nlo = (Sp == lower[..., None]).sum(-1); nup = (Sp == upper[..., None]).sum(-1)
        pref_up = nup < nlo
    else:
        pref_up = xup - x < x - xlo
    take_up = (lower < Lo) | ((upper <= Hi) & pref_up)
    tie = np.where(take_up, upper, lower)
    return np.where(g >= 1, pos, tie).astype(float)


def simulate(p, R):
    """Run the online phase and the revision. Returns dict with scores S (N,J,n) and X."""
    n, J, Lo, Hi = p["n"], p["J"], p["Lo"], p["Hi"]
    N = R["q"].shape[0]
    s0 = np.sqrt(1 + p["tau"] ** 2 + p["sigma"] ** 2 + p["delta"] ** 2)
    common = R["q"] + p["tau"] * R["c"] + p["delta"] * R["d"][:, None]          # (N,n)
    X = common[:, None, :] + p["sigma"] * R["e"]                                   # (N,J,n)
    if "X" in R:                       # perceptions supplied by the caller (style-sequence models)
        X = R["X"]
    lev = p["mu"] + p["zeta_sd"] * R["zeta"][:, None] + p["beta"] * R["b"]       # (N,J)
    kap = p["kappa"] * np.exp(p["omega"] * R["nu"])                               # (N,J)
    S = np.zeros((N, J, n))
    rule, disc, lam = p["rule"], p["disc"], p["lam"]
    cumX = np.zeros((N, J))
    for k in range(n):
        kk = k + 1
        x = X[:, :, k]
        mhat = cumX / (p["lam0"] + k) if p["learn"] else 0.0
        z = (x - mhat) / s0
        off = np.zeros((N, J)); g = np.ones((N, J))
        if disc == "A" and k >= 1 and lam > 0:
            Sp = S[:, :, :k]
            off = -lam * (Sp.mean(-1) - Sp.mean((1, 2))[:, None])
            if p["spread"] and k >= 2:
                sd = np.maximum(Sp.std(-1), 0.5)
                g = (sd.mean(1, keepdims=True) / sd) ** (lam * k / (k + 3))
        w = 1 - p["alpha"] / kk
        pen = p["eta"] / kk if p.get("eta_shape", "inv") == "inv" else (p["eta"] if kk <= p.get("eta_len", 3) else 0.0)
        t = lev + off + g * kap * w * z - pen
        if "tadd" in R:                    # additive target shift supplied by the caller (N,J,n)
            t = t + R["tadd"][:, :, k]
        if rule == "R3":
            lo_b, hi_b = _interval(X[:, :, :k], S[:, :, :k], x, p["theta"], Lo, Hi)
        else:
            lower, upper, xlo, xup = _bounds(X[:, :, :k], S[:, :, :k], x, Lo, Hi)

        def score(tj, sl):
            if rule == "R0":                   # continuous scores: no rounding, no clipping
                return tj
            if rule == "R1":
                return np.clip(np.rint(tj), Lo, Hi)
            if rule == "R3":
                return np.clip(np.rint(tj), lo_b[:, sl], hi_b[:, sl])
            return _rank_only(rule, x[:, sl], lower[:, sl], upper[:, sl], xlo[:, sl], xup[:, sl], Lo, Hi,
                              S[:, sl, :k], p.get("tie", "dist"))

        if disc in ("N", "A") or lam == 0 and disc != "BBAYES":
            S[:, :, k] = score(t, slice(None))
        elif disc in ("BSIM", "BSIMI"):
            # first round: private targets rounded (half to even, numpy rint) and clipped
            r1 = np.clip(np.rint(t), Lo, Hi)
            oth = (r1.sum(1, keepdims=True) - r1) / (J - 1)
            own = t if disc == "BSIM" else r1      # BSIM: hybrid (own unrounded); BSIMI: integers on both sides
            S[:, :, k] = score((1 - lam) * own + lam * oth, slice(None))
        elif disc == "BSEQ":
            for j in range(J):
                tj = t[:, j]
                if j > 0:
                    tj = (1 - lam) * tj + lam * S[:, :j, k].mean(1)
                S[:, j, k] = score(tj, j)
        elif disc == "BBAYES":
            v = 1 + p["tau"] ** 2 + p["delta"] ** 2
            sig2 = p["sigma"] ** 2
            Shat = np.zeros(N)
            for j in range(J):
                m = j + 1
                own = x[:, j] - (mhat[:, j] if p["learn"] else 0.0)
                if j > 0:
                    mp = j
                    zprev = (S[:, j - 1, k] - lev[:, j - 1] - off[:, j - 1] + pen) / (g[:, j - 1] * kap[:, j - 1] * w)
                    Shat = zprev * np.sqrt(mp * mp * v + mp * sig2) / 1.0
                    Ssum = Shat + own
                else:
                    Ssum = own
                zj = Ssum / np.sqrt(m * m * v + m * sig2)
                # standardised report: same marginal sd as a single standardised signal
                tj = lev[:, j] + off[:, j] + g[:, j] * kap[:, j] * w * zj - pen
                S[:, j, k] = score(tj, j)
        cumX += x
    S_online = S.copy()
    # ---- revision ----
    rev = p["rev"]
    if rev != "V0":
        mfin = cumX / (p["lam0"] + n) if p["learn"] else 0.0
        offf = np.zeros((N, J)); gf = np.ones((N, J))
        if disc == "A" and lam > 0:
            offf = -lam * (S.mean(-1) - S.mean((1, 2))[:, None])
            if p["spread"]:
                sd = np.maximum(S.std(-1), 0.5)
                gf = (sd.mean(1, keepdims=True) / sd) ** (lam * n / (n + 3))
        tf = (lev + offf)[:, :, None] + (gf * kap)[:, :, None] * (X - (mfin[:, :, None] if p["learn"] else 0.0)) / s0
        rf = np.clip(np.rint(tf), Lo, Hi)
        if rev == "V1":
            S = rf
        elif rev in ("VK1", "VK2"):
            K = 1 if rev == "VK1" else 2
            S = np.clip(S + np.clip(rf - S, -K, K), Lo, Hi)
        elif rev in ("V2", "V2U"):
            # V2: earliest position among the maximisers of |round(t_fin) - s|; V2U: uniform among them
            dev = np.abs(rf - S)
            if rev == "V2":
                idx = dev.argmax(-1)
            else:
                ismax = dev == dev.max(-1, keepdims=True)
                idx = np.where(ismax, R["v"], -1.0).argmax(-1)
            S = S.copy()
            ii, jj = np.meshgrid(np.arange(N), np.arange(J), indexing="ij")
            S[ii, jj, idx] = rf[ii, jj, idx]
        elif rev == "V3":
            # only acts that share their score with another act may move, by at most 1, toward round(t_fin)
            same = (S[:, :, :, None] == S[:, :, None, :]).sum(-1) >= 2
            S = np.where(same, np.clip(S + np.clip(rf - S, -1, 1), Lo, Hi), S)
    return dict(S=S, S_online=S_online, X=X, common=common)


def outcomes(S, R, n_top=3):
    """Totals, selected top 3 (random tie-break), true ranks (by q)."""
    T = S.sum(1) + 0.5 * R["u"]                       # u in [0,1): random tie-break among equal totals
    N, n = T.shape
    sel_order = np.argsort(-T, axis=1)
    adv = np.zeros((N, n), bool)
    np.put_along_axis(adv, sel_order[:, :n_top], True, axis=1)
    win = np.zeros((N, n), bool)
    np.put_along_axis(win, sel_order[:, :1], True, axis=1)
    true_rank = (np.argsort(np.argsort(-R["q"], axis=1), axis=1) + 1).astype(np.int8)   # 1 = best
    return adv, win, true_rank


def position_table(adv, win, true_rank, ranks=(1, 2, 3, 4, 5)):
    """P_r(k) = P(act of true rank r advances | it is at position k); SE binomial."""
    N, n = adv.shape
    out = {}
    for r in ranks:
        m = true_rank == r
        cnt = m.sum(0)
        p = (adv & m).sum(0) / cnt
        out[("adv", r)] = (p, np.sqrt(p * (1 - p) / cnt))
    m = true_rank == 1
    cnt = m.sum(0)
    p = (win & m).sum(0) / cnt
    out[("win", 1)] = (p, np.sqrt(p * (1 - p) / cnt))
    p = adv.mean(0)
    out[("adv", "all")] = (p, np.sqrt(p * (1 - p) / N))
    return out


def summary_metrics(adv, win, true_rank):
    """Per-contest overlap of selected and true top 3, exact match, best wins."""
    ttop = true_rank <= 3
    ov = (adv & ttop).sum(1)
    best = (win & (true_rank == 1)).any(1)
    return dict(overlap=ov / 3.0, exact=(ov == 3).astype(float), bestwin=best.astype(float))


def scoring_stats(S, Hi=99):
    """Same statistics as data_targets.py, per judge-contest; returns per-contest arrays."""
    N, J, n = S.shape
    mean = S.mean((1, 2))
    sd = S.std(-1)                                           # (N,J)
    ties = ((S[:, :, :, None] == S[:, :, None, :]).sum((-1, -2)) - n) / 2
    lev = S.mean(-1).std(1)                                   # sd of judge means
    Z = S - S.mean(-1, keepdims=True)
    num = np.einsum("njk,nik->nji", Z, Z)
    nrm = np.sqrt(np.einsum("njk,njk->nj", Z, Z)) + 1e-12
    C = num / (nrm[:, :, None] * nrm[:, None, :])
    iu = np.triu_indices(J, 1)
    corr = C[:, iu[0], iu[1]].mean(1)
    runmax = np.maximum.accumulate(S, axis=-1)
    head = (Hi - runmax).mean(1)                             # (N,n)
    prevmax = np.concatenate([np.full((N, J, 1), -1.0), runmax[:, :, :-1]], -1)
    exc = (S > prevmax).mean(1)
    tie_e = np.zeros((N, n))
    for k in range(1, n):
        tie_e[:, k] = (S[:, :, :k] == S[:, :, k:k + 1]).any(-1).mean(1)
    lo, hi = S.min(-1, keepdims=True), S.max(-1, keepdims=True)
    ap = np.where(hi > lo, (S - lo) / np.maximum(hi - lo, 1), 0.5).mean(1)
    return dict(mean=mean, sd=sd.mean(1), logsd=np.log(np.maximum(sd, 0.2)), ties=ties.mean(1),
                lev=lev, corr=corr, head=head, exc=exc, tie_e=tie_e, ap=ap,
                distinct=np.array([[len(set(r)) for r in Sj] for Sj in S[:2000]]).mean(1) if N >= 1 else None)
