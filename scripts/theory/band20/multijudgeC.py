"""Several judges with perception noise, band m = 20, objective 'select the true top 3'.
Model (mathematical model only; no claim about real judges or contests):
  n acts, true strengths theta_i ~ N(0,1) i.i.d., uniformly random order of appearance.
  Judge j perceives theta_i + sigma * eps_ij and labels online (1..20) by a policy:
    C1 : C1-optimal for its own perceptions (objC; lowest optimal label on ties)
    C2 : C2-optimal (same convention)
    A  : heap-low (objective-A optimal)
    B  : fewest expected tied pairs (lowest optimal label on ties)
  Total = sum over judges; the 3 highest totals advance, ties broken uniformly at random.
Outputs (binomial standard errors in parentheses):
  P(the advancing set = true top 3), P(true top 3 strictly above all others in total),
  per position k: P(an act appearing k-th that is truly top 3 advances).
Floating-point Monte Carlo (not exact).
Usage: python3 multijudgeC.py policy sigma J n N seed
"""
import sys, os, random, bisect, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.setrecursionlimit(100000)
policy = sys.argv[1]; sigma = float(sys.argv[2]); J = int(sys.argv[3])
n = int(sys.argv[4]); N = int(sys.argv[5]); seed = int(sys.argv[6])
m = 20; K = 3
sys.argv = [sys.argv[0], str(n)]          # objAB reads n from argv
from objAB import heap_choice
import positions_lib as PL
from objC import make
PL.set_m(m)
if policy in ("C1", "C2"):
    _, BEST = make(n, m, K, policy)
rng = random.Random(seed)


def judge_labels(xs):
    vals = []; lab = []; out = []
    for k, x in enumerate(xs):
        j = bisect.bisect_left(vals, x)          # ascending order
        if policy in ("C1", "C2"):
            jt = k - j                            # slot counted from the top (0 = new best)
            top = tuple(lab[::-1][:K])
            others = lab[:max(0, k - K)]
            M = max(others) if others else 0
            if jt >= K:
                y = 1
            else:
                y = min(BEST(k, top, M, jt)[1])
        elif policy == "B":
            y = PL.ties_choice(tuple(lab), j, len(xs) - k - 1)
        else:
            y = heap_choice(lab, j, False)
        vals.insert(j, x); lab.insert(j, y); out.append(y)
    return out


setok = strict = 0
adv = [0] * n; cnt = [0] * n
for _ in range(N):
    theta = [rng.gauss(0, 1) for _ in range(n)]
    true3 = set(sorted(range(n), key=lambda i: theta[i], reverse=True)[:K])
    tot = [0] * n
    for _j in range(J):
        xs = [t + sigma * rng.gauss(0, 1) for t in theta]
        for i, y in enumerate(judge_labels(xs)):
            tot[i] += y
    order = sorted(range(n), key=lambda i: (tot[i], rng.random()), reverse=True)
    advset = set(order[:K])
    if advset == true3: setok += 1
    if min(tot[i] for i in true3) > max(tot[i] for i in range(n) if i not in true3): strict += 1
    for i in true3:
        cnt[i] += 1
        if i in advset: adv[i] += 1


def fmt(c, t):
    p = c / t; return "%.4f(%.4f)" % (p, math.sqrt(p * (1 - p) / t))


print("# policy=%s sigma=%g J=%d m=%d n=%d N=%d seed=%d" % (policy, sigma, J, m, n, N, seed))
print("P(advancing set = true top 3) =", fmt(setok, N), "  P(true top 3 strictly separated) =", fmt(strict, N))
print("per position k: P(true-top-3 act at k advances):", " ".join(fmt(adv[k], cnt[k]) for k in range(n)))
