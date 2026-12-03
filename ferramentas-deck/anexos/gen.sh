#!/bin/bash
# gen.sh PORTA URL LISTA.json SAIDA_DIR [abas=3] [lote=120]: roda gen.js em lotes, em várias abas, e junta em SAIDA_DIR/res.json
P=$1;U=$2;L=$3;O=$4;N=${5:-3};B=${6:-120};D=$(cd "$(dirname "$0")";pwd);export BRAVE_CDP_PORT=$P;mkdir -p $O
python3 -I -c "
import json,sys;ns=json.load(open('$L'));B=$B
for i in range(0,len(ns),B):open('$O/lote_%04d.js'%(i//B),'w').write('window.__NS='+json.dumps(ns[i:i+B])+';')
print(len(ns),'cartas',-(-len(ns)//B),'lotes')"
roda_lote(){ local f=$1 tab=$2 r=$O/$(basename $1 .js).json; [ -s $r ] && return
  brave-cdp goto $tab "$U/index.html?bot=1&t=$(date +%s%N)" >/dev/null; sleep 9
  brave-cdp eval $tab "$(cat $D/base.js)" >/dev/null; brave-cdp eval $tab "$(cat $f)" >/dev/null; timeout 30 brave-cdp eval $tab "$(cat $D/gen.js)" >/dev/null
  local t0=$(date +%s); while :; do sleep 8; local fim=$(timeout 15 brave-cdp eval $tab "String(window.__G&&window.__G.__fim||0)" 2>/dev/null)
    [ "$fim" = "1" ] && break; [ $(( $(date +%s)-t0 )) -gt 1500 ] && { echo "lote $f passou do tempo"; break; }; done
  timeout 60 brave-cdp eval $tab "JSON.stringify(window.__G)" > $r; echo "$(date +%T) $(basename $f) pronto"; }
TABS=(); for i in $(seq 1 $N); do id=$(brave-cdp open "about:blank" | awk '{print $1}'); TABS+=($id); done
LS=($O/lote_*.js); for ((k=0;k<${#LS[@]};k+=N)); do for ((j=0;j<N&&k+j<${#LS[@]};j++)); do roda_lote ${LS[$((k+j))]} ${TABS[$j]} & done; wait; done
python3 -I - $O <<'PY'
import json,glob,sys
R={}
for f in sorted(glob.glob(sys.argv[1]+'/lote_*.json')):
  try:d=json.load(open(f));d=json.loads(d) if isinstance(d,str) else d
  except Exception as e:print('lote ilegível',f,e);continue
  d.pop('__fim',None);R.update(d)
json.dump(R,open(sys.argv[1]+'/res.json','w'),ensure_ascii=False)
print('cartas com resultado',len(R),'falhas',sum(1 for v in R.values() if v['st']!='ok'))
PY
