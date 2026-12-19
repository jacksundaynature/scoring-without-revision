#!/bin/zsh
# sequential: one computation at a time
cd "$(dirname "$0")"
for n in 5 6 7; do
  for m in R1 R0step R1step R0lin R3 R3step R3t05step2 HEAPb R3discA; do
    python3 perm_enum.py $n 300 $m 1000 >> out_enum_n$n.jsonl 2>> out_enum_log.txt
  done
done
python3 perm_enum.py 10 2 R1 1000 >> out_enum_n10.jsonl 2>> out_enum_log.txt
for m in R0step R1step R0lin R3 R3step R3t05step2 HEAPb R3discA; do
  python3 perm_enum.py 10 10 $m 1000 >> out_enum_n10.jsonl 2>> out_enum_log.txt
done
echo done >> out_enum_log.txt
