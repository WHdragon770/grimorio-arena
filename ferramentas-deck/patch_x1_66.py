#!/usr/bin/env python3
"""Lote 66 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MJ1: ChoosePlayer Player.withMostLife (Defined You) com Effect CantBlockBy RememberedPlayerCtrl: escolha some (no X1 o efeito só vale se algum oponente tem vida >= a sua).
MJ2: Effect CantBlockBy ValidBlocker Creature.RememberedPlayerCtrl + atacante IsRemembered: op kt unblockable com mv (The Black Gate).
MJ3: kt com mv: se você tem mais vida que todo oponente, não faz nada.
Reaplicável. Uso: python3 -I patch_x1_66.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_65.py."""
import sys
P = [
 ("/*MJ1*/", "/*MH1*/if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)", "/*MH1*/if(api==='ChoosePlayer'&&d.Defined==='You'&&d.Choices==='Player.withMostLife'&&d.SubAbility&&/CantBlockBy/.test(String((ctx.sv||{})[fgPP((ctx.sv||{})[d.SubAbility]||'').d.StaticAbilities]||'')))return [];/*MJ1*/if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)"),
 ("/*MJ2*/", "if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.nonSpirit'", "if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.RememberedPlayerCtrl'&&/IsRemembered/.test(st.ValidAttacker||'')&&al){o.push({op:'kt',al,kw:'unblockable',mv:1});continue;}/*MJ2*/if(md==='CantBlockBy'&&st.ValidBlocker==='Creature.nonSpirit'"),
 ("/*MJ3*/", "case 'kt':xNoAlvo(", "case 'kt':if(s.mv&&!Object.values(X.ops||{}).some(o=>!xMorto(o)&&(o.vida||0)>=(e.vida||0))){feito.push('você tem mais vida que os oponentes: nada muda');break;}/*MJ3*/xNoAlvo("),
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
