import time
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS
bS,bW,kap,eps,delta=Fr(3,4),Fr(1,4),Fr(1,4),Fr(1,10),Fr(1,4)
m0=MS.ModelS(bS,bW,M4.none_shift); m1=MS.ModelS(bS,bW,M4.contrast(kap))
for R in (1,2):
  for fam,d,name in (([m0],None,'e00'),([m0],delta,'e01'),([m0,m1],delta,'e11')):
    t=time.time(); L=MS.build_s(fam,eps,d,R=R,mode="honest"); res,v=M4.solve_float(L)
    print(R,name,round(v,9),len(L.names),len(L.ub),round(time.time()-t,1),flush=True)
print("targets: 179/512",179/512,"1147/2176",1147/2176,"e11 0.545166058260 ; R2 1333/4096",1333/4096,"1753/4096",1753/4096,"A_i e11 0.450882")
