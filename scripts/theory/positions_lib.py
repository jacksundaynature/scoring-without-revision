"""ties-optimal policy as a library (same rule as positions.py: minimise expected tied
pairs, lowest label among optimal actions)."""
from functools import lru_cache
from dp_ties import W, canon

M = None


def set_m(m):
    global M
    M = m
    ties_choice.cache_clear()


def state_of(lab):
    s = [lab[0] - 1]
    c = 1
    for i in range(1, len(lab)):
        if lab[i] == lab[i - 1]:
            c += 1
        else:
            s += [c, lab[i] - lab[i - 1] - 1]
            c = 1
    s += [c, M - lab[-1]]
    return tuple(s)


@lru_cache(maxsize=None)
def ties_choice(lab, j, r):
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else M + 1
    cands = []
    for x in range(max(left, 1), min(right, M) + 1):
        new = tuple(sorted(lab + (x,)))
        cost = sum(1 for y in lab if y == x)
        cands.append((cost + W(canon(state_of(new)), r), x))
    return min(cands)[1]
