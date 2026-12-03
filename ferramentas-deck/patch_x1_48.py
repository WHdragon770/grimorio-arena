#!/usr/bin/env python3
"""Lote 9 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
W1: filtros cmc/power/toughness com X usam o valor da resolução (rv do xFaz0 exposto em X.__rv; X pago = it.x): Birthing Pod (Sacrificed$CardManaCost/Plus.1), Thieving Skydiver (Count$xPaid).
W2: Attach com Object$ ParentTarget (Thieving Skydiver acopla o Equipamento roubado).
W3: MultiplyCounter (dobra +1/+1 e, no seu campo, os outros tipos): alvo, Self ou TriggeredAttacker/Card.
W4: gatilho de ataque concedido (Level Up) sem carta do gatilho: dobrar marcadores usa a própria criatura.
Reaplicável. Uso: python3 -I patch_x1_48.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_47.py."""
import sys
P = [
 ("/*W1a*/", "const rv=v=>{", "const rv=X.__rv/*W1a*/=v=>{", 'troca'),
 ("/*W1b*/", "const v=m[3]==='X'?fgConta('X',ctx):+m[3];if(v==null)return true;", "let v=m[3]==='X'?fgConta('X',(()=>{if(ctx&&ctx.sv&&ctx.sv.X!=null)return ctx;const sc=ctx&&ctx.src&&ctx.src!=='__x'&&xAchaK(ctx.src),nm=(sc&&sc.n)||(X.__itA&&X.__itA.nm)||'';const g=nm&&FG.get(fgN(nm));return g&&g.sv&&g.sv.X!=null?Object.assign({},ctx,{sv:g.sv}):ctx;})()):+m[3];/*W1b*/if(m[3]==='X'&&typeof v!=='number'&&X.__itA){const it=X.__itA;let r=null;if(v==='X'||v==null||(v&&v.q==='X'))r=typeof it.x==='number'?it.x:null;else if(X.__rv){try{r=X.__rv(v);}catch(er){}}if(typeof r==='number')v=r;}if(v==null)return true;", 'troca'),
 ("/*W2a*/", "case 'Attach':{", "case 'Attach':{/*W2a*/if(d.Object==='ParentTarget'&&/^(Self|TriggeredCard(LKICopy)?)$/.test(d.Defined||'Self')&&(!d.ConditionDefined||d.ConditionDefined==='ParentTarget'))return [{op:'equipaPT'}];", 'troca'),
 ("/*W2b*/", "case 'equipaTc':{", "case 'equipaPT':{/*W2b*/const k=String((it.al||[])[0]||''),f=()=>{const eq=X.eu.campo.find(q=>q.k===k),cr=X.eu.campo.find(q=>q.k===it.k);if(!eq||!cr||!xInfo(eq).equip)return 0;eq.an=cr.k;xLog(`${eq.n} foi acoplado em ${cr.n}`);xSobe();xPintaEu();return 1;};if(!f())setTimeout(f,900);feito.push('acopla o alvo se for Equipamento');break;}\n      case 'equipaTc':{", 'troca'),
 ("/*W3a*/", "return [{op:'dobraVarios'}];return nao('ação MultiplyCounter');}", "return [{op:'dobraVarios'}];/*W3a*/{const ty=d.CounterType||'',m=d.Multiplier?+d.Multiplier:2;if(!(m>1))return nao('multiplicador');if(al)return put({op:'dobraCnt2',ty,m,al},[]);const df=d.Defined||'Self';if(/^Triggered(Attacker|Card|Blocker)?(LKICopy)?$/.test(df))return [{op:'dobraCnt2',ty,m,q:'tc'}];if(df==='Self')return [{op:'dobraCnt2',ty,m,q:'self'}];}return nao('ação MultiplyCounter');}", 'troca'),
 ("/*W3b*/", "case 'equipaPT':{", "case 'dobraCnt2':{/*W3b*/const k=s.q==='tc'?(it.tc||{}).tk:s.q==='self'?it.k:(t||'');const c=k&&xAchaK(k);if(!c){feito.push('sem criatura pra dobrar');break;}const f=s.m-1,fx=[];if((!s.ty||s.ty==='P1P1')&&(c.cnt||0)>0){fx.push(`+${c.cnt*f} +1/+1`);xNoAlvo(k,'cnt',c.cnt*f,ev);}if(s.ty!=='P1P1'&&X.eu.campo.includes(c)&&c.mk){const mk=Object.assign({},c.mk);for(const [kk,vv] of Object.entries(mk))if(+vv>0&&(!s.ty||s.ty.toLowerCase()===kk)){mk[kk]=+vv*s.m;fx.push(`${kk} x${s.m}`);}c.mk=mk;}feito.push(`${c.n}: ${fx.length?'marcadores multiplicados ('+fx.join(', ')+')':'sem marcadores pra multiplicar'}`);break;}\n      case 'equipaPT':{", 'troca'),
 ("/*W4*/", "s.anx?((xAchaK(it.k)||{}).an||''):s.tk?((it.tc||{}).tk||''):", "s.anx?((xAchaK(it.k)||{}).an||''):s.tk?((it.tc||{}).tk||(s.op==='dobraCnt2'?(()=>{/*W4*/const c=xAchaK(it.k);if(!c||!xCri(c))return '';it.tc=Object.assign({},it.tc,{tk:c.k});return c.k;})():'')):", 'troca'),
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
