#!/usr/bin/env python3
"""Oráculo (lote 107): "You have no maximum hand size" confere xMaoMax(); "Umbra armor" o motor lê pelo texto (xUmbra, casos_r107)."""
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
A="  /*O106*/if((m=lo.match(/^toxic (\\d+)$/)))"
B="  /*O107*/if(/^you have no maximum hand size$/.test(lo))return {t:'semmax'};\n  if(/^(?:umbra|totem) armor$/.test(lo))return {t:'nada'};\n"+A
C="   case 'dor':{"
D="   /*O107*/case 'semmax':{if(qc&&xMaoMax()<100)err.push('sem limite de mão: motor diz '+xMaoMax());break;}\n"+C
for a,b in ((A,B),(C,D)):
    if b in s: print("já"); continue
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
