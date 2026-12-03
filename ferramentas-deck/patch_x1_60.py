#!/usr/bin/env python3
"""Lote 60 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MD1-MD2: ChangeZone Battlefield,Stack -> Library com LibraryPosition (Commit: mágica ou permanente vai pra 2ª do grimório do dono), op pBibSP.
MD3: aoZona aceita pos (posição no grimório do dono da mágica).
MD4: RevealHand sem Look com Defined Targeted e alvo jogador/oponente vira verMao (Kitesail Freebooter).
Reaplicável. Uso: python3 -I patch_x1_60.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_59.py."""
import sys
P = [
 ("/*MD1*/", "if(/^(Battlefield,Stack|Stack,Battlefield)$/.test(og)&&ds==='Hand'&&al&&/Stack/.test(d.TgtZone||''))return [{op:'voltaSP'", "if(/^(Battlefield,Stack|Stack,Battlefield)$/.test(og)&&ds==='Library'&&al&&/Stack/.test(d.TgtZone||'')&&/^(\\d+|-1)$/.test(String(d.LibraryPosition||'0'))&&d.Shuffle!=='True'&&!d.SubAbility)return [{op:'pBibSP',al:'spell or permanent',v:d.ValidTgts.split(',').filter(x=>!/inZoneStack/.test(x)).join(','),pos:+(d.LibraryPosition||0)}];/*MD1*/if(/^(Battlefield,Stack|Stack,Battlefield)$/.test(og)&&ds==='Hand'&&al&&/Stack/.test(d.TgtZone||''))return [{op:'voltaSP'"),
 ("/*MD2*/", "case 'pBib':{if(!t){feito.push('sem alvo');break;}", "case 'pBibSP':{if(String(t).startsWith('S:')){const P0=rest.length?rest:((X.sala||{}).pilha||[]),p=P0.find(p=>'S:'+p.id===t);if(!p||p.tipo!=='mag'||!p.c){feito.push('a mágica alvo já tinha saído');break;}rest=rest.filter(q=>q!==p);if(p.de===me){if(s.pos<0)e.bib.push(p.c);else e.bib.splice(Math.min(s.pos,e.bib.length),0,p.c);}else ev({op:'aoZona',c:p.c,z:'bib',pos:s.pos},p.de);feito.push(p.nm+' foi pro grimório do dono');break;}if(!t){feito.push('sem alvo');break;}const nm0=xAlvoNome(t);xNoAlvo(t,'pBib',0,ev,{pos:s.pos,warp:0,xv:it.x||0});feito.push(`${nm0} vai pro grimório do dono`);break;}/*MD2*/case 'pBib':{if(!t){feito.push('sem alvo');break;}"),
 ("/*MD3*/", "v.op==='aoZona'){X.eu[v.z].push(v.c);", "v.op==='aoZona'){if(v.pos!=null&&v.pos>=0)X.eu[v.z].splice(Math.min(v.pos,X.eu[v.z].length),0,v.c);else X.eu[v.z].push(v.c);/*MD3*/"),
 ("/*MD4*/", "if(d.Look!=='True'&&!d.Look)return nao('ação RevealHand');", "if(d.Look!=='True'&&!d.Look&&!(d.Defined==='Targeted'&&/^target (player|opponent)$/.test(al||'')))/*MD4*/return nao('ação RevealHand');"),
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
