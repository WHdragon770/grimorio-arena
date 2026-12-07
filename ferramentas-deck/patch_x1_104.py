#!/usr/bin/env python3
"""Lote 104 de 07/12/2026. R104a: o passo de desvirar (xTurno) não lia a regra da própria carta
"This artifact/creature doesn't untap during your untap step" (Basalt Monolith, Grim Monolith, Mana Vault,
Battered Golem...): desviravam todo turno. Agora xNaoDesv(c) lê pelo texto (This ... / nome da carta).
Teste: anexos/casos_r104.js. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
E = [
 ("function xTurno(){const s=X.sala,e=X.eu,me=xUid();",
  "/*R104a*/function xNaoDesv(c){const t=String(xInfo(c).tx||''),n=String(c.n||'').split(/,| \\/\\/ /)[0].replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');return /^This (?:artifact|creature|permanent|land|enchantment|card|Vehicle) doesn't untap during your untap step\\.?$/mi.test(t)||(n&&new RegExp('^'+n+\" doesn't untap during your untap step\\\\.?$\",'mi').test(t));}\nfunction xTurno(){const s=X.sala,e=X.eu,me=xUid();"),
 ("e.campo.forEach(c=>{const nd=c.nd||xTrd(c);", "e.campo.forEach(c=>{const nd=c.nd||xTrd(c)||xNaoDesv(c)/*R104a*/;"),
]
for i,(a,b) in enumerate(E):
    if b in s: print(i,"já aplicado"); continue
    assert s.count(a)==1,(i,s.count(a)); s=s.replace(a,b); print(i,"ok")
open(P,"w",encoding="utf-8").write(s)
