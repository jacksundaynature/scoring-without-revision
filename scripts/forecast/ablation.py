#!/usr/bin/env python3
"""段 1 の特徴を落とした場合の上位 k の交差検証(厳密、1 年抜き)。
使い方: python3 ablation.py > out/ablation.txt"""
import math
import numpy as np
from exact import load, fit, make_data
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import cv_exact as C  # 交差検証の表の出力は抑える

events = C.events
NAMES = ["log1p(prior finals)", "finalist previous edition", "reached final three before",
         "repechage", "repechage x drawn era", "position 1-3"]
D1, D2 = make_data(events, "full")
U = C.per_year(C.uniform())
def cv_mask(drop):
    m = np.ones(6); m[list(drop)] = 0
    out = []
    for t, ev in enumerate(events):
        tr = [i for i in range(len(events)) if i != t]
        b1 = fit([(X * m, s) for X, s in (D1[i] for i in tr)], 6); b2 = fit([D2[i] for i in tr], 2)
        out.append((ev,) + C.exact_probs(b1 * m, b2, ev, C.M2S["full"]))
    return C.per_year(out)
print("| dropped from stage 1 | top-k log loss | diff vs uniform ± SE | top-k Brier | win log loss |")
print("|---|---|---|---|---|")
for drop in [(), (0,), (1,), (2,), (0, 1, 2), (3, 4), (4,), (5,), (3, 4, 5)]:
    A = cv_mask(drop); d = A[:, 3] - U[:, 3]
    lab = ", ".join(NAMES[i] for i in drop) or "none (main model)"
    print(f"| {lab} | {A[:,3].mean():.4f} | {d.mean():+.4f} ± {d.std(ddof=1)/math.sqrt(21):.4f} | {A[:,4].mean():.4f} | {A[:,0].mean():.4f} |")
