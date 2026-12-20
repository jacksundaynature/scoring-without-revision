"""Check of the cause of the superseded rows 4-7 of out_s_scan1_r1.txt: rebuild with judge A's types at lam=0
(the earlier implementation) and B's types at lam; compare e01 with the old row (0.580623 at lam=1/4, mu=0)."""
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS
orig = MS.types
calls = {"n": 0}
def patched(lam):
    calls["n"] += 1
    return orig(0) if calls["n"] % 2 == 1 else orig(lam)    # build_s calls types for A first, then for B
MS.types = patched
m0 = MS.ModelS(Fr(3, 4), Fr(1, 4), M4.none_shift)
print("e01, A lam=0, B lam=1/4, mu=0:", M4.solve_float(MS.build_s([m0], Fr(1, 10), Fr(1, 4), R=1, mode="sep", lam=Fr(1, 4)))[1])
