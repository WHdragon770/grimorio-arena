#!/bin/bash
# caca_parte.sh LISTA K N: oráculo na parte K (0..N-1) das cartas de LISTA (caçar bug, não barra). Saída em caca_K.txt.
L=$1;K=$2;N=$3;D=$(cd "$(dirname "$0")";pwd);R=$(cd "$D/../..";pwd);export CDP_PORT=$((9500+K))
T=$(mktemp -d);trap 'kill $sv 2>/dev/null;rm -rf $T' EXIT
python3 -m http.server 8768 -d "$R" >/dev/null 2>&1 & sv=$!;sleep 1
if [[ $L == *.js ]]; then [ "$K" = 0 ] && timeout 1500 node "$D/roda.mjs" http://127.0.0.1:8768 "$L" < /dev/null > "$R/caca_0.txt" 2>&1; exit 0; fi
grep -v '^#' "$D/$L" | awk -v k=$K -v n=$N '(NR-1)%n==k' > $T/ns.txt
timeout 3000 node "$D/roda.mjs" http://127.0.0.1:8768 casos_oraculo.js --ns $T/ns.txt --lote 100 --saida "$R/caca_$K.txt" < /dev/null 2>&1 | grep RESUMO | tail -1
