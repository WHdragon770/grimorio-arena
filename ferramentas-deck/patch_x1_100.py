#!/usr/bin/env python3
"""Lote 100 de 07/12/2026 (pedido do Edigar: ensinar frases novas ao oráculo e checar as cartas).
- R100a: no índice do banco (IX), uma linha em branco (tipo "Card", sem texto) não tapa mais a linha de verdade
  com o mesmo nome. cards.json tem 12 nomes assim (Savage Lands, Inferno, Blink, Drowned, Cunning...);
  Savage Lands estava num deck e jogava como carta em branco (sem mana, sem entrar virada).
- R100b: linha de palavras-chave com "ward {N}" junto (Colossal Skyturtle: "Flying, ward {2}") perdia todas.
  xKwTx agora ignora a parte "ward ..." como já ignorava "protection from"; o ward segue em xInfo().ward.
- R100c: xInfo().ward só lia "Ward {N}" no começo da linha; agora lê também depois de outras palavras-chave ("Flying, ward {2}").
- Oráculo (ferramentas-deck/anexos/casos_oraculo.js) passa a conferir permanentes linha a linha. Ver COMO_TESTAR_CARTA.md.
  Teste: anexos/casos_r100.js. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
A = "for(const r of DB){const k=norm(r[0]);if(!IX.has(k))IX.set(k,r);const f=norm(r[0].split(' // ')[0]);if(!IX.has(f))IX.set(f,r);}"
B = "for(const r of DB){/*R100a*/const vz=q=>!q||(q[3]==='Card'&&!q[6]);const k=norm(r[0]);if(vz(IX.get(k))&&!(IX.has(k)&&vz(r)))IX.set(k,r);const f=norm(r[0].split(' // ')[0]);if(vz(IX.get(f))&&!(IX.has(f)&&vz(r)))IX.set(f,r);}"
C = ".filter(p=>!/^(?:protection )?from /.test(p));"
D = ".filter(p=>!/^(?:protection )?from /.test(p)&&!/^ward\\b/.test(p)/*R100b*/);"
E = "const w=tx.match(/^Ward(?:\\s*|—)((?:\\{[^}]+\\})+)/im)"
F = "const w=tx.match(/^(?:[a-z ]+, )*Ward(?:\\s*|—)((?:\\{[^}]+\\})+)/im)/*R100c*/"
for a,b,n in ((A,B,"R100a"),(C,D,"R100b"),(E,F,"R100c")):
    if b in s: print(n,"já aplicado"); continue
    assert s.count(a)==1,(n,s.count(a)); s=s.replace(a,b); print(n,"ok")
open(P,"w",encoding="utf-8").write(s)
