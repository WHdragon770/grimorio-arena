#!/usr/bin/env python3
"""Lote 61 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
ME1-ME2: ChangeZone Battlefield -> Exile Defined$ Enchanted sem alvo: op exiAnx exila a criatura encantada (Redemption Arc).
ME3-ME4: Effect CantBlockBy ValidBlocker Creature.nonSpirit no alvo lembrado: kt kw soEsp, bloqueio só por Espírito (Departed Deckhand).
Reaplicável. Uso: python3 -I patch_x1_61.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_60.py."""
import sys
P = [
 ("/*ME1*/", "case 'ChangeZone':/* Foggy Swamp Visions", "case 'ChangeZone':if(d.Origin==='Battlefield'&&d.Destination==='Exile'&&d.Defined==='Enchanted'&&!al&&!d.SubAbility&&!d.RememberChanged)return [{op:'exiAnx'}];/*ME1*//* Foggy Swamp Visions"),
 ("/*ME2*/", "case 'viraSi':{", "case 'exiAnx':{const c0=e.campo.find(q=>q.k===it.k),h=c0&&c0.an&&xAchaK(c0.an);if(!h){feito.push('não tinha criatura encantada');break;}const nm0=h.n;xNoAlvo(c0.an,'exila',0,ev);feito.push(`exilou ${nm0}`);break;}/*ME2*/case 'viraSi':{"),
 ("/*ME3*/", "if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.withoutHaste'", "if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.nonSpirit'&&/IsRemembered/.test(st.ValidAttacker||'')&&al){o.push({op:'kt',al,kw:'soEsp'});continue;}/*ME3*/if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.withoutHaste'"),
 ("/*ME4*/", "if(va.kw.has('blqHaste')&&!vb.kw.has('haste'))", "if(va.kw.has('soEsp')&&!/\\bSpirit\\b/.test(xInfo(c).tipo||''))return a.n+' só pode ser bloqueada por Espíritos neste turno.';/*ME4*/if(va.kw.has('blqHaste')&&!vb.kw.has('haste'))"),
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
