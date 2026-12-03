#!/usr/bin/env python3
"""Lote 3 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
Q1: Animate só com Types$ Artifact (Liquimetal Torque) voltava [] = "ainda não faz". Agora op anima com art:1
    (c.ani.art, some no fim do turno junto com o ani); fgProp Artifact enxerga.
Q2: Activation$ Blessing (Arch of Orazca) = precisa da bênção da cidade (xBless).
Q3: Kicker pago (Tear Asunder, Rite of Replication...): o texto reescrito pelo xKick começa com "Kicker ..." e não bate com o
    script; o leitor de texto faz certo, então não avisa mais "trecho sem script" quando o texto tem a linha de Kicker.
Q4: "Whenever you discard a card" (Currency Converter): o gatilho agora leva a carta descartada (tc.tk).
Reaplicável. Uso: python3 -I patch_x1_42.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_41.py."""
import sys
P = [
 ("/*Q1a*/", "if(!cri&&a==null&&b==null&&!kws.length)return [];return put({op:'anima',al:al||'',p:a,t:b,cri:cri?1:0,kws,perm:du?1:0},[]);}", "/*Q1a*/const art=tp.map(x=>x.trim()).includes('Artifact')&&!cri?1:0;if(!cri&&a==null&&b==null&&!kws.length&&!art)return [];return put({op:'anima',al:al||'',p:a,t:b,cri:cri?1:0,kws,perm:du?1:0,art},[]);}", 'troca'),
 ("/*Q1b*/", "gan:s.gan,cor:s.cor,ow:s.ow}", "gan:s.gan,cor:s.cor,ow:s.ow,/*Q1b*/art:s.art}", 'troca'),
 ("/*Q1c*/", "if(x.gan)c.ani.gan=x.gan;", "if(x.gan)c.ani.gan=x.gan;/*Q1c*/if(x.art)c.ani.art=1;", 'troca'),
 ("/*Q1d*/", "if(w==='Artifact')return /Artifact/.test(i.tipo||'')||!!c.art;", "if(w==='Artifact')return /Artifact/.test(i.tipo||'')||!!c.art/*Q1d*/||!!(c.ani&&c.ani.art);", 'troca'),
 ("/*Q2*/", "if(d.Activation&&d.Activation!=='Threshold')return", "/*Q2*/if(d.Activation==='Blessing'&&!xBless())return 'Precisa da bênção da cidade (10 permanentes com Ascend).';if(d.Activation&&d.Activation!=='Threshold'&&d.Activation!=='Blessing')return", 'troca'),
 ("/*Q3*/", "if(FG.has(fgN(n))&&!fgEhEst(tx,n))fgAv(", "if(FG.has(fgN(n))&&!fgEhEst(tx,n)/*Q3*/&&!/^(Kicker|Multikicker)\\b/m.test(String(tx)))fgAv(", 'troca'),
 ("/*Q4*/", "for(let j=0;j<(m[1]==='a'?q:1);j++)xGatTx(c,m[2],'descarte');", "{/*Q4*/const DD=X.eu.cem.slice(-q);for(let j=0;j<(m[1]==='a'?q:1);j++)xGatTx(c,m[2],'descarte',m[1]==='a'&&DD[j]?{tk:DD[j].k}:undefined);}", 'troca'),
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
