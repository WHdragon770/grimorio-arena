#!/usr/bin/env python3
"""Lote 68 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
ML1: ChangeZone Battlefield -> Library sem Defined/alvo/ChangeType = a própria carta (Fencer Clique): op topoSi.
ML2: ChangeZone Battlefield -> topo do Library Hidden ChangeType Creature.YouCtrl: op topoEsc, escolhe uma criatura sua e põe no topo (Nulltread Gargantuan).
Reaplicável. Uso: python3 -I patch_x1_68.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_67.py."""
import sys
P = [
 ("/*ML1*/", "og==='Battlefield'&&ds==='Library'&&!al&&d.Defined==='Self'", "og==='Battlefield'&&ds==='Library'&&!al&&d.Hidden==='True'&&d.ChangeType==='Creature.YouCtrl'&&d.LibraryPosition==='0'&&(!d.ChangeNum||d.ChangeNum==='1'))return [{op:'topoEsc'}];/*ML1*/if(og==='Battlefield'&&ds==='Library'&&!al&&(d.Defined==='Self'||!d.Defined&&!d.ValidTgts&&!d.ChangeType&&!d.Hidden&&!d.DefinedCards)"),
 ("/*ML2*/", "case 'topoSi':{", "case 'topoEsc':{const L=e.campo.filter(q=>xInfo(q).cri);if(!L.length){feito.push('nenhuma criatura sua');break;}const fim=k=>{const c=e.campo.find(q=>q.k===k);if(!c)return;e.campo.splice(e.campo.indexOf(c),1);if(!c.tok){xReset(c);e.bib.unshift(c);}xLog(`${it.nm}: ${c.n} foi pro topo do grimório`);};\n        if(XBOT||L.length===1){const c=L.slice().sort((a,b)=>xMVc(a)-xMVc(b))[0];fim(c.k);feito.push(`${c.n} foi pro topo do grimório`);break;}\n        {const res=st.slice(si+1);setTimeout(async()=>{const k=await xEscolhe(`${it.nm}: qual criatura sua vai pro topo do grimório?`,L.map(c=>({c,lado:'Seu campo'})));fim(k||L[0].k);if(res.length)xFazDepois(res,it);else{xVarre();xSobe();xPintaEu();}},200);return rest;}}/*ML2*/\n      case 'topoSi':{"),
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
