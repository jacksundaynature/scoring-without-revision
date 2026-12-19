"""Ranking models for weak orders (ties = unobserved order among the tied acts).

A judge's scores on the n acts give a weak order: blocks B_1 > B_2 > ... > B_m of tied acts.  Every model below is a
distribution over full rankings; the probability of a weak order is the total probability of its linear extensions
(the order inside a block is not observed).  This convention is the same for all three models.

Mallows (Kendall distance, centre sigma, theta >= 0):  P(pi) = exp(-theta d(pi, sigma)) / Z_n(theta).
  Summing over the orders inside each block gives exactly
  P(weak order) = exp(-theta D) * prod_blocks [m]_q! / Z_n,  q = e^-theta,
  where D = number of pairs in different blocks ordered against sigma, [m]_q! = prod_{k<=m} (1-q^k)/(1-q) and
  Z_n = [n]_q!.  (Inside a block every order occurs once, and the inversions inside the block have the Mahonian
  generating function [m]_q!, whatever sigma is.)  Hence for theta > 0 the maximum-likelihood centre is a Kemeny
  median for the weights W[a][b] = #judges with a strictly above b.
Plackett-Luce (worths w_i > 0): blocks are chosen top-down; the probability that the acts of block B are the next
  |B| choices from the remaining set R, in any order, is computed exactly by a DP over subsets of B.
Thurstone (rank version of the common-value + independent Gaussian noise model): x_i = mu_i + e_i, e_i ~ N(0,1)
  independent.  P(weak order) is computed by numerical integration on a grid (blocks processed bottom-up).
"""
import math
import site
import sys

sys.path.append(site.getusersitepackages())  # numpy/scipy live in the user site (-I hides it)
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.special import ndtr


def blocks_of(scores):
    """scores: list of numbers (higher = better).  Returns list of blocks (lists of indices), best first."""
    vals = sorted(set(scores), reverse=True)
    return [[i for i, s in enumerate(scores) if s == v] for v in vals]


# ------------------------------------------------------------------ Kemeny / Mallows
def pref_weights(profiles, n):
    W = [[0] * n for _ in range(n)]
    for sc in profiles:
        for a in range(n):
            for b in range(n):
                if sc[a] > sc[b]:
                    W[a][b] += 1
    return W


def kemeny(W, n):
    """Exact Kemeny median(s) by DP over subsets.  Returns (cost, number of optimal orders, list of optimal orders
    (all of them if at most 5000))."""
    N = 1 << n
    INF = float("inf")
    dp = [INF] * N
    cnt = [0] * N
    dp[0] = 0
    cnt[0] = 1
    # cost of appending x after the set S: judges preferring x to some y in S disagree
    for S in range(N):
        if dp[S] == INF:
            continue
        for x in range(n):
            if S >> x & 1:
                continue
            c = dp[S] + sum(W[x][y] for y in range(n) if S >> y & 1)
            T = S | 1 << x
            if c < dp[T]:
                dp[T] = c
                cnt[T] = cnt[S]
            elif c == dp[T]:
                cnt[T] += cnt[S]
    full = N - 1
    orders = []
    if cnt[full] <= 5000:
        def back(T, suffix):
            if T == 0:
                orders.append(list(reversed(suffix)))
                return
            for x in range(n):
                if T >> x & 1:
                    S = T & ~(1 << x)
                    if dp[S] + sum(W[x][y] for y in range(n) if S >> y & 1) == dp[T]:
                        back(S, suffix + [x])
        back(full, [])
    return dp[full], cnt[full], orders


def kendall_against(sc, order):
    """D = number of pairs strictly ordered by the judge against `order` (list, best first)."""
    pos = {a: k for k, a in enumerate(order)}
    n = len(order)
    return sum(1 for a in range(n) for b in range(n) if pos[a] < pos[b] and sc[a] < sc[b])


def log_qfact(m, q):
    if q == 1.0:
        return math.lgamma(m + 1)
    return sum(math.log((1 - q ** k) / (1 - q)) for k in range(1, m + 1))


