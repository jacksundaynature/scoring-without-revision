#!/bin/bash
# Fetch the raw wikitext of each act's Japanese Wikipedia article (one request per act, 2.5 s apart;
# a redirect is followed once). Saved as untrusted data under raw/styles/.
set -u
in=work/style_titles.csv
out=raw/styles
UA="research-script/1.0 (non-commercial; low rate)"
tail -n +2 "$in" | while IFS=, read -r act title how; do
  f="$out/$(printf '%s' "$act" | python3 -I -c 'import sys,hashlib;print(hashlib.sha1(sys.stdin.buffer.read()).hexdigest()[:16])').wiki"
  [ -s "$f" ] && continue
  enc=$(printf '%s' "$title" | python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.stdin.read().replace(" ","_")))')
  curl -sS -A "$UA" "https://ja.wikipedia.org/w/index.php?title=${enc}&action=raw" -o "$f"
  sleep 2.5
  red=$(head -c 300 "$f" | python3 -I -c 'import sys,re;m=re.match(r"\s*#(?:REDIRECT|転送)\s*\[\[([^\]#|]+)",sys.stdin.read(),re.I);print(m.group(1) if m else "")')
  if [ -n "$red" ]; then
    enc=$(printf '%s' "$red" | python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.stdin.read().strip().replace(" ","_")))')
    curl -sS -A "$UA" "https://ja.wikipedia.org/w/index.php?title=${enc}&action=raw" -o "$f"
    echo "$act -> $red" >> work/style_redirects.txt
    sleep 2.5
  fi
done
echo done
