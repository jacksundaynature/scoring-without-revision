"""Minimal m guaranteeing C1 / C2 against every order, for given K and n (scan in m)."""
import sys
from worstC import thr
obj = sys.argv[1]; K = int(sys.argv[2]); MMAX = int(sys.argv[3])
prev = None
for m in range(1, MMAX + 1):
    t = thr(m, K, obj)
    if t != prev:
        print(obj, "K=%d" % K, "n*=%d first at m=%d" % (t, m), flush=True)
        prev = t
