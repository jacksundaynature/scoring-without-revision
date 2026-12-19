#!/usr/bin/env python3
"""Exact computations and brute-force checks for the propositions of section_code.md.

(1) brute force on small instances (all rewrites of t judges, integer scale 0..R): checks the exact
    condition for the sum (Prop. C.2), the trimmed-sum interval (Prop. C.3), the noise-free radii of
    sum / trimmed / median / Borda / Copeland / Kemeny (Props. C.2-C.6), and the pairwise-margin
    certificate (Lemma C.5).
(2) one pair with noise (Prop. C.8): lower bound 1/2 P(Bin(J, 2Phi(d)-1) <= 2t) for every rule, error of
    the sign majority P(Bin(J, Phi(d)) <= (J-1)/2 + t), and the limit threshold Phi^{-1}(1/2 + eps).
(3) top 3 with noise at a fixed field (normal-quantile qualities, n = 10, base-set sigma): lower bound from
    the 3rd/4th pair, upper bound by the union over finalist/non-finalist pairs of the majority error.
usage: python3 theory.py > out/theory.txt
"""
import itertools, math, random, json
import numpy as np

# ------------------------------------------------------------------ rules on a score matrix (J, n)
def sure(keys, K):
    n = len(keys)
    return frozenset(a for a in range(n) if sum(1 for b in range(n) if b != a and keys[b] >= keys[a]) < K)

def r_sum(M):   return list(M.sum(0))
def r_trim(k):
    def f(M):
        s = np.sort(M, axis=0); J = M.shape[0]
        return list(s[k:J - k].sum(0))
    return f
def r_borda(M):
    J, n = M.shape
    return [sum((M[j] < M[j, a]).sum() + 0.5 * ((M[j] == M[j, a]).sum() - 1) for j in range(J)) for a in range(n)]
def pw(M): return (M[:, :, None] > M[:, None, :]).sum(0)
def r_copeland(M):
    w = pw(M); n = M.shape[1]
    return [sum(1.0 if w[a, b] > w[b, a] else 0.5 if w[a, b] == w[b, a] else 0.0 for b in range(n) if b != a) for a in range(n)]
def kemeny_sets(M, K):
    w = pw(M); n = M.shape[1]; best = -1; sets = set()
    for p in itertools.permutations(range(n)):
        v = sum(w[p[i], p[k]] for i in range(n) for k in range(i + 1, n))
        if v > best: best, sets = v, {frozenset(p[:K])}
        elif v == best: sets.add(frozenset(p[:K]))
    return sets
def s_kemeny(M, K):
    sets = kemeny_sets(M, K)
    return frozenset.intersection(*sets)