def mallows_loglik(theta, profiles, order, n):
    q = math.exp(-theta)
    ll = 0.0
    lz = log_qfact(n, q)
    for sc in profiles:
        D = kendall_against(sc, order)
        ll += -theta * D + sum(log_qfact(len(B), q) for B in blocks_of(sc)) - lz
    return ll


def fit_mallows(profiles, n):
    W = pref_weights(profiles, n)
    cost, nopt, orders = kemeny(W, n)
    order = orders[0]
    res = minimize_scalar(lambda t: -mallows_loglik(t, profiles, order, n), bounds=(1e-6, 20), method="bounded",
                          options={"xatol": 1e-9})
    return dict(order=order, theta=res.x, loglik=-res.fun, kemeny_cost=cost, n_opt=nopt, orders=orders)


def sample_mallows(order, theta, rng, size):
    """Repeated insertion: item order[i] is placed above v of the i earlier items with P(v) proportional to q^v."""
    n = len(order)
    q = math.exp(-theta)
    out = np.empty((size, n), dtype=np.int64)
    probs = []
    for i in range(n):
        p = np.array([q ** v for v in range(i + 1)])
        probs.append(p / p.sum())
    for s in range(size):
        lst = []
        for i in range(n):
            v = rng.choice(i + 1, p=probs[i])
            lst.insert(i - v, order[i])
        out[s] = lst
    return out  # each row: acts from best to worst


# ------------------------------------------------------------------ Plackett-Luce
def pl_block_logprob(lw, B, R):
    """log P(the acts of B are the next |B| choices from R, in any order)."""
    w = np.exp(lw)
    WR = sum(w[i] for i in R)
    k = len(B)
    if k == len(R):
        return 0.0
    f = [0.0] * (1 << k)
    f[0] = 1.0
    wsum = [0.0] * (1 << k)
    for S in range(1, 1 << k):
        low = (S & -S).bit_length() - 1
        wsum[S] = wsum[S & ~(1 << low)] + w[B[low]]
    for S in range(1, 1 << k):
        tot = 0.0
        for t in range(k):
            if S >> t & 1:
                P = S & ~(1 << t)
                tot += f[P] * w[B[t]] / (WR - wsum[P])
        f[S] = tot
    return math.log(f[(1 << k) - 1])


def pl_loglik(lw, profiles):
    ll = 0.0
    n = len(lw)
    for sc in profiles:
        R = list(range(n))
        for B in blocks_of(sc):
            ll += pl_block_logprob(lw, B, R)
            R = [i for i in R if i not in B]
    return ll


def fit_pl(profiles, n):
    def f(x):
        lw = np.append(x, 0.0)
        return -pl_loglik(lw, profiles)
    res = minimize(f, np.zeros(n - 1), method="L-BFGS-B")
    lw = np.append(res.x, 0.0)
    lw = lw - lw.mean()
    return dict(lw=lw, loglik=-res.fun)


def sample_pl(lw, rng, size):
    g = lw[None, :] + rng.gumbel(size=(size, len(lw)))
    return np.argsort(-g, axis=1)


# ------------------------------------------------------------------ Thurstone (rank-ordered probit)
def thurstone_logprob(mu, blocks, h=0.04, pad=7.0):
    grid = np.arange(min(mu) - pad, max(mu) + pad + h, h)
    G = len(grid)
    L = np.ones(G)  # P(everything below t is consistent) for the empty set of lower blocks
    for B in reversed(blocks):
        if len(B) == 1:
            m = mu[B[0]]
            dens = np.exp(-0.5 * (grid - m) ** 2) / math.sqrt(2 * math.pi)
            integrand = dens * L
            # cumulative trapezoid: L_new(t_k) = int_{-inf}^{t_k}
            cum = np.concatenate([[0.0], np.cumsum((integrand[1:] + integrand[:-1]) * h / 2)])
            L = cum
        else:
            Phi = np.array([ndtr(grid - mu[i]) for i in B])  # |B| x G
            # Q[t, u] = prod_i max(Phi_i(t) - Phi_i(u), 0) for u <= t
            Q = np.ones((G, G))
            for r in range(len(B)):
                Q *= np.clip(Phi[r][:, None] - Phi[r][None, :], 0.0, None)
            # weights for cells [u_l, u_{l+1}]: Q(t,u_l) - Q(t,u_{l+1}); L at the midpoint
            dQ = Q[:, :-1] - Q[:, 1:]
            Lmid = (L[:-1] + L[1:]) / 2
            with np.errstate(all="ignore"):  # spurious BLAS warnings on exact zeros; result checked below
                L = dQ @ Lmid
            assert np.all(np.isfinite(L))
    return math.log(max(L[-1], 1e-300))


