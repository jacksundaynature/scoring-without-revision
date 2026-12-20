"""Information-limited misreporting: policies that are functions of what one judge observes.

The manipulating judge (judge 0 of the panel) wants one act T to advance.  It knows the rule, its own perceptions
(through its own honest scores, which are a function of its perceptions and its own level and slope; the
converse does not hold exactly because of rounding, clipping and the order-consistent rule R3), and, under disclosure (A), the scores of all
judges on the acts already scored (AMR-2026-007: after each act all scores are shown).  It does not know the
qualities, the common performance effects or the other judges' perceptions.  Under (N) it sees no other score
during the first round.  Under both conditions the re-review decision and the re-reviewed set are public (they
have to be announced); under (A) the first-round totals are public as well.  The honest judges ignore the
disclosed scores (lam = 0, as in the calibrated base), so their scores are the same under (N) and (A).

A policy is fixed before the contest and maps the judge's observations to its reports (first round in running
order, then the re-review).  Parameters:
  a    in {0,1,2,3}: points added to T (the judge knows which act is T when it scores it);
  c    in {0,1,2,3}: points subtracted from "competitors";
  pre  competitors among the acts scored before T:  0 none;  1 'high': honest score >= own level + 0.5 * own slope
       (roughly a perception half a standard deviation above the mean; not exactly, under rounding and R3);  2 all;  (with a budget K also)
       3 honest score >= own level + own slope;
  post competitors among the acts scored after T:  0 none;  1 honest score >= honest score of T - 2;
       2 honest score >= honest score of T;  3 all;  (with a budget K also) 4 >= honest score of T + 2;
  e    in {0,3}: in re-review, +e on T and -e on the other re-reviewed acts (the set is public);
  g    (only under (A)) 0 off; 1 'gate': a competitor scored after T is penalised only if, on the scores shown so
       far, T's total is not ahead of the third-best other act already scored by more than W = 6 points (fewer
       than three other acts scored: always penalised).
Every score is clipped to 80..99; each first-round score moves by at most 3 points, as in the oracle grid of sim/.
Budget variant (K = 2): at most K first-round scores may differ from the honest ones (one reserved for T when
a > 0); competitors are penalised in running order while the budget lasts.
The policy is chosen on training contests (maximal mean advance probability of T) and evaluated on separate
contests, paired with honest reporting on the same contests and draws.
"""
import itertools
import numpy as np
import mech

W_GATE = 6.0


def policies(disc, K=None):
    pres = (0, 1, 2) if K is None else (0, 1, 2, 3)
    posts = (0, 1, 2, 3) if K is None else (0, 1, 2, 3, 4)
    out = []
    for a, e in itertools.product((0, 1, 2, 3), (0, 3)):
        out.append((a, 0, 0, 0, e, 0))
        for c, pre, post in itertools.product((1, 2, 3), pres, posts):
            if pre == 0 and post == 0:
                continue
            out.append((a, c, pre, post, e, 0))
            if disc == "A" and post > 0:
                out.append((a, c, pre, post, e, 1))
    return out


def shifted(S, FR, T, pol, j=0, sign=1, K=None):
    """First-round reports of judge j under policy pol (sign=-1: the judge wants T *not* to advance; then the
    roles of + and - are exchanged).  S (B,J,n) honest scores; returns a copy with row j replaced.
    K: None, or the largest number of first-round scores the judge may change (one is reserved for T if a > 0;
    competitors are penalised in running order while the budget lasts)."""
    a, c, pre, post, e, g = pol
    B, J, n = S.shape
    ar = np.arange(B)
    h = S[:, j, :]
    hT = h[ar, T]
    pos = np.arange(n)[None, :]
    before, after = pos < T[:, None], pos > T[:, None]
    lv, kp = FR["lev"][:, j][:, None], FR["kap"][:, j][:, None]
    pm = [np.zeros_like(before), before & (h >= lv + 0.5 * kp), before, before & (h >= lv + kp)][pre]
    qm = [np.zeros_like(after), after & (h >= hT[:, None] - 2), after & (h >= hT[:, None]), after,
          after & (h >= hT[:, None] + 2)][post]
    S1 = S.copy()
    if c == 0:
        pm = pm & False; qm = qm & False
    if g == 0 and K is None:
        sh = np.zeros((B, n)); sh[ar, T] = a
        sh = sh - c * (pm | qm)
        S1[:, j, :] = np.clip(h + sign * sh, mech.Lo, mech.Hi)
        return S1
    # sequential: budget and/or gate on the scores shown so far (own manipulated scores included)
    row = h.astype(float).copy()
    row[ar, T] = np.clip(h[ar, T] + sign * a, mech.Lo, mech.Hi)
    budget = np.full(B, np.inf if K is None else float(K)) - (a > 0)
    others_tot = S.sum(1) - h                                         # other judges' totals (B,n)
    for k in range(n):
        pk = pm[:, k] | qm[:, k]
        if not pk.any():
            continue
        if g == 1 and k > 0:
            P = others_tot[:, :k] + row[:, :k]                        # public totals of acts 0..k-1
            PT = np.where(T < k, (others_tot + row)[ar, T], np.nan)
            Pm = np.where(np.arange(k)[None, :] == T[:, None], -np.inf, P)
            n_other = k - (T < k)                                     # other acts already scored
            third = -np.sort(-Pm, 1)[:, 2] if k >= 3 else np.full(B, -np.inf)
            ahead = (T < k) & (n_other >= 3) & (PT - third > W_GATE)  # fewer than 3 others: always penalise
            pk = pk & ~(qm[:, k] & ahead)
        pk = pk & (budget >= 1)
        budget = budget - pk
        row[:, k] = np.where(pk, np.clip(h[:, k] - sign * c, mech.Lo, mech.Hi), row[:, k])
    S1[:, j, :] = row
    return S1
