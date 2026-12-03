#!/usr/bin/env python3
"""Lote de 02/12/2026 (8) do Claude do Deck no X1 (grimorio-arena). Achado pelo teste genérico efeito-por-carta em 3097
cartas de 60 decks públicos (Archidekt): 0 travam, 2 davam erro de programa.
M1: emblema "quando aquela criatura morrer neste turno" (Cryptek, Together Forever) era criado com st:{} (objeto) e o
    xPT quebrava ("object is not iterable") pra TODA carta da mesa até o fim do turno; o xVarre também.
    Agora o emblema sempre guarda lista, e o xPT/xVarre ignoram st que não for lista.
Reaplicável. Uso: python3 -I patch_x1_39.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_38.py."""
import sys
P = [
 ("/*M1a*/", "case 'emblema':(e.emb=e.emb||[]).push({nm:s.nm,L:s.L||[],st:s.st||[],", "case 'emblema':(e.emb=e.emb||[]).push({nm:s.nm,L:s.L||[],st:/*M1a*/Array.isArray(s.st)?s.st:[],", 'troca'),
 ("/*M1b*/", "for(const em of (pl&&pl.emb)||[])for(const z of em.st||[]){", "for(const em of (pl&&pl.emb)||[])for(const z of /*M1b*/(Array.isArray(em.st)?em.st:[])){", 'troca'),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append((marca, s.count(anc))); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read(); s, a, p, x = aplica(s); open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m)
    if x: sys.exit(1)
