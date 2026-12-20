#!/bin/sh
# ANS-301: (A) policies with the corrected gate; confirmation runs on disjoint seeds
cd "$(dirname "$0")"
python3 check_seeds.py > out/log_check_seeds.txt 2>&1 || exit 1
for t in t4 rand; do
  python3 run_real.py 40000 40000 7100001 $t A > out/log_real_${t}_A.txt 2>&1
  python3 run_real.py 15000 40000 7100001 $t A 2 > out/log_real_${t}_A_K2.txt 2>&1
done
for k in 0 1 2 3 4 5 6 7; do
  s=$((20000101 + 1000000 * k))
  MECH_NORM=1 python3 run_inc.py 4000 64 3 $s t4 > out/log_conf_norm_$s.txt 2>&1
  MECH_NORM=1 MECH_CTX=rr python3 run_inc.py 4000 64 3 $s t4 > out/log_conf_norm_rr_$s.txt 2>&1
  MECH_NORM=1 MECH_CTX=first python3 run_inc.py 4000 64 3 $s t4 > out/log_conf_norm_first_$s.txt 2>&1
  if [ $k -le 3 ]; then python3 run_inc.py 4000 64 3 $s t4 > out/log_conf_raw_$s.txt 2>&1; fi
done
echo done > out/chain5.done
