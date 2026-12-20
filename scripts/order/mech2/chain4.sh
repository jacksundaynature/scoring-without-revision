#!/bin/sh
# (2) coalitions, (4) format variants, (3) four more seeds of the normalised run
cd "$(dirname "$0")"
python3 run_coal.py 400000 7400001 t4 > out/log_coal_t4.txt 2>&1
python3 run_coal.py 400000 7500001 rand > out/log_coal_rand.txt 2>&1
python3 run_pareto.py 300000 600000 200000 7300001 > out/log_pareto.txt 2>&1
for s in 6170101 6180101 6190101 6200101; do
  MECH_NORM=1 python3 run_inc.py 4000 64 3 $s t4 > out/log_inc_norm_$s.txt 2>&1
done
echo done > out/chain4.done
