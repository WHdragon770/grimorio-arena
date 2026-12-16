#!/bin/bash
# testa_parte.sh K N: a parte K (0..N-1) da regressão do testa_tudo.sh, pra rodar em paralelo no GitHub Actions.
# Pega a linha i de casos.lista e de oraculo_ok.txt quando i%N==K. Sai 0 = PASSA, 1 = BARRA.
K=$1;N=$2;D=$(cd "$(dirname "$0")";pwd);R=$(cd "$D/../..";pwd);export CDP_PORT=$((9400+K))
T=$(mktemp -d);trap 'kill $sv 2>/dev/null;rm -rf $T' EXIT
python3 -m http.server 8768 -d "$R" >/dev/null 2>&1 & sv=$!;sleep 1;U=http://127.0.0.1:8768
roda(){ timeout ${TMAX:-900} node "$D/roda.mjs" $U "$@" < /dev/null; }
ruim=0
if [ "$K" = 0 ]; then n=$(ls "$R"/ferramentas-deck/patch_x1_*.py | grep -o '[0-9]*\.py' | tr -d .py | sort -n | tail -1)
  if [ "$n" -ge 98 ] && ! grep -q "^casos_r$n.js" "$D/casos.lista"; then echo "BARRA: lote $n sem casos_r$n.js na casos.lista";ruim=1;fi;fi
grep -v '^\s*\(#\|$\)' "$D/casos.lista" | awk -v k=$K -v n=$N '(NR-1)%n==k' | while read -r f m; do
  o=$(case $m in h) roda "$f" --h;; partida) roda "$f" --partida;; *) roda "$f";; esac 2>&1)
  echo "$o" | grep -q '^==' || echo "$o" | head -5; echo "$o" | grep '^==' ; echo "$o" | grep -E '^  (FALHA|ERRO)' | head -5
  echo "$o" | grep -q 'falha=0 sem_fim=0' || touch $T/ruim
done; [ -e $T/ruim ] && ruim=1
grep -v '^#' "$D/oraculo_ok.txt" | awk -v k=$K -v n=$N '(NR-1)%n==k' > $T/ns.txt
o=$(TMAX=2400 roda casos_oraculo.js --ns $T/ns.txt --lote 100 --saida $T/o.txt 2>&1); echo "$o" | grep -E 'RESUMO' | tail -1; [ -s $T/o.txt ] || { echo "$o" | head -5; touch $T/o.txt; ruim=1; }
cai=$(grep -E '^FALHA' $T/o.txt | head -8); [ -n "$cai" ] && { echo "BARRA: carta do oraculo_ok.txt deu FALHA:";echo "$cai" | cut -c1-220;ruim=1; }
[ $ruim = 1 ] && { echo BARRA;exit 1; }; echo PASSA
