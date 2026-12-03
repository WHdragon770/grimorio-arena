#!/usr/bin/env python3
"""Lote 70 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MN1: Token TokenOwner Targeted/TargetedPlayer sem alvo próprio (alvo de jogador vem do passo pai, ex. Mogg Infestation) ou com ValidTgts Opponent: dq alvo (xQuemJ pega o P: do alvo, senão o oponente) (Phelddagrif, Ox Drover).
Reaplicável. Uso: python3 -I patch_x1_70.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_69.py."""
import sys
P = [
 ("/*MN1*/", "const dq=/^(This)?Targeted(Player)?$/.test(ow)&&/^target (opponent|player)$/.test(al||'')", "const dq=/^(This)?Targeted(Player)?$/.test(ow)&&(/^target (opponent|player)$/.test(al||'')||!al||/^(Opponent|Player)$/.test(d.ValidTgts||''))/*MN1*/"),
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
