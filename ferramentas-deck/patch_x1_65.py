#!/usr/bin/env python3
"""Lote 65 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MI1: contagem PlayerCountOpponents$HasPropertyIsRememberedOrController = oponentes vivos (Cut a Deal: cada oponente compra 1, você compra 1 por oponente).
Reaplicável. Uso: python3 -I patch_x1_65.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_64.py."""
import sys
P = [
 ("/*MI1*/", "else if(base==='PlayerCountOpponents$Amount')", "else if(base==='PlayerCountOpponents$Amount'||base==='PlayerCountOpponents$HasPropertyIsRememberedOrController'/*MI1*/)"),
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