def thurstone_loglik(mu, profiles):
    return sum(thurstone_logprob(mu, blocks_of(sc)) for sc in profiles)


def fit_thurstone(profiles, n, start):
    def f(x):
        mu = np.append(x, 0.0)
        return -thurstone_loglik(mu, profiles)
    x0 = np.asarray(start, dtype=float)
    x0 = x0[:-1] - x0[-1]
    res = minimize(f, x0, method="L-BFGS-B", options={"maxiter": 200})
    mu = np.append(res.x, 0.0)
    mu = mu - mu.mean()
    return dict(mu=mu, loglik=-res.fun, ok=bool(res.success))


def sample_thurstone(mu, rng, size):
    x = mu[None, :] + rng.standard_normal((size, len(mu)))
    return np.argsort(-x, axis=1)


# ------------------------------------------------------------------ samplers with given random inputs (common random numbers)
def sample_mallows_u(order, theta, U):
    """U: size x n uniforms.  Repeated insertion with inverse-CDF draws."""
    size, n = U.shape
    q = math.exp(-theta)
    cdfs = []
    for i in range(n):
        p = np.array([q ** v for v in range(i + 1)])
        cdfs.append(np.cumsum(p / p.sum()))
    V = np.empty((size, n), dtype=np.int64)
    for i in range(n):
        V[:, i] = np.minimum(np.searchsorted(cdfs[i], U[:, i], side="right"), i)
    out = np.empty((size, n), dtype=np.int64)
    for s in range(size):
        lst = []
        for i in range(n):
            lst.insert(i - V[s, i], order[i])
        out[s] = lst
    return out


def sample_pl_g(lw, G):
    return np.argsort(-(lw[None, :] + G), axis=1)


def sample_thurstone_e(mu, E):
    return np.argsort(-(mu[None, :] + E), axis=1)


# ------------------------------------------------------------------ separation and penalised (MAP) fits
def separating_sets(profiles, n):
    """All nonempty proper subsets T such that no judge scores an act outside T strictly above an act in T, and some
    judge scores an act in T strictly above an act outside T.  For such T the PL and Thurstone likelihoods increase
    without bound in the direction 'raise every value in T' (no finite maximum-likelihood estimate)."""
    out = []
    for mask in range(1, (1 << n) - 1):
        T = [i for i in range(n) if mask >> i & 1]
        C = [i for i in range(n) if not mask >> i & 1]
        bad = strict = False
        for sc in profiles:
            for a in T:
                for b in C:
                    if sc[b] > sc[a]:
                        bad = True
                        break
                    if sc[a] > sc[b]:
                        strict = True
                if bad:
                    break
            if bad:
                break
        if not bad and strict:
            out.append(T)
    return out


PRIOR_SD = 2.0  # independent N(0, PRIOR_SD^2) prior on each PL log-worth and on each Thurstone mean


def fit_pl_map(profiles, n, prior_sd=PRIOR_SD):
    def f(x):
        return -pl_loglik(x, profiles) + (x ** 2).sum() / (2 * prior_sd ** 2)
    res = minimize(f, np.zeros(n), method="L-BFGS-B")
    return dict(lw=res.x - res.x.mean(), loglik=pl_loglik(res.x, profiles), ok=bool(res.success))


def fit_thurstone_map(profiles, n, starts, prior_sd=PRIOR_SD):
    best = None
    for st in starts:
        def f(x):
            return -thurstone_loglik(x, profiles) + (x ** 2).sum() / (2 * prior_sd ** 2)
        res = minimize(f, np.asarray(st, float), method="L-BFGS-B", options={"maxiter": 200})
        if best is None or res.fun < best.fun:
            best = res
    x = best.x
    return dict(mu=x - x.mean(), loglik=thurstone_loglik(x, profiles), ok=bool(best.success))