RULES = {"sum": lambda M, K: sure(r_sum(M), K), "trim1": lambda M, K: sure(r_trim(1)(M), K),
         "median": lambda M, K: sure(r_trim((M.shape[0] - 1) // 2)(M), K),
         "borda": lambda M, K: sure(r_borda(M), K), "copeland": lambda M, K: sure(r_copeland(M), K),
         "kemeny": s_kemeny}


def radius(rule, M, K, R, tmax):
    """largest t such that NO rewrite of any t judges (scores in 0..R) changes the sure top-K set.
    Exhaustive over rewrites.  Returns t (>= 0) or -1 if the honest set is not a sure K-set."""
    J, n = M.shape
    S0 = RULES[rule](M, K)
    if len(S0) != K: return -1
    cols = list(itertools.product(range(R + 1), repeat=n))
    for t in range(1, tmax + 1):
        for T in itertools.combinations(range(J), t):
            for rw in itertools.product(cols, repeat=t):
                M2 = M.copy()
                for j, c in zip(T, rw): M2[j] = c
                if RULES[rule](M2, K) != S0: return t - 1
    return tmax


def sum_condition(M, K, R, t):
    """Prop C.2 (recovery semantics): the sure top-K set S of the sum survives every rewrite of t judges
    (scores in 0..R) iff for every y in S and every T with |T| = t:
        #{a != y : sum_{j not in T}(s_ja - s_jy) + t R >= 0} <= K - 1."""
    J, n = M.shape
    S0 = sure(r_sum(M), K)
    for T in itertools.combinations(range(J), t):
        keep = [j for j in range(J) if j not in T]
        for y in S0:
            cnt = sum(1 for a in range(n) if a != y and (M[keep, a] - M[keep, y]).sum() + t * R >= 0)
            if cnt >= K: return False
    return True


def brute_checks():
    out = []
    rng = random.Random(20261219)
    # (a) noise-free radii: honest judges identical
    out.append("## (a) noise-free radii (honest judges identical), exhaustive over rewrites, scale 0..R")
    out.append("| n | K | J | R | honest scores | rule | brute-force radius | formula |")
    out.append("|---|---|---|---|---|---|---|---|")
    cases = [(4, 1, 3, 3, (3, 2, 1, 0)), (4, 1, 4, 3, (3, 2, 1, 0)), (4, 1, 5, 3, (3, 2, 1, 0)),
             (4, 2, 5, 3, (3, 2, 1, 0)), (4, 1, 5, 3, (3, 1, 1, 0)), (3, 1, 5, 3, (3, 2, 0)), (3, 1, 6, 2, (2, 1, 0)),
             (4, 1, 4, 2, (2, 1, 0, 0)), (3, 1, 7, 2, (2, 1, 0))]
    for n, K, J, R, v in cases:
        M = np.array([v] * J, float)
        vs = sorted(v, reverse=True); g = vs[K - 1] - vs[K]
        for rule in ("sum", "trim1", "median", "borda", "copeland", "kemeny"):
            if rule == "trim1" and J < 3: continue
            tmax = min(J, 3 if n <= 3 else 2)
            if rule in ("copeland", "kemeny", "median") and n == 4 and J >= 5: tmax = 2
            br = radius(rule, M, K, R, tmax)
            if rule == "sum": f = math.ceil(J * g / (g + R)) - 1 if g > 0 else -1
            elif rule == "trim1": f = 1 if g > 0 else -1          # unbounded-scale value; bounded scale: >= 1
            elif rule == "median": f = (J - 1) // 2 if g > 0 else -1
            elif rule == "borda": f = math.ceil(J / n) - 1 if len(set(v)) == n else None
            else: f = (J - 1) // 2 if len(set(v)) == n else None
            ff = "—" if f is None else (f"{f}" if f <= tmax else f">={tmax}")
            bb = f"{br}" if br < tmax else f">={tmax}"
            out.append(f"| {n} | {K} | {J} | {R} | {v} | {rule} | {bb} | {ff} |")
    # (b) exact condition for the sum on random noisy instances
    out.append("\n## (b) Prop C.2 (sum, bounded scale): exact condition vs exhaustive search, random instances")
    agree = tot = 0
    for it in range(60):
        n, K, J, R = rng.choice([(4, 1, 3, 3), (4, 2, 3, 3), (3, 1, 4, 3), (4, 1, 4, 2)])
        M = np.array([[rng.randint(0, R) for _ in range(n)] for _ in range(J)], float)
        if len(sure(r_sum(M), K)) != K: continue
        t = rng.choice([1, 2])
        br = radius("sum", M, K, R, t) >= t
        cond = sum_condition(M, K, R, t)
        tot += 1; agree += (br == cond)
    out.append(f"agreement {agree}/{tot}")
    # (c) trimmed-sum interval and the pairwise-margin certificate on random instances
    out.append("\n## (c) trimmed sum (k=1): t <= k radius check, and Lemma C.5 certificate (Copeland, Kemeny)")
    ok_trim = tot_trim = ok_cert = tot_cert = 0
    for it in range(40):
        n, K, J, R = rng.choice([(4, 1, 4, 3), (4, 2, 4, 3), (3, 1, 5, 3)])
        M = np.array([[rng.randint(0, R) for _ in range(n)] for _ in range(J)], float)
        S0 = sure(r_trim(1)(M), K)
        if len(S0) == K:
            # interval prediction: robust at t=1 iff for all x outside and T: #{y: lo_y >= hi_x} >= K
            pred = True
            for T in itertools.combinations(range(J), 1):
                keep = [j for j in range(J) if j not in T]
                hs = np.sort(M[keep], axis=0)          # J-1 honest values per act
                lo = hs[0:J - 2].sum(0)                 # adversary at the bottom: trims itself + top honest
                hi = hs[1:J - 1].sum(0)                 # adversary at the top: trims itself + bottom honest
                for y in S0:
                    # y loses sureness iff >= K other acts can reach hi >= lo_y
                    if sum(1 for a in range(n) if a != y and hi[a] >= lo[y]) >= K: pred = False
            br = radius("trim1", M, K, R, 1) >= 1
            tot_trim += 1; ok_trim += (pred == br)
        for rule in ("copeland", "kemeny"):
            S0 = RULES[rule](M, K)
            if len(S0) != K: continue
            w = pw(M); t = 1
            cert = all(((w[y] - w[:, y])[x] - 0) > 0 for y in S0 for x in range(n) if x not in S0)
            # certificate for t: for all T, honest margins (without T) > t
            cert = True
            for T in itertools.combinations(range(J), t):
                keep = [j for j in range(J) if j not in T]
                wh = pw(M[keep]); hm = wh - wh.T
                if not all(hm[y, x] > t for y in S0 for x in range(n) if x not in S0): cert = False
            if cert:
                tot_cert += 1; ok_cert += radius(rule, M, K, R, 1) >= 1
    out.append(f"trimmed interval prediction agrees with exhaustive search: {ok_trim}/{tot_trim}")
    out.append(f"certificate holds -> robust at t=1 (Copeland and Kemeny): {ok_cert}/{tot_cert}")
    return out


# ------------------------------------------------------------------ noisy pair
def Phi(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def Phiinv(p):
    lo, hi = -10, 10
    for _ in range(200):
        m = (lo + hi) / 2
        if Phi(m) < p: lo = m
        else: hi = m
    return (lo + hi) / 2
def binom_cdf(k, J, p):
    return sum(math.comb(J, i) * p ** i * (1 - p) ** (J - i) for i in range(0, min(k, J) + 1)) if k >= 0 else 0.0


def pair_tables():
    out = ["\n## (2) one pair with noise: delta = per-judge mean difference / its SD"]
    out.append("| J | t | delta | lower bound (any rule): max(coupling, no-adversary Bayes) | sign majority (worst rewrite) | sum (t=0 only) |")
    out.append("|---|---|---|---|---|---|")
    for J in (7, 9):
        for t in (0, 1, 2, 3):
            for d in (0.25, 0.5, 1.0, 1.5, 2.0):
                tv = 2 * Phi(d) - 1
                lb = max(0.5 * binom_cdf(2 * t, J, tv), 1 - Phi(math.sqrt(J) * d))
                ub = binom_cdf((J - 1) // 2 + t, J, Phi(d))
                sm = 1 - Phi(math.sqrt(J) * d) if t == 0 else float("nan")
                out.append(f"| {J} | {t} | {d} | {lb:.4f} | {ub:.4f} | {sm:.4f} |")
    out.append("\nlimit threshold delta*(eps) = Phi^{-1}(1/2+eps): " +
               ", ".join(f"eps={e:.4f}: {Phiinv(0.5 + e):.4f}" for e in (1/9, 1/7, 2/9, 2/7, 1/3, 3/7, 0.45)))
    return out


def top3_bounds(sigma, N=1_000_000, seed=20261221):
    n, K = 10, 3
    q = np.array([math.sqrt(2) * erfinv(1 - 2 * (i + 0.5) / n) for i in range(n)])
    out = [f"\n## (3) top 3 with noise, fixed field (normal quantiles n=10), R0 perceptions, sigma={sigma:.4f}"]
    out.append("lower bound: any rule, from the 3rd/4th pair = max(1/2 P(Bin(J, 2Phi(d34)-1) <= 2t), Phi(-sqrt(J) d34)) [computed]")
    out.append("upper bound: Copeland / Kemeny worst case <= P(some finalist/non-finalist pair has at most (J-1)/2 + t honest votes for the better act) [simulated, N=%d, seed %d]" % (N, seed))
    out.append("| J | t | lower bound (any rule) | upper bound (Copeland, Kemeny) | SE |")
    out.append("|---|---|---|---|---|")
    rng = np.random.default_rng(seed)
    for J in (7, 9):
        d34 = (q[2] - q[3]) / (sigma * math.sqrt(2))
        V = np.zeros((N, K, n - K), np.int16)
        for c0 in range(0, N, 100000):
            m = min(100000, N - c0)
            x = q[None, None, :] + sigma * rng.standard_normal((m, J, n))
            V[c0:c0 + m] = (x[:, :, :K, None] > x[:, :, None, K:]).sum(1)
        Vmin = V.reshape(N, -1).min(1)
        for t in (0, 1, 2, 3):
            lb = max(0.5 * binom_cdf(2 * t, J, 2 * Phi(d34) - 1), 1 - Phi(math.sqrt(J) * d34))
            fail = (Vmin <= (J - 1) // 2 + t)
            out.append(f"| {J} | {t} | {lb:.4f} | {fail.mean():.4f} | {fail.std()/math.sqrt(N):.4f} |")
    return out


def erfinv(y):
    lo, hi = -6.0, 6.0
    for _ in range(200):
        m = (lo + hi) / 2
        if math.erf(m) < y: lo = m
        else: hi = m
    return (lo + hi) / 2


def review_examples():
    """ANS-294 counterexamples, checked numerically."""
    out = ["\n## (4) ANS-294 examples"]
    M = np.array([[2, 1], [100, 99], [50, 49]], float)
    M2 = M.copy(); M2[2] = [0, 101]
    out.append(f"median, identical rankings only: medians {np.median(M, 0).tolist()} -> {np.median(M2, 0).tolist()}")
    A = np.array([[3, 2, 1, 0]] * 3, float)                     # acts A,B,C,D; scores give A>B>C>D
    W1 = A.copy(); W1[2] = [0, 1, 0, 0]                         # B > (A = C = D)
    W2 = A.copy(); W2[2] = [0, 3, 2, 1]                         # B > C > D > A
    out.append(f"Borda, ballot B>(A=C=D): totals {r_borda(W1)}; ballot B>C>D>A: totals {r_borda(W2)}")
    P = np.array([[0, 0], [10, 10], [0, 10]], float)
    P2 = P.copy(); P2[2] = [10, 0]
    d1 = np.median(P, 0); d2 = np.median(P2, 0)
    out.append(f"pair influence of one row on the median difference: {d1[0]-d1[1]} -> {d2[0]-d2[1]} (change {abs((d2[0]-d2[1])-(d1[0]-d1[1]))})")
    return out


if __name__ == "__main__":
    base = json.load(open("calib_base.json"))
    lines = brute_checks() + pair_tables() + top3_bounds(base["sigma"]) + review_examples()
    print("\n".join(lines))
