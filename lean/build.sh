#!/bin/bash
# usage: ./build.sh M4/Basic.lean [more files...]   (compiles in order, one at a time)
# Borrows a Mathlib-enabled Lean project read-only (set LEAN_PROJ); writes oleans to ./build only.
HERE="$(cd "$(dirname "$0")" && pwd)"
: "${LEAN_PROJ:?set LEAN_PROJ to a Lean project directory with Mathlib built}"
mkdir -p "$HERE/build"
for f in "$@"; do
  mod="${f%.lean}"
  mkdir -p "$HERE/build/$(dirname "$mod")"
  echo "== $f  $(date '+%H:%M:%S')"
  ( cd "$LEAN_PROJ" && /usr/bin/time -l lake env bash -c \
      "LEAN_PATH=\"\$LEAN_PATH:$HERE/build\" lean --root=\"$HERE\" -o \"$HERE/build/$mod.olean\" \"$HERE/$f\"" ) 2>&1 \
    | grep -v "^ *[0-9]* *\(page\|average\|voluntary\|involuntary\|block\|messages\|signals\|swaps\|instructions\|cycles\|peak\)" 
  echo "== done $f  $(date '+%H:%M:%S')"
done
