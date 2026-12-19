"""Several judges with independent perception noise (Thurstone type), Monte Carlo.

Model (all inside the mathematical model; no claim about real judges):
  n acts, true strengths theta_i ~ N(0,1) i.i.d., order of appearance uniform.
  Judge j perceives X_ij = theta_i + sigma * eps_ij (eps i.i.d. N(0,1)) and labels the
  acts online with labels 1..m using only the relative rank of X among the acts seen
  so far (policy below).  Total = sum over judges.  Ranking by total; ties in the total
  are broken uniformly at random.
Policies:
  heaplow  : heap split, smaller gap below (room left above)   [optimal for objective A]
  heaphigh : heap split, larger gap below
  heapmix  : each judge picks one of the two orientations by a fair coin (per contest)
  ties     : minimises the expected number of tied pairs (dp_ties), lowest label among optima
  (heap*: empty gap -> join the neighbouring block of smaller size, left on equality)
Output per appearance position k (1..n), with binomial standard errors:
  P(best act wins outright or by tie-break | best act appears k-th)
  P(best act in top 3 | best appears k-th)
  P(act appearing k-th is in top 3)       (no order effect <=> 3/n)
  P(best act's total is strictly highest | best appears k-th)  (sigma=0 check)
Usage: python3 multijudge.py policy sigma J m n N seed
"""
import sys, random, bisect, math

policy = sys.argv[1]; sigma = float(sys.argv[2]); J = int(sys.argv[3])
m = int(sys.argv[4]); n = int(sys.argv[5]); N = int(sys.argv[6]); seed = int(sys.argv[7])
rng = random.Random(seed)


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


if policy == "ties":
    sys.setrecursionlimit(100000)
    import positions_lib as PL
    PL.set_m(m)


def heap_label(lab, j, high):
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else m + 1
    if left == right:
        return left
    g = right - left - 1
    if g == 0:
        cl = lab.count(left) if left >= 1 else 10 ** 9
        cr = lab.count(right) if right <= m else 10 ** 9
        return left if cl <= cr else right
    s, t = heap_split(g)
    return left + 1 + (t if high else s)


def judge_labels(xs, mode):
    """xs: perceived values in order of appearance -> labels in order of appearance"""
    vals = []; lab = []; out = []
    for k, x in enumerate(xs):
        j = bisect.bisect_left(vals, x)
        if mode == "ties":
            y = PL.ties_choice(tuple(lab), j, len(xs) - k - 1)
        else:
            y = heap_label(lab, j, mode == "heaphigh")
        vals.insert(j, x); lab.insert(j, y); out.append(y)
    return out


win = [0] * n; top3 = [0] * n; strict = [0] * n; cnt = [0] * n
pos_top3 = [0] * n
for _ in range(N):
    theta = [rng.gauss(0, 1) for _ in range(n)]       # already in order of appearance
    best = max(range(n), key=lambda i: theta[i])
    tot = [0] * n
    for jj in range(J):
        if policy == "heapmix":
            mode = "heaphigh" if rng.random() < 0.5 else "heaplow"
        else:
            mode = policy
        xs = [t + sigma * rng.gauss(0, 1) for t in theta]
        for i, y in enumerate(judge_labels(xs, mode)):
            tot[i] += y
    key = [(tot[i], rng.random()) for i in range(n)]
    order = sorted(range(n), key=lambda i: key[i], reverse=True)
    cnt[best] += 1
    if order[0] == best: win[best] += 1
    if best in order[:3]: top3[best] += 1
    if all(tot[best] > tot[i] for i in range(n) if i != best): strict[best] += 1
    for i in order[:3]: pos_top3[i] += 1


def fmt(c, t):
    p = c / t if t else float("nan")
    se = math.sqrt(p * (1 - p) / t) if t else float("nan")
    return "%.4f(%.4f)" % (p, se)


print("# policy=%s sigma=%g J=%d m=%d n=%d N=%d seed=%d" % (policy, sigma, J, m, n, N, seed))
print("# k  #best_at_k  P(win|best@k)  P(top3|best@k)  P(strict top|best@k)  P(act@k in top3)")
for k in range(n):
    print(k + 1, cnt[k], fmt(win[k], cnt[k]), fmt(top3[k], cnt[k]), fmt(strict[k], cnt[k]), fmt(pos_top3[k], N))
print("# overall P(best wins) =", fmt(sum(win), N), " P(best in top3) =", fmt(sum(top3), N))
