#!/usr/bin/env python3
"""Lote de 30/11/2026 do Claude do Deck no motor X1 (grimorio-arena): bugs achados no mesão dos 4 decks do Edigar.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_30.py ARQUIVO.html"""
import sys
P = []

# ---------- M1. Gatilho com condição de vida (LifeTotal$ You | LifeAmount$ GE50) ----------
# Test of Endurance, Felidar Sovereign, Near-Death Experience, Rune-Tail, Second Chance...: antes o motor ignorava a condição e Test of Endurance ganhava com 3 de vida.
P.append(("v.q==='vidaEu'", "let n=v.q==='vvT'?", "let n=v.q==='vidaEu'?(X.eu.vida||0):v.q==='vvT'?", 'troca'))
P.append(("function fgTrigVida(", "function fgEfeitos(",
"""/* M1: gatilho com "if you have N or more/less life": confere na resolução (op se) */
function fgTrigVida(p,r){const g=p.trig||{};if(p.tipo!=='T'||g.LifeTotal==null||r.some(o=>o.op==='nao'))return r;const c=String(g.LifeAmount||'');
  if(g.LifeTotal!=='You'||!/^(GE|GT|LE|LT|EQ|NE)\\d+$/.test(c))return [{op:'nao',d:'condição de vida do gatilho ('+g.LifeTotal+' '+c+')'}];
  return [{op:'se',d:'n',q:{q:'vidaEu'},cmp:c,st:r}];}
""", 'antes'))
P.append(("M.flatMap(p=>fgTrigVida(p,", "if(M.length){const ctx={eu:xUid(),src:k||'',sv:s.sv||{}};return M.flatMap(p=>fgCadeia(p.d,p.api,ctx));}",
"if(M.length){const ctx={eu:xUid(),src:k||'',sv:s.sv||{}};return M.flatMap(p=>fgTrigVida(p,fgCadeia(p.d,p.api,ctx)));}", 'troca'))

# ---------- M2. Mágica com custo adicional "sacrifique um(a) ..." ----------
# Kazuul's Fury, Fling, Thud, Village Rites, Deadly Dispute, Bone Splinters, Altar's Reap...: antes conjurava sem sacrificar e o dano "igual ao poder da sacrificada" dava 0.
P.append(("/* M2 sacrifício como custo de mágica */", "for(const k of ks){const ix=e.mao.findIndex(q=>q.k===k);if(ix>=0){const d=e.mao.splice(ix,1)[0];e.cem.push(xReset(d));xLog(`descartou ${d.n} (custo de ${c.n})`);}}xDescartou(ks.length);}}",
"""
  /* M2 sacrifício como custo de mágica */{const ad=i.tx.match(/As an additional cost to cast this spell, sacrifice (a|an|one|two|three) ([a-z]+(?: or (?:an? )?[a-z]+)*)\\./i);if(ad){const n=xN(ad[1]),f=ad[2].replace(/\\b(an?) /g,''),L=e.campo.filter(q=>xFiltro(f,q));if(L.length<n)return xAv(`${c.n}: precisa sacrificar ${n} ${f} como custo.`);
    let ks=null;if(XBOT){const pw=/sacrificed (?:creature|permanent|artifact)'s power/i.test(i.tx),vl=q=>(q.tok?0:10)+xMVc(q)+(q.cmd?99:0);ks=L.slice().sort((a,b)=>pw?((xPT(b).p||0)-(xPT(a).p||0))||((a.cmd?1:0)-(b.cmd?1:0)):vl(a)-vl(b)).slice(0,n).map(q=>q.k);}
    else ks=await xMarca(`${c.n}: sacrifique ${n} ${f} (custo adicional)`,L.map(q=>({k:q.k,rot:xNomeF(q)})),n,n);if(!ks||!e[z].includes(c))return;
    for(const k of ks){const y=e.campo.find(q=>q.k===k);if(!y)continue;xt.scA=xTc(y);xLog(`sacrificou ${y.n} (custo de ${c.n})`);xMorre(y);}}}""", 'depois'))
P.append(("...(xt.scA?{sc:xt.scA}:{})", "xEmpilha(Object.assign({id:xId(),de:xUid(),tipo:'mag',c,an:alvo,al,x,nm:c.n,img:c.img||'',ss:",
"xEmpilha(Object.assign({id:xId(),de:xUid(),tipo:'mag',c,an:alvo,al,x,nm:c.n,img:c.img||'',...(xt.scA?{sc:xt.scA}:{}),...(xt.dsNL?{dsNL:1}:{}),ss:", 'troca'))

# ---------- M3. Contas "Count$Valid <filtro>$GreatestCardPower" e cia ----------
# Return of the Wildspeaker e mais de 200 scripts: antes "Count$Valid X$GreatestCardPower" caía no "Count$Valid X" e contava QUANTAS cartas em vez do maior poder.
P.append(("/* M3 Count$Valid com sufixo */", "if(m=base.match(/^Count\\$Valid (.+)$/))n=fgTodos()",
"""/* M3 Count$Valid com sufixo */if(m=base.match(/^Count\\$Valid(Graveyard|Hand)? (.+?)\\$([A-Za-z]+)$/)){const L=(m[1]==='Graveyard'?((X.eu||{}).cem||[]):m[1]==='Hand'?((X.eu||{}).mao||[]):fgTodos()).filter(c=>{try{return fgValid(c,m[2],ctx);}catch(er){return false;}});
    const P=c=>{try{return +xPT(c).p||0;}catch(er){return 0;}},T=c=>{try{return +xPT(c).t||0;}catch(er){return 0;}};
    const F={GreatestCardPower:()=>Math.max(0,...L.map(P)),GreatestCardToughness:()=>Math.max(0,...L.map(T)),GreatestCardManaCost:()=>Math.max(0,...L.map(xMVc)),LeastCardPower:()=>L.length?Math.min(...L.map(P)):0,
      CardPower:()=>L.reduce((a,c)=>a+P(c),0),CardToughness:()=>L.reduce((a,c)=>a+T(c),0),CardManaCost:()=>L.reduce((a,c)=>a+xMVc(c),0),CardTypes:()=>new Set(L.flatMap(c=>String(xInfo(c).tipo||'').replace(/Tribal/g,'Kindred').match(/\b(Artifact|Battle|Creature|Enchantment|Instant|Kindred|Land|Planeswalker|Sorcery)\b/g)||[])).size,CardTypesPermanent:()=>new Set(L.flatMap(c=>String(xInfo(c).tipo||'').match(/\b(Artifact|Battle|Creature|Enchantment|Land|Planeswalker)\b/g)||[])).size,CreatureType:()=>new Set(L.flatMap(c=>xSubCri(c).filter(x=>x!=='*'))).size,DifferentColorPair:()=>new Set(L.map(c=>[...new Set(String(xInfo(c).custo||'').match(/[WUBRG]/g)||[])].sort().join('')).filter(x=>x.length===2)).size,Colors:()=>new Set(L.flatMap(c=>String(xInfo(c).custo||'').match(/[WUBRG]/g)||[])).size,DifferentCardNames:()=>new Set(L.map(c=>c.n)).size,DifferentCardPower:()=>new Set(L.map(P)).size,DifferentCardManaCost:()=>new Set(L.map(xMVc)).size}[m[3]];
    if(!F){fgAv('conta do Forge ainda não lida: '+v);return null;}n=F();}
  else """, 'antes'))

# ---------- M4. Dobrar a vida do jogador alvo (SetLife TargetedPlayer$LifeTotal/Twice) ----------
# Beacon of Immortality, Boon Reflection-like: antes "o jogo ainda não faz".
P.append(("op:'vidaDobra'", "case 'SetLife':{const n=N('LifeAmount');",
"case 'SetLife':{if(String((ctx.sv||{})[d.LifeAmount]||'').trim()==='TargetedPlayer$LifeTotal/Twice'&&(al==='target player'||al==='target opponent'))return [{op:'vidaDobra',al}];const n=N('LifeAmount');", 'troca'))
P.append(("case 'vidaDobra':", "case 'vidaFixa':{",
"""case 'vidaDobra':{const u=String(t||'').startsWith('P:')?String(t).slice(2):me;if(u===me){const g=Math.max(0,e.vida);e.vida+=g;feito.push(`sua vida dobrou (${e.vida})`);}else{const v=Math.max(0,((X.ops||{})[u]||{}).vida||0);ev({op:'vida',d:v},u);feito.push(`a vida de ${xNomeU(u)} dobrou`);}break;}
       """, 'antes'))

