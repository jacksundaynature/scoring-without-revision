"""Independent audit of Codex's n = h+3 theorem (review ANS-282 §3.1) and of
the review's counterexamples, using this folder's exact tables."""
import json
from fractions import Fraction as Fr
from math import factorial
d = json.load(open("heap_U_table_n16_m260.json"))
U = {int(g): [Fr(c) for c in v] for g, v in d["U"].items()}
def C(h): return Fr((h + 1) * (h + 2), 2) - 3
def alpha(h): return Fr(3*h**4 + 26*h**3 + 45*h**2 - 74*h - 288, 24)
def beta(h): return (h - 1) * (h + 6)
def psi(r): return 2 * (r // 4) + (1 if r % 4 == 3 else 0)
def E(h): return alpha(h) + (h + 2) * (h + 3) + Fr(beta(h), 2) + 6
def D(h, r): return 2**h * E(h) - alpha(h) * r - beta(h) * (r // 2) - 12 * psi(r)
def T(h, r): return (2**h - r) * C(h) + 3 * 2**h - 2 * (r // 2)
# (a) alpha recurrence, alpha_2=0
assert alpha(2) == 0 and all(alpha(h) - alpha(h-1) == (h+2)*C(h) for h in range(3, 200))
assert all(E(h) - E(h-1) == (h+2)*(C(h)+3) for h in range(3, 200))
assert all(beta(h) - beta(h-1) == 2*(h+2) for h in range(3, 200))
# (18) endpoint
assert all(D(h, 2**h) == 2**h*(h+2)*(h+3) for h in range(2, 200))
# (b) value formula vs exact table (U = L verified) for n=h+3, m<=254
bad = 0
for m in range(3, 255):
    h = (m+1).bit_length() - 1; r = m - (2**h - 1)
    if h < 2 or r >= 2**h: continue
    if 1 - U[m][h+3] != D(h, r) / factorial(h+3): bad += 1; print("value mismatch", m)
print("value check m<=254 mismatches:", bad)
# (c) optimal first-split sets (16) for h>=3 vs L recursion (U=L, so L-values of each split)
def conv(A, B, k): return sum(A[j]*B[k-j] for j in range(k+1))
bad = 0
for m in range(7, 255):
    h = (m+1).bit_length() - 1; r = m - (2**h - 1); n = h + 3; p = 2**(h-1)
    vals = [conv(U[a], U[m-1-a], n-1) for a in range(m)]
    mx = max(vals); opt = {a for a in range(m) if vals[a] == mx}
    pred = {a for a in range(m) if p-1 <= a <= 2*p-1 and p-1 <= m-1-a <= 2*p-1
            and ((a-(p-1)) % 4 == 0 or (m-1-a-(p-1)) % 4 == 0)}
    if opt != pred: bad += 1; print("set mismatch m=", m, sorted(opt), sorted(pred))
print("optimal-set check 7<=m<=254 mismatches:", bad)
# (d) (19),(20): F(a) = (h+2)! A_N(a), N = h+3
bad = 0
for h in range(3, 8):
    p = 2**(h-1); N = h+3; Z = D(h, 0) / 2
    for y in range(0, 3*p):
        a = p - 1 + y
        if a > 260: break
        F = factorial(h+2) * sum(1 - U[a][j] for j in range(N))
        f = (Z - alpha(h)*y - beta(h)*(y//2) - 12*psi(y)) if y <= p else ((3*p - y)*C(h+1) + 6*p - 2*((y-p)//2))
        if F != f: bad += 1; print("f mismatch h=%d y=%d" % (h, y), F, f)
print("(19)/(20) check h=3..7 mismatches:", bad)
# (e) u=0 identity in (22) and polynomial identities (24),(25): polynomials in h of degree <=5,
# checked at 200 points (=> identical as polynomials) where applicable
def R(h): return (h+2)*(h*(h+1) + (h+1)*C(h-2) + alpha(h-2))
def M(h): return alpha(h) + beta(h) + 12
for h in range(4, 200):
    q = 2**(h-2)
    lhs = (h+2)*(h+1)*(3*q - 2*(q//2)) + (h+2)*D(h-2, q) + D(h-1, 0)
    assert lhs == D(h, 0)/2, h
    x = h - 4
    assert 24*(R(h)-M(h)) == 1464+5558*x+3199*x**2+739*x**3+77*x**4+3*x**5, h
    if h >= 5:
        x = h - 5
        assert 24*(R(h)-2*E(h)) == 2760+9950*x+4975*x**2+991*x**3+89*x**4+3*x**5, h
print("identities (u=0, (24), (25)) hold for h=4..199")
print("D_4(0) =", D(4, 0), " 4*6! =", 4*720, " alpha_3 - C_4 - 1 =", alpha(3) - C(4) - 1)
# (f) review counterexamples
print("n=7,m=7: min_{a+b=6} A7(a)+A7(b) =", min(sum(1-U[a][j] for j in range(7)) + sum(1-U[6-a][j] for j in range(7)) for a in range(7)),
      " 7*delta(7,7) =", 7*(1-U[7][7]))
