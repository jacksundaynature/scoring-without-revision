#!/bin/sh
# sequential multi-judge runs (one computation at a time)
for J in 7 9; do for s in 0.3 1; do for p in C1 C2 A B; do
  python3 multijudgeC.py $p $s $J 10 20000 2026 > out_mjC_${p}_s${s}_J${J}.txt
done; done; done
echo done > out_mjC_done.txt
