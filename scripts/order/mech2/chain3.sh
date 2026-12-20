#!/bin/sh
# (3): more contests for the trigger part; context only in the first round / only in re-review (normalised contrast)
cd "$(dirname "$0")"
for s in 6130101 6140101 6150101 6160101; do
  MECH_NORM=1 python3 run_inc.py 4000 64 3 $s t4 > out/log_inc_norm_$s.txt 2>&1
done
for c in first rr; do for s in 6120101 6130101 6140101 6150101; do
  MECH_NORM=1 MECH_CTX=$c python3 run_inc.py 4000 64 3 $s t4 > out/log_inc_norm_ctx${c}_$s.txt 2>&1
done; done
for s in 6130101 6140101 6150101 6160101; do
  python3 run_inc.py 4000 64 3 $s t4 > out/log_inc_$s.txt 2>&1
done
echo done > out/chain3.done
