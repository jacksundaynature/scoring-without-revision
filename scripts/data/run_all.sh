#!/bin/sh
# Re-run the whole pipeline from the saved raw/ files (run from the M1DATA folder).
set -e
python3 -I scripts/parse_wiki.py raw/wiki work
python3 -I scripts/parse_official.py raw/official work
python3 -I scripts/parse_oricon2021.py "raw/news/https___www.oricon.co.jp_news_2218321_full_.html" work/oricon2021_scores.csv
python3 -I scripts/crosscheck.py work raw/gh out/crosscheck.txt
python3 -I scripts/build_data.py work data
python3 -I scripts/check_totals.py data
python3 -I scripts/analyze.py data out > /dev/null
python3 -I scripts/summarize.py out > /dev/null
python3 -I scripts/verify_mov.py data
python3 -I scripts/verify_independent.py data   # needs numpy/scipy in the user site
python3 -I scripts/descriptive.py data out 20000 > /dev/null
python3 -I scripts/band20.py data out > /dev/null
python3 -I scripts/empirical.py data out > /dev/null
python3 -I scripts/order.py data out 20000 > /dev/null
