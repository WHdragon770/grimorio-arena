#!/usr/bin/env python3
"""Lote 105 de 07/12/2026 (Edigar: "quando clico em sair ainda fica o menu de vitória").
R105a: xFimTira() tira o painel de fim (.x1-fim), a barra (.x1-fimbar), a cena (.x1-cena) e a classe x1-acabou;
chamada no Sair do painel e da barra, e no hashchange quando o endereço sai da sala. Teste: anexos/casos_r105.js."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
E = [
 ("function xFimMostra(el,ganhei,mortos){",
  "/*R105a*/function xFimTira(){document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());document.body.classList.remove('x1-acabou');}\naddEventListener('hashchange',()=>{if(!X.cod||!String(location.hash).includes(X.cod))xFimTira();});\nfunction xFimMostra(el,ganhei,mortos){"),
 ("else if(f==='novo')xDeNovo();else if(f==='sair')location.hash='#x1';};",
  "else if(f==='novo')xDeNovo();else if(f==='sair'){xFimTira();location.hash='#x1';}};"),
 ("if(f==='novo')xDeNovo();else if(f==='sair')location.hash='#x1';else{b.remove();",
  "if(f==='novo')xDeNovo();else if(f==='sair'){xFimTira();location.hash='#x1';}else{b.remove();"),
]
for i,(a,b) in enumerate(E):
    if b in s: print(i,"já aplicado"); continue
    assert s.count(a)==1,(i,s.count(a)); s=s.replace(a,b); print(i,"ok")
open(P,"w",encoding="utf-8").write(s)
