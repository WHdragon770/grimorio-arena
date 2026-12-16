#!/usr/bin/env python3
"""Lote 147. X147a: ganho de vida no resolvedor avisa o xVidaEv na hora (dobro do Rhox/Archive, gatilhos de ganhar vida)."""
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
p.write_text(s)
