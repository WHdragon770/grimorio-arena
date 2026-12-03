#!/usr/bin/env python3
"""Lote 16 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
K1/K2/K3: marcador de habilidade (voar, ameaça, hexproof...) em criatura alvo vira c.kwC (Butch DeLoria, Double Jump, Slippery Bogbonder).
K4/K5: marcador de habilidade em cada criatura sua que passa no filtro (Song of Eärendil cap. 3).
Reaplicável. Uso: python3 -I patch_x1_55.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_54.py."""
import sys
P = [
 ("/*K1*/", "return put({op:'mkA',n,t:ty==='LOYALTY'?'lealdade':ty.toLowerCase(),al},[]);return nao('marcador '+ty);", "return put({op:'mkA',n,t:ty==='LOYALTY'?'lealdade':ty.toLowerCase(),al},[]);if(al&&FGKW[ty]&&typeof n==='number'&&n>0/*K1*/)return put({op:'kwCnt',kw:FGKW[ty],al},[]);return nao('marcador '+ty);"),
 ("/*K2*/", "case 'cntTodos':{const ctx=", "case 'kwCnt':{/*K2*/if(!t){feito.push('sem alvo');break;}xNoAlvo(t,'kwCnt',0,ev,{kw:s.kw});feito.push(`marcador de ${s.kw}`);break;}\n      case 'kwTodos':{/*K5*/const cx={eu:me,src:it.k,sv:{}};const L=e.campo.filter(c=>{try{return fgValid(c,s.v,cx);}catch(er){return false;}});for(const c of L)c.kwC=[...new Set([...(c.kwC||[]),s.kw])];feito.push(`marcador de ${s.kw} em ${L.length} criatura(s)`);break;}\n      case 'cntTodos':{const ctx="),
 ("/*K3*/", "function xEfCarta(c,op,n,x){const i=xInfo(c);if(op==='mkA'/*BL3*/){", "function xEfCarta(c,op,n,x){const i=xInfo(c);if(op==='kwCnt'/*K3*/){const w=(x||{}).kw;if(w)c.kwC=[...new Set([...(c.kwC||[]),w])];return;}if(op==='mkA'/*BL3*/){"),
 ("/*K4*/", "if(d.CounterType!=='P1P1'&&d.CounterType!=='M1M1')return nao('marcador '+d.CounterType);", "if(FGKW[d.CounterType]&&typeof n==='number'&&n>0&&!d.ValidTgts&&/YouCtrl/.test(d.ValidCards||'Creature.YouCtrl')&&fgSpecOk(d.ValidCards||'Creature.YouCtrl',ctx)/*K4*/)return [{op:'kwTodos',kw:FGKW[d.CounterType],v:d.ValidCards||'Creature.YouCtrl'}];if(d.CounterType!=='P1P1'&&d.CounterType!=='M1M1')return nao('marcador '+d.CounterType);"),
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
