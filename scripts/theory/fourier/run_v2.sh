#!/bin/sh
# v2 (after review ANS-292): 8 replicates, pooled-ratio jackknife; sequential, one at a time
python3 fourier.py 6 Q0 step,R3 1000 8 12 > out/ex_n6_Q0.txt 2>&1
python3 fourier.py 7 E R1,R3,step,HEAPb,A 500 8 20261220 > out/ex_n7_E.txt 2>&1
python3 fourier.py 7 Talt R3,P,C,F,V,stepV,Vpm,R1Vpm 500 8 20261221 > out/ex_n7_Talt.txt 2>&1
python3 fourier.py 6 Tpair R3,C,F,V,Vpm 2000 8 20261222 > out/ex_n6_Tpair.txt 2>&1
python3 sampled.py E R1,R3,step,HEAPb,A 1500000 10000 200 20261230 16 > out/sa_n10_E.txt 2>&1
python3 sampled.py Talt R3,P,C,F,V,stepV,Vpm,R1Vpm 1500000 10000 200 20261231 16 > out/sa_n10_Talt.txt 2>&1
echo finished
