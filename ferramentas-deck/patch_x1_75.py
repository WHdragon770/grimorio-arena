#!/usr/bin/env python3
"""Lote 75 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MR1: xPT soma marcadores de P/T que não são +1/+1 nem -1/-1 (p0p1, p1p0, p1p2, m0m1, m2m1...) guardados em c.mk (Necropolis).
MR2: custo adicional de mágica "discard X cards" (X pago) e soma da carta descartada em it.sc (Nahiri's Wrath, Discarded$CardManaCost).
MR3: custo adicional de mágica "exile a [tipo] card from your graveyard": paga e guarda a carta exilada em it.sc (Corpse Explosion, Draconic Intervention).
Reaplicável. Uso: python3 -I patch_x1_75.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_74.py."""
import sys
P = [
 ("/*MR1*/", "+(c.pT||0);const kw=new Set(i.kws);",
  "+(c.pT||0);/*MR1*/for(const [kk,vv] of Object.entries(c.mk||{})){const mm=/^([pm])(\\d+)([pm])(\\d+)$/.exec(kk);if(!mm||kk==='p1p1'||kk==='m1m1'||!(+vv>0))continue;p+=(mm[1]==='p'?1:-1)*mm[2]*vv;t+=(mm[3]==='p'?1:-1)*mm[4]*vv;}const kw=new Set(i.kws);"),
 ("/*MR2*/", "discard (a|an|one|two|three) cards?/i);if(ad){const n=xN(ad[1].toLowerCase()),L=e.mao.filter(q=>q!==c);",
  "discard (a|an|one|two|three|X) cards?/i);if(ad&&ad[1]==='X'&&!x){const mx=e.mao.filter(q=>q!==c).length,pq=`Valor de X pra ${c.n}? (descarta X cartas, máx ${mx})`;const v=XBOT?Math.min(mx,2):parseInt((xDlgN()?prompt(pq,String(mx)):await xDlgP(pq,String(mx)))||'0',10);if(!e[z].includes(c))return;x=Math.max(0,Math.min(mx,v||0));}if(ad&&!(ad[1]==='X'&&!x)){const n=/*MR2*/ad[1]==='X'?x:xN(ad[1].toLowerCase()),L=e.mao.filter(q=>q!==c);"),
 ("/*MR2b*/", "e.cem.push(xReset(d));if(!xInfo(d).land)xt.dsNL=1;",
  "e.cem.push(xReset(d));/*MR2b*/{const v=Object.assign({p:0,t:0},xTc(d)||{},{mv:xMVc(d)}),a=xt.scD?xt.scA:{p:0,t:0,mv:0};xt.scA={p:a.p+(+v.p||0),t:a.t+(+v.t||0),mv:a.mv+(+v.mv||0)};xt.scD=1;}if(!xInfo(d).land)xt.dsNL=1;"),
 ("/*MR3*/", "/* M2 sacrifício como custo de mágica */",
  "/*MR3*/{const ad=i.tx.match(/As an additional cost to cast this spell, exile (?:a|an|one) ([a-z]+(?: or [a-z]+)*) card from your graveyard/i);if(ad){const f=ad[1],L=e.cem.filter(q=>q!==c&&xFiltro(f,q));if(!L.length)return xAv(`${c.n}: precisa exilar um card ${f} do cemitério como custo.`);const k0=XBOT?L.slice().sort((a,b)=>((xInfo(b).cri?xPT(b).p:0)+xMVc(b))-((xInfo(a).cri?xPT(a).p:0)+xMVc(a)))[0].k:await xEscolhe(`${c.n}: exile ${f} do cemitério (custo adicional)`,L.map(q=>({c:q,lado:'Cemitério'})));if(!k0||!e[z].includes(c))return;const ix=e.cem.findIndex(q=>q.k===k0);if(ix<0)return;const y=e.cem.splice(ix,1)[0];e.exi.push(y);xt.scA=Object.assign({p:0,t:0},xTc(y)||{},{mv:xMVc(y)});xLog(`exilou ${y.n} do cemitério (custo de ${c.n})`);}}/* M2 sacrifício como custo de mágica */"),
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
