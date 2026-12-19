"""Intermediate model (one judge): knows the quality distribution F, perceives quality
with noise, knows the exact relative ranks of the acts seen so far; scores are final.
  true quality x ~ N(0,1); perceived y = x + sigma*eps; perceived quantile
  q = Phi(y / sqrt(1 + sigma^2)); target label = Q_p(q) (quantile bins with masses p).
Rules:
  quant : label = target (ignores ranks; may invert or tie)
  mixed : target clamped into the strict room left by the neighbours in true rank;
          if there is no strict room, share the neighbour's label nearer the target
  heap  : rank-only heap-low rule of the paper (ignores the prior)
p: 'unif' (20 equal bins) or 'emp' (pooled 2015-2025 score distribution, hist_2015.json).
Outputs (Monte Carlo, floating point, s.e. in parentheses): tied pairs (mean, median,
distribution 0..6+), distinct scores (mean, median), P(all distinct), P(no inversion),
P(strictly order-preserving), P(true top 3 strictly above the rest), per-position tie
share, first-act label mean and quartiles.
Usage: python3 intermediate.py rule p sigma n N seed
"""
import sys, os, json, math, random, bisect, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
rule, psrc = sys.argv[1], sys.argv[2]; sigma = float(sys.argv[3])
n = int(sys.argv[4]); N = int(sys.argv[5]); seed = int(sys.argv[6])
m = 20
p = [1 / m] * m if psrc == "unif" else json.load(open(os.path.join(HERE, "hist_2015.json")))["p_all"]
cum = []; s = 0.0
for x in p: s += x; cum.append(s)
cum[-1] = 1.0
rng = random.Random(seed)
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


def heap_choice(lab, j):
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else m + 1
    if left == right: return left
    g = right - left - 1
    if g == 0:
        cl = lab.count(left) if left >= 1 else 10 ** 9
        cr = lab.count(right) if right <= m else 10 ** 9
        return left if cl <= cr else right
    s, t = heap_split(g)
    return left + 1 + s


ties_hist = [0] * 8; dist_l = []; ties_l = []; alld = noinv = strict = top3 = 0
pos_tie = [0] * n; first = []
for _ in range(N):
    xs = [rng.gauss(0, 1) for _ in range(n)]
    vals = []; lab = []; out = []
    for k, x in enumerate(xs):
        j = bisect.bisect_left(vals, x)
        q = Phi((x + sigma * rng.gauss(0, 1)) / math.sqrt(1 + sigma * sigma))
        tgt = bisect.bisect_left(cum, q) + 1
        if rule == "quant":
            y = tgt
        elif rule == "heap":
            y = heap_choice(lab, j)
        else:
            left = lab[j - 1] if j > 0 else 0
            right = lab[j] if j < len(lab) else m + 1
            if right - left >= 2:
                y = min(max(tgt, left + 1), right - 1)
            else:
                lo, hi = max(left, 1), min(right, m)
                y = lo if abs(tgt - lo) <= abs(tgt - hi) else hi
        vals.insert(j, x); lab.insert(j, y); out.append(y)
    t = 0; cnt = {}
    for y in out: cnt[y] = cnt.get(y, 0) + 1
    t = sum(c * (c - 1) // 2 for c in cnt.values())
    ties_hist[min(t, 7)] += 1; ties_l.append(t); dist_l.append(len(cnt))
    if len(cnt) == n: alld += 1
    order = sorted(range(n), key=lambda i: xs[i])
    ls = [out[i] for i in order]
    if all(ls[i] <= ls[i + 1] for i in range(n - 1)): noinv += 1
    if all(ls[i] < ls[i + 1] for i in range(n - 1)): strict += 1
    if min(ls[-3:]) > max(ls[:-3]): top3 += 1
    for k in range(n):
        if cnt[out[k]] > 1: pos_tie[k] += 1
    first.append(out[0])


def f(c):
    pr = c / N; return "%.4f(%.4f)" % (pr, math.sqrt(pr * (1 - pr) / N))


qs = statistics.quantiles(first, n=4)
print("# rule=%s p=%s sigma=%g n=%d N=%d seed=%d" % (rule, psrc, sigma, n, N, seed))
print("tied pairs: mean %.3f median %s  dist(0..6,7+) %s" % (statistics.mean(ties_l), statistics.median(ties_l),
      " ".join("%.3f" % (c / N) for c in ties_hist)))
print("distinct: mean %.3f median %s  P(all distinct) %s" % (statistics.mean(dist_l), statistics.median(dist_l), f(alld)))
print("P(no inversion) %s  P(strict order) %s  P(top3 separated) %s" % (f(noinv), f(strict), f(top3)))
print("per-position tie share:", " ".join("%.3f" % (c / N) for c in pos_tie))
print("first act: mean label %.3f (score %.2f), quartiles (scores) %s" % (statistics.mean(first), 79 + statistics.mean(first), [79 + x for x in qs]))