# ---------- M5. Bot: só anula o que o contra-feitiço pode mirar ----------
# Antes o bot gastava Essence Scatter em encantamento e Negate em criatura (o motor recusava e a carta ia embora).
P.append(("const anulaOk=", "const tem=(c,op)=>ops(xInfo(c).tx,c.n).includes(op);",
"""
  const anulaOk=(c,top)=>{try{const a=(xEfeitos(xInfo(c).tx,c.n)||[]).find(o=>o.op==='anula');return !a||!a.vs||!top.c||fgValid(top.c,a.vs,{eu:xUid(),src:'',sv:{}});}catch(er){return true;}};""", 'depois'))
P.append(("tem(c,'anula')&&anulaOk(c,top)", "if(doi&&top.tipo==='mag')for(const [z,c] of mao())if(inst(c)&&tem(c,'anula')&&pode(e,c,z)",
"if(doi&&top.tipo==='mag')for(const [z,c] of mao())if(inst(c)&&tem(c,'anula')&&anulaOk(c,top)&&pode(e,c,z)", 'troca'))

# ---------- M6. Bot: alvo de gatilho conforme o efeito (ruim mira oponente) ----------
# Antes o gatilho "ao conjurar" do Ulamog (destrua permanente alvo) destruía terreno do próprio bot.
P.append(("X.__bs=1;try{await xConjura", "try{await xConjura(z,c.k);}finally{mal=0;pref='';stAlvo='';dmgN=0;}",
"""X.__bs=1;try{await xConjura(z,c.k);}finally{X.__bs=0;mal=0;pref='';stAlvo='';dmgN=0;}""", 'troca'))
P.append(("const pa0=xPedeAlvos", "const anulaOk=",
"""const pa0=xPedeAlvos;xPedeAlvos=async(st,nome,k)=>{if(X.__bs||mal)return pa0(st,nome,k);const m0=mal,d0=dmgN;mal=(st||[]).some(s=>s&&MAL.has(s.op))?1:0;const dn=(st||[]).find(s=>s&&s.op==='dano'&&typeof s.n==='number');dmgN=dn?dn.n:0;try{return await pa0(st,nome,k);}finally{mal=m0;dmgN=d0;}};
  """, 'antes'))

# ---------- D1. Conta de masmorras completas (DungeonsCompleted$Amount) ----------
# Rilsa Rael, Safana, Imoen, Dungeon Delver, Ravenloft Adventurer...: antes "conta do Forge ainda não lida".
P.append(("base==='DungeonsCompleted$Amount'", "/* M3 Count$Valid com sufixo */",
"if(base==='DungeonsCompleted$Amount')n=(X.eu&&X.eu.dgOk)||0;else ", 'antes'))

# ---------- D2. "O dono embaralha o cemitério no grimório" (Defined TriggeredCardOwner/Controller) ----------
# Kozilek, Butcher of Truth, Ulamog, the Infinite Gyre, Emrakul e cia: antes "ChangeZoneAll (de quem)".
P.append(("d.Defined==='TriggeredCardOwner'||d.Defined==='TriggeredCardController'", "else if(d.Defined==='You'||/\\.(YouCtrl|YouOwn)\\b/.test(v))quem='eu';",
"else if(d.Defined==='You'||d.Defined==='TriggeredCardOwner'||d.Defined==='TriggeredCardController'||/\\.(YouCtrl|YouOwn)\\b/.test(v))quem='eu';", 'troca'))

# ---------- D3. Cartas especiais lidas inteiras (antes do switch do fgPasso0) ----------
# Torment of Hailfire, Valakut Awakening, Field of Ruin, Corpse Augur, Vizkopa Guildmage, Elixir of Immortality.
P.append(("/* D3 especiais */", "\n  switch(api){\n    case 'Repeat':{",
r"""
  /* D3 especiais */{const SV=ctx.sv||{},pp=x=>fgPP(SV[x]||''),pula=(...a)=>{ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),...a.filter(Boolean)];};
    if(api==='Repeat'&&d.RepeatSubAbility&&String(SV[d.MaxRepeat]||'').trim()==='Count$xPaid'){const g=pp(d.RepeatSubAbility);if(g.api==='GenericChoice'&&g.d.Defined==='Opponent'&&/SacNonland/.test(g.d.Choices||'')&&/Discard/.test(g.d.Choices||''))return [{op:'hailfire',n:'X'}];}
    if(api==='ChangeZone'&&d.Origin==='Hand'&&d.Destination==='Library'&&d.LibraryPosition==='-1'&&d.RememberChanged&&String(SV[d.ChangeNum]||'').trim()==='Count$ValidHand Card.YouOwn'){const dr=pp(d.SubAbility);if(dr.api==='Draw'&&String(SV[dr.d.NumCards]||'').trim()==='Count$RememberedSize/Plus.1'){pula(d.SubAbility,dr.d.SubAbility);return [{op:'valakut'}];}}
    if(api==='ChangeZone'&&d.Origin==='Library'&&d.Destination==='Battlefield'&&d.DefinedPlayer==='Player'&&d.ChangeType==='Land.Basic'&&!d.ChangeNum&&!d.SubAbility)return [{op:'buscaTodos',n:1,tap:d.Tapped==='True'?1:0}];
    if(api==='Draw'&&d.ValidTgts==='Player'&&String(SV[d.NumCards]||'').trim()==='TargetedPlayer$ValidGraveyard Creature.YouOwn'){const ll=pp(d.SubAbility);if(ll.api==='LoseLife'&&ll.d.LifeAmount===d.NumCards){pula(d.SubAbility);return [{op:'augur'}];}}
    if(api==='Effect'&&d.Triggers&&!d.StaticAbilities&&!d.SubAbility){const tg=fgPP(SV[d.Triggers]||'');const ex=pp(tg.d.Execute);if(tg.d.Mode==='LifeGained'&&tg.d.ValidPlayer==='You'&&ex.api==='LoseLife'&&ex.d.Defined==='Player.Opponent'&&String(SV[ex.d.LifeAmount]||'').trim()==='TriggerCount$LifeAmount')return [{op:'vizkopa'}];}
    if(api==='ChangeZone'&&d.Origin==='Battlefield'&&d.Destination==='Library'&&d.Defined==='Self'&&d.SubAbility){const g2=pp(d.SubAbility),s3=g2.d&&pp(g2.d.SubAbility);if(g2.api==='ChangeZoneAll'&&g2.d.Origin==='Graveyard'&&g2.d.Destination==='Library'&&/^Card(\.YouCtrl|\.YouOwn)?$/.test(g2.d.ChangeType||'')&&s3&&s3.api==='Shuffle'){pula(d.SubAbility,g2.d.SubAbility,s3.d.SubAbility);return [{op:'elixir'}];}}}
""", 'antes'))

