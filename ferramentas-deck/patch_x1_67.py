#!/usr/bin/env python3
"""Lote 67 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MK1: CastWithFlash ValidCard Card.ChosenType (tipo de criatura escolhido ao entrar): op lampejoT.
MK2: lampejoT pega o tipoE da fonte e libera lampejo só pra próxima mágica desse tipo no turno (Progenitor's Icon).
Reaplicável. Uso: python3 -I patch_x1_67.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_66.py."""
import sys
P = [
 ("/*MK1*/", "/*MF3*/", "if(md==='CastWithFlash'&&(st.Caster||'You')==='You'&&st.ValidCard==='Card.ChosenType'&&(st.ValidSA||'Spell')==='Spell'){o.push({op:'lampejoT'});continue;}/*MK1*//*MF3*/"),
 ("/*MK2*/", "case 'lampejo':e.flT=", "case 'lampejoT':{const sc=e.campo.find(z=>z.k===it.k);e.flT=(X.sala||{}).turno;e.flV=(sc&&sc.tipoE)||'Creature';e.flU=1;feito.push(`a próxima mágica ${e.flV} deste turno pode ser conjurada com lampejo`);break;}/*MK2*/\n      case 'lampejo':e.flT="),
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
