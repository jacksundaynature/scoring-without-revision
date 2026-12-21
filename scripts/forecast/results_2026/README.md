# Scoring of the 2026 forecast (AMR-2026-009, version 2)

- Source of the finalists, the winner and the scores: https://www.m-1gp.com/ , data file `2026/final/json/final_control.json`, retrieved 2026-12-21 about 09:30 JST. SHA-256 of the retrieved file: `c55496301d8286f789c64d1999978c734bd9e72db58c2a190245af7866a7238d`. The file itself is not redistributed here.
- Running order: https://delaymania.com/202612/entame/m1-2026/ (secondary), consistent with the numbering of the official first-round video list on the official site. The inputs in CSV form are in `scripts/prereg/results_2026/`.
- Command (from `scripts/forecast/`): `python3 score_2026.py --order "空前メテオ,しんみ,真空ジェシカ,アインシュタイン,ジョックロック,ミキ,豪快キャプテン,ダンビラムーチョ,ヤーレンズ,敗者復活組" --final3 "敗者復活組,真空ジェシカ,豪快キャプテン" --winner "豪快キャプテン" --source "https://www.m-1gp.com/ (2026/final/json/final_control.json, retrieved 2026-12-21 JST)"`
- `score_2026.txt`: the unedited output. `out/frozen_f1.json` is unchanged from version 1.