# executores das especiais (antes do case 'vidaDobra' do M4)
P.append(("case 'hailfire':", "case 'vidaDobra':",
r"""case 'hailfire':{const q=Math.max(0,+n||0);const us=xOpsL().filter(u=>!xMorto(X.ops[u]));us.forEach(u=>ev({op:'hailfire',n:q,nm:it.nm},u));feito.push(`cada oponente: ${q}x perde 3 de vida a menos que sacrifique uma permanente não-terreno ou descarte`);break;}
       case 'valakut':{const L=e.mao.slice();setTimeout(async()=>{let ks=[];if(XBOT){const ter=e.campo.filter(q=>xInfo(q).land).length;ks=L.filter(q=>xInfo(q).land&&ter>=5).map(q=>q.k);}else{const r=await xMarca(`${it.nm}: escolha as cartas da mão pra pôr no fundo do grimório (compra essa quantidade + 1)`,L.map(q=>({k:q.k,rot:q.n})),0,L.length);ks=r||[];}
         const P0=e.mao.filter(q=>ks.includes(q.k));P0.forEach(q=>{e.mao.splice(e.mao.indexOf(q),1);e.bib.push(q);});for(let z=0;z<P0.length+1&&e.bib.length;z++)xCmp1(e);xLog(`${it.nm}: pôs ${P0.length} no fundo do grimório e comprou ${P0.length+1}`);xSobe();xPintaEu();},300);feito.push('põe cartas da mão no fundo e compra');break;}
       case 'buscaTodos':{xOpsL().filter(u=>!xMorto(X.ops[u])).forEach(u=>ev({op:'buscaB',n:s.n||1,dest:'campo',tap:s.tap||0,nm:it.nm},u));setTimeout(()=>xFazDepois([{op:'busca',n:s.n||1,dest:'campo',tap:s.tap||0}],{nm:it.nm,k:'',al:[],tc:{},sc:{}}),350);feito.push('cada jogador busca um terreno básico');break;}
       case 'augur':{const cs=u=>(u===me?e.cem:(((X.ops||{})[u]||{}).cem||[])).filter(q=>/Creature/.test(xInfo(q).tipo||'')).length;const L=[me,...xOpsL()].map(u=>({u,q:cs(u)}));
         setTimeout(async()=>{let u=null;if(XBOT){u=(L.filter(x=>x.q<e.vida-3).sort((a,b)=>b.q-a.q)[0]||{u:me}).u;}else{const k=await xEscolhe(`${it.nm}: escolha o jogador (você compra e perde 1 por criatura no cemitério dele)`,L.map(x=>({jog:x.u,nome:(x.u===me?'Você':xNomeU(x.u))+' ('+x.q+')'})));u=k?String(k).replace(/^P:/,''):me;}
           const q=cs(u);for(let z=0;z<q&&e.bib.length;z++)xCmp1(e);e.vida-=q;xLog(`${it.nm}: ${q} criatura(s) no cemitério de ${u===me?'você':xNomeU(u)}; comprou ${q} e perdeu ${q} de vida`);xSobe();xPintaEu();},300);feito.push('compra e perde vida pelas criaturas no cemitério de um jogador');break;}
       case 'vizkopa':{e.vizT=(X.sala||{}).turno||0;feito.push('neste turno, quando você ganhar vida, cada oponente perde o mesmo tanto');break;}
       case 'elixir':{const c=e.campo.find(q=>q.k===it.k);if(c){e.campo.splice(e.campo.indexOf(c),1);if(!c.tok)e.bib.push(xReset(c));}const nc=e.cem.length;e.bib.push(...e.cem.splice(0).map(xReset));xEmb(e.bib);feito.push(`${c?c.n+' e ':''}${nc} carta(s) do cemitério voltaram pro grimório, embaralhado`);break;}
       """, 'antes'))

# lado de quem recebe o Torment of Hailfire
P.append(("v.op==='hailfire'", "\n  else if(v.op==='fazPra'){",
r"""
  else if(v.op==='hailfire'){const n=v.n||0;let vida=0;if(!XBOT&&n){const r=parseInt(prompt(`${v.nm} de ${xNomeU(v.de)}: ${n} vez(es) você perde 3 de vida a menos que descarte ou sacrifique uma permanente não-terreno. Quantas vezes você prefere PERDER 3 DE VIDA? (0 a ${n}; o resto descarta/sacrifica o que vale menos)`,'0'),10);vida=isNaN(r)?0:Math.max(0,Math.min(n,r));}
    const val=c=>(c.tok?0:10)+xMVc(c)+(c.cmd?99:0),feito=[];for(let z=0;z<n;z++){if(z<vida||(XBOT&&e.vida>3*(n-z)+15)){e.vida-=3;feito.push('-3 vida');continue;}
      if(e.mao.length){e.mao.sort((a,b)=>(xInfo(b).land?1:0)-(xInfo(a).land?1:0)||xMVc(a)-xMVc(b));const c=e.mao.shift();e.cem.push(xReset(c));xDescartou(1);feito.push('descartou '+c.n);continue;}
      const P=e.campo.filter(c=>!xInfo(c).land).sort((a,b)=>val(a)-val(b));if(P.length){xMorre(P[0]);feito.push('sacrificou '+P[0].n);continue;}e.vida-=3;feito.push('-3 vida');}
    xLog(`${v.nm} de ${xNomeU(v.de)}: ${feito.join(', ')||'nada'}`);xVarre();xSobe();xPintaEu();}""", 'antes'))

# Vizkopa: ganho de vida drena os oponentes no turno marcado
P.append(("X.eu.vizT===", "function xGanhouVida(n){",
"function xGanhouVida(n){if(X.eu&&X.eu.vizT===((X.sala||{}).turno||0)&&n>0){const us=xOpsL().filter(u=>!xMorto(X.ops[u]));us.forEach(u=>xEvia({op:'vida',d:-n,para:u}));if(us.length)xLog(`Vizkopa: você ganhou ${n}, cada oponente perdeu ${n}`);}", 'troca'))

# ---------- D4. Grab the Prize: dano se a carta descartada no custo não era terreno ----------
P.append(("if(!xInfo(d).land)xt.dsNL=1;", "e.cem.push(xReset(d));xLog(`descartou ${d.n} (custo de ${c.n})`);",
"e.cem.push(xReset(d));if(!xInfo(d).land)xt.dsNL=1;xLog(`descartou ${d.n} (custo de ${c.n})`);", 'troca'))
P.append(("base==='Discarded$Valid Card.nonLand'", "if(base==='DungeonsCompleted$Amount')",
"if(base==='Discarded$Valid Card.nonLand'){if(fgMods(1,mods)==null)return null;return {q:'dscNL',md:mods};}", 'antes'))
P.append(("v.q==='dscNL'", "let n=v.q==='vidaEu'?",
"let n=v.q==='dscNL'?(it.dsNL||0):v.q==='vidaEu'?", 'troca'))


# ---------- D5. Mosswort Bridge e cia: "jogue a exilada" com condição já cumprida ----------
P.append(("||fgCond(d,ctx,'Condition')===true))return [{op:'jogaHide'", "&&!d.SubAbility&&!d.WithTotalCMC&&!d.ValidSA&&!Object.keys(d).some(k=>k.startsWith('Condition')))return [{op:'jogaHide'",
"&&!d.SubAbility&&!d.WithTotalCMC&&!d.ValidSA&&(!Object.keys(d).some(k=>k.startsWith('Condition'))||fgCond(d,ctx,'Condition')===true))return [{op:'jogaHide'", 'troca'))

# ---------- D6. Geode Golem: conjurar o comandante da zona de comando sem pagar o custo de mana ----------
P.append(("op:'golem'", "/* D3 especiais */{",
"/* D6 */if(api==='Play'&&d.Valid==='Card.IsCommander+YouOwn'&&d.ValidZone==='Command'&&d.WithoutManaCost==='True'&&!d.SubAbility)return [{op:'golem',opc:d.Optional==='True'?1:0}];\n  ", 'antes'))
P.append(("case 'golem':", "case 'hailfire':",
r"""case 'golem':{const L=e.cmdz.filter(q=>q.cmd);if(!L.length){feito.push('o comandante não está na zona de comando');break;}setTimeout(async()=>{let c=L[0];if(L.length>1&&!XBOT){const k=await xEscolhe(`${it.nm}: conjurar qual comandante de graça?`,L.map(q=>({c:q,lado:'Comando'})));c=L.find(q=>q.k===k)||c;}if(!XBOT&&s.opc&&!confirm(`${it.nm}: conjurar ${c.n} da zona de comando sem pagar o custo de mana? (o imposto de comandante continua)`))return;xAlt('cmdz',c.k,'{0}',undefined,1);},300);feito.push('pode conjurar o comandante de graça');break;}
       """, 'antes'))

# ---------- D7. Kediss: dano em cada OUTRO oponente (OppNonTriggeredTarget) ----------
P.append(("op:'danoOutros'", "/* D3 especiais */{",
"/* D7 */if(api==='DamageAll'&&d.ValidPlayers==='OppNonTriggeredTarget'&&!d.ValidCards){const n=N('NumDmg');if(n!=null)return [{op:'danoOutros',n}];}\n  ", 'antes'))
P.append(("case 'danoOutros':", "case 'hailfire':",
r"""case 'danoOutros':{const td=String((it.tc||{}).td||'').replace(/^P:/,''),q=Math.max(0,+n||0);const us=xOpsL().filter(u=>u!==td&&!xMorto(X.ops[u]));us.forEach(u=>ev({op:'vida',d:-q,sk:it.k||''},u));feito.push(`${q} de dano em cada outro oponente (${us.length})`);break;}
       """, 'antes'))

