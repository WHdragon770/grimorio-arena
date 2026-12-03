#!/usr/bin/env python3
"""Lote 58 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MB1: Token com TokenOwner$ TargetedAndYou (você e o oponente alvo criam a ficha: Bloodroot Apothecary).
MB2: ChangeZone Stack -> Library LibraryPosition$ -1 (a própria mágica vai pro fundo do grimório: Ever After).
MB3: embSelf com fundo=1 põe no fundo sem embaralhar.
Reaplicável. Uso: python3 -I patch_x1_58.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_57.py."""
import sys
P = [
 ("/*MB1*/", "const ow=d.TokenOwner||'You',dn=", "if(d.TokenOwner==='TargetedAndYou'){const o1=fgFicha(d.TokenScript||'',n),o2=fgFicha(d.TokenScript||'',n);if(o1&&o2&&o2.some(q=>q.op==='ficha')){const dq=/^target (opponent|player)$/.test(al||'')?'alvo':'ops';o2.forEach(q=>{if(q.op==='ficha')q.dq=dq;});return o1.concat(o2.filter(q=>q.op==='ficha'));}}/*MB1*/const ow=d.TokenOwner||'You',dn="),
 ("/*MB2*/", "if(og==='Stack'&&ds==='Library'&&d.Shuffle==='True'&&!al&&", "if(og==='Stack'&&ds==='Library'&&String(d.LibraryPosition)==='-1'&&d.Shuffle!=='True'&&!al&&(!d.Defined||d.Defined==='Self'||d.Defined==='Parent'))return [{op:'embSelf',fundo:1}];/*MB2*/if(og==='Stack'&&ds==='Library'&&d.Shuffle==='True'&&!al&&"),
 ("/*MB3*/", "if(j>=0){e.bib.push(e.cem.splice(j,1)[0]);e.bib=xEmb(e.bib);feito.push(c.n+' foi embaralhada no grimório');}", "if(j>=0){e.bib.push(e.cem.splice(j,1)[0]);if(s.fundo)feito.push(c.n+' foi pro fundo do grimório');else{e.bib=xEmb(e.bib);feito.push(c.n+' foi embaralhada no grimório');}}/*MB3*/"),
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
