"""Exact Gram matrices of position-indicator functions under the uniform distribution on S_n.

A column is a set of constraints {act -> position}.  For two columns, the product of indicators is the
indicator of the union of constraints; it has probability (n-m)!/n! if the union is consistent
(equal acts <-> equal positions) and involves m distinct acts, and 0 otherwise.
Column families:
  first   : (a, k)                         1[pi(a)=k]                 n^2 columns
  unord   : (a<b, k<l)                     1[{pi(a),pi(b)}={k,l}]     C(n,2)^2 columns (sum of 2 ordered)
  ordered : (a!=b, k!=l)                   1[pi(a)=k, pi(b)=l]        n^2 (n-1)^2 columns
"""
import itertools, math
import numpy as np


def columns(n, fam):
    if fam == "first":
        return [((a, k),) for a in range(n) for k in range(n)]
    if fam == "ordered":
        return [((a, k), (b, l)) for a in range(n) for b in range(n) if a != b
                for k in range(n) for l in range(n) if k != l]
    if fam == "unord":
        return [(a, b, k, l) for a, b in itertools.combinations(range(n), 2) for k, l in itertools.combinations(range(n), 2)]
    raise KeyError(fam)


def prob(cons, n):
    """cons: list of (act, pos). Probability under uniform pi that all hold."""
    d = {}
    used = {}
    for a, k in cons:
        if a in d and d[a] != k: return 0.0
        if k in used and used[k] != a: return 0.0
        d[a] = k; used[k] = a
    m = len(d)
    return math.factorial(n - m) / math.factorial(n)


def _ord_arrays(n):
    cols = columns(n, "ordered")
    A = np.array([[c[0][0], c[1][0]] for c in cols]); K = np.array([[c[0][1], c[1][1]] for c in cols])
    return A, K


def gram_ordered(n, chunk=200):
    A, K = _ord_arrays(n)
    C = len(A)
    fac = np.array([math.factorial(n - m) / math.factorial(n) for m in range(5)])
    G = np.zeros((C, C))
    for r0 in range(0, C, chunk):
        acts = np.concatenate([np.broadcast_to(A[r0:r0 + chunk, None, :], (min(chunk, C - r0), C, 2)),
                               np.broadcast_to(A[None, :, :], (min(chunk, C - r0), C, 2))], 2)   # (c,C,4)
        poss = np.concatenate([np.broadcast_to(K[r0:r0 + chunk, None, :], (min(chunk, C - r0), C, 2)),
                               np.broadcast_to(K[None, :, :], (min(chunk, C - r0), C, 2))], 2)
        ok = np.ones(acts.shape[:2], bool)
        for s, t in itertools.combinations(range(4), 2):
            ok &= (acts[..., s] == acts[..., t]) == (poss[..., s] == poss[..., t])
        # distinct acts among 4
        srt = np.sort(acts, -1)
        m = 1 + (np.diff(srt, axis=-1) != 0).sum(-1)
        G[r0:r0 + chunk] = np.where(ok, fac[m], 0.0)
    return G


def gram_from_ordered(n, fam, Go):
    """Gram of 'first' or 'unord' columns as linear combinations of ordered columns (first = sum over
    b != a, l != k of ordered (a,k),(b,l) divided by (n-1)... handled via coefficient matrix)."""
    T = transform(n, fam)
    return T @ Go @ T.T


def transform(n, fam):
    """Coefficient matrix T with (family column) = T @ (ordered columns) as functions on S_n."""
    A, K = _ord_arrays(n)
    C = len(A)
    idx = {(A[c, 0], A[c, 1], K[c, 0], K[c, 1]): c for c in range(C)}
    if fam == "unord":
        cols = columns(n, "unord")
        T = np.zeros((len(cols), C))
        for r, (a, b, k, l) in enumerate(cols):
            T[r, idx[(a, b, k, l)]] = 1; T[r, idx[(a, b, l, k)]] = 1
        return T
    if fam == "first":
        cols = columns(n, "first")
        T = np.zeros((len(cols), C))
        for r, ((a, k),) in enumerate(cols):
            b = (a + 1) % n            # 1[pi(a)=k] = sum_{l != k} 1[pi(a)=k, pi(b)=l] for any fixed b != a
            for l in range(n):
                if l != k: T[r, idx[(a, b, k, l)]] = 1
        return T
    raise KeyError(fam)


