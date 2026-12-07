#!/usr/bin/env python3
"""Lote 99 de 07/12/2026 (bug achado pelo oráculo do lote 98, ok do recap).
- R99a: fgEfeitos troca também "this Class/Case/Room/Vehicle/Equipment/Aura/Spacecraft/Planet/Siege/Battle"
  pelo nome da carta, senão o texto não casa com o efeito do Forge (Alchemist's Talent não criava os 2 Tesouros).
- R99b: xEtbTx (gatilho "When this X enters") aceita os mesmos tipos novos.
  Teste: anexos/casos_r99.js. Reaplicável."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
A = r"\bthis (?:creature|permanent|artifact|enchantment|land)\b|\b[Tt]his Saga\b"
B = r"\b[Tt]his (?:creature|permanent|artifact|enchantment|land|[Cc]lass|[Cc]ase|[Rr]oom|[Vv]ehicle|[Ee]quipment|[Aa]ura|[Ss]pacecraft|[Pp]lanet|[Ss]iege|[Bb]attle)\b|\b[Tt]his Saga\b"
C = "function xEtbTx(tx,n){const m=xNorm(tx,n).match(/^(?:[A-Z][a-z]+(?: [a-z]+)* — )?When(?:ever)? this (?:card|creature|artifact|enchantment|permanent) enters"
D = C.replace("|permanent) enters", "|permanent|Class|Case|Room|Vehicle|Equipment|Aura|Spacecraft|Planet|Siege|Battle) enters")
for nm, a, b in (("R99a", A, B), ("R99b", C, D)):
    if b in s: print(nm, "já aplicado"); continue
    assert s.count(a) == 1, (nm, s.count(a)); s = s.replace(a, b); print(nm, "ok")
open(P, "w", encoding="utf-8").write(s)
