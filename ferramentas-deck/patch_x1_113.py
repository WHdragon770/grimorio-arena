#!/usr/bin/env python3
"""Lote 113 (oráculo O113: cycling/ninjutsu + gatilho de dano de combate).
R113a: gatilho "Whenever a <Subtipo> you control deals combat damage to a player" (sem a palavra creature,
ex. Ingenious Infiltrator "a Ninja you control") agora dispara; o filtro passa o subtipo pro xFiltro."""
P="../index.html"; s=open(P,encoding="utf-8").read()
A="xGatCampo(/Whenever (?:a|another) ((?:nontoken )?[A-Za-z -]*?)creature you control deals combat damage to a player, ([^\\n]+)/i"
B="xGatCampo(/*R113a*//Whenever (?:a|another) ((?:nontoken )?[A-Za-z -]*?(?:creature|[A-Z][a-z]+)) you control deals combat damage to a player, ([^\\n]+)/i"
if B in s: print("já")
else:
    assert s.count(A)==1,s.count(A); s=s.replace(A,B); open(P,"w",encoding="utf-8").write(s); print("ok")
