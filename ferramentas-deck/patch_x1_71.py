#!/usr/bin/env python3
"""Lote 71 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MO1: gatilho de declaração de ataque, uma vez por ataque: "Whenever you attack, ..." e "Whenever one or more [other] [tipo] creatures you control attack, ..." (Alibou, Ancient Witness, Aloy, Arboreal Alliance, Tactical Officer...).
Reaplicável. Uso: python3 -I patch_x1_71.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_70.py."""
import sys
P = [
 ("/*MO1*/", "  for(const a of at)xGatCampo(/^(Whenever equipped creature attacks, [^\\n]+)$/im,", "  /*MO1*/if(at.length)xGatCampo(/^(?:Whenever you attack|Whenever one or more (other )?((?:nontoken )?[A-Za-z -]*?)creatures you control attack)(?: a player)?, ([^\\n]+)$/im,'você atacou',(m,c)=>at.some(a=>!(m[1]&&a===c)&&(!m[2]||!m[2].trim()||xFiltro(m[2].trim(),a))),null,Object.assign({},xTc(at[0]),{tk:at[0].k,td:'P:'+(xDefDe(at[0])||xOutro())}));\n  for(const a of at)xGatCampo(/^(Whenever equipped creature attacks, [^\\n]+)$/im,"),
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
