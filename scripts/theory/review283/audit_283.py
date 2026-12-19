"""Independent audit of the referee's report on heap optimality (fourth layer, n = m-1,
exchange obstruction, fixed-layer scheme).  Integer recurrences only:
  C(n,m) = max_{a+b=m-1} sum_j binom(n-1,j) C(j,a) C(n-1-j,b)   (= n! L(n,m))
  c_H(n,m) = same with the heap split only                        (= n! P(BST_n in heap))
Usage: python3 audit_283.py NMAX MMAX
"""
import sys
from math import comb, factorial
NMAX, MMAX = int(sys.argv[1]), int(sys.argv[2])


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


C = [[0] * (MMAX + 1) for _ in range(NMAX + 1)]
Hc = [[0] * (MMAX + 1) for _ in range(NMAX + 1)]
OPT = {}                                   # (n,m) -> set of optimal first labels
for m in range(MMAX + 1):
    C[0][m] = Hc[0][m] = 1
for n in range(1, NMAX + 1):
    B = [comb(n - 1, j) for j in range(n)]
    for m in range(1, MMAX + 1):
        if n > m:
            continue
        best = -1; arg = []
        for a in range(m):
            b = m - 1 - a
            v = sum(B[j] * C[j][a] * C[n - 1 - j][b] for j in range(n) if j <= a and n - 1 - j <= b)
            if v > best: best, arg = v, [a + 1]
            elif v == best: arg.append(a + 1)
        C[n][m] = best; OPT[(n, m)] = arg
        s, t = heap_split(m)
        Hc[n][m] = sum(B[j] * Hc[j][s] * Hc[n - 1 - j][t] for j in range(n) if j <= s and n - 1 - j <= t)

ok = True
# ---- Theorem 1: n = m-1
bad = [m for m in range(2, min(MMAX, NMAX) + 1)
       if not (C[m - 1][m] == C[m][m] and Hc[m - 1][m] == C[m - 1][m] and sorted(OPT[(m - 1, m)]) == sorted(OPT[(m, m)]))]
print("Thm 1 (n=m-1): C(m-1,m)=C(m,m), heap attains, same optimal labels, m<=%d: %s" % (min(MMAX, NMAX), "PASS" if not bad else bad))
hl = [m for m in range(2, min(MMAX, NMAX) + 1)
      if sorted(OPT[(m - 1, m)]) != sorted({heap_split(m)[0] + 1, heap_split(m)[1] + 1})]
print("   optimal labels = heap labels:", "PASS" if not hl else hl)
# ---- Proposition 2
n, m = 6, 7
print("Prop 2 root numerators (0,6),(1,5),(2,4),(3,3):",
      [sum(comb(n - 1, j) * C[j][a] * C[n - 1 - j][m - 1 - a] for j in range(n) if j <= a and n - 1 - j <= m - 1 - a) for a in range(4)])
