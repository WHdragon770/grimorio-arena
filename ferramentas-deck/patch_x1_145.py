#!/usr/bin/env python3
"""Lote 145: 'Whenever you gain life' dispara uma vez por ganho, não uma vez pela soma.
Antes a vida ganha era medida dentro do atraso do xSobe (setTimeout), então 1+1+1 seguidos viravam um ganho de 3
e a Cliffhaven Vampire fazia o oponente perder 1 em vez de 3. Agora a medição roda na hora, a cada xSobe (xVidaEv)."""
import sys
P=sys.argv[1] if len(sys.argv)>1 else "index.html"; s=open(P,encoding="utf-8").read()
if "/*R145*/" in s: print("já"); sys.exit()
j=s.find("function xSobe(){"); a=s.find("if(e.__vv!=null&&e.vida<e.__vv){/*V129c*/",j); fim="e.__vv=e.vida;"; b=s.find(fim,a)+len(fim)
B=s[a:b]; assert B.count("xGanhouVida(e.vida-e.__vv);")==1
B2=B.replace("xGanhouVida(e.vida-e.__vv);","X.__gq=e.vida-e.__vv;")
fn="function xVidaEv(){/*R145*/const e=X.eu;if(!e||!X.cod)return;X.__gq=0;"+B2+"const g=X.__gq;X.__gq=0;if(g>0)xGanhouVida(g);}\n"
s=s[:a]+"xVidaEv();"+s[b:]
s=s.replace("function xSobe(){/*V130b*/try{xTapsVe();}catch(er){}","function xSobe(){/*V130b*/try{xTapsVe();}catch(er){}try{xVidaEv();}catch(er){}",1)
s=s.replace("function xSobe(){",fn+"function xSobe(){",1)
open(P,"w",encoding="utf-8").write(s); print("ok")
