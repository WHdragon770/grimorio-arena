#!/usr/bin/env python3
"""Lote 78 de 03/12/2026 do Claude do PC (Edigar) no X1.
MU1: PlayerCount(Opponents|Players)$(Lowest|Highest)LifeTotal (Ruthless Cullblade, Blood Baron, Feudkiller's Verdict...).
MU2: Count$StartingPlayer.A.B (Smites, Desert Cenote, Captivating Crossroads...): sorteio grava sala.ini0; resolve A se o controlador começou.
MU3: TargetedController$Counters.Poison (Corrupted Resolve, Anoint with Affliction, Bring the Ending): veneno de quem controla o alvo (permanente ou mágica na pilha).
MU4: alvo dentro de condição (se) agora é pedido ao conjurar (Anoint, Corrupted...); MU5: condição falsa ainda guarda o alvo pro passo seguinte.
MU6-MU8: Counter "Defined Targeted" em ramo + Branch anula/anula-a-menos-que-pague vira um anula só (Bring the Ending).
MU9: "Defined Targeted" + ConditionDefined Targeted (Anoint): o passo dentro da condição também usa o mesmo alvo.
Reaplicável, depois do patch_x1_77.py."""
import sys
P = [
 ("/*MU1*/", "/*V3*/  if(b==='PlayerCountPlayers$AttackersDeclared')",
  "/*MU1*/if(m=b.match(/^PlayerCount(Opponents|Players)\\$(Lowest|Highest)LifeTotal$/)){const T=[X.eu,...Object.values(X.ops||{})].filter(o=>o&&!o.morto),L=(m[1]==='Players'?T:T.filter(o=>o!==e)).map(o=>+o.vida||0);if(!L.length)return 0;return m[2]==='Lowest'?Math.min(...L):Math.max(...L);}/*V3*/  if(b==='PlayerCountPlayers$AttackersDeclared')"),
 ("/*MU2*/", "{const mm=v.match(/^Count\\$(Monarch|Initiative)\\.(\\d+)\\.(\\d+)$/);",
  "/*MU2*/{const mm=v.match(/^Count\\$StartingPlayer\\.(\\d+)\\.(\\d+)$/);if(mm)return {q:'ini0',a:+mm[1],b:+mm[2]};}{const mm=v.match(/^Count\\$(Monarch|Initiative)\\.(\\d+)\\.(\\d+)$/);"),
 ("/*MU2b*/", "xSala({vez:v,turno:1,fase:0,ini:v,cb:''",
  "xSala({vez:v,turno:1,fase:0,ini:v,ini0:v/*MU2b*/,cb:''"),
 ("/*MU2c*/", "v.q==='mon'?(((X.sala||{})[v.f==='Monarch'?'mon':'ini']||{}).u===me?v.a:v.b):",
  "v.q==='mon'?(((X.sala||{})[v.f==='Monarch'?'mon':'ini']||{}).u===me?v.a:v.b):/*MU2c*/v.q==='ini0'?((((X.sala||{}).ini0)||(typeof (X.sala||{}).ini==='string'?X.sala.ini:''))===me?v.a:v.b):v.q==='tcVen'?(()=>{const t=(it.al||[]).find(a=>a&&!/^P:/.test(a));if(!t)return 0;const u=String(t).startsWith('S:')?((((X.sala||{}).pilha||[]).find(p=>'S:'+p.id===t)||{}).de||''):(X.eu.campo.some(c=>c.k===t)?xUid():xDonoK(t));if(!u)return 0;return u===xUid()?(X.eu.ven||0):(((X.ops||{})[u]||{}).ven||0);})():"),
 ("/*MU3*/", "if(m=base.match(/^TargetedPlayer\\$CardsIn(Hand|Library|Graveyard)$/))",
  "/*MU3*/if(base==='TargetedController$Counters.Poison'){if(fgMods(1,mods)==null){fgAv('conta do Forge ainda não lida: '+v);return null;}return {q:'tcVen',md:mods};}if(m=base.match(/^TargetedPlayer\\$CardsIn(Hand|Library|Graveyard)$/))"),
 ("/*MU4*/", "st=st.flatMap(s=>(s.op==='pagaOu'||s.op==='sacOu')&&Array.isArray(s.st)?[s,...s.st]:[s]);",
  "/*MU4*/{const fl=s=>(s.op==='pagaOu'||s.op==='sacOu'||s.op==='se')&&Array.isArray(s.st)?[s,...s.st.flatMap(fl)]:[s];st=st.flatMap(fl);}"),
 ("/*MU5*/", "if(ok)st.splice(si+1,0,...s.st);else for(const q of s.st)if(xPrecisaAlvo(q))j++;continue;}",
  "if(ok)st.splice(si+1,0,...s.st);else for(const q of s.st)if(xPrecisaAlvo(q)){/*MU5*/const t0=(it.al||[])[j];if(t0&&!String(t0).startsWith('M#'))ult=t0;j++;}continue;}"),
 ("/*MU6*/", "case 'Counter':if(d.Defined==='TriggeredSpellAbility'",
  "case 'Counter':/*MU6*/if(d.__m&&!d.TargetType&&!d.ValidTgts&&!d.SubAbility)return [{op:'anula',al:'spell'}];if(d.Defined==='TriggeredSpellAbility'"),
 ("/*MU7*/", "if(T.concat(F).some(o=>o.op==='nao'))return T.concat(F).filter(o=>o.op==='nao');return [...(al?[{op:'alvoB',al,v:d.ValidTgts}]:[]),",
  "if(T.concat(F).some(o=>o.op==='nao'))return T.concat(F).filter(o=>o.op==='nao');/*MU7*/if(d.TargetType==='Spell'&&T.length===1&&F.length===1&&T[0].op==='anula'&&F[0].op==='anula'&&!!T[0].pz!==!!F[0].pz){const P=T[0].pz?T[0]:F[0],N=T[0].pz?F[0]:T[0];return [Object.assign({},N,{al:'spell',vs:d.ValidTgts&&d.ValidTgts!=='Card'?d.ValidTgts:'',pz:P.pz,pzSe:{q:v,cmp:T[0].pz?m[1]+m[2]:NG[m[1]]+m[2]}})];}return [...(al?[{op:'alvoB',al,v:d.ValidTgts}]:[]),"),
 ("/*MU8*/", "if(s.pz){p.pz=Object.assign({nm:it.nm},s.pz",
  "if(s.pz&&!(s.pzSe&&!fgCmp(rv(s.pzSe.q),s.pzSe.cmp))/*MU8*/){p.pz=Object.assign({nm:it.nm},s.pz"),
 ("/*MU9*/", "for(const o of r)if(o.op!=='nao'&&!o.al)o.mesmo=1;return r;}",
  "/*MU9*/{const mk=o=>{if(o.op==='nao'||o.al)return;o.mesmo=1;if(o.op==='se'&&o.d==='alvo'&&Array.isArray(o.st))o.st.forEach(mk);};r.forEach(mk);}return r;}"),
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
