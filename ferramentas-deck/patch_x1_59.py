#!/usr/bin/env python3
"""Lote 59 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MC1: Effect com Continuous Creature.withoutFlying + "CARDNAME can't block." vira op nbVoo (Sundering Eruption).
MC2-MC3: nbVoo marca o turno em você e nos oponentes (ev). MC4: no bloqueio, criatura sem voar recusa.
MC5-MC6: CantBlockBy ValidAttacker Creature.named<Nome> vira pumpTodos unblockable só nas suas com esse nome (Leitmotif Composer).
Reaplicável. Uso: python3 -I patch_x1_59.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_58.py."""
import sys
P = [
 ("/*MC1*/", "if(md==='Continuous'&&st.Affected==='You'&&st.SetMaxHandSize==='Unlimited'", "if(md==='Continuous'&&st.Affected==='Creature.withoutFlying'&&st.AddHiddenKeyword===\"CARDNAME can't block.\"&&!du){o.push({op:'nbVoo'});continue;}/*MC1*/if(md==='Continuous'&&st.Affected==='You'&&st.SetMaxHandSize==='Unlimited'"),
 ("/*MC2*/", "case 'trava':{const tn=(X.sala||{}).turno,", "case 'nbVoo':{const tn=(X.sala||{}).turno;e.nbV=tn;for(const u of Object.keys(X.ops||{}).filter(u=>!xMorto(X.ops[u])))ev({op:'nbVoo',tn},u);feito.push('criaturas sem voar não bloqueiam neste turno');break;}/*MC2*/case 'trava':{const tn=(X.sala||{}).turno,"),
 ("/*MC3*/", "else if(v.op==='trava')X.eu.trv=v.tv;", "else if(v.op==='trava')X.eu.trv=v.tv;else if(v.op==='nbVoo')X.eu.nbV=v.tn;/*MC3*/"),
 ("/*MC4*/", "if(vb.kw.has('nbloq')||vb.kw.has('natkb')/*MA3*/)", "if((X.eu||{}).nbV!=null&&X.eu.nbV===(X.sala||{}).turno&&!vb.kw.has('flying'))return c.n+' não tem voar e não pode bloquear neste turno.';/*MC4*/if(vb.kw.has('nbloq')||vb.kw.has('natkb')/*MA3*/)"),
 ("/*MC5*/", "if(va==='Creature.YouCtrl'){o.push({op:'pumpTodos',p:0,t:0,kw:['unblockable'],v:'Creature.YouCtrl'});continue;}", "if(va==='Creature.YouCtrl'){o.push({op:'pumpTodos',p:0,t:0,kw:['unblockable'],v:'Creature.YouCtrl'});continue;}{const mn=va.match(/^Creature\\.named([^+,.]+)$/);if(mn){o.push({op:'pumpTodos',p:0,t:0,kw:['unblockable'],v:'Creature.YouCtrl',nm:mn[1]});continue;}}/*MC5*/"),
 ("/*MC6*/", "e.campo.filter(c=>(s.todasP||xCri(c))&&(!s.v||", "e.campo.filter(c=>(s.todasP||xCri(c))&&(!s.nm||c.n===s.nm)/*MC6*/&&(!s.v||"),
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
