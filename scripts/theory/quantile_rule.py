"""Compare the 'online quantile' rule (score = relative rank r among the t acts seen
so far, as r/(t+1); the parametric rating function studied in arXiv:2205.01607),
rounded to labels 1..m by label = floor(q*(m+1)+1/2), with the optimal policy.
Exhaustive over all n! orders (exact counts).
Reports P(strictly order-preserving), E[#tied pairs], E[#inverted pairs].
Usage: python3 quantile_rule.py n m"""
import sys
from math import factorial
from fractions import Fraction
n = int(sys.argv[1]); m = int(sys.argv[2])
ok = 0; ties = 0; inv = 0
def lab(r, t):   # r = 1..t rank (1 = lowest) of the new act among t acts seen
    q = Fraction(r, t + 1)
    return int(q * (m + 1) + Fraction(1, 2))
def dfs(order_labels, k):
    # order_labels: labels in true sorted order (lowest first)
    global ok, ties, inv
    if k == n:
        tp = ip = 0
        for i in range(n):
            for j in range(i + 1, n):
                if order_labels[i] == order_labels[j]: tp += 1
                elif order_labels[i] > order_labels[j]: ip += 1
        ties += tp; inv += ip
        if tp == 0 and ip == 0: ok += 1
        return
    for j in range(k + 1):
        x = lab(j + 1, k + 1)
        dfs(order_labels[:j] + (x,) + order_labels[j:], k + 1)
dfs((), 0)
F = factorial(n)
print("n=%d m=%d quantile rule: P(strict order)=%d/%d=%.6f  E[tied pairs]=%.4f  E[inverted pairs]=%.4f"
      % (n, m, ok, F, ok / F, ties / F, inv / F))
