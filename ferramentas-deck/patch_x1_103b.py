#!/usr/bin/env python3
"""Lote 103b de 07/12/2026: o Edigar viu "lagadinha e morre rápido". A parada no brilho do R103a (0-40% parado,
curva que acelera no meio) parecia travada seguida de voo rápido. R103c: movimento contínuo sem parada, curva linear
com ease-in-out por quadro: brilha (15%), fica cinza (35%), meio caminho (70%), chega no cemitério; 1600 ms
(sem destino 1300 ms). Pulo no cemitério em 1450 ms. Reaplicável."""
import sys,re
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
if "/*R103c*/" in s: print("já aplicado"); sys.exit()
i = s.index("function xVisFantasma(k,a){"); j = s.index("function xVisFlut(", i); f = s[i:j]
a = f.index("if(d){const [tx,ty]=xVisCentro(d.getBoundingClientRect());kf=["); b = f.index("g.animate(kf,"); e = f.index(";", f.index(".onfinish=", b)) + 1
novo = ("/*R103c*/const E='ease-in-out';if(d){const [tx,ty]=xVisCentro(d.getBoundingClientRect()),dx=tx-cx,dy=ty-cy;kf=["
 "{transform:`rotate(${rot}deg)`,filter:'brightness(1)',opacity:1,easing:E},"
 "{transform:`rotate(${rot}deg) scale(1.08)`,filter:'brightness(1.5) saturate(.6)',opacity:1,offset:.15,easing:E},"
 "{transform:`rotate(${rot}deg) scale(1)`,filter:'brightness(.8) grayscale(.8)',opacity:1,offset:.35,easing:E},"
 "{transform:`translate(${dx*.5}px,${dy*.5}px) rotate(${rot}deg) scale(.6)`,filter:'brightness(.75) grayscale(1)',opacity:.75,offset:.7,easing:E},"
 "{transform:`translate(${dx}px,${dy}px) rotate(${rot}deg) scale(.22)`,filter:'brightness(.7) grayscale(1)',opacity:.15}];\n"
 "    setTimeout(()=>d.animate([{transform:'scale(1)'},{transform:'scale(1.2)',filter:'brightness(1.6)'},{transform:'scale(1)'}],{duration:420}),1450);}\n"
 "  else kf=[{transform:`rotate(${rot}deg)`,opacity:1,easing:E},{transform:`rotate(${rot}deg) scale(1.1)`,filter:'brightness(1.8)',opacity:1,offset:.2,easing:E},"
 "{transform:`rotate(${rot}deg) scale(.9)`,filter:'brightness(1.1) grayscale(.8) blur(1px)',opacity:.7,offset:.55,easing:E},{transform:`rotate(${rot}deg) scale(.5)`,filter:'brightness(1.5) blur(4px)',opacity:0}];\n"
 "  g.animate(kf,{duration:d?1600:1300,easing:'linear',fill:'forwards'}).onfinish=()=>g.remove();")
s = s[:i] + f[:a] + novo + f[e:] + s[j:]
open(P,"w",encoding="utf-8").write(s); print("R103c ok")