# ---------- E0. Condição "se ..." do gatilho (CheckSVar/SVarCompare, IsPresent/PresentCompare) ----------
# Mesmo problema do M1, mas com conta ou presença: antes o motor ignorava. Agora: se a condição é falsa (na hora do gatilho e de novo na resolução), não faz nada.
P.append(("/* E0 cond do gatilho */", "function fgTrigVida(p,r){const g=p.trig||{};if(p.tipo!=='T'||g.LifeTotal==null||r.some(o=>o.op==='nao'))return r;",
"""function fgTrigVida(p,r){const g=p.trig||{};/* E0 cond do gatilho */if(p.tipo==='T'&&(g.CheckSVar!=null||g.IsPresent!=null)&&!r.some(o=>o.op==='nao')){const g2={};for(const k of ['CheckSVar','SVarCompare','IsPresent','PresentCompare'])if(g[k]!=null)g2[k]=g[k];let ok=null;try{ok=fgCond(g2,X.__ctxTV||{eu:xUid(),src:'',sv:{}});}catch(er){ok=null;}if(ok===false)return [{op:'se',d:'n',q:0,cmp:'GE1',st:r}];}
  if(p.tipo!=='T'||g.LifeTotal==null||r.some(o=>o.op==='nao'))return r;""", 'troca'))
P.append(("X.__ctxTV=ctx;", "return M.flatMap(p=>fgTrigVida(p,",
"X.__ctxTV=ctx;return M.flatMap(p=>fgTrigVida(p,", 'troca'))

# ---------- E1. Fichas Role (Wicked, Monster, Royal, Sorcerer, Virtuous, Young Hero, Cursed) anexadas a uma criatura sua ----------
# Witch's Mark e as cartas de Eldraine com Role: antes "ficha role_...". Simplificado: a Role vira c.role na criatura (uma por criatura; a nova troca a velha).
P.append(("op:'role'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E1 */if(api==='Token'&&/^role_[a-z_]+$/.test(d.TokenScript||'')&&d.AttachedTo==='Targeted'&&/YouCtrl/.test(d.ValidTgts||'')&&!d.SubAbility)return [{op:'role',r:d.TokenScript.slice(5)}];\n  ", 'depois'))
P.append(("case 'role':", "case 'golem':",
r"""case 'role':{const L=e.campo.filter(q=>xCri(q));if(!L.length){feito.push('nenhuma criatura sua pra receber a Role');break;}const pr=c=>{c.role=s.r;xLog(`${it.nm}: ${c.n} ganhou a ${s.r.replace(/_/g,' ')} Role`);xSobe();xPintaEu();};
         if(XBOT||L.length===1){pr(L.slice().sort((a,b)=>(xPT(b).p+xPT(b).t)-(xPT(a).p+xPT(a).t))[0]);}else setTimeout(async()=>{const k=await xEscolhe(`${it.nm}: qual criatura sua ganha a Role? (fechar = nenhuma)`,L.map(q=>({c:q,lado:'Seu'})));const c=L.find(q=>q.k===k);if(c)pr(c);},300);feito.push('cria uma Role');break;}
       """, 'antes'))
P.append(("/* E1 role no PT */", "for(const b of xHB(c)){p+=b.p||0;",
"""/* E1 role no PT */if(c.role){if(c.role==='cursed'){const bp=c.ptF?c.ptF[0]:c.ani&&c.ani.p!=null?c.ani.p:i.p,bt=c.ptF?c.ptF[1]:c.ani&&c.ani.t!=null?c.ani.t:i.t;p+=1-bp;t+=1-bt;}else{p+=1;t+=1;if(c.role==='monster')kw.add('trample');}}for(const b of xHB(c)){p+=b.p||0;""", 'troca'))
P.append(("function xRoleSai(", "function xSai(c,z){",
"""function xRoleSai(c){if(!c||!c.role)return;const r=c.role;delete c.role;if(r==='wicked'){const us=xOpsL().filter(u=>!xMorto(X.ops[u]));us.forEach(u=>xEvia({op:'vida',d:-1,para:u}));xLog(`Wicked Role de ${c.n} foi pro cemitério: cada oponente perdeu 1`);}}
""", 'antes'))
P.append(("if(ix<0)return;xRoleSai(c);", "function xSai(c,z){if(z==='cem')return xMorre(c);const e=X.eu,ix=e.campo.indexOf(c);if(ix<0)return;",
"function xSai(c,z){if(z==='cem')return xMorre(c);const e=X.eu,ix=e.campo.indexOf(c);if(ix<0)return;xRoleSai(c);", 'troca'))
P.append(("xRoleSai(c);const tc0=xTc(c);", "const tc0=xTc(c);delete c.__atk;e.campo.splice(ix,1);",
"xRoleSai(c);const tc0=xTc(c);delete c.__atk;e.campo.splice(ix,1);", 'troca'))

# ---------- E2. Athreos, God of Passage: volta pra mão a menos que o oponente alvo pague 3 de vida ----------
P.append(("op:'athreos'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E2 */if(api==='ChangeZone'&&/^TriggeredNewCardLKICopy|TriggeredCard$/.test(d.Defined||'')&&d.Origin==='Graveyard'&&d.Destination==='Hand'&&/^PayLife<\\d+>$/.test(d.UnlessCost||'')&&d.UnlessPayer==='Targeted'&&/Opponent/.test(d.ValidTgts||'')&&!d.SubAbility)return [{op:'athreos',v:+d.UnlessCost.match(/\\d+/)[0],tk:1}];\n  ", 'depois'))
P.append(("case 'athreos':", "case 'golem':",
r"""case 'athreos':{const c=e.cem.find(q=>q.k===(it.tc||{}).tk)||e.cem.find(q=>q.k===t);if(!c){feito.push('a criatura não está no cemitério');break;}const us=xOpsL().filter(u=>!xMorto(X.ops[u]));if(!us.length){e.cem.splice(e.cem.indexOf(c),1);e.mao.push(c);feito.push(`${c.n} voltou pra mão`);break;}
         const k=c.k;setTimeout(async()=>{let u=us.slice().sort((a,b)=>((X.ops[a]||{}).vida||0)-((X.ops[b]||{}).vida||0))[0];if(!XBOT&&us.length>1){const r=await xEscolhe(`${it.nm}: escolha o oponente (paga ${s.v} de vida ou ${c.n} volta pra sua mão)`,us.map(x=>({jog:x,nome:xNomeU(x)})));if(r)u=String(r).replace(/^P:/,'');}xEvia({op:'athreosQ',k,n:c.n,v:s.v,nm:it.nm,para:u});xLog(`${it.nm}: ${xNomeU(u)} decide se paga ${s.v} de vida`);},200);feito.push('o oponente alvo decide se paga vida');break;}
       """, 'antes'))
P.append(("v.op==='athreosQ'", "\n  else if(v.op==='hailfire')",
r"""
  else if(v.op==='athreosQ'){setTimeout(()=>{const pg=XBOT?e.vida>v.v+12:confirm(`${v.nm} (${xNomeU(v.de)}): pagar ${v.v} de vida? Se não pagar, ${v.n} volta pra mão dele.`);if(pg){e.vida-=v.v;xLog(`${v.nm}: você pagou ${v.v} de vida (${v.n} fica no cemitério)`);}else xLog(`${v.nm}: você não pagou; ${v.n} volta pra mão de ${xNomeU(v.de)}`);xEvia({op:'athreosR',k:v.k,p:pg?1:0,nm:v.nm,para:v.de});xSobe();xPintaEu();},300);}
  else if(v.op==='athreosR'){const ix=e.cem.findIndex(q=>q.k===v.k);if(!v.p&&ix>=0){const c=e.cem.splice(ix,1)[0];e.mao.push(c);xLog(`${v.nm}: ${xNomeU(v.de)} não pagou, ${c.n} voltou pra sua mão`);}else xLog(`${v.nm}: ${xNomeU(v.de)} pagou a vida`);xSobe();xPintaEu();}""", 'antes'))

# ---------- E3. Arcane Lighthouse: criaturas dos oponentes perdem hexproof/shroud até o fim do turno ----------
P.append(("op:'farol'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E3 */if(api==='AnimateAll'&&d.ValidCards==='Creature.OppCtrl'&&/Hexproof/.test(d.RemoveKeywords||'')&&/Shroud/.test(d.RemoveKeywords||'')&&!d.SubAbility)return [{op:'farol'}];\n  ", 'depois'))
P.append(("case 'farol':", "case 'golem':",
"case 'farol':{e.farolT=(X.sala||{}).turno||0;feito.push('até o fim do turno as criaturas dos oponentes perdem hexproof e shroud (pra você mirar)');break;}\n       ", 'antes'))
P.append(("const fr=lado!=='Seu'&&xCri(c)&&X.eu&&X.eu.farolT", "if(kw.has('shroud'))return true;if(lado!=='Seu'&&kw.has('hexproof'))return true;",
"const fr=lado!=='Seu'&&xCri(c)&&X.eu&&X.eu.farolT===((X.sala||{}).turno||0);if(!fr&&kw.has('shroud'))return true;if(!fr&&lado!=='Seu'&&kw.has('hexproof'))return true;", 'troca'))

