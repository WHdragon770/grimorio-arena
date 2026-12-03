#!/usr/bin/env python3
"""Lote 72 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MO2: gatilho "attacks alone" (só 1 atacante): "Whenever this creature [or a commander you control] attacks alone, ..." e "Whenever a [tipo] creature you control attacks alone, ..." (Ironsoul Enforcer, Samurai/Warrior, equipada, Sovereigns of Lost Alara, Grunn, Eiganjo Exemplar...).
Reaplicável. Uso: python3 -I patch_x1_72.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_71.py."""
import sys
P = [
 ("/*MO2*/", "  /*MO1*/", "  /*MO2*/if(at.length===1){const a=at[0];xGatCampo(/^(?:[A-Za-z ]+ — )?Whenever (this (?:card|creature)( or a commander you control)?|equipped creature|(?:a|another) ((?:nontoken )?[A-Za-z -]*?)(?:creature )?you control) attacks alone, ([^\\n]+)$/im,xNomeF(a)+' atacou sozinha',(m,c)=>/^this/i.test(m[1])?(c===a||(!!m[2]&&!!a.cmd)):/^equipped/i.test(m[1])?c.an===a.k:!(/^another/i.test(m[1])&&c===a)&&(!m[3]||!m[3].trim()||m[3].trim().split(/ or /i).some(t=>xFiltro(t,a))),null,Object.assign({},xTc(a),{tk:a.k,td:'P:'+(xDefDe(a)||xOutro())}));}\n  /*MO1*/"),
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
