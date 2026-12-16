#!/usr/bin/env python3
"""Lote 147. X147a: ganho de vida no resolvedor avisa o xVidaEv na hora (dobro do Rhox/Archive, gatilhos de ganhar vida). X147b: compra 2 em vez de 1 no xCmp1. X147c: gatilho de fase só com a bênção."""
import sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'index.html';s=p.read_text()
def r(a,b):
    global s
    n=s.count(a)
    if n!=1:sys.exit(f'achou {n}x: {a[:80]}')
    s=s.replace(a,b)
r("}e.vida+=n;feito.push(`ganhou ${n} de vida`);break;","}e.vida+=n;/*X147a*/xVidaEv();feito.push(`ganhou ${n} de vida`);break;")
r("dar=u=>{if(u===me){X.eu.vida+=q;}","dar=u=>{if(u===me){X.eu.vida+=q;xVidaEv();}")
r("if(s.todos){e.vida+=q;ev(","if(s.todos){e.vida+=q;xVidaEv();ev(")
r("if(!s.so&&(XBOT||!vv.length)){e.vida+=q;feito","if(!s.so&&(XBOT||!vv.length)){e.vida+=q;xVidaEv();feito")
r('xTT().cmp=(xTT().cmp||0)+1;/* F17 avisa compra */xAvCmp(e,1);return e.mao.push(c);}',"xTT().cmp=(xTT().cmp||0)+1;/* F17 avisa compra */xAvCmp(e,1);e.mao.push(c);/*X147b compra 2 em vez de 1 (Archive, Thought Reflection)*/if(e===X.eu){const kd=e.campo.filter(q=>!q.fd&&/If you would draw a card(?: except the first one you draw in each of your draw steps)?, draw two cards instead/i.test(String(xInfo(q).tx||''))).length;if(kd){const ex=Math.pow(2,Math.min(kd,5))-1;let n=0;for(let q=0;q<ex&&e.bib.length;q++){e.mao.push(e.bib.shift());n++;}if(n){xTT().cmp+=n;xAvCmp(e,n);xLog(`compra dobrada (${kd}x): +${n}`);}}}return e.mao.length;}")
# X147c: gatilho de fase 'if you have the city's blessing' só dispara com a bênção (Twilight Prophet)
r("for(const m of (c.harn||c.solv?xNormC(c).replace(c.harn?/^∞ —\\s*/gm:/^Solved —\\s*/gm,''):xNormC(c)).matchAll(rg))if(!f||f(m,c)){","for(const m of (c.harn||c.solv?xNormC(c).replace(c.harn?/^∞ —\\s*/gm:/^Solved —\\s*/gm,''):xNormC(c)).matchAll(rg))if((!f||f(m,c))&&/*X147c se-tiver-bênção*/!(/^if you have the city's blessing\\b/i.test(m[m.length-1])&&!xBless())){")
p.write_text(s)
