#!/bin/sh
python3 step120.py 16 2000 20261260 > out/step120_n10_E.txt 2>&1
python3 cells.py R3,P,C,F,V,Vpm 500 20261240 4 > out/cells_n7_Talt.txt 2>&1
python3 swap.py R3,P,C,F,V,Vpm,stepV 400000 20261250 > out/swap.txt 2>&1
echo finished
