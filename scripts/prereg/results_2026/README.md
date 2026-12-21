# Scoring of the 2026 contest (AMR-2026-011, version 2)

- Source of scores, totals, places and final votes: https://www.m-1gp.com/ , data file `2026/final/json/final_control.json`, retrieved 2026-12-21 about 09:30 JST. SHA-256 of the retrieved file: `c55496301d8286f789c64d1999978c734bd9e72db58c2a190245af7866a7238d`. The file itself is not redistributed here.
- Running order: https://delaymania.com/202612/entame/m1-2026/ (secondary; agrees with the official file in all 90 scores and 27 votes), consistent with the numbering of the official first-round video list (`2026/final/json/final_movie.json`, SHA-256 `74c06d9c119475b08bfcaeeb91abf2008c16d809b86e74a05e351c75cedd48c1`).
- `scores_2026.csv`, `final_2026.csv`: the inputs, in the format of `data/m1_scores.csv` and `data/m1_final.csv`. Like `data/`, they name acts and judges, as the sources do.
- Command: `python3 score_prereg.py frozen_prereg.json results_2026/scores_2026.csv 2026 results_2026/final_2026.csv --winner 7 --published-order 10,3,7,4,9,6,1,8,5,2`
- `score_prereg.txt`: the unedited output.
- The registered deadline for corrections is 2026-12-21 23:59 JST; the official file is to be retrieved again after it.
