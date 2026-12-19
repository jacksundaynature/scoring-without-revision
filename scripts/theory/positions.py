"""Order-of-appearance effects in the model, by exhaustive enumeration of all
n! arrival orders (exact counts).

Policies:
  ties     : minimises expected tied pairs (dp_ties.W), ties broken toward the
             lowest label among optimal actions
  heaplow  : heap split (optimal for perfect-order probability), smaller gap below
  heaphigh : heap split, larger gap below
  (heap*: when the gap is empty, join the neighbouring block of smaller size,
   left on equality; inside a block: forced.)
Output per arrival position k = 1..n:
  tie_k  : #orders in which the k-th arrival shares its final label with another item
  win_k  : #orders in which the true best arrives k-th AND has a unique top label
  (P(best unique top | best arrives k-th) = win_k / (n-1)!)
Usage: python3 positions.py n m policy
"""
import sys
from math import factorial
from functools import lru_cache
from dp_ties import W, canon

n = int(sys.argv[1]); m = int(sys.argv[2]); policy = sys.argv[3]


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


def state_of(lab):
    s = [lab[0] - 1]
    c = 1
    for i in range(1, len(lab)):
        if lab[i] == lab[i - 1]:
            c += 1
        else:
            s += [c, lab[i] - lab[i - 1] - 1]
            c = 1
    s += [c, m - lab[-1]]
    return tuple(s)


@lru_cache(maxsize=None)
def ties_choice(lab, j, r):
    """label for a new item at slot j (r items still to come after it)"""
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else m + 1
    cands = []
    for x in range(max(left, 1), min(right, m) + 1):
        new = tuple(sorted(lab + (x,)))
        cost = sum(1 for y in lab if y == x)
        cands.append((cost + W(canon(state_of(new)), r), x))
    return min(cands)[1]


def heap_choice(lab, j, high):
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else m + 1
    if left == right:
        return left
    g = right - left - 1
    if g == 0:
        cl = sum(1 for y in lab if y == left) if left >= 1 else 10 ** 9
        cr = sum(1 for y in lab if y == right) if right <= m else 10 ** 9
        return left if cl <= cr else right
    s, t = heap_split(g)
    lower = t if high else s
    return left + 1 + lower


tie = [0] * n
win = [0] * n


def dfs(lab, arr, k):
    """lab: sorted labels (tuple), arr: arrival index of each sorted item"""
    if k == n:
        cnt = {}
        for x in lab:
            cnt[x] = cnt.get(x, 0) + 1
        for x, a in zip(lab, arr):
            if cnt[x] > 1:
                tie[a] += 1
        if cnt[lab[-1]] == 1:
            win[arr[-1]] += 1
        return
    for j in range(k + 1):
        if policy == "ties":
            x = ties_choice(lab, j, n - k - 1)
        else:
            x = heap_choice(lab, j, policy == "heaphigh")
        dfs(lab[:j] + (x,) + lab[j:], arr[:j] + (k,) + arr[j:], k + 1)


dfs((), (), 0)
F = factorial(n); G = factorial(n - 1)
print("# n=%d m=%d policy=%s ; counts out of n!=%d" % (n, m, policy, F))
print("# k  tie_count  P(tie)  win_count  P(best unique | best at k)")
for k in range(n):
    print(k + 1, tie[k], "%.6f" % (tie[k] / F), win[k], "%.6f" % (win[k] / G))
print("# P(best unique top) overall = %d/%d = %.6f" % (sum(win), F, sum(win) / F))
print("# E[#items in a tie] = %.6f" % (sum(tie) / F))
