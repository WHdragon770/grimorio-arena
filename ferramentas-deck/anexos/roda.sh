#!/bin/bash
# roda.sh PORTA_CDP URL_BASE CASOS.js [espera_s]: carrega ?bot=1, injeta base.js + casos, imprime o resultado
P=$1;U=$2;C=$3;W=${4:-150};D=$(dirname "$0");export BRAVE_CDP_PORT=$P
T=$(brave-cdp tabs | awk '{print $2}' | head -1)
brave-cdp goto $T "$U/index.html?bot=1&t=$(date +%s)" >/dev/null; sleep 10
brave-cdp eval $T "$(cat $D/base.js)" >/dev/null; timeout 30 brave-cdp eval $T "$(cat $C)" >/dev/null
for i in $(seq 1 $((W/5))); do sleep 5; r=$(timeout 20 brave-cdp eval $T "window.__R.join('\n')"); echo "$r" | grep -q '^FIM' && break; done; echo "$r"
