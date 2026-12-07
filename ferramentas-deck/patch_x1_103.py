#!/usr/bin/env python3
"""Lote 103 de 07/12/2026 (pedido do Edigar: "as animações de morte tão acontecendo muito rápido").
- R103a: xVisFantasma (carta saindo do campo pro cemitério/exílio/mão) 720 ms -> 1500 ms, sem destino 520 -> 1200 ms;
  a carta fica parada no brilho até 40% antes de voar; o pulo no cemitério espera 1300 ms (antes 620).
- R103b: .slot.sai (replay da Análise) .9s -> 1.6s. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
E = [
 ("filter:'brightness(1.9) saturate(.5)',offset:.22},", "filter:'brightness(1.9) saturate(.5)',offset:.18},{transform:`rotate(${rot}deg) scale(1.1)`,filter:'brightness(1.6) saturate(.5)',offset:.4}/*R103a*/,"),
 ("{duration:360}),620);}", "{duration:420}),1300);}"),
 ("filter:'brightness(2.2)',opacity:.9,offset:.3},", "filter:'brightness(2.2)',opacity:.9,offset:.25},{transform:`rotate(${rot}deg) scale(1.15)`,filter:'brightness(2)',opacity:.9,offset:.45},"),
 ("g.animate(kf,{duration:d?720:520,", "g.animate(kf,{duration:d?1500:1200,"),
 (".slot.sai .cd{animation:sai .9s forwards}", ".slot.sai .cd{animation:sai 1.6s forwards}"),
]
for i,(a,b) in enumerate(E):
    if b in s: print(i,"já aplicado"); continue
    assert s.count(a)==1,(i,s.count(a)); s=s.replace(a,b); print(i,"ok")
open(P,"w",encoding="utf-8").write(s)
