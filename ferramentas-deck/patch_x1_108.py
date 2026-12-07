#!/usr/bin/env python3
"""Lote 108.
R108a: fgConta lê RememberedLKI$CardPower/Toughness quando vem de um Destroy com alvo e RememberLKI (Noxious Gearhulk:
ganha vida = resistência da criatura destruída) como Targeted$Card...
R108b: tutor do bot não junta cartas de mesmo nome (Ranger of Eos pega 2 Llanowar Elves); só junta com "different names" (s.dif)."""
P="../index.html"; s=open(P,encoding="utf-8").read()
A="/*R102b*/v=v.replace(/^TriggeredCardController\\$Valid(Graveyard|Hand|Exile|Library) /,'Count$Valid$1 ');"
B=A+"/*R108a*/if(/^RememberedLKI\\$Card(Power|Toughness)$/.test(v)&&Object.values((ctx&&ctx.sv)||{}).some(x=>/\\bDB\\$ Destroy\\b/.test(String(x))&&/\\bValidTgts\\$/.test(String(x))&&/\\bRememberLKI\\$ True\\b/.test(String(x))))v=v.replace(/^RememberedLKI/,'Targeted');"
C="else if(XBOT)ks=U.slice().sort("
D="else if(XBOT)ks=/*R108b*/(s.dif?U:L).slice().sort("
for a,b in ((A,B),(C,D)):
    if b in s: print("já"); continue
    assert s.count(a)==1,(a[:40],s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
