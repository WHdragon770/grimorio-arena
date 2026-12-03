#!/usr/bin/env python3
"""Lote 73 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MP1: terreno ganha "{T}: Add one mana of any color" de outra permanente do mesmo dono ("Lands you control have ..."): xManaC soma WUBRG (Chromatic Lantern, Joiner Adept).
Reaplicável. Uso: python3 -I patch_x1_73.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_72.py."""
import sys
P = [
 ("/*MP1*/", "function xManaC(c){const i=xInfo(c);", "function xManaC(c){const i=xInfo(c);/*MP1*/if(i.land){const dn=[X.eu,...Object.values(X.ops||{})].find(p=>p&&(p.campo||[]).includes(c));if(dn&&dn.campo.some(a=>a!==c&&/Lands you control have \"(?:\\{T\\}|Tap): Add (?:one|1) mana of any colou?r/i.test(xInfo(a).tx||'')))return [...new Set([...(i.mana||[]),'W','U','B','R','G'])];}"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
