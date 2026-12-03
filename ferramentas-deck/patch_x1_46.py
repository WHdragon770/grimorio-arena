#!/usr/bin/env python3
"""Lote 7 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck. X em habilidade ativada + custos.
U1: habilidade do campo com {X} no custo (ou custo extra com X) pergunta o X (bot: o maior que paga), paga X de mana
    e põe x no item da pilha (antes pagava X=0). fgXHab calcula o teto pelos recursos.
U2: custos tapXType<X/Tipo>, ExileFromGrave<X/Tipo> (n:'X' = X escolhido), RemoveAnyCounter<N/Any/Tipo>,
    PutCardToLibFromBattlefield<1/-1/CARDNAME> (esta vai pro fundo do grimório).
Reaplicável. Uso: python3 -I patch_x1_46.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_45.py."""
import sys
P = [
 ("/*U1a*/", "const r=hb.pw?{ok:true,pool:e.pool,tap:[],vida:0}:xPaga(e,xCusto(hb.mana||''),0);", "/*U1a*/const csH=xCusto(hb.mana||'');let xH=0;if(!hb.pw&&(csH.x||(hb.fg&&hb.fg.cu.ex.some(q=>q.n==='X')))){xH=await fgXHab(c,hb,csH);if(xH==null)return;}const r=hb.pw?{ok:true,pool:e.pool,tap:[],vida:0}:xPaga(e,csH,csH.x*xH);", 'troca'),
 ("/*U1b*/", "if(!al||!e.campo.includes(c))return;if(!(await fgPagaEx(c,hb))){xSobe();return xPintaEu();}", "if(!al||!e.campo.includes(c))return;if(!(await fgPagaEx(c,xH?Object.assign({},hb,{xv:xH}):hb/*U1b*/))){xSobe();return xPintaEu();}", 'troca'),
 ("/*U1c*/", "xEmpilha({id:xId(),de:xUid(),tipo:'hab',tx:hb.tx,nm:c.n,img:c.img||'',k:ck,al,sc,tes});", "xEmpilha({id:xId(),de:xUid(),tipo:'hab',tx:hb.tx,nm:c.n,img:c.img||'',k:ck,al,sc,tes,x:xH/*U1c*/});", 'troca'),
 ("/*U1d*/", "/* paga a parte do custo que não é mana nem {T}. false = cancelou */", "/*U1d*/async function fgXHab(c,hb,cs){const e=X.eu,g=hb.fg||{},ctx={eu:xUid(),src:c.k,sv:g.sv||{}};let mx=+((g.d||{}).XMax)||30;const V=(y,v)=>{try{return fgValid(y,v,ctx);}catch(er){return false;}};for(const q of (g.cu||{}).ex||[]){if(q.n!=='X')continue;if(q.k==='virax')mx=Math.min(mx,e.campo.filter(y=>!y.tap&&y!==c&&V(y,q.v)).length);else if(q.k==='exG')mx=Math.min(mx,e.cem.filter(y=>V(y,q.v)).length);}const ok=x=>!cs.x||xPaga(e,cs,cs.x*x).ok;if(XBOT){let x=mx;while(x>0&&!ok(x))x--;return x||null;}const v=parseInt((xDlgN()?prompt(`Valor de X pra ${c.n}? (máx ${mx})`,String(Math.min(1,mx))):await xDlgP(`Valor de X pra ${c.n}? (máx ${mx})`,String(Math.min(1,mx)))),10);if(isNaN(v)||v<0)return null;if(v>mx){xAv(`${c.n}: X no máximo ${mx}.`);return null;}if(!ok(v)){xAv(`${c.n}: falta mana pra X=${v}.`);return null;}return v;}\n/* paga a parte do custo que não é mana nem {T}. false = cancelou */", 'troca'),
 ("/*U1e*/", "for(const x of g.cu.ex){", "for(const x0 of g.cu.ex){const x=x0.n==='X'?Object.assign({},x0,{n:hb.xv||0}):x0;/*U1e*/", 'troca'),
 ("/*U2a*/", "else if(m=p.match(/^tapXType<(\\d+)\\/([^/>]+)(?:\\/([^>]+))?>$/)){", "/*U2a*/else if(m=p.match(/^tapXType<X\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'virax',n:'X',v:m[1]});o.rot.push(`vire X ${m[2]||m[1]}`);}else if(m=p.match(/^ExileFromGrave<X\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'exG',n:'X',v:m[1]});o.rot.push(`exile X ${m[2]||m[1]} do cemitério`);}else if(m=p.match(/^RemoveAnyCounter<(\\d+)\\/Any\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'rmAny',n:+m[1],v:m[2]});o.rot.push(`tire ${m[1]} marcador de ${m[3]||m[2]} seu`);}else if(m=p.match(/^PutCardToLibFromBattlefield<1\\/-1\\/(CARDNAME|NICKNAME)>$/)){o.ex.push({k:'fundoS'});o.rot.push('ponha esta no fundo do grimório');}\n    else if(m=p.match(/^tapXType<(\\d+)\\/([^/>]+)(?:\\/([^>]+))?>$/)){", 'troca'),
 ("/*U2b*/", "    /*S2b*/else if(x.k==='volS'){", "    /*U2b*/else if(x.k==='fundoS'){const ix=e.campo.indexOf(c);if(ix<0)return false;e.campo.splice(ix,1);if(!c.tok)e.bib.push(xReset(c));xLog(`${c.n} foi pro fundo do grimório (custo)`);}\n    else if(x.k==='rmAny'){for(let q=0;q<x.n;q++){const tem=y=>(y.cnt>0?1:0)+Object.values(y.mk||{}).filter(v=>v>0).length;const l=e.campo.filter(y=>tem(y)&&fgValid(y,x.v,ctx)).map(y=>({c:y,lado:'Seu'}));if(!l.length){xAv(`${c.n}: nenhum marcador pra tirar`);return false;}const a=XBOT?l[0].c.k:await xEscolhe(`${c.n}: tire um marcador de qual permanente?`,l);if(!a)return false;const y=e.campo.find(z=>z.k===a);if(!y)return false;const tp=[...(y.cnt>0?['+1/+1']:[]),...Object.keys(y.mk||{}).filter(t=>y.mk[t]>0)];let t=tp[0];if(tp.length>1&&!XBOT){const q2=`${y.n}: qual marcador tirar? (${tp.join(', ')})`;const r=String((xDlgN()?prompt(q2,tp[0]):await xDlgP(q2,tp[0]))||'').trim();if(!r)return false;t=tp.find(z=>z.toLowerCase()===r.toLowerCase())||tp[0];}if(t==='+1/+1')y.cnt--;else y.mk=Object.assign({},y.mk,{[t]:y.mk[t]-1});xLog(`tirou 1 marcador ${t} de ${y.n} (custo de ${c.n})`);}}\n    /*S2b*/else if(x.k==='volS'){", 'troca'),
 ("/*U2c*/", "if(x.k==='virax'&&e.campo.filter(q=>!q.tap&&q!==c&&fgValid(q,x.v,ctx)).length<x.n)", "if(x.k==='rmAny'&&!e.campo.some(q=>((q.cnt||0)>0||Object.values(q.mk||{}).some(v=>v>0))&&fgValid(q,x.v,ctx)))return 'Nenhum marcador pra tirar.';/*U2c*/if(x.k==='virax'&&e.campo.filter(q=>!q.tap&&q!==c&&fgValid(q,x.v,ctx)).length<x.n)", 'troca'),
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