# ---------- E4. Knowledge Exploitation: busca instantânea/feitiço no grimório do oponente e conjura de graça ----------
P.append(("op:'kex'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E4 */if(api==='ChangeZone'&&d.Origin==='Library'&&d.Destination==='Library'&&/Opponent/.test(d.ValidTgts||'')&&d.DefinedPlayer==='Targeted'&&d.Chooser==='You'&&/^Instant,Sorcery$|^Sorcery,Instant$/.test(d.ChangeType||'')&&d.SubAbility){const pl=fgPP((ctx.sv||{})[d.SubAbility]||'');if(pl.api==='Play'&&pl.d.Defined==='Remembered'&&pl.d.WithoutManaCost==='True'){let q=pl.d.SubAbility,v=0;const ps=[d.SubAbility];while(q&&++v<5){ps.push(q);q=fgPP((ctx.sv||{})[q]||'').d.SubAbility;}ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),...ps];return [{op:'kex'}];}}\n  ", 'depois'))
P.append(("case 'kex':", "case 'golem':",
r"""case 'kex':{const us=xOpsL().filter(u=>!xMorto(X.ops[u]));if(!us.length){feito.push('sem oponente');break;}setTimeout(async()=>{let u=us.slice().sort((a,b)=>((X.ops[b]||{}).nb||0)-((X.ops[a]||{}).nb||0))[0];if(!XBOT&&us.length>1){const r=await xEscolhe(`${it.nm}: grimório de qual oponente?`,us.map(x=>({jog:x,nome:xNomeU(x)})));if(r)u=String(r).replace(/^P:/,'');}xEvia({op:'kexQ',nm:it.nm,para:u});},200);feito.push('procura no grimório de um oponente');break;}
       """, 'antes'))
P.append(("v.op==='kexQ'", "\n  else if(v.op==='hailfire')",
r"""
  else if(v.op==='kexQ'){const L=e.bib.filter(c=>/\b(Instant|Sorcery)\b/.test(xInfo(c).tipo||''));xEvia({op:'kexL',cs:JSON.parse(JSON.stringify(L)),nm:v.nm,para:v.de});xLog(`${v.nm}: ${xNomeU(v.de)} procura no seu grimório`);}
  else if(v.op==='kexL'){setTimeout(async()=>{const L=v.cs||[];if(!L.length){xLog(`${v.nm}: ${xNomeU(v.de)} não tem instantânea nem feitiço no grimório`);xEvia({op:'kexTira',k:'',nm:v.nm,para:v.de});return;}let c=L.slice().sort((a,b)=>xMVc(b)-xMVc(a))[0];if(!XBOT){const k=await xEscolhe(`${v.nm}: escolha a carta do grimório de ${xNomeU(v.de)} (conjura de graça)`,L.map(q=>({c:q,lado:'Grimório dele'})));c=L.find(q=>q.k===k)||null;}
    xEvia({op:'kexTira',k:c?c.k:'',nm:v.nm,para:v.de});if(!c)return;const tn=(X.sala||{}).turno||0;c.dono0=v.de;c.gratisAte=tn;c.jogaAte=tn;X.eu.exi.push(c);xLog(`${v.nm}: pegou ${c.n} de ${xNomeU(v.de)} e conjura de graça`);xSobe();xPintaEu();setTimeout(()=>xAlt('exi',c.k,'{0}',undefined,1),300);},200);}
  else if(v.op==='kexTira'){const ix=e.bib.findIndex(c=>c.k===v.k);if(ix>=0)e.bib.splice(ix,1);xEmb(e.bib);xLog(`${v.nm}: ${ix>=0?'tiraram uma carta do seu grimório; ':''}você embaralhou`);xSobe();}""", 'antes'))

# ---------- E5. Ravenloft Adventurer: criatura do oponente que morreria vai pro exílio com marcador hit; perda de vida conta os hit ----------
P.append(("/* E5 hit */", "X.__cemV=new Set(e.cem.map(c=>c.k));}",
r"""/* E5 hit */{let cc=null;for(const u of xOpsL()){for(const c of ((X.ops[u]||{}).campo||[])){if(c.fd)continue;const m=xNorm(xInfo(c).tx,c.n).match(/^If a creature an opponent controls would die, (?:instead )?exile it(?: instead)?(?: and put an? ([a-z]+) counter on it)?\.?$/im);if(m){cc=m[1]?m[1].toUpperCase():'';break;}}if(cc!=null)break;}
    const pc=X.__campoV;if(cc!=null&&ant&&pc)for(const c of e.cem.slice())if(!ant.has(c.k)&&pc.has(c.k)&&!c.tok&&/Creature/.test(xInfo(c).tipo||'')){e.cem.splice(e.cem.indexOf(c),1);if(cc){c.mk=Object.assign({},c.mk);c.mk[cc]=(c.mk[cc]||0)+1;}e.exi.push(c);xLog(`${c.n} foi pro exílio em vez de morrer${cc?' com marcador '+cc.toLowerCase():''}`);}
    X.__campoV=new Set(e.campo.map(c=>c.k));}
  X.__cemV=new Set(e.cem.map(c=>c.k));}""", 'troca'))
P.append(("base==='TriggeredDefendingPlayer$ValidExile Card.YouOwn+counters_GE1_HIT'", "const [base,...mods]=v.split('/');let n=null,m;",
"const [base,...mods]=v.split('/');let n=null,m;if(base==='TriggeredDefendingPlayer$ValidExile Card.YouOwn+counters_GE1_HIT'){if(fgMods(1,mods)==null)return null;return {q:'hitDef',md:mods};}", 'troca'))
P.append(("v.q==='hitDef'", "let n=v.q==='dscNL'?",
"let n=v.q==='hitDef'?(()=>{const s0=xAchaK(it.k)||{},u=String(s0.alv||'').replace(/^P:/,''),p=u&&u!==me?(X.ops||{})[u]:null;return ((p&&p.exi)||[]).filter(c=>((c.mk||{}).HIT||0)>0).length;})():v.q==='dscNL'?", 'troca'))

# ---------- E6. Alora, Merry Thief: atacante alvo imbloqueável neste turno e volta pra mão no próximo final de turno ----------
P.append(("op:'alora'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E6 */if(api==='Effect'&&/Creature\\.attacking/.test(d.ValidTgts||'')&&d.StaticAbilities&&/CantBlockBy/.test(String((ctx.sv||{})[d.StaticAbilities]||''))&&d.SubAbility){const dt=fgPP((ctx.sv||{})[d.SubAbility]||''),ex=dt.d&&fgPP((ctx.sv||{})[dt.d.Execute]||'');if(dt.api==='DelayedTrigger'&&/^End of Turn$/i.test(dt.d.Phase||'')&&ex.api==='ChangeZone'&&ex.d.Origin==='Battlefield'&&ex.d.Destination==='Hand'){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility];return [{op:'alora'}];}}\n  ", 'depois'))
P.append(("case 'alora':", "case 'golem':",
r"""case 'alora':{const L=e.campo.filter(q=>q.atk&&xCri(q));if(!L.length){feito.push('nenhum atacante seu');break;}const ap=c=>{c.pK=[...new Set([...(c.pK||[]),'unblockable'])];(e.atr=e.atr||[]).push({ph:'EndP',t0:(X.sala||{}).turno||0,st:[{op:'volta',fixT:c.k}],nm:it.nm,k:it.k||'',lemb:null,tc:null});xLog(`${it.nm}: ${c.n} não pode ser bloqueada neste turno e volta pra mão no final do turno`);xSobe();xPintaEu();};
         if(XBOT||L.length===1)ap(L.slice().sort((a,b)=>xPT(b).p-xPT(a).p)[0]);else setTimeout(async()=>{const k=await xEscolhe(`${it.nm}: qual atacante fica imbloqueável (e volta pra mão no fim do turno)? fechar = nenhum`,L.map(q=>({c:q,lado:'Seu'})));const c=L.find(q=>q.k===k);if(c)ap(c);},300);feito.push('um atacante fica imbloqueável');break;}
       """, 'antes'))

