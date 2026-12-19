"""Choosing the running order of a three-act final: win probabilities and subgame-perfect choices.

Acts are indexed by first-round rank r = 0, 1, 2 (0 = best).  An assignment is pos[r] in {0,1,2}
(0 = performs first).  Judge j perceives (all in quality-SD units)
    y_r = q_r + lam[pos r] * (q_r - mean q) + tau * c_r + a[pos r] + prior_r + sigma * e_{rj}
and, with a contrast parameter gamma, the perception of the act at position k >= 2 is
    x(k) = y(k) + gamma * (y(k) - y(k-1))       (contrast with the immediately preceding act).
Noise: c_r ~ N(0,1) common to all judges (the performance on the day), e i.i.d. N(0,1).
Each judge votes for its highest perception; the most votes wins; equal votes -> better first-round rank.
Given c, judges are i.i.d., so the vote vector is multinomial(J, pi); pi is a bivariate normal orthant
probability (computed by 1-D Gauss-Legendre quadrature); c is integrated by 3-D Gauss-Hermite.
"""
import itertools, math, warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)
import numpy as np
from scipy.special import ndtr, gammaln

ASSIGN = list(itertools.permutations(range(3)))         # pos tuples, indexed by rank
GL_X, GL_W = np.polynomial.legendre.leggauss(96)


def outcome_table(J):
    rows = [(a, b, J - a - b) for a in range(J + 1) for b in range(J + 1 - a)]
    n = np.array(rows)
    logc = gammaln(J + 1) - gammaln(n + 1).sum(1)
    win = np.array([max(range(3), key=lambda i: (r[i], -i)) for r in rows])   # ties -> better rank
    return n, logc, win


_TAB = {}


def win_from_pi(pi, J):
    """pi (..., 3) -> P(each act wins) (..., 3)."""
    if J not in _TAB: _TAB[J] = outcome_table(J)
    n, logc, win = _TAB[J]
    lp = np.log(np.clip(pi, 1e-300, 1.0))
    pm = np.exp(logc + (lp[..., None, :] * n).sum(-1))           # (..., outcomes)
    W = np.stack([(pm * (win == i)).sum(-1) for i in range(3)], -1)
    return W


def bvn_upper(mx, my, sx, sy, rho):
    """P(X>0, Y>0) for bivariate normal; vectorised. = P(U < h, V < k) with h=mx/sx, k=my/sy."""
    h, k = mx / sx, my / sy
    s = np.sqrt(np.maximum(1 - rho ** 2, 1e-12))
    lo = np.minimum(h, -9.0) - 0.0
    # integrate u from -10 to h of phi(u) Phi((k - rho u)/s)
    a, b = -10.0 * np.ones_like(h), h
    u = (b - a)[..., None] / 2 * GL_X + (b + a)[..., None] / 2
    f = np.exp(-u ** 2 / 2) / math.sqrt(2 * math.pi) * ndtr((k[..., None] - rho[..., None] * u) / s[..., None])
    return np.where(b > a, (f * GL_W).sum(-1) * (b - a) / 2, 0.0)


def perception_moments(q, pos, P, cnode):
    """Mean vector (by rank) and covariance (from judge noise) of the perceptions, for one assignment.
    cnode: (..., 3) common-noise values by rank."""
    lam, a, prior, sigma, tau, gamma = P["lam"], P["a"], P["prior"], P["sigma"], P["tau"], P["gamma"]
    pos = np.array(pos)
    base = q + lam[pos] * (q - q.mean()) + tau * cnode + a[pos] + prior          # (...,3) by rank
    # position-ordered linear map A (positions) : x = A y
    A = np.eye(3)
    for k in (1, 2):
        A[k, k] += gamma; A[k, k - 1] -= gamma
    # by rank: x_rank = R A R^T y_rank, R permutation rank<-position
    R = np.zeros((3, 3))
    for r in range(3): R[r, pos[r]] = 1
    B = R @ A @ R.T
    mean = base @ B.T
    cov = sigma ** 2 * B @ B.T
    return mean, cov


def vote_probs(q, pos, P, cnode):
    mean, cov = perception_moments(q, pos, P, cnode)
    pis = []
    for i in range(3):
        k, l = [x for x in range(3) if x != i]
        mx, my = mean[..., i] - mean[..., k], mean[..., i] - mean[..., l]
        vx = cov[i, i] + cov[k, k] - 2 * cov[i, k]
        vy = cov[i, i] + cov[l, l] - 2 * cov[i, l]
        cxy = cov[i, i] - cov[i, l] - cov[k, i] + cov[k, l]
        rho = np.full(mx.shape, cxy / math.sqrt(vx * vy))
        pis.append(bvn_upper(mx, my, np.full(mx.shape, math.sqrt(vx)), np.full(mx.shape, math.sqrt(vy)), rho))
    pi = np.stack(pis, -1)
    return pi / pi.sum(-1, keepdims=True)


GH_X, GH_W = np.polynomial.hermite_e.hermegauss(9)
GH_W = GH_W / GH_W.sum()
CN = np.array(list(itertools.product(GH_X, repeat=3)))
CW = np.array([a * b * c for a, b, c in itertools.product(GH_W, repeat=3)])


def win_matrix(q, P, J):
    """6 x 3 matrix: for each assignment (ASSIGN order), P(rank r wins)."""
    q = np.asarray(q, float)
    out = np.zeros((6, 3))
    for s, pos in enumerate(ASSIGN):
        cn = CN if P["tau"] > 0 else np.zeros((1, 3))
        cw = CW if P["tau"] > 0 else np.ones(1)
        pi = vote_probs(q, pos, P, cn)
        out[s] = (win_from_pi(pi, J) * cw[:, None]).sum(0)
    return out


def spe(Wm, order=(0, 1, 2), tie="late", tol=1e-12):
    """Backward induction. order = sequence of choosers (ranks). Returns assignment pos (by rank),
    and whether any chooser on the path was indifferent (|diff| < 1e-9)."""
    idx = {pos: s for s, pos in enumerate(ASSIGN)}

    def solve(chosen):                 # chosen: dict rank->pos ; returns (pos tuple, indiff flag)
        if len(chosen) == 3:
            return tuple(chosen[r] for r in range(3)), False
        r = order[len(chosen)]
        best, bestv, flag = None, -1, False
        free = [p for p in range(3) if p not in chosen.values()]
        for p in (sorted(free, reverse=True) if tie == "late" else sorted(free)):
            res, f = solve({**chosen, r: p})
            v = Wm[idx[res], r]
            if best is None or v > bestv + tol:
                if best is not None and abs(v - bestv) <= tol: flag = True
                best, bestv, bflag = res, v, f
            elif abs(v - bestv) <= tol:
                flag = True
        return best, flag or bflag
    return solve({})


def params(**kw):
    P = dict(lam=np.zeros(3), a=np.zeros(3), prior=np.zeros(3), sigma=0.83, tau=0.5, gamma=0.0)
    for k, v in kw.items():
        P[k] = np.asarray(v, float) if k in ("lam", "a", "prior") else v
    return P
