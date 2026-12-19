"""Checks of the weak-order likelihoods against brute force / Monte Carlo (small n)."""
import itertools, math, sys
sys.path.insert(0, ".")
import models as M
import numpy as np

def extensions(sc):
    n = len(sc)
    for p in itertools.permutations(range(n)):
        if all(sc[p[i]] >= sc[p[i + 1]] for i in range(n - 1)):
            yield p

rng = np.random.default_rng(1)
n = 5
for trial in range(5):
    sc = list(rng.integers(0, 3, n))
    order = list(rng.permutation(n))
    theta = 0.7
    pos = {a: k for k, a in enumerate(order)}
    q = math.exp(-theta)
    Z = math.exp(M.log_qfact(n, q))
    brute = sum(math.exp(-theta * sum(1 for i in range(n) for j in range(i + 1, n) if pos[p[i]] > pos[p[j]])) for p in extensions(sc)) / Z
    form = math.exp(M.mallows_loglik(theta, [sc], order, n))
    lw = rng.normal(size=n)
    w = np.exp(lw)
    def plp(p):
        pr = 1.0; R = list(range(n))
        for a in p:
            pr *= w[a] / sum(w[i] for i in R); R.remove(a)
        return pr
    bpl = sum(plp(p) for p in extensions(sc))
    fpl = math.exp(M.pl_loglik(lw, [sc]))
    mu = rng.normal(size=n)
    x = mu[None, :] + rng.standard_normal((400000, n))
    ok = np.ones(400000, bool)
    for a in range(n):
        for b in range(n):
            if sc[a] > sc[b]:
                ok &= x[:, a] > x[:, b]
    mc = ok.mean()
    th = math.exp(M.thurstone_logprob(mu, M.blocks_of(sc)))
    print(sc, f"mallows {brute:.6g} {form:.6g} | PL {bpl:.6g} {fpl:.6g} | thurstone MC {mc:.5f} (se {math.sqrt(mc*(1-mc)/400000):.5f}) grid {th:.5f}")
# Kemeny DP vs brute force
for trial in range(3):
    prof = [list(rng.integers(0, 4, 6)) for _ in range(5)]
    W = M.pref_weights(prof, 6)
    cost, cnt, orders = M.kemeny(W, 6)
    costs = [sum(M.kendall_against(sc, list(p)) for sc in prof) for p in itertools.permutations(range(6))]
    print("kemeny", cost, min(costs), cnt, costs.count(min(costs)), len(orders))