# ---------- E7. Ugin, Eye of the Storms (−11): exila as incolores não-terreno do grimório, conjura de graça neste turno ----------
P.append(("op:'uginUlt'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E7 */if(api==='ChangeZone'&&d.Origin==='Library'&&d.Destination==='Exile'&&d.ChangeType==='Card.nonLand+Colorless'&&d.SubAbility){const ef=fgPP((ctx.sv||{})[d.SubAbility]||'');if(ef.api==='Effect'&&/MayPlayWithoutManaCost\\$ True/.test(String((ctx.sv||{})[ef.d.StaticAbilities]||''))){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility,ef.d.SubAbility];return [{op:'uginUlt'}];}}\n  ", 'depois'))
P.append(("case 'uginUlt':", "case 'golem':",
r"""case 'uginUlt':{const tn=(X.sala||{}).turno||0,L=e.bib.filter(c=>!xInfo(c).land&&!/[WUBRG]/.test(String(xInfo(c).custo||'')));L.forEach(c=>{e.bib.splice(e.bib.indexOf(c),1);c.jogaAte=tn;c.gratisAte=tn;e.exi.push(c);});xEmb(e.bib);feito.push(`exilou ${L.length} carta(s) incolor(es); pode conjurar de graça neste turno (toque no exílio)`);break;}
       """, 'antes'))

# ---------- E8. Ultron: artefato não-ficha entra → pode pagar {2} e criar ficha cópia (vira 2/2 Robot Villain se não for criatura) ----------
P.append(("op:'ultron'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E8 */if(api==='CopyPermanent'&&(!d.Defined||/^TriggeredCard(LKICopy)?$/.test(d.Defined))&&d.RememberTokens&&d.SubAbility){const an=fgPP((ctx.sv||{})[d.SubAbility]||'');if(an.api==='AnimateAll'&&/IsRemembered\\+nonCreature/.test(an.d.ValidCards||'')){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility,an.d.SubAbility];return [{op:'ultron',cu:String(d.Cost||'').trim(),p:+an.d.Power||2,t:+an.d.Toughness||2,ty:String(an.d.Types||'')}];}}\n  ", 'depois'))
P.append(("case 'ultron':", "case 'golem':",
r"""case 'ultron':{const c=xAchaK((it.tc||{}).tk);if(!c){feito.push('o artefato já saiu');break;}const cs=xCusto(s.cu?s.cu.split(/\s+/).map(x=>'{'+x+'}').join(''):'');const r=xPaga(e,cs,0);if(!r.ok){feito.push(`sem mana pra copiar ${c.n}`);break;}
         if(!XBOT&&!confirm(`${it.nm}: pagar ${s.cu||'0'} pra criar uma ficha cópia de ${c.n}?`)){feito.push('não pagou');break;}const pg=xAplica(e,r);const q=xCopiaF(c);if(!xCri(q))xEfCarta(q,'anima',0,{p:s.p,t:s.t,kws:[],cri:1,perm:1});feito.push(`criou uma ficha cópia de ${c.n}${xCri(c)?'':' (criatura '+s.p+'/'+s.t+')'}${pg?' · '+pg:''}`);break;}
       """, 'antes'))

# ---------- E9. Urza's Saga capítulo I ("This Saga gains {T}: Add {C}") e afins: o texto "this Saga/Class/Vehicle" casa com o script ----------
P.append(("|\\b[Tt]his Saga\\b/g", "\\bthis (?:creature|permanent|artifact|enchantment|land)\\b/g,fgN(n)),n)",
"\\bthis (?:creature|permanent|artifact|enchantment|land)\\b|\\b[Tt]his Saga\\b/g,fgN(n)),n)", 'troca'))
P.append(("op:'manaSi'", "function fgPasso0(d,api,ctx){const nao=why=>[{op:'nao',d:(d.SpellDescription||d.StackDescription||api)+(why?' ('+why+')':'')}];\n",
"  /* E9 */if(api==='Animate'&&d.Defined==='Self'&&d.Abilities&&!d.Power&&!d.Types&&!d.Keywords&&!d.SubAbility){const ab=fgPP((ctx.sv||{})[d.Abilities]||'');if(ab.api==='Mana'&&ab.d.Cost==='T'&&/^[WUBRGC]$/.test(ab.d.Produced||'')&&!ab.d.Amount)return [{op:'manaSi',c:ab.d.Produced}];}\n  ", 'depois'))
P.append(("case 'manaSi':", "case 'golem':",
"case 'manaSi':{const c=e.campo.find(q=>q.k===it.k);if(!c){feito.push('a carta saiu');break;}c.mnG=s.c;feito.push(`${c.n} ganhou \"{T}: adicione {${s.c}}\"`);break;}\n       ", 'antes'))
P.append(("if(c.mnG&&", "function xManaC(c){const i=xInfo(c);",
"function xManaC(c){const i=xInfo(c);if(c.mnG&&!(i.mana&&i.mana.length))return [c.mnG];", 'troca'))


# ---------- B1. Bot: "bloqueios prontos" recusado porque a pilha encheu (aniquilador etc.) travava a mesa: tenta de novo ----------
P.append(("/* B1 */", "X.bq=s.turno;bloqueia();setTimeout(()=>xBotao('blqok'),700);",
"X.bq=s.turno;bloqueia();setTimeout(()=>{/* B1 */if(((X.sala||{}).pilha||[]).length){X.bq=null;return;}xBotao('blqok');},700);", 'troca'))

# ---------- B2. Bot: vidência não abre a janela de pessoa (manda terreno pro fundo se já tem 6+ terrenos) ----------
P.append(("/* B2 */", "case 'scry':setTimeout(()=>xLista('bib','Vidência '+n+': mande pro topo ou pro fundo',n),300);",
"case 'scry':/* B2 */if(XBOT){const L=e.bib.slice(0,n),mt=e.campo.filter(c=>xInfo(c).land).length>=6,fu=L.filter(c=>mt&&xInfo(c).land&&!xInfo(c).cri);for(const c of fu){e.bib.splice(e.bib.indexOf(c),1);e.bib.push(c);}feito.push('vidência '+n+(fu.length?` (${fu.length} pro fundo)`:''));break;}setTimeout(()=>xLista('bib','Vidência '+n+': mande pro topo ou pro fundo',n),300);", 'troca'))


# ---------- E10. Texto Oracle novo "sacrifices a creature of their choice" não casava com o script antigo (Grave Pact caía no leitor de texto e não fazia nada) ----------
P.append(("/ of their choice/g", ",n).toLowerCase().replace(/\\([^)]*\\)/g,'').replace(/[^a-z0-9]/g,'",
",n).toLowerCase().replace(/ of their choice/g,'').replace(/\\([^)]*\\)/g,'').replace(/[^a-z0-9]/g,'", 'troca'))


# ---------- D8. DungeonsCompleted$Valid Card.named<Masmorra> (Acererak the Archlich: "se você não completou Tomb of Annihilation") ----------
P.append(("(e.dgL=e.dgL||[]).push(d.d)", "if(!sai.length){e.dgOk=(e.dgOk||0)+1;",
"if(!sai.length){e.dgOk=(e.dgOk||0)+1;(e.dgL=e.dgL||[]).push(d.d);", 'troca'))
P.append(("dgL:e.dgL||[],", "dgOk:e.dgOk||0,", "dgOk:e.dgOk||0,dgL:e.dgL||[],", 'troca'))
P.append(("DungeonsCompleted\\$Valid Card\\.named", "if(base==='DungeonsCompleted$Amount')n=(X.eu&&X.eu.dgOk)||0;else ",
"if(base==='DungeonsCompleted$Amount')n=(X.eu&&X.eu.dgOk)||0;else if(m=base.match(/^DungeonsCompleted\\$Valid Card\\.named(.+)$/)){const nm=m[1];n=((X.eu&&X.eu.dgL)||[]).filter(x=>x===nm).length;}else ", 'troca'))


