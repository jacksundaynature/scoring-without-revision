"""Consistency checks of mech.py (small N).  Usage: python3 test_mech.py"""
import numpy as np
import mech, m1order as E

N, n = 4000, 10
R = E.draw(N, n, 7, 99)
rr = mech.rr_draws(np.random.default_rng(5), N, 5, n, gseed=6)

# 1. gamma = 0, running order: first round equals the engine run directly with the calibrated parameters
FR = mech.first_round(R, 7, 0.0, 0.0)
S_eng = E.simulate(mech.params(7), R)["S"]
print("1 first round = engine (gamma 0):", np.array_equal(FR["S"], S_eng))

# 2. identity viewing orders give the same scores as no viewing orders (gamma 0.5)
ident = np.broadcast_to(np.arange(n), (N, 7, n)).copy()
print("2 identity views = running order:", np.array_equal(mech.first_round(R, 7, 0.5, 0.0, view=ident)["S"],
                                                          mech.first_round(R, 7, 0.5, 0.0)["S"]))

# 3. F4 with b -> 0 equals F3; F5 equals F2 at gamma 0
FR5 = mech.first_round(R, 5, 0.0, 0.0)
a3 = mech.run_format("F3", FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.0, 0.0, "review", h=2)[0]
a4 = mech.run_format("F4", FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.0, 0.0, "review", h=2, b=1e-9)[0]
a2 = mech.run_format("F2", FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.0, 0.0, "review")[0]
a5 = mech.run_format("F5", FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.0, 0.0, "review")[0]
print("3 F4(b->0) = F3:", np.array_equal(a3, a4), "; F5 = F2 at gamma 0:", np.array_equal(a2, a5))

# 4. with tau = 0, review and reperform coincide
FRt = mech.first_round(R, 5, 0.5, 0.0)
x = [mech.run_format("F2", FRt["S"], FRt, R["q"], R["c"], R["u"], rr, 0.5, 0.0, m)[0] for m in ("review", "reperform")]
print("4 tau 0: review = reperform:", np.array_equal(*x))

# 5. forced with the honest order and gap equals the free run when reports are honest
tot = FR5["S"].sum(1); o = mech.top_order(tot, R["u"]); s = np.take_along_axis(tot, o, 1)
for f, kw in (("F2", {}), ("F3", dict(h=2)), ("F4", dict(h=2, b=1.0))):
    fr = mech.run_format(f, FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.25, 0.0, "review", **kw)[0]
    fo = mech.run_format(f, FR5["S"], FR5, R["q"], R["c"], R["u"], rr, 0.25, 0.0, "review",
                         forced=dict(order=o, gap=s[:, 2] - s[:, 3]), **kw)[0]
    print("5 forced = free under honesty,", f, np.array_equal(fr, fo))

# 6. exact F6 probability agrees with Gumbel sampling
N6, B = 1000, 200
T = np.zeros(N6, int)
pe = mech.f6_prob(FR["S"][:N6].sum(1), T, 1e6).mean()
FRr = {k: (np.repeat(v[:N6], B, 0) if isinstance(v, np.ndarray) else v) for k, v in FR.items()}
rrB = mech.rr_draws(np.random.default_rng(7), N6 * B, 5, n, gseed=8)
adv = mech.run_format("F6", FRr["S"], FRr, np.repeat(R["q"][:N6], B, 0), None, np.repeat(R["u"][:N6], B, 0), rrB,
                      0.0, 0.0, "review", delta=1e6)[0]
ps = adv[:, 0].mean()
print(f"6 F6 exact {pe:.4f} vs sampled {ps:.4f} (binomial SE {np.sqrt(ps * (1 - ps) / (N6 * B)):.4f})")
