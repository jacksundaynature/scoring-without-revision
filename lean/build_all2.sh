#!/bin/bash
# Compile the continuation files (after build_all.sh), one file at a time. Usage: LEAN_PROJ=... ./build_all2.sh
cd "$(dirname "$0")"
# Continuation (new files)
G="M4/Decomp.lean"
for n in R0eC0 FC0 R1eC0; do G="$G M4/Cert/${n}Data.lean M4/Cert/${n}Lower.lean M4/Cert/${n}Achieve.lean"; done
G="$G M4/ThmD.lean M4/AxiomsD.lean M4/Structure.lean M4/Param.lean M4/Transfer.lean M4/ThmK.lean M4/Axioms2.lean"
G="$G M4/C/Basic.lean M4/C/Duality.lean M4/C/Achieve.lean"
for n in CA00 CA01 CAi10 CAi11 CAii10 CAii11; do G="$G M4/C/Cert/${n}Data.lean M4/C/Cert/${n}Lower.lean M4/C/Cert/${n}Achieve.lean"; done
G="$G M4/C/ThmC2.lean M4/C/AxiomsC.lean"
./build.sh $G