# ---------- E11. "Whenever you cast a spell that targets one or more creatures [or Vehicles] you control" (Arcee, Acrobatic Coupe; Feather; Zada...) ----------
# Antes disparava em QUALQUER mágica e o "that many" não era lido. Agora o xConjura guarda os alvos (X.__alC), o gatilho só dispara se mirou uma sua, e TriggerObjectsSpellAbilityTargets$Valid conta quantas.
P.append(("X.__alC=[...(al||[])", "{const sp=xCastou(c);",
"{X.__alC=[...(al||[]),...(alvo?[alvo]:[])];const sp=xCastou(c);X.__alC=null;", 'troca'))
P.append(("X.__alC=al||[];xCastou(a);X.__alC=null;xSobe();", "xCastou(a);xSobe();xPintaEu();return true;}",
"X.__alC=al||[];xCastou(a);X.__alC=null;xSobe();xPintaEu();return true;}", 'troca'))
P.append(("X.__alC=al||[];xCastou(a);X.__alC=null;}}", "xCastou(a);}}",
"X.__alC=al||[];xCastou(a);X.__alC=null;}}", 'troca'))
P.append(("/* E11 alvo seu */", "'conjurou '+c.n,m=>xFiltro(m[2],c),null,Object.assign({},xTc(c)||{},{tk:c.k,mv:xMVc(c),nc:xCorFonte(c.n).size,mg:c.mg||0}));",
"'conjurou '+c.n,m=>{/* E11 alvo seu */const am=m[0].match(/spells? that targets? (?:one or more |a )?(creatures?(?: or Vehicles?)?|permanents?) you control/i);if(am){const vh=/Vehicle/i.test(am[1]),pm=/permanent/i.test(am[1]);if(!(X.__alC||[]).some(k=>{const q=X.eu.campo.find(z=>z.k===k);return q&&(pm||xCri(q)||(vh&&/Vehicle/.test(xInfo(q).tipo||'')));}))return false;return true;}return xFiltro(m[2],c);},null,Object.assign({},xTc(c)||{},{tk:c.k,mv:xMVc(c),nc:xCorFonte(c.n).size,mg:c.mg||0,alC:[...(X.__alC||[])]}));", 'troca'))
P.append(("TriggerObjectsSpellAbilityTargets\\$Valid", "const [base,...mods]=v.split('/');let n=null,m;",
"const [base,...mods]=v.split('/');let n=null,m;if(m=base.match(/^TriggerObjectsSpellAbilityTargets\\$Valid (.+)$/)){if(fgMods(1,mods)==null)return null;return {q:'trigAlv',v:m[1],md:mods};}", 'troca'))
P.append(("v.q==='trigAlv'", "let n=v.q==='hitDef'?",
"let n=v.q==='trigAlv'?((it.tc||{}).alC||[]).filter(k=>{const q=X.eu.campo.find(z=>z.k===k);if(!q)return false;try{return fgValid(q,v.v,{eu:xUid(),src:'',sv:{}});}catch(er){return false;}}).length:v.q==='hitDef'?", 'troca'))


# ---------- E12. "target opponent/target player loses N life" na mesa de 3+: só UM oponente perde (antes: cada oponente; Sanguine Bond drenava 3x) ----------
P.append(("quem:'alvo1'", "if(df==='Opponent'||df==='Player.Opponent'||al)return [{op:'perde',n,quem:'op'}];",
"if(df==='Opponent'||df==='Player.Opponent')return [{op:'perde',n,quem:'op'}];if(al)return [{op:'perde',n,quem:'alvo1'}];", 'troca'))
P.append(("/* E12 */", "case 'perde':ev({op:'vida',d:-n});",
"case 'perde':/* E12 */if(s.quem==='alvo1'&&xMax()>2){const us=xOpsL().filter(u=>!xMorto(X.ops[u]));const ta=(it.al||[]).map(String).find(a=>a.startsWith('P:')&&us.includes(a.slice(2)));const u=ta?ta.slice(2):XBOT?us.slice().sort((a,b)=>((X.ops[a]||{}).vida||0)-((X.ops[b]||{}).vida||0))[0]:(us.includes(xOutro())?xOutro():us[0]);if(!u){feito.push('sem oponente');break;}ev({op:'vida',d:-n},u);it.perdeu=(it.perdeu||0)+Math.max(0,+n||0);feito.push(`${xNomeU(u)} perdeu ${n} de vida`);break;}ev({op:'vida',d:-n});", 'troca'))
P.append(("quem:m[1]==='each player'?'todos':/^target/.test(m[1])?'alvo1':'op'", "L.push({op:'perde',n:xN(m[2]),quem:m[1]==='each player'?'todos':'op'});",
"L.push({op:'perde',n:xN(m[2]),quem:m[1]==='each player'?'todos':/^target/.test(m[1])?'alvo1':'op'});", 'troca'))


# ---------- E13. Platinum Angel e afins: "You can't lose the game and your opponents can't win the game" / Abyssal Persecutor "You can't win the game and your opponents can't lose the game" ----------
# Antes só aparecia como etiqueta do deck: o jogador perdia normal. Agora o xMorto respeita, e o op 'vence' é barrado.
P.append(("function xAnjoTx(", "const xMorto=p=>!p||(p.anjoT!=null&&p.anjoT===((X.sala||{}).turno||0)?false:(p.vida<=0||(p.dc||0)>=21||(p.ven||0)>=10));",
r"""function xAnjoTx(p,re){return ((p&&p.campo)||[]).some(c=>{if(!c||c.fd||(c.ani&&c.ani.sem))return false;try{const tx=String(xInfo(c).tx||'');return /can't (?:lose|win) the game/i.test(tx)&&re.test(xNorm(tx,c.n));}catch(er){return false;}});}
function xJogs(){return [X.eu,...Object.values(X.ops||{})].filter(Boolean);}
/* não pode perder: ele controla "You can't lose the game" ou outro controla "Your opponents can't lose the game" */
function xNaoPerde(p){if(!p)return false;if(xAnjoTx(p,/(?:^|\n|\. )You can't lose the game/im))return true;return xJogs().some(o=>o!==p&&xAnjoTx(o,/your opponents can't lose the game/i));}
/* não pode vencer: um oponente controla "your opponents can't win the game" ou ele controla "You can't win the game" */
function xNaoVence(p){if(!p)return '';const a=(p.campo||[]).find(c=>!c.fd&&/can't win the game/i.test(String(xInfo(c).tx||''))&&/(?:^|\n)You can't win the game/im.test(xNorm(xInfo(c).tx||'',c.n)));if(a)return a.n;for(const o of xJogs()){if(o===p)continue;const c=(o.campo||[]).find(q=>!q.fd&&!(q.ani&&q.ani.sem)&&/your opponents can't win the game/i.test(String(xInfo(q).tx||'')));if(c)return c.n;}return '';}
const xMorto=p=>!p||(p.anjoT!=null&&p.anjoT===((X.sala||{}).turno||0)?false:xNaoPerde(p)?false:(p.vida<=0||(p.dc||0)>=21||(p.ven||0)>=10));""", 'troca'))
P.append(("const na=xNaoVence(e);if(na)", "case 'vence':ev({op:'perdeJogo',nm:it.nm});feito.push('VENCEU O JOGO');break;",
"case 'vence':{const na=xNaoVence(e);if(na){feito.push(`ganharia o jogo, mas não pode vencer (${na})`);break;}}ev({op:'perdeJogo',nm:it.nm});feito.push('VENCEU O JOGO');break;", 'troca'))
P.append(("if(xNaoPerde(e)){xLog(`não perdeu o jogo", "else if(v.op==='perdeJogo'){e.vida=0;xLog(`perdeu o jogo (${v.nm||'efeito'})`);}",
"else if(v.op==='perdeJogo'){if(xNaoPerde(e)){xLog(`não perdeu o jogo (${v.nm||'efeito'}): você não pode perder`);}else{e.vida=0;xLog(`perdeu o jogo (${v.nm||'efeito'})`);}}", 'troca'))


# ---------- E14. SetState Transform com RememberChanged: a carta convertida fica lembrada (Ratchet "When you do, return target artifact..." nunca devolvia) ----------
P.append(("{op:'transforma',lembSi:1}", "return (d.Mode==='Transform'&&(!d.Defined||d.Defined==='Self'))?[{op:'transforma'}]:nao('estado '+(d.Mode||''));",
"return (d.Mode==='Transform'&&(!d.Defined||d.Defined==='Self'))?[d.RememberChanged==='True'?{op:'transforma',lembSi:1}:{op:'transforma'}]:nao('estado '+(d.Mode||''));", 'troca'))
P.append(("if(s.lembSi)it.lemb=", "case 'transforma':{const c=e.campo.find(q=>q.k===it.k);if(c){xConv(c);feito.push('transformou');}",
"case 'transforma':{const c=e.campo.find(q=>q.k===it.k);if(c){xConv(c);if(s.lembSi)it.lemb=[...(it.lemb||[]),c];feito.push('transformou');}", 'troca'))


