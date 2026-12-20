"""Check that runs meant to be independent use disjoint random streams.
run_inc.py batch b of a run with seed s uses the seeds s + 1000 b + {0, 11, 13, 19}; run_real.py, run_coal.py and
run_pareto.py use similar offsets.  For every pair of runs in a set the seed sets must be disjoint, and, as a direct
check, the qualities drawn in the first batch of every run must differ from those of every batch of the others.
Usage: python3 check_seeds.py"""
import itertools, sys
import numpy as np
import m1order as E

BATCH = 250


def seeds(s, N):
    return {s + 1000 * b + o for b in range(N // BATCH) for o in (0, 11, 13, 19)}


def check(name, runs, N=4000, data=True, new=None):
    """new: if given, only pairs with at least one run in `new` are checked."""
    ok = True
    for (a, b) in itertools.combinations(runs, 2):
        if new is not None and a not in new and b not in new:
            continue
        if seeds(a, N) & seeds(b, N):
            ok = False
            print(f"  {name}: runs {a} and {b} share {len(seeds(a, N) & seeds(b, N)) // 4} batches")
    if data and ok:
        H = {}
        for s in runs:
            for b in range(N // BATCH):
                q = E.draw(BATCH, 10, 7, s + 1000 * b)["q"]
                for row in map(bytes, q):
                    if row in H and H[row] != s:
                        ok = False
                H.update({row: s for row in map(bytes, q)})
    print(f"{name}: {len(runs)} runs, {'disjoint' if ok else 'OVERLAP'}")
    return ok


# the earlier design (reproduces the overlap reported in ANS-301)
check("earlier normalised runs", [6120101, 6130101, 6140101, 6150101, 6160101, 6170101, 6180101, 6190101, 6200101], data=False)
# confirmation design (ANS-301): new seeds 1,000,000 apart, disjoint from all earlier runs of this model
CONF = [20000101 + 1000000 * k for k in range(8)]
EARLIER = [6120101 + 10000 * k for k in range(10)] + [6120201]
good = check("confirmation runs", CONF)
good &= check("confirmation runs against all earlier oracle runs", CONF + EARLIER, data=False, new=set(CONF))
sys.exit(0 if good else 1)
