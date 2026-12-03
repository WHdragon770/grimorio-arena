#!/usr/bin/env python3
"""Lote 12 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
AA1: RepeatEach de oponentes (Opponent / Player.Opponent / Opponent.LostLifeThisTurn) + ChooseCard maior poder ou maior VM + SacrificeAll ou volta pra mão (Papalymo Totolymo, Summon: Valefor).
AA2: Decimate, cada oponente sacrifica um décimo das criaturas arredondado pra cima (Legate Lanius).
AA3: xSacr aceita pv (só quem perdeu vida no turno), dec (fração) e mao (devolve em vez de sacrificar).
AA4: xSobe marca e.pvT = turno em que a vida caiu.
AB1: Play do próprio cemitério com qualquer tipo + cmcLE/LT/EQ (Goblin Dark-Dwellers, Horde of Notions; sem ReplaceGraveyard não exila).
AC1: oferta tentadora (RepeatOptionalForEachPlayer de oponentes): oponentes recusam, o bônus "pra cada um que aceitar" fica 0 (Tempt with Vengeance, Tempt with Bunnies).
AD1-6: Effect "até seu próximo turno" com estáticas de regra (RaiseCost, MustAttack, CantAttackUnless...) vira objeto e.efT lido por fgEst e fgReduz; some no próximo turno do dono (Kardur, The Akroan War, Elspeth Conquers Death, Summon: Yojimbo).
AE: EachDamage só das criaturas viradas (The Akroan War cap 3). AF1: GainControl LoseControl$ LeavesPlay sozinho = enquanto a fonte ficar no campo.
Reaplicável. Uso: python3 -I patch_x1_51.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_50.py."""
import sys
P = [
 ("/*AA1*/", "/* regra geral: cada jogador escolhe N das suas pra ficar", "/*AA1*/{const m0=String(sb.d.Choices||'').match(/^Creature\\.(greatestPowerControlledByRemembered|greatestCMC_CreatureControlledByRemembered)$/),cl0=nx.d&&nx.d.SubAbility?fgPP((ctx.sv||{})[nx.d.SubAbility]||''):null;if(/^(Player\\.Opponent|Opponent|Opponent\\.LostLifeThisTurn)$/.test(d.RepeatPlayers||'')&&!d.StartingWith&&sb.api==='ChooseCard'&&/^(Remembered|Player\\.IsRemembered)$/.test(sb.d.Defined||'')&&!sb.d.SubAbility&&m0&&((nx.api==='SacrificeAll'&&nx.d.ValidCards==='Card.IsRemembered')||(nx.api==='ChangeZone'&&nx.d.Origin==='Battlefield'&&nx.d.Destination==='Hand'&&nx.d.Defined==='Remembered'))&&(!cl0||(cl0.api==='Cleanup'&&!cl0.d.SubAbility))){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility,nx.d.SubAbility].filter(Boolean);return [{op:'sacr',n:1,tipo:'creature',quem:'each opponent',maior:/CMC/.test(m0[1])?'mv':'pow',pv:/LostLife/.test(d.RepeatPlayers)?1:0,mao:nx.api==='ChangeZone'?1:0}];}}/* regra geral: cada jogador escolhe N das suas pra ficar"),
 ("/*AA2*/", "const rpT={Player:'todos',Opponent:'op','Player.Opponent':'op'}[d.RepeatPlayers||''];", "/*AA2*/{const s1=fgPP((ctx.sv||{})[d.RepeatSubAbility]||'');if(/^(Opponent|Player\\.Opponent)$/.test(d.RepeatPlayers||'')&&s1.api==='Sacrifice'&&/^(Remembered|Player\\.IsRemembered)$/.test(s1.d.Defined||'')&&s1.d.SacValid==='Creature'&&!s1.d.SubAbility&&!d.SubAbility&&/^Count\\$Valid Creature\\.RememberedPlayerCtrl\\/DivideEvenlyUp\\.10$/.test(String((ctx.sv||{})[s1.d.Amount]||'').trim()))return [{op:'sacr',n:1,tipo:'creature',quem:'each opponent',dec:10}];}const rpT={Player:'todos',Opponent:'op','Player.Opponent':'op'}[d.RepeatPlayers||''];"),
 ("/*AA3a*/", "maior:s.maior||'',descSe:s.descSe||0,rsp}", "maior:s.maior||'',descSe:s.descSe||0,rsp,pv:s.pv||0,dec:s.dec||0,mao:s.mao||0/*AA3a*/}"),
 ("/*AA3b*/", "function xSacr(v){const e=X.eu,ok=", "function xSacr(v){const e=X.eu;/*AA3b*/if(v.pv&&e.pvT!==((X.sala||{}).turno||0)){xLog(`${v.nm}: você não perdeu vida neste turno, nada acontece`);return [];}if(v.dec)v.n=Math.ceil(e.campo.filter(c=>xCri(c)).length/v.dec);const ok="),
 ("/*AA3c*/", "xLog(`sacrificou ${c.n} (${v.nm})`);cs0.push({n:c.n,k:c.k});xMorre(c);", "/*AA3c*/xLog(`${v.mao?'devolveu pra mão':'sacrificou'} ${c.n} (${v.nm})`);cs0.push({n:c.n,k:c.k});if(v.mao)xSai(c,'mao');else xMorre(c);"),
 ("/*AA4*/", "xVidaT(X.eu);const e=X.eu;if(!e||!X.cod)return;", "xVidaT(X.eu);const e=X.eu;if(!e||!X.cod)return;/*AA4*/{const tu=(X.sala||{}).turno||0;if(typeof e.__vU==='number'&&e.vida<e.__vU)e.pvT=tu;e.__vU=e.vida;}"),
 ("/*AB1*/", "if(d.TgtZone==='Graveyard'&&d.WithoutManaCost==='True'&&/*O2*/", "/*AB1*/if(d.TgtZone==='Graveyard'&&d.WithoutManaCost==='True'&&!d.SubAbility&&(!d.ValidSA||d.ValidSA==='Spell')&&(!d.ReplaceGraveyard||d.ReplaceGraveyard==='Exile')&&!d.ManaConversion){const ps=String(d.ValidTgts||'').split(',');if(ps.every(p=>/^[A-Z][a-z]+\\.You(Ctrl|Own)(\\+cmc(LE|LT|EQ)\\d+)?$/.test(p))){const v=ps.map(p=>p.replace(/\\.You(?:Ctrl|Own)(\\+)?/,(a,b)=>b?'.':'')).join(',');if(fgSpecOk(v,ctx))return [{op:'cemJoga',v,nx:d.ReplaceGraveyard?0:1,opc:d.Optional==='True'?1:0}];}}if(d.TgtZone==='Graveyard'&&d.WithoutManaCost==='True'&&/*O2*/"),
 ("/*AB2*/", "if(c)await xGratis(c,'cem',1,it.nm);},300);", "if(c)await xGratis(c,'cem',s.nx/*AB2*/?0:1,it.nm);},300);"),
 ("/*AC1*/", "/*AA2*/{const s1=", "/*AC1*/if(d.RepeatOptionalForEachPlayer==='True'&&/^(Player\\.Opponent|Opponent)$/.test(d.RepeatPlayers||'')){const pl=[];let k=d.SubAbility;for(let i=0;k&&i<12;i++){pl.push(k);k=fgPP((ctx.sv||{})[k]||'').d?.SubAbility;}ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),...pl];return [{op:'info',tx:'oferta tentadora: nenhum oponente aceitou'}];}/*AA2*/{const s1="),
 ("/*AD1*/", "case 'Effect':{if(api==='Effect'&&!d.Duration&&!d.Triggers", "case 'Effect':{/*AD1*/if(d.Duration==='UntilYourNextTurn'&&d.StaticAbilities&&Object.keys(d).every(k=>/^(DB|SP|Duration|StaticAbilities|SpellDescription|StackDescription|SubAbility|AILogic|Name|Image)$/.test(k))){const ls=String(d.StaticAbilities).split(',').map(k=>String((ctx.sv||{})[k.trim()]||(k.trim()==='MustAttack'&&/creatures your opponents control attack each combat if able/i.test(d.SpellDescription||'')?'Mode$ MustAttack | ValidCreature$ Creature.OppCtrl | Description$ '+d.SpellDescription:'')));if(ls.every(l=>/^Mode\\$ (RaiseCost|ReduceCost|MustAttack|CantAttackUnless|CantAttack|CantBlock|CantBeCast|CantBeActivated|CantTarget) /.test(l)&&!/Remembered|Imprinted|Targeted|Chosen|Triggered|EFFECTSOURCE|Self\\b/.test(l.replace(/Description\\$.*$/,''))))return [{op:'efT',S:ls,sv:ctx.sv||{},tx:String(d.SpellDescription||(ls[0].match(/Description\\$ (.*)$/)||[])[1]||'efeito').slice(0,160)}];}if(api==='Effect'&&!d.Duration&&!d.Triggers"),
 ("/*AD2*/", "case 'info':feito.push(s.tx);break;", "case 'efT':{/*AD2*/const tu=(X.sala||{}).turno||0;e.efT=(e.efT||[]).concat([{n:it.nm,k:'ef'+Math.random().toString(36).slice(2,8),S:s.S,sv:s.sv,t0:tu}]);feito.push('até seu próximo turno: '+s.tx);break;}case 'info':feito.push(s.tx);break;"),
 ("/*AD3*/", "  for(const [cp,u] of fgCampos())for(const q of cp){if(q.fd||q.ph)continue;const st=fgDe(q);if(st&&st.S)ver(q,u,st,0);}", "  for(const [cp,u] of fgCampos())for(const q of cp){if(q.fd||q.ph)continue;const st=fgDe(q);if(st&&st.S)ver(q,u,st,0);}/*AD3*/for(const [u,f] of fgEfs())ver({k:f.k,n:f.n},u,{S:f.S,sv:f.sv},0);"),
 ("/*AD4*/", "  for(const [cp,u] of fgCampos())for(const q of cp){const st=fgDe(q);if(st&&q!==c)ver(st,u,q,0);}", "  for(const [cp,u] of fgCampos())for(const q of cp){const st=fgDe(q);if(st&&q!==c)ver(st,u,q,0);}/*AD4*/for(const [u,f] of fgEfs())ver({S:f.S,sv:f.sv},u,{k:f.k,n:f.n},0);"),
 ("/*AD5*/", "const fgCampos=()=>", "/*AD5*/function fgEfs(){const L=[],s=X.sala||{},ad=(p,u)=>{for(const f of (p&&p.efT)||[]){if(s.vez===u&&(s.turno||0)>f.t0)continue;L.push([u,f]);}};ad(X.eu,xUid());for(const u in X.ops||{})ad(X.ops[u],u);return L;}\nconst fgCampos=()=>"),
 ("/*AD6*/", "/*AA4*/{", "/*AA4*//*AD6*/if(e.efT&&e.efT.length){const s=X.sala||{};e.efT=e.efT.filter(f=>!(s.vez===xUid()&&(s.turno||0)>f.t0));}{"),
 ("/*AE1*/", "if(d.ValidCards==='Creature'&&d.EachToItself==='True'&&d.NumDmg==='Count$CardPower')return [{op:'autoDano'}];", "if(/^Creature(\\.tapped)?$/.test(d.ValidCards||'')&&d.EachToItself==='True'&&d.NumDmg==='Count$CardPower')return [{op:'autoDano',tp:/tapped/.test(d.ValidCards)?1:0/*AE1*/}];"),
 ("/*AE2*/", "case 'autoDano':{for(const c of e.campo.slice())if(xCri(c)){", "case 'autoDano':{for(const c of e.campo.slice())if(xCri(c)&&(!s.tp||c.tap)/*AE2*/){"),
 ("/*AE3*/", "ev({op:'autoDano'},'*');feito.push('cada criatura causou", "ev({op:'autoDano',tp:s.tp||0},'*');feito.push((s.tp?'cada criatura virada':'cada criatura')/*AE3*/+' causou"),
 ("/*AE4*/", "else if(v.op==='autoDano'){for(const c of e.campo.slice())if(xCri(c)){", "else if(v.op==='autoDano'){for(const c of e.campo.slice())if(xCri(c)&&(!v.tp||c.tap)/*AE4*/){"),
 ("/*AF1*/", "!/^LeavesPlay,LoseControl$/.test(lc))return nao('duração do controle')", "!/^LeavesPlay(,LoseControl)?$/.test(lc)/*AF1*/)return nao('duração do controle')"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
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
