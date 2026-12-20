"""R=1: honest vs same-judge with a common type family (lam), first re-review context k1 from the last first-pass act."""
import sys
from fractions import Fraction as Fr
from s_scan1 import run
kap=Fr(1,4)
lam=Fr(sys.argv[1]); mus=[Fr(x) for x in sys.argv[2].split(",")]
for k1 in (0,-kap,kap):
    run(1,"honest",lam,0,k1=k1)
    run(1,"sep",lam,0,k1=0) if k1==0 else None
    for mu in mus: run(1,"same",lam,mu,k1=k1)