# ---------- E15. Regra da lendária (704.5j): não existia. Duas+ permanentes lendárias suas com o mesmo nome: fica com uma, as outras vão pro cemitério (conta como morrer; indestrutível não impede) ----------
P.append(("/* E15 lendária */", "if(m){xLog(c.n+' morreu');xMorre(c);mud=1;}}",
r"""if(m){xLog(c.n+' morreu');xMorre(c);mud=1;}}
  /* E15 lendária */if(!e.campo.some(q=>/legend rule["”]? doesn't apply/i.test(String(xInfo(q).tx||'')))){const G={};for(const c of e.campo){if(c.fd)continue;const i=xInfo(c);if(!/\bLegendary\b/.test(String(i.tipo||''))&&!(c.tok&&c.cp&&/\bLegendary\b/.test(String((xInfo(Object.assign({},c,{tok:0}))||{}).tipo||''))))continue;const nm=xNomeF(c);(G[nm]=G[nm]||[]).push(c);}
    for(const [nm,L] of Object.entries(G)){if(L.length<2)continue;const vl=c=>(c.tok?0:100)+(c.cnt||0)*3+(c.tap?0:1)+Object.values(c.mk||{}).reduce((a,b)=>a+(+b||0),0);
      const fica=(c)=>{for(const q of L)if(q!==c&&e.campo.includes(q)){xLog(`regra da lendária: ${nm} repetida, ${q.tok?'a ficha ':''}${q.n} foi pro cemitério`);xMorre(q);}xSobe();xPintaEu();};
      if(XBOT){fica(L.slice().sort((a,b)=>vl(b)-vl(a))[0]);mud=1;}
      else{X.__lendP=X.__lendP||{};const ch=L.map(q=>q.k).sort().join(',');if(X.__lendP[ch])continue;X.__lendP[ch]=1;setTimeout(async()=>{let k=null;try{k=await xEscolhe(`Regra da lendária: você controla ${L.length} ${nm}. Qual fica? (as outras vão pro cemitério)`,L.map(q=>({c:q,lado:'Seu'})));}catch(er){}const c=L.find(q=>q.k===k)||L.slice().sort((a,b)=>vl(b)-vl(a))[0];delete X.__lendP[ch];fica(c);xVarre();},200);}}}""", 'troca'))


# ---------- E16. Achados do teste mecânica por mecânica ----------
# a) Ultron: a ficha que vira criatura ganha os tipos Robot Villain e entra com enjoo; criatura animada com enjoo não vira pra mana
P.append(("q.ani.ctA=", "const pg=xAplica(e,r);const q=xCopiaF(c);if(!xCri(q))xEfCarta(q,'anima',0,{p:s.p,t:s.t,kws:[],cri:1,perm:1});",
"const pg=xAplica(e,r);const q=xCopiaF(c);if(!xCri(q)){xEfCarta(q,'anima',0,{p:s.p,t:s.t,kws:[],cri:1,perm:1});if(q.ani)q.ani.ctA=String(s.ty||'').split(',').filter(w=>w&&w!=='Creature').join(' ');}q.sk=1;", 'troca'))
P.append(("if(c.ani&&c.ani.ctA)return", "function xSubCri(c){const i=xInfo(c);",
"function xSubCri(c){const i=xInfo(c);if(c.ani&&c.ani.ctA)return String(c.ani.ctA).split(/\\s+/).filter(Boolean);", 'troca'))
P.append(("if((i.cri||xCri(c))&&c.sk&&", "if(i.cri&&c.sk&&!xPT(c).kw.has('haste'))continue;",
"if((i.cri||xCri(c))&&c.sk&&!xPT(c).kw.has('haste'))continue;", 'troca'))
# b) Rhox Faithmender / Alhammarret's Archive / Boon Reflection: "If you would gain life, you gain twice that much life instead" (cada um dobra)
P.append(("/* E16 dobra vida */", "if(e.__vv!=null&&e.vida>e.__vv)xGanhouVida(e.vida-e.__vv);e.__vv=e.vida;",
"if(e.__vv!=null&&e.vida>e.__vv){/* E16 dobra vida */const kd=e.campo.filter(c=>!c.fd&&/If you would gain life, you gain twice that much life instead/i.test(String(xInfo(c).tx||''))).length;if(kd){const g=e.vida-e.__vv,ex=g*(Math.pow(2,Math.min(kd,10))-1);e.vida+=ex;xLog(`ganho de vida dobrado (${kd}x): +${g} virou +${g+ex}`);}xGanhouVida(e.vida-e.__vv);}e.__vv=e.vida;", 'troca'))
# c) Blightsteel/Darksteel Colossus, Progenitus...: "If X would be put into a graveyard from anywhere, reveal it and shuffle it into its owner's library instead"
P.append(("/* E16 volta pro grimório */", "for(const c of e.cem)if(/When this card is put into a graveyard from anywhere, (?:its owner shuffles",
"/* E16 volta pro grimório */for(const c of e.cem.slice())if(/would be put into a graveyard from anywhere, (?:reveal [^.]+? and )?shuffle it into its owner's library instead/i.test(String(xInfo(c).tx||''))){e.cem.splice(e.cem.indexOf(c),1);e.bib.push(xReset(c));xEmb(e.bib);xLog(`${c.n} foi embaralhado no grimório em vez de ir pro cemitério`);mud=1;}\n   for(const c of e.cem)if(/When this card is put into a graveyard from anywhere, (?:its owner shuffles", 'troca'))


# ---------- E17. "Whenever an opponent loses life" (Exquisite Blood, Sanguine Bond do outro lado do combo, Bloodlord...): não existia gatilho. Cada jogador vê a vida dos oponentes cair (pub) e dispara. Trava de laço infinito: 30 por turno. ----------
P.append(("/* E17 oponente perdeu vida */", "q.forEach(d=>{if(d.id!==me)X.ops[d.id]=d.data();});xDgVigia();",
"""const v0=X.__vOps||{};q.forEach(d=>{if(d.id!==me)X.ops[d.id]=d.data();});/* E17 oponente perdeu vida */{const nv0={};for(const [u,p] of Object.entries(X.ops)){nv0[u]=p.vida;const a=v0[u];if(a!=null&&p.vida<a&&X.eu){const dif=a-p.vida,tn=(X.sala||{}).turno||0;X.__lacoT=X.__lacoT===tn?tn:(X.__lacoN=0,tn);if(X.eu.campo.some(c=>/^Whenever an opponent loses life/im.test(xNorm(xInfo(c).tx||'',c.n)))){if(++X.__lacoN>(X.__lacoTrip?3:30)){if(!X.__lacoTrip||X.__lacoN===4){X.__lacoTrip=1;xLog('⚠ laço obrigatório sem fim (oponente perde vida → gatilho): parei o laço neste turno (30 voltas na 1ª vez, 3 nas seguintes). Na regra de papel seria empate.');}}else xGatCampo(/^Whenever an opponent loses life(?: during your turn)?, ([^\\n]+)$/im,xNomeU(u)+' perdeu '+dif+' de vida',null,null,{vida:dif,tku:u,ganhou:dif});}}}X.__vOps=nv0;}xDgVigia();""", 'troca'))


def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s:
            if modo == 'troca' and anc in s and anc not in novo:
                falhou.append(('SUSPEITA (marca já existe mas a âncora da troca continua): '+marca, s.count(anc)))
            pulados.append(marca); continue
        if modo == 'todas':
            if not s.count(anc): falhou.append((marca, 0)); continue
            s = s.replace(anc, novo); feitos.append(marca)
            if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
            continue
        if s.count(anc) != 1:
            falhou.append((marca, s.count(anc))); continue
        if modo in ('antes', 'depois') and anc.strip() and anc.strip() in novo:
            falhou.append(('TEXTO NOVO REPETE A ÂNCORA (modo '+modo+'): '+marca, 1)); continue
        if modo == 'antes': s = s.replace(anc, novo + anc)
        elif modo == 'depois': s = s.replace(anc, anc + novo)
        else: s = s.replace(anc, novo)
        feitos.append(marca)
        if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
    return s, feitos, pulados, falhou


if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
