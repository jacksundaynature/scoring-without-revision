#!/bin/bash
# Compile everything in dependency order, one file at a time. Usage: LEAN_PROJ=... ./build_all.sh
cd "$(dirname "$0")"
F="M4/Basic.lean M4/Duality.lean M4/Achieve.lean M4/Opt.lean"
for R in 0 1; do for t in 00 10 01 11; do
  F="$F M4/Cert/R${R}e${t}Data.lean M4/Cert/R${R}e${t}Lower.lean M4/Cert/R${R}e${t}Achieve.lean"
done; done
F="$F M4/Fixed.lean"
for t in 00 10 01 11; do F="$F M4/Cert/F${t}Data.lean M4/Cert/F${t}Lower.lean M4/Cert/F${t}Achieve.lean"; done
F="$F M4/ThmB.lean M4/ThmA.lean M4/ThmC.lean M4/Main.lean M4/Axioms.lean"
./build.sh $F
