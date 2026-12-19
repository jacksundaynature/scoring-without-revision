"""Simulate the calibrated model for 2026 (n = 10 acts, J = 9 judges, regime N, no revision) and compute the
pre-registered first-round quantities of every simulated contest.

usage: python3 simulate_prereg.py SET SEED N OUT.npz
  SET  : base | anchor   (calibration files calib_SET.json, copied unchanged from the order sections)
  SEED : seed of the engine's draw(); N contests are simulated in batches of 5,000 (seed + batch index)
The model's selection uses the official rule (total, then the judges' pairwise majority) and, for acts still
level, the engine's uniform tie-break u.  Scores are integers 80..99 as in the calibration.
"""
import json
import sys
import time

import numpy as np

import m1order as M
import qty

BATCH = 5000


def params(name, J=9, n=10):
    p = dict(M.DEFAULT)
    p.update(json.load(open(f"calib_{name}.json")))
    p.update(J=J, n=n)
    return p


def main():
    name, seed, N, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    p = params(name)
    t0 = time.time()
    rows = []
    for b in range(0, N, BATCH):
        R = M.draw(min(BATCH, N - b), p["n"], p["J"], seed + b // BATCH)
        S = M.simulate(p, R)["S"].astype(int)                      # (N, J, n), positions in running order
        for i in range(S.shape[0]):
            q = qty.first_round(S[i], tiekey=R["u"][i])
            rows.append([q[k] for k in qty.FIRST_ROUND])
        print(f"{name}: {b + S.shape[0]} contests, {time.time() - t0:.0f} s", flush=True)
    A = np.array(rows, float)
    np.savez_compressed(out, names=np.array(qty.FIRST_ROUND), values=A,
                        meta=np.array(json.dumps(dict(set=name, seed=seed, N=N, J=p["J"], n=p["n"]))))
    print(f"done {name} N={N} in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
