#!/usr/bin/env python3
"""Lote 101 de 07/12/2026 (checagem das 1565 cartas dos decks com o oráculo novo: 15 FALHAs).
- R101a: conta do Forge Count$LifeOppsLostThisTurn (Vampire Socialite e afins). O sync dos oponentes (E17) já via
  a vida cair; agora soma em xPerdeuOp(u,dif) -> X.__lop do turno X.__lopT, lido como q:'lop' nos 2 avaliadores.
- Resto das FALHAs era leitura do oráculo (eventos pro oponente: moer, veneno, -X/-X, sacrificar; prowess é por texto;
  Fabricate/Modular mudam P/T) e o filtro "ERRO" do base.js pegava "Terror". Ver AVISO_OUTRA_SESSAO.md.
  Teste: anexos/casos_r101.js. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
E = [
 ("function xEvia(v){", "/*R101a*/function xPerdeuOp(u,dif){const tn=(X.sala||{}).turno||0;if(X.__lopT!==tn){X.__lopT=tn;X.__lop=0;}X.__lop+=dif;}\nfunction xEvia(v){"),
 ("const dif=a-p.vida,tn=(X.sala||{}).turno||0;", "const dif=a-p.vida,tn=(X.sala||{}).turno||0;xPerdeuOp(u,dif);"),
 ("if(base==='Count$LifeYouGainedThisTurn'){", "if(base==='Count$LifeOppsLostThisTurn'){if(fgMods(1,mods)==null){fgAv('conta do Forge ainda não lida: '+v);return null;}return {q:'lop',md:mods};}/*R101a*/if(base==='Count$LifeYouGainedThisTurn'){"),
 ("/*T4a*/if(n.q==='vgt'){", "/*R101a*/if(n.q==='lop'){const r=fgMods(X.__lopT===(X.sala||{}).turno?(X.__lop||0):0,n.md||[]);return r==null?n:r;}/*T4a*/if(n.q==='vgt'){"),
 (":v.q==='vgt'?(", ":v.q==='lop'?(X.__lopT===(X.sala||{}).turno?(X.__lop||0):0):v.q==='vgt'?("),
]
for i,(a,b) in enumerate(E):
    if b in s: print(i,"já aplicado"); continue
    assert s.count(a)==1,(i,s.count(a)); s=s.replace(a,b); print(i,"ok")
open(P,"w",encoding="utf-8").write(s)
