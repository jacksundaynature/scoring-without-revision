#!/bin/sh
# (1): information-limited policies and the budget oracle, one run at a time (each well under 20 minutes)
cd "$(dirname "$0")"
for t in t4 rand; do for d in N A; do
  python3 run_real.py 40000 40000 7100001 $t $d > out/log_real_${t}_${d}.txt 2>&1
  python3 run_real.py 15000 40000 7100001 $t $d 2 > out/log_real_${t}_${d}_K2.txt 2>&1
done; done
python3 run_inc.py 4000 64 3 6120101 t4 0 review K2 > out/log_inc_K2_t4.txt 2>&1
python3 run_inc.py 4000 64 3 6120201 rand 0 review K2 > out/log_inc_K2_rand.txt 2>&1
echo done > out/chain1.done