# ---- Theorem 3 (fourth layer)
from fractions import Fraction as Fr
Ch = lambda h: (h + 1) * (h + 2) // 2 - 3
al = lambda h: Fr(3 * h ** 4 + 26 * h ** 3 + 45 * h ** 2 - 74 * h - 288, 24)
be = lambda h: (h - 1) * (h + 6)
psi = lambda r: 2 * (r // 4) + (1 if r % 4 == 3 else 0)
E3 = lambda h: al(h) + (h + 2) * (h + 3) + Fr(be(h), 2) + 6
vt = (0, 0, 0, 0, 1, 3, 5, 7)
th = lambda r: 10 * (r // 8) + vt[r % 8]
lam = lambda h: 130 + sum((t + 3) * al(t) for t in range(4, h + 1))
mu = lambda h: 108 + sum((t + 3) * be(t) for t in range(4, h + 1))
nu = lambda h: 6 * h * h + 42 * h - 88
eta = lambda h: lam(h) + Fr(mu(h) + nu(h), 2) + 50 + 2 * E3(h + 1)
D4 = lambda h, r: 2 ** h * eta(h) - lam(h) * r - mu(h) * (r // 2) - nu(h) * psi(r) - 40 * th(r)
mism = 0; cnt = 0; setbad = []
for h in range(3, 9):
    N = h + 4
    if N > NMAX: break
    for r in range(0, 2 ** h):
        m = 2 ** h - 1 + r
        if m > MMAX: break
        cnt += 1
        if factorial(N) - C[N][m] != D4(h, r) or Hc[N][m] != C[N][m]: mism += 1
        p = 2 ** (h - 1)
        if h >= 4:
            pred = sorted(a + 1 for a in range(m) if p - 1 <= a <= 2 * p - 1 and p - 1 <= m - 1 - a <= 2 * p - 1
                          and ((a - (p - 1)) % 8 == 0 or (m - 1 - a - (p - 1)) % 8 == 0))
        else:
            pred = sorted({heap_split(m)[0] + 1, heap_split(m)[1] + 1})
        if pred != sorted(OPT[(N, m)]): setbad.append((h, r))
print("Thm 3 value formula and heap attainment: %d cases, %d mismatches" % (cnt, mism))
print("Thm 3 optimal-label sets (2.14) / heap labels at h=3:", "PASS" if not setbad else setbad[:10])
small = {m: (C[6][m], OPT.get((6, m), "impossible: all labels")) for m in range(3, 7)}
print("check C(10,101)/10! =", Fr(C[10][101], factorial(10)))
print("h=2 cases n=6:", small, " n=5,m=1,2 C:", [C[5][m] for m in (1, 2)])
print("(2.16) endpoint:", all(D4(h, 2 ** h) == 2 ** (h + 1) * E3(h + 1) for h in range(3, 60)))
print("(2.18):", all(eta(h) - eta(h - 1) == (h + 3) * ((h + 2) * (h + 1) + (h + 2) * (Ch(h - 1) + 3) + E3(h - 1)) for h in range(5, 60)))
# (2.21) residue matrix with mu=108, nu=92
G = lambda r, mu_, nu_: mu_ * (r // 2) + nu_ * psi(r) + 40 * th(r)
mat = [[G(x + y, 108, 92) - G(x, 108, 92) - G(y, 108, 92) for y in range(1, 8)] for x in range(1, 8)]
print("(2.21) matrix:", mat, " all positive:", all(v > 0 for row in mat for v in row))
print("superadditivity of floor(r/2), psi, theta on residues (min over x,y<16):",
      min(a // 2 + 0 for a in [0]) if False else
      [min(f(x + y) - f(x) - f(y) for x in range(16) for y in range(16)) for f in (lambda r: r // 2, psi, th)])
# (2.32)
print("(2.32): 8!A_9(7) =", sum(factorial(8) * Fr(factorial(j) - C[j][7], factorial(j)) for j in range(9)), " D_5(0) =", D4(5, 0))
# (2.24) at u=0 equals Z ; inequalities (2.23),(2.28),(2.31)
T = lambda j, y: (2 ** j - y) * Ch(j) + 3 * 2 ** j - 2 * (y // 2)
D3 = lambda h, r: 2 ** h * E3(h) - al(h) * r - be(h) * (r // 2) - 12 * psi(r)
u0 = all((h + 3) * (h + 2) * (h + 1) * T(h - 2, 2 ** (h - 2)) + (h + 3) * (h + 2) * D3(h - 2, 2 ** (h - 2))
         + (h + 3) * D4(h - 2, 2 ** (h - 2)) + D4(h - 1, 0) == 2 ** (h - 1) * eta(h) for h in range(5, 60))
print("(2.24) at u=0 equals Z:", u0)
R = lambda h: (h + 3) * ((h + 2) * (h + 1) * h + (h + 2) * (h + 1) * Ch(h - 2) + (h + 2) * al(h - 2) + lam(h - 2))
M3 = lambda h: al(h + 1) + be(h + 1) + 12
Mh = lambda h: lam(h) + mu(h) + nu(h) + 120
print("(2.23) lam-M3>0 h=4..300:", all(lam(h) - M3(h) > 0 for h in range(4, 301)),
      " (2.28) R>M h=5..300:", all(R(h) > Mh(h) for h in range(5, 301)),
      " (2.31) R>2eta h=6..300:", all(R(h) > 2 * eta(h) for h in range(6, 301)), " R_5 vs 2eta_5:", R(5), 2 * eta(5))
# Newton coefficients
def newton(Q, h0, d):
    vals = [Q(h0 + i) for i in range(d + 1)]; out = []
    for _ in range(d + 1):
        out.append(vals[0]); vals = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    return out
print("Newton lam-M3 @4:", newton(lambda h: lam(h) - M3(h), 4, 7))
print("Newton R-M @5:", newton(lambda h: R(h) - Mh(h), 5, 8))
print("Newton R-2eta @6:", newton(lambda h: R(h) - 2 * eta(h), 6, 8))
# ---- Theorem 4 scheme: heap deficit affine + periodic, k<=5
for k in range(1, 6):
    d = 2 ** (k - 1); good = True; tested = 0
    for h in range(k, 9):
        N = h + k
        if N > NMAX or 2 ** (h + 1) - 1 > MMAX: break
        Bh = [factorial(N) - Hc[N][2 ** h - 1 + r] for r in range(2 ** h + 1)]
        U2 = Bh[0]; W = Fr(Bh[d] - Bh[0], d)
        Q = [Bh[s] - Bh[0] - s * W for s in range(d)]
        for r in range(2 ** h + 1):
            tested += 1
            if Bh[r] != U2 + r * W + Q[r % d]: good = False
    print("Thm 4 scheme k=%d: affine+periodic(mod %d) on %d values: %s" % (k, d, tested, good))