def pinv_factor(G, rel=1e-9):
    """W with G^+ = W W^T (G symmetric PSD); also the rank."""
    w, V = np.linalg.eigh(G)
    keep = w > w.max() * rel
    return V[:, keep] / np.sqrt(w[keep]), int(keep.sum())


# ---- memory-light route: symmetric / antisymmetric pair columns (a<b, k<l) -------------------------
#   sym (a,b,k,l)  = 1[pi(a)=k,pi(b)=l] + 1[pi(a)=l,pi(b)=k]   (= unordered column)
#   anti(a,b,k,l)  = 1[pi(a)=k,pi(b)=l] - 1[pi(a)=l,pi(b)=k]
# span(sym) = U2u's pair columns, span(sym + anti) = U2o (every ordered column is (sym +- anti)/2).

def sa_pairs(n):
    A, K = _ord_arrays(n)
    idx = {(A[c, 0], A[c, 1], K[c, 0], K[c, 1]): c for c in range(len(A))}
    rows = [(a, b, k, l) for a, b in itertools.combinations(range(n), 2) for k, l in itertools.combinations(range(n), 2)]
    i1 = np.array([idx[(a, b, k, l)] for a, b, k, l in rows]); i2 = np.array([idx[(a, b, l, k)] for a, b, k, l in rows])
    return i1, i2


def _gram_rows(n, A, K, rsel):
    fac = np.array([math.factorial(n - m) / math.factorial(n) for m in range(5)])
    acts = np.concatenate([np.broadcast_to(A[rsel, None, :], (len(rsel), len(A), 2)),
                           np.broadcast_to(A[None, :, :], (len(rsel), len(A), 2))], 2)
    poss = np.concatenate([np.broadcast_to(K[rsel, None, :], (len(rsel), len(A), 2)),
                           np.broadcast_to(K[None, :, :], (len(rsel), len(A), 2))], 2)
    ok = np.ones(acts.shape[:2], bool)
    for s, t in itertools.combinations(range(4), 2):
        ok &= (acts[..., s] == acts[..., t]) == (poss[..., s] == poss[..., t])
    m = 1 + (np.diff(np.sort(acts, -1), axis=-1) != 0).sum(-1)
    return np.where(ok, fac[m], 0.0)


def gram_sa(n, chunk=150):
    """Gram matrix (2C x 2C, C = C(n,2)^2) of [sym | anti] columns, built from rows of the ordered Gram."""
    A, K = _ord_arrays(n)
    i1, i2 = sa_pairs(n)
    C = len(i1)
    G = np.zeros((2 * C, 2 * C))
    for r0 in range(0, C, chunk):
        r = np.arange(r0, min(C, r0 + chunk))
        G1 = _gram_rows(n, A, K, i1[r]); G2 = _gram_rows(n, A, K, i2[r])   # rows of ordered Gram
        # columns -> sa
        H1 = np.concatenate([G1[:, i1] + G1[:, i2], G1[:, i1] - G1[:, i2]], 1)
        H2 = np.concatenate([G2[:, i1] + G2[:, i2], G2[:, i1] - G2[:, i2]], 1)
        G[r] = H1 + H2            # sym rows
        G[C + r] = H1 - H2        # anti rows
    return G


def to_sa(b, n):
    """ordered-column moments b (..., n^2(n-1)^2) -> [sym | anti] moments."""
    i1, i2 = sa_pairs(n)
    return np.concatenate([b[..., i1] + b[..., i2], b[..., i1] - b[..., i2]], -1)
