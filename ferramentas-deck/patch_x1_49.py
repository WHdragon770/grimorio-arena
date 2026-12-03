#!/usr/bin/env python3
"""Lote 10 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
Y1: Goad com Defined$ Valid <filtro> (provoca todas que casam): Disrupt Decorum, Fast Forward.
Y2: moagem registra as cartas no turno (X.tt.mlL, c.mlT): filtro milledThisTurn e
    Count$ThisTurnEntered_Graveyard_from_Library_<v> / _from_Hand_ (descartes do turno): Welcome the Dead.
Y3: MoveCounter genérico (op moveCnt2): 2 alvos (de/para), Source$ ParentTarget ou Self pra alvo; Any/All/tipo, N ou tudo.
Y4: RemoveCounter Any/All + CounterNum$ All em alvo (lembra o total): Nexus Mentality.
Y5: PlayerCountPropertyYou$OpponentsAttackedThisTurn (xTT().opA anota quem suas criaturas atacaram): Fast Forward.
Y6: filtro attackedThisTurn (c.atT) e AddPhase com FollowedBy$ Main2: Own the Day.
Reaplicável. Uso: python3 -I patch_x1_49.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_48.py."""
import sys
P = [
 ("/*Y1a*/", "case 'Goad':return al?put({op:'goad',al},[]):nao('provocar');", "case 'Goad':{/*Y1a*/if(al)return put({op:'goad',al},[]);const m=String(d.Defined||'').match(/^Valid (.+)$/);if(m)return [{op:'goadV',v:m[1]}];return nao('provocar');}", 'troca'),
 ("/*Y1b*/", "case 'goad':xNoAlvo(", "case 'goadV':{/*Y1b*/const cx={eu:xUid(),src:it.k||'',sv:{}},L=fgTodos().filter(c=>{try{return fgValid(c,s.v,cx);}catch(er){return false;}});L.forEach(c=>xNoAlvo(c.k,'goad',0,ev,{u:xUid(),tn:(X.sala||{}).turno}));feito.push(L.length?L.length+' criatura'+(L.length>1?'s':'')+' provocada'+(L.length>1?'s':''):'nada pra provocar');break;}\n      case 'goad':xNoAlvo(", 'troca'),
 ("/*Y2a*/", "const c=e.bib.shift();e.cem.push(c);ml.push(c);}it.lemb=ml;}", "const c=e.bib.shift();e.cem.push(c);ml.push(c);c.mlT=(X.sala||{}).turno||0;}/*Y2a*/xTT().mlL=(xTT().mlL||[]).concat(ml);it.lemb=ml;}", 'troca'),
 ("/*Y2b*/", "  if(p==='ThisTurnEntered')return c.etT===", "  if(p==='milledThisTurn')/*Y2b*/return c.mlT!=null&&c.mlT===((X.sala||{}).turno||0);\n  if(p==='ThisTurnEntered')return c.etT===", 'troca'),
 ("/*Y2c*/", "  if(m=b.match(/^Count\\$ThisTurnEntered_Graveyard_from_Battlefield_(.+)$/)){", "  if(m=b.match(/^Count\\$ThisTurnEntered_Graveyard_from_(Library|Hand)_(.+)$/)){/*Y2c*/const v=m[2];if(/Opp|Remembered|Targeted|Triggered|Chosen/.test(v))return null;const v2=v.replace(/[.+](YouCtrl|YouOwn)\\b/g,'');if(m[1]==='Hand')return v2==='Card'?fgMods(xTT().dsc||0,md):null;if(!fgSpecOk(v2,ctx))return null;return fgMods((xTT().mlL||[]).filter(z=>{try{return fgValid(z,v2,ctx);}catch(er){return false;}}).length,md);}\n  if(m=b.match(/^Count\\$ThisTurnEntered_Graveyard_from_Battlefield_(.+)$/)){", 'troca'),
 ("/*Y3a*/", "return nao('ação MoveCounter');}", "/*Y3a*/{const ty=d.CounterType||'Any',nm=d.CounterNum||'1';if(al&&ty!=='EachNotOn'&&!d.ValidSource&&(/^\\d+$/.test(nm)||nm==='Any'||nm==='All')){const n=/^\\d+$/.test(nm)?+nm:0;if(d.TargetMin==='2'&&d.TargetMax==='2')return put({op:'moveCnt2',ty,n,par:1,al},[]);if(d.Source==='ParentTarget')return put({op:'moveCnt2',ty,n,de:'pai',al},[]);if(d.Source==='Self'||d.Defined==='Self'&&!d.Source)return put({op:'moveCnt2',ty,n,de:'self',al},[]);}}return nao('ação MoveCounter');}", 'troca'),
 ("/*Y3b*/", "case 'goadV':{", "case 'moveCnt2':{/*Y3b*/const src=s.par?t:s.de==='self'?it.k:String((it.al||[])[j-2]||''),dst=s.par?String((it.al||[])[j++]||''):t,sc=xAchaK(src),dc=xAchaK(dst);if(!sc||!dc||src===dst){feito.push('não moveu marcadores');break;}const sm=e.campo.includes(sc),dm=e.campo.includes(dc);let ks=[['P1P1',+sc.cnt||0],...(sm?Object.entries(sc.mk||{}):[])].filter(([k,v])=>+v>0);if(!/^(Any|All)$/.test(s.ty))ks=ks.filter(([k])=>k===s.ty);if(!ks.length){feito.push('sem marcadores pra mover');break;}if(s.n)ks=[[ks[0][0],Math.min(s.n,+ks[0][1])]];const tx=[];for(const [k,v0] of ks){const v=+v0;if(k==='P1P1'){if(sm)sc.cnt=(+sc.cnt||0)-v;else xNoAlvo(src,'cnt',-v,ev);if(dm)dc.cnt=(+dc.cnt||0)+v;else xNoAlvo(dst,'cnt',v,ev);}else{if(!dm)continue;sc.mk[k]=(+sc.mk[k]||0)-v;dc.mk=dc.mk||{};dc.mk[k]=(+dc.mk[k]||0)+v;}tx.push(v+' '+(k==='P1P1'?'+1/+1':k));}feito.push(tx.length?'moveu '+tx.join(', ')+' de '+sc.n+' pra '+dc.n:'não moveu marcadores');break;}\n      case 'goadV':{", 'troca'),
 ("/*Y4a*/", "case 'RemoveCounter':{", "case 'RemoveCounter':{/*Y4a*/if(al&&/^(Any|All)$/.test(d.CounterType||'')&&d.CounterNum==='All'&&!d.Defined&&!d.TgtZone){if(d.RememberAmount)ctx.__rn=1;return put({op:'rmcTudo',ra:d.RememberAmount?1:0,al},[]);}", 'troca'),
 ("/*Y4b*/", "case 'moveCnt2':{", "case 'rmcTudo':{/*Y4b*/const c=xAchaK(t);if(!c){feito.push('o alvo saiu');break;}let r=0;if(e.campo.includes(c)){r=(+c.cnt||0)+Object.values(c.mk||{}).reduce((a,v)=>a+(+v>0?+v:0),0);c.cnt=0;c.mk={};}else{r=+c.cnt||0;if(r)xNoAlvo(t,'cnt',-r,ev);}feito.push('tirou '+r+' marcador'+(r===1?'':'es')+' de '+c.n);if(s.ra)it.rn=r;break;}\n      case 'moveCnt2':{", 'troca'),
 ("/*Y5a*/", "if(T.t&&!X.__semGat)setTimeout(()=>xGatOpCast(p),200);}}return X.tt;}", "if(T.t&&!X.__semGat)setTimeout(()=>xGatOpCast(p),200);}/*Y5a*/for(const c of ((X.eu||{}).campo||[]))if(c.atk&&/^P:/.test(c.alv||'')){T.opA=T.opA||[];c.atT=T.t;if(!T.opA.includes(c.alv))T.opA.push(c.alv);}}return X.tt;}", 'troca'),
 ("/*Y5b*/", "  if(m=b.match(/^Count\\$ThisTurnEntered_Graveyard_from_(Library|Hand)_(.+)$/)){", "  if(b==='PlayerCountPropertyYou$OpponentsAttackedThisTurn')/*Y5b*/return fgMods((xTT().opA||[]).length,md);\n  if(m=b.match(/^Count\\$ThisTurnEntered_Graveyard_from_(Library|Hand)_(.+)$/)){", 'troca'),
 ("/*Y6a*/", "  if(p==='milledThisTurn')", "  if(p==='attackedThisTurn')/*Y6a*/return !!c.atk||c.atT===((X.sala||{}).turno||0)&&c.atT!=null;\n  if(p==='milledThisTurn')", 'troca'),
 ("/*Y6b*/", "case 'AddPhase':{if(d.ExtraPhase!=='Combat'||(d.AfterPhase&&d.AfterPhase!=='EndCombat')||Object.keys(d).some(k=>!/^(AB|DB|SP|Cost|ExtraPhase|AfterPhase|SpellDescription|StackDescription|SubAbility)$/", "case 'AddPhase':{/*Y6b*/if(d.ExtraPhase!=='Combat'||(d.AfterPhase&&d.AfterPhase!=='EndCombat')||(d.FollowedBy&&d.FollowedBy!=='Main2')||Object.keys(d).some(k=>!/^(AB|DB|SP|Cost|ExtraPhase|AfterPhase|FollowedBy|__cnd|SpellDescription|StackDescription|SubAbility)$/", 'troca'),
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
