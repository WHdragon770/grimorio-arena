#!/usr/bin/env python3
"""Lote 18 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MA1: palavras HIDDEN "can't attack or block" (natkb) e "can't attack" (natk) no FGKW (Endbringer e mais 13 scripts).
MA2: criatura com natkb/natk não ataca. MA3: com natkb não bloqueia.
Reaplicável. Uso: python3 -I patch_x1_57.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_56.py."""
import sys
P = [
 ("/*MA1*/", "\"CARDNAME can't block.\":'nbloq'};", "\"CARDNAME can't block.\":'nbloq',\"HIDDEN CARDNAME can't attack or block.\":'natkb',\"CARDNAME can't attack or block.\":'natkb',\"HIDDEN CARDNAME can't attack.\":'natk',\"CARDNAME can't attack.\":'natk'/*MA1*/};"),
 ("/*MA2*/", "&&!v.pz&&!fgEstAtk(c);}", "&&!v.pz&&!v.kw.has('natkb')&&!v.kw.has('natk')/*MA2*/&&!fgEstAtk(c);}"),
 ("/*MA3*/", "if(vb.kw.has('nbloq'))return c.n+' não pode bloquear neste turno.';", "if(vb.kw.has('nbloq')||vb.kw.has('natkb')/*MA3*/)return c.n+' não pode bloquear neste turno.';"),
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
