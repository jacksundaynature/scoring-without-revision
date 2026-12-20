"""Regenerates the separate-B rows with lam > 0 of out_s_scan1_r1.txt under the current model (A and B share lam).
The original rows 4-7 of out_s_scan1_r1.txt were produced before mech4s.py was changed so that A's types also use lam
(then A had lam = 0); they are superseded by this file's output."""
from fractions import Fraction as Fr
from s_scan1 import run
for lam in (Fr(1, 4), Fr(1, 2)):
    for mu in (0, Fr(1, 8)):
        run(1, "sep", lam, mu)
