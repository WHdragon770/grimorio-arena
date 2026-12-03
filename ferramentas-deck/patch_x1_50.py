#!/usr/bin/env python3
"""Lote 11 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
Z1: PutCounterAll com X pago (Black Sun's Zenith).
Z2: AnimateAll com Power/Toughness X pago (Biomass Mutation).
Z3: Count$LastStateBattlefieldWithFallback <filtro>$Greatest... usa a conta M3 (Lifestream's Blessing).
Z4: PlayerCountOpponents$HasPropertyhasFewerCreaturesInPlayThanYou / HasPropertycontrols<filtro> (Birth of the Imperium, Summon: Yojimbo).
Reaplicável. Uso: python3 -I patch_x1_50.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_49.py."""
import sys
P = [
 ("/*Z1a*/", "case 'PutCounterAll':{const n=N('CounterNum');if(n==null)return nao('número');if(d.CounterType!=='P1P1'&&d.CounterType!=='M1M1')return nao('marcador '+d.CounterType);", "case 'PutCounterAll':{const n=N('CounterNum');if(n==null)return nao('número');if(d.CounterType!=='P1P1'&&d.CounterType!=='M1M1')return nao('marcador '+d.CounterType);/*Z1a*/if(n==='X'&&!d.ValidTgts)return [{op:'cntTodos',n:'X',ng:d.CounterType==='M1M1'?1:0,v:d.ValidCards||'Creature.YouCtrl'}];", 'troca'),
 ("/*Z1b*/", "case 'cntTodos':{const ctx={eu:me,src:it.k,sv:{}};const nn=n,", "case 'cntTodos':{const ctx={eu:me,src:it.k,sv:{}};const nn=s.ng/*Z1b*/?-(+n||0):n,", 'troca'),
 ("/*Z2a*/", "||a==='X'||b==='X')return nao('número');", "/*Z2a*/)return nao('número');", 'troca'),
 ("/*Z2b*/", "case 'animaTodos':{const p=s.p==null?null:rv(s.p),q=s.t==null?null:rv(s.t);", "case 'animaTodos':{const p=s.p==null?null:s.p==='X'/*Z2b*/?(it.x||0):rv(s.p),q=s.t==null?null:s.t==='X'?(it.x||0):rv(s.t);", 'troca'),
 ("/*Z3*/", "if(m=b.match(/^Count\\$LastStateBattlefieldWithFallback (.+)$/))", "if(m=b.match(/^Count\\$LastStateBattlefieldWithFallback ([^$]+)$/))/*Z3*/", 'troca'),
 ("/*Z3b*/", "if(m=base.match(/^Count\\$Valid(Graveyard|Hand)? (.+?)\\$([A-Za-z]+)$/))", "if(m=base.match(/^Count\\$(?:Valid|LastStateBattlefieldWithFallback)(Graveyard|Hand)? (.+?)\\$([A-Za-z]+)$/))/*Z3b*/", 'troca'),
 ("/*Z4*/", "/*R2i*/if(m=b.match(", "/*Z4*/if(m=b.match(/^PlayerCountOpponents\\$HasProperty(hasFewerCreaturesInPlayThanYou|controls(.+))$/)){const nc=cp=>(cp||[]).filter(c=>{try{return xCri(c);}catch(er){return false;}}).length,mc=nc(e.campo);let n=0;for(const u of Object.keys(X.ops||{})){const o=X.ops[u]||{};if(xMorto(o))continue;if(m[2]){if((o.campo||[]).some(c=>{try{return fgValid(c,m[2],ctx);}catch(er){return false;}}))n++;}else if(nc(o.campo)<mc)n++;}return n;}/*R2i*/if(m=b.match(", 'troca'),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append((marca, s.count(anc))); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read(); s, a, p, x = aplica(s)
    if x:
        for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m)
        sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam 0')
