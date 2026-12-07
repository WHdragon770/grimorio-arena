#!/usr/bin/env python3
"""Lote 102 de 07/12/2026 (FALHAs que sobraram da checagem dos decks).
- R102a: gatilho com Charm e MinCharmNum$ 0 ("choose up to one —", Ertai Resurrected) montava a descrição como
  "choose one —" e não batia com o texto da carta: caía em "trecho sem script" e o gatilho não fazia nada.
- R102b: Herald of the Forgotten (TriggeredCardController$ValidGraveyard + withCycling/withTypeCycling).
  Teste: anexos/casos_r102.js. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
A = "replace(/,?\\s*ABILITY\\s*$/,', choose one —')"
B = "replace(/,?\\s*ABILITY\\s*$/,/*R102a*/String(q.d.MinCharmNum)==='0'?', choose up to '+({1:'one',2:'two',3:'three'}[q.d.CharmNum||1]||q.d.CharmNum)+' —':', choose one —')"
if B in s: print("R102a já aplicado")
else:
    assert s.count(A)==1, s.count(A); s=s.replace(A,B); print("R102a ok")
open(P,"w",encoding="utf-8").write(s)
# R102b: Herald of the Forgotten. fgConta lê TriggeredCardController$Valid<Zona> como Count$Valid<Zona> (o dono do
# gatilho é quem conta) e fgProp lê withCycling / withTypeCycling (Plainscycling, Basic landcycling...) pelo texto.
s = open(P, encoding="utf-8").read()
E = [
 ("function fgConta(v,ctx,fundo){if(v==null||v==='')return 1;v=String(v).trim().replace(/^\\+/,'');",
  "function fgConta(v,ctx,fundo){if(v==null||v==='')return 1;v=String(v).trim().replace(/^\\+/,'');/*R102b*/v=v.replace(/^TriggeredCardController\\$Valid(Graveyard|Hand|Exile|Library) /,'Count$Valid$1 ');"),
 ("function fgProp(c,p,ctx){let m;",
  "function fgProp(c,p,ctx){let m;/*R102b*/if(p==='withCycling'||p==='withTypeCycling'){const t=String(xInfo(c).tx||'');return p==='withCycling'?/(^|\\n|, )Cycling\\b/i.test(t):/[a-z]cycling (?:\\{|—)/i.test(t);}"),
]
for i,(a,b) in enumerate(E):
    if b in s: print("R102b",i,"já aplicado"); continue
    assert s.count(a)==1,(i,s.count(a)); s=s.replace(a,b); print("R102b",i,"ok")
open(P,"w",encoding="utf-8").write(s)
