#!/bin/bash
# testa_tudo.sh: TODA a regressão do X1 antes de publicar. Sai 0 = PASSA, 1 = BARRA.
#   ./testa_tudo.sh            casos.lista + oráculo nas cartas de oraculo_ok.txt + checagem do lote novo
#   ./testa_tudo.sh grava      igual, e se PASSA acrescenta no oraculo_ok.txt as cartas que viraram OK
#   ./testa_tudo.sh decks      oráculo nas 1565 cartas dos decks (demora ~30 min; caçar bug, não barra)
# NODE=caminho do node (padrão: node; no PC Windows /mnt/c/.../node.exe). CDP_PORT padrão 9336. Servidor local na 8768.
D=$(cd "$(dirname "$0")";pwd);R=$(cd "$D/../..";pwd);NODE=${NODE:-node};export CDP_PORT=${CDP_PORT:-9336}
w(){ case "$NODE" in *.exe) wslpath -w "$1";; *) echo "$1";; esac; }
T=$(mktemp -d);trap 'kill $sv 2>/dev/null;rm -rf $T' EXIT
python3 -m http.server 8768 -d "$R" >/dev/null 2>&1 & sv=$!;sleep 1;U=http://${TESTE_HOST:-127.0.0.1}:8768
roda(){ timeout ${TMAX:-900} "$NODE" "$(w $D/roda.mjs)" $U "$@" < /dev/null; }
if [ "$1" = decks ]; then TMAX=${TMAX:-4500} roda casos_oraculo.js --ns "$(w $D/oraculo_decks.txt)" --lote 100 --saida "$(w $T/o.txt)" | grep -E '^  FALHA|RESUMO';cp $T/o.txt "$D/oraculo_decks_saida.txt";echo "detalhe: oraculo_decks_saida.txt";exit 0;fi
ruim=0
# 1. lote novo tem caso próprio?
n=$(ls "$R"/ferramentas-deck/patch_x1_*.py | grep -o '[0-9]*\.py' | tr -d .py | sort -n | tail -1)
if [ "$n" -ge 98 ] && ! grep -q "^casos_r$n.js" "$D/casos.lista"; then echo "BARRA: lote $n sem casos_r$n.js na casos.lista";ruim=1;fi
# 2. todos os casos escritos à mão
while read -r f m; do [ -z "$f" ] && continue; case "$f" in \#*) continue;; esac
  o=$(case $m in h) roda "$f" --h;; partida) roda "$f" --partida;; *) roda "$f";; esac 2>&1)
  echo "$o" | grep '^==' ; echo "$o" | grep -E '^  (FALHA|ERRO)' | head -5
  echo "$o" | grep -q 'falha=0 sem_fim=0' || ruim=1
done < "$D/casos.lista"
# 3. oráculo: carta que já foi OK não pode deixar de ser
o=$(TMAX=2400 roda casos_oraculo.js --ns "$(w $D/oraculo_ok.txt)" --lote 100 --saida "$(w $T/o.txt)" 2>&1)
echo "$o" | grep -E '^==|RESUMO' | tail -1
cai=$(grep -E '^FALHA' $T/o.txt | head -8)
[ -n "$cai" ] && { echo "BARRA: carta do oraculo_ok.txt deu FALHA:";echo "$cai" | cut -c1-220;ruim=1; }
[ $ruim = 1 ] && { echo BARRA;exit 1; }
echo PASSA
if [ "$1" = grava ] && [ -s "$D/oraculo_decks_saida.txt" ]; then
  grep -E '^(OK|PARCIAL)' "$D/oraculo_decks_saida.txt" | sed -E 's/^(OK|PARCIAL) *//; s/ \| .*//' | sort -u | comm -13 <(grep -v '^#' "$D/oraculo_ok.txt" | sort -u) - >> "$D/oraculo_ok.txt"; echo "oraculo_ok.txt: $(grep -vc '^#' "$D/oraculo_ok.txt") cartas";fi
