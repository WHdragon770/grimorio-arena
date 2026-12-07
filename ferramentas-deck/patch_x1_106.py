#!/usr/bin/env python3
"""Lote 106. R106a: painland/Talisman ("{T}: Add {U} or {R}. This land deals 1 damage to you."):
quando o pagamento usa a mana colorida dela, você perde 1 de vida; {C} não dói."""
P="../index.html"; s=open(P,encoding="utf-8").read()
A="function xAplica(e,r){e.pool=r.pool;r.tap.forEach(([c])=>c.tap=1);if(r.vida)e.vida-=r.vida;"
B="""/*R106a*/function xDorMana(c){const t=String(xInfo(c).tx||''),n=String(c.n||'').replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');return new RegExp('^\\\\{T\\\\}: Add [^\\\\n]*\\\\{[WUBRG]\\\\}[^\\\\n]*\\\\. (?:This (?:land|artifact)|'+(n||'@@')+') deals 1 damage to you\\\\.?$','mi').test(t);}
"""+A+"""{const dr=r.tap.filter(([c,o])=>[...(o||'')].some(y=>y!=='C')&&xDorMana(c));if(dr.length){e.vida-=dr.length;r.dor=dr.length;xLog(`${dr.map(([c])=>xNomeF(c)).join(', ')}: ${dr.length} de dano em você (mana colorida)`);}}"""
if "/*R106a*/" in s: print("já")
else:
    assert s.count(A)==1; s=s.replace(A,B); open(P,"w",encoding="utf-8").write(s); print("ok")
