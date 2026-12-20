"""Checks for the sim2 additions: format G reproduces F2 and F3; js-manipulation with one judge equals j=..."""
import numpy as np, mech, m1order as E
from policy import shifted, policies
R = E.draw(3000, 10, 7, 99); rng = np.random.default_rng(5); rr = mech.rr_draws(rng, 3000, 5, 10)
T = rng.integers(0, 10, 3000)
for g in (0.0, 0.5):
    FR = mech.first_round(R, 5, g, 0.0); S = FR["S"]
    S1 = shifted(S, FR, T, (3, 3, 2, 3, 3, 0))
    run = lambda f, **kw: mech.run_format(f, S1, FR, R["q"], R["c"], R["u"], rr, g, 0.0, "review", **kw)[0]
    m1 = dict(j=0, target=T, D=3); m2 = dict(js=[(0, 1)], target=T, D=3)
    print("G=F2", (run("G", rset=(2, 5), h=None, b=None, manip=m1) == run("F2", manip=m1)).all(),
          "G=F3", (run("G", rset=(2, 5), h=2, b=0.0, manip=m1) == run("F3", h=2, manip=m1)).all(),
          "js=j", (run("F2", manip=m1) == run("F2", manip=m2)).all(),
          "seq=vec", (shifted(S, FR, T, (2, 3, 1, 2, 3, 0)) == shifted(S, FR, T, (2, 3, 1, 2, 3, 0), K=99)).all())
print(len(policies("N")), len(policies("A")), len(policies("N", 2)), len(policies("A", 2)))
# gate (disclosure A): fewer than three other acts scored -> competitors are always penalised (ANS-301 example)
S = np.full((1, 5, 10), 90.0)
FRg = dict(lev=np.full((1, 5), 90.0), kap=np.full((1, 5), 2.0))
row = shifted(S, FRg, np.array([0]), (3, 3, 2, 3, 3, 1))[0, 0, :4]
print("gate, first four reports", row, (row == [93, 87, 87, 87]).all())
