"""ANS-290 check: re-run the single row with the largest deviation in alloc_theory.py part (1)
(J0 = 9, balanced r = 6) with four fresh seeds, SE = V sqrt(2/[N(n-1)]).
usage: python3 alloc_check290.py"""
import warnings
from math import sqrt
import numpy as np
import alloc as A
import alloc_theory as T

warnings.filterwarnings("ignore", category=RuntimeWarning)
N, n = 40000, 10
base = A.load("base"); base.update(rule="R0", omega=0.0)
s0 = sqrt(1 + base["tau"] ** 2 + base["sigma"] ** 2)
kap, sig, bet = base["kappa"], base["sigma"], base["beta"]
bq = s0 * bet / kap
rng = np.random.default_rng(2851601 + 99)       # same design construction as alloc.py / alloc_theory.py
designs = {J0: A.make_designs(J0, rng) for J0 in (7, 9)}
dsg = designs[9]["balanced r=6"]
J0, r = 9, 6
E = n * (r - 1) / (r * (n - 1))
f_ls = 2 * sig ** 2 / (J0 * E)
iu = np.triu_indices(n, 1)
for seed in (2901001, 2901002, 2901003, 2901004):
    out, q, u, perm, D_id, bases = T.scores(base, dsg, seed, N)
    f_raw = np.mean([(2 * sig ** 2 / J0 + 2 * bq ** 2 * (J0 - A.concurrence(D)[iu]) / J0 ** 2).mean() for D in bases])
    res = []
    for key, f in (("raw", f_raw), ("LS", f_ls)):
        err = out[key] * s0 / kap - q
        v = (err[:, iu[0]] - err[:, iu[1]]).var(0).mean()
        res.append(f"{key} {f:.4f} / {v:.4f} (z = {(v - f) / (sqrt(2 / (N * (n - 1))) * v):+.2f})")
    print(f"seed {seed}: " + "; ".join(res), flush=True)
