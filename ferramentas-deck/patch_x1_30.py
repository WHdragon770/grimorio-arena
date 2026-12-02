#!/usr/bin/env python3
"""Lote de 30/11/2026 (+ E23 de 01/12) do Claude do Deck no motor X1 (grimorio-arena): bugs achados no mesão dos 4 decks do Edigar.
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


# ---------- E18. Regras completas, rodada 1: ações de estado que faltavam (704.5b, 704.5m/n, 704.6c/d, 903.9), 1º turno em mesa de 3+ (103.8c),
# mulligan grátis (103.5c) e uma camada única pras estáticas do Forge que mudam regra (linhas S: de tudo no campo) ----------
FGE = r"""/* E18 estáticas do Forge que mudam regra: lê as linhas S: de tudo no campo (mesmo modelo do fgReduz) */
const FGE_OK=new Set(['Mode','Description','EffectZone','Secondary','IsPresent','PresentCompare','PresentZone','CheckSVar','SVarCompare','Condition']);
function fgEV(c,spec,ctx){if(!spec)return true;let av=0;const o=fgAv;fgAv=()=>{av++;};try{const r=fgValid(c,spec,ctx);return !!r&&!av;}catch(er){return false;}finally{fgAv=o;}}
function fgEst(md,ok,own){const R=[],vz=(X.sala||{}).vez;
  const ver=(q,u,st,eu)=>{for(const l of st.S||[]){if(!String(l).includes(md))continue;const {d}=fgPP(l);if(d.Mode!==md)continue;const ez=d.EffectZone||'Battlefield';if(eu?!/All|Hand|Stack|Command|Graveyard|Exile/.test(ez):(ez!=='Battlefield'&&ez!=='All'))continue;if(d.PresentZone&&d.PresentZone!=='Battlefield')continue;
      if(Object.keys(d).some(k=>!FGE_OK.has(k)&&!(ok||[]).includes(k)))continue;
      if(d.Condition&&!((d.Condition==='PlayerTurn'&&vz===u)||(d.Condition==='NotPlayerTurn'&&vz&&vz!==u)))continue;
      const ctx={eu:u,src:q.k,sv:st.sv||{}};let cd=null,av=0;const o=fgAv;fgAv=()=>{av++;};try{const d2=Object.assign({},d);delete d2.Condition;cd=fgCond(d2,ctx);}catch(er){cd=null;}finally{fgAv=o;}if(cd!==true||av)continue;R.push({d,q,u,ctx});}};
  for(const [cp,u] of fgCampos())for(const q of cp){if(q.fd||q.ph)continue;const st=fgDe(q);if(st&&st.S)ver(q,u,st,0);}
  if(own){const st=fgDe(own);if(st&&st.S)ver(own,xUid(),st,1);}return R;}
/* jogador u cabe no ValidPlayer/Caster/Activator (ctl = quem controla a estática) */
function fgJogV(u,spec,ctl,src){if(!spec)return true;const act=(X.sala||{}).vez===u;return String(spec).split(',').some(a=>{a=a.trim();const j=a.indexOf('.'),t=j<0?a:a.slice(0,j),ps=j<0?[]:a.slice(j+1).split('+').filter(Boolean);
  const ok=t==='Player'||t==='Any'?true:t==='You'?u===ctl:t==='Opponent'?u!==ctl:false;if(!ok)return false;
  for(const p of ps){if(p==='Opponent'){if(u===ctl)return false;}else if(p==='You'){if(u!==ctl)return false;}else if(p==='Active'){if(!act)return false;}else if(p==='!Active'){if(act)return false;}else if(p==='EnchantedBy'){if(!(src&&src.an==='P:'+u))return false;}else return false;}return true;});}
function fgEstJog(md,u,ok){return fgEst(md,['ValidPlayer',...(ok||[])]).find(z=>fgJogV(u,z.d.ValidPlayer||'Player',z.u,z.q))||null;}
function fgEstBlq(a,c){for(const z of fgEst('CantBlock',['ValidCard']))if(fgEV(c,z.d.ValidCard,z.ctx))return `${c.n} não pode bloquear (${z.q.n}).`;
  for(const z of fgEst('CantBlockBy',['ValidAttacker','ValidBlocker'])){if(!z.d.ValidAttacker&&!z.d.ValidBlocker)continue;if(z.d.ValidAttacker&&!fgEV(a,z.d.ValidAttacker,z.ctx))continue;if(z.d.ValidBlocker&&!fgEV(c,z.d.ValidBlocker,z.ctx))continue;return `${a.n} não pode ser bloqueada por ${c.n} (${z.q.n}).`;}return '';}
function fgEstIgnW(w,c){const L=w.replace('walk','').toLowerCase();return fgEst('IgnoreLandWalk',['ValidKeyword','ValidBlocker']).some(z=>(!z.d.ValidKeyword||String(z.d.ValidKeyword).toLowerCase().endsWith(':'+L))&&(!z.d.ValidBlocker||fgEV(c,z.d.ValidBlocker,z.ctx)));}
function fgEstAtk(c){return fgEst('CantAttack',['ValidCard']).some(z=>fgEV(c,z.d.ValidCard,z.ctx));}
function fgEstDef(c){return fgEst('CanAttackDefender',['ValidCard']).some(z=>fgEV(c,z.d.ValidCard,z.ctx));}
function fgEstFlash(c){const me=xUid();return fgEst('CastWithFlash',['ValidSA','Caster','ValidCard'],c).some(z=>(!z.d.ValidSA||z.d.ValidSA==='Spell')&&fgJogV(me,z.d.Caster||'You',z.u,z.q)&&fgEV(c,z.d.ValidCard||'Card',z.ctx));}
function fgEstNao(c,z0){const me=xUid(),OZ={Graveyard:'cem',Exile:'exi',Hand:'mao',Command:'cmdz',Library:'bib'};for(const z of fgEst('CantBeCast',['ValidCard','Caster','Origin','NumLimitEachTurn'],c)){const d=z.d;if(!fgJogV(me,d.Caster||'Player',z.u,z.q))continue;if(d.ValidCard&&!fgEV(c,d.ValidCard,z.ctx))continue;if(d.Origin&&!String(d.Origin).split(',').some(o=>OZ[o.trim()]===z0))continue;if(d.NumLimitEachTurn!=null){const n=xTT().conj.filter(q=>!d.ValidCard||fgEV(q,d.ValidCard,z.ctx)).length;if(n<+d.NumLimitEachTurn)continue;}return `Não dá pra conjurar ${c.n} agora (${z.q.n}${d.Description?': '+String(d.Description).replace(/CARDNAME/g,z.q.n):''}).`;}return '';}
function fgEstAtv(c,hb){const me=xUid();for(const z of fgEst('CantBeActivated',['ValidCard','ValidSA','AffectedZone','Activator'])){const d=z.d;if(d.AffectedZone&&d.AffectedZone!=='Battlefield')continue;if(!fgJogV(me,d.Activator||'Player',z.u,z.q))continue;const sa=d.ValidSA||'Activated';if(!/^Activated(\.!ManaAbility|\.Loyalty)?$/.test(sa))continue;if(sa==='Activated.Loyalty'&&!(hb&&hb.pw))continue;if(d.ValidCard&&!fgEV(c,d.ValidCard,z.ctx))continue;return `As habilidades de ${c.n} não podem ser ativadas (${z.q.n}).`;}return '';}
function fgEstMnNao(c){const me=xUid();return fgEst('CantBeActivated',['ValidCard','ValidSA','AffectedZone','Activator']).some(z=>{const d=z.d;return (!d.AffectedZone||d.AffectedZone==='Battlefield')&&(d.ValidSA||'Activated')==='Activated'&&fgJogV(me,d.Activator||'Player',z.u,z.q)&&(!d.ValidCard||fgEV(c,d.ValidCard,z.ctx));});}
function fgEstAlvo(c,lado,src){if(!src)return false;const L=fgEst('CantTarget',['ValidTarget','ValidSource','ValidSA','Activator','AffectedZone']);if(!L.length)return false;const me=xUid();let f=null;try{f=xCarta(String(src));}catch(er){}const sp=!!f&&/Instant|Sorcery/.test(xInfo(f).tipo||'');
  return L.some(z=>{const d=z.d;if(d.AffectedZone&&d.AffectedZone!=='Battlefield')return false;if(!d.ValidTarget||!fgEV(c,d.ValidTarget,z.ctx))return false;if(d.Activator&&!fgJogV(me,d.Activator,z.u,z.q))return false;
    if(d.ValidSA){const w=String(d.ValidSA).split(',');if(!(sp?w.includes('Spell'):w.some(x=>/^(Activated|Triggered)$/.test(x))))return false;}
    if(d.ValidSource){if(!f)return false;const vs=String(d.ValidSource).replace(/(^|,)Spell\./g,'$1Card.');if(/Self/.test(vs))return false;if(!fgEV(f,vs.replace(/\+?(OppCtrl|YouCtrl)/g,''),z.ctx))return false;}return true;});}
function fgEstTou(c){return fgEst('CombatDamageToughness',['ValidCard']).some(z=>fgEV(c,z.d.ValidCard,z.ctx));}
function fgEstSemB(a){const c=a.c,tn=(X.sala||{}).turno||0;if(!fgEst('AssignCombatDamageAsUnblocked',['ValidCard','Optional']).some(z=>fgEV(c,z.d.ValidCard,z.ctx)))return false;if(!c.__acu||c.__acu.t!==tn)c.__acu={t:tn,v:XBOT?1:(confirm(`${c.n} foi bloqueada. Causar o dano de combate como se não tivesse sido bloqueada (no jogador)?`)?1:0)};return !!c.__acu.v;}
function xNaoCompra(){const z=fgEstJog('CantDraw',xUid(),['DrawLimit']);if(!z)return '';const n=(xTT().cmp||0)+(xTT().cmpD||0);if(z.d.DrawLimit!=null&&n<+z.d.DrawLimit)return '';return z.q.n;}
/* 704.5b: comprou com o grimório vazio = perde (Laboratory Maniac / Jace, Wielder of Mysteries: vence no lugar) */
function xBibV(e){if(e!==X.eu)return;const w=e.campo.find(q=>!q.fd&&/If you would draw a card while your library has no cards in it, you win the game instead/i.test(xNorm(xInfo(q).tx||'',q.n)));if(w){if(!e.vbV){e.vbV=1;xLog(`${w.n}: ia comprar com o grimório vazio, VENCE o jogo`);xFazDepois([{op:'vence'}],{nm:w.n,k:w.k,al:[],x:0,tc:{},sc:{}});}return;}if(!e.bibV){e.bibV=1;xLog('tentou comprar com o grimório vazio: perde o jogo (regra 704.5b)');}}
"""
P.append(("/* E18 estáticas do Forge", "function fgAplRed(cs,rd){", FGE, 'antes'))
# bloqueio: CantBlock / CantBlockBy / travessia ignorada / mínimo e máximo de bloqueadores
P.append(("{const r0=fgEstBlq(a,c);", "function xBlqErr(a,c){const va=xPT(a),vb=xPT(c),", "function xBlqErr(a,c){/* E18 */{const r0=fgEstBlq(a,c);if(r0)return r0;}const va=xPT(a),vb=xPT(c),", 'troca'))
P.append(("!fgEstIgnW(w,c)", "if(va.kw.has(w)&&X.eu.campo", "if(va.kw.has(w)&&!fgEstIgnW(w,c)&&X.eu.campo", 'troca'))
P.append(("/* E18 min/max bloqueadores */", "for(const q of at)if(xPT(q).kw.has('menace')&&e.campo.filter(c=>c.bl===q.k).length===1)return xAv(",
"/* E18 min/max bloqueadores */for(const q of at){const L=e.campo.filter(c=>c.bl===q.k),n=L.length;if(!n)continue;for(const z of fgEst('MinMaxBlocker',['ValidCard','Min','Max'])){if(!fgEV(q,z.d.ValidCard,z.ctx))continue;const mi=+(z.d.Min||0),mx=z.d.Max!=null?+z.d.Max:99;if(n>=mi&&n<=mx)continue;if(XBOT){(n<mi?L:L.slice(mx)).forEach(c=>c.bl='');xLog(`${q.n}: bloqueio desfeito (${n<mi?'precisa de '+mi+' ou mais':'no máximo '+mx} bloqueador(es), ${z.q.n})`);break;}return xAv(`${q.n}: ${n<mi?'só pode ser bloqueada por '+mi+' ou mais criaturas':'não pode ser bloqueada por mais de '+mx+' criatura(s)'} (${z.q.n}).`);}}\n    ", 'antes'))
# ataque: CantAttack (sem alvo específico) e CanAttackDefender
P.append(("||fgEstDef(c))&&!v.pz&&!fgEstAtk(c)", "&&!(c.sk&&!v.kw.has('haste'))&&!v.kw.has('defender')&&!v.pz;}", "&&!(c.sk&&!v.kw.has('haste'))&&(!v.kw.has('defender')||fgEstDef(c))&&!v.pz&&!fgEstAtk(c);}", 'troca'))
# conjurar: lampejo dado por estática e "não pode conjurar"
P.append(("fgEstNao(c,z);if(e2)", "const er=xPode(c.semVel?{inst:1}:i);if(er)return xAv(er);",
"const er=xPode(c.semVel?{inst:1}:fgEstFlash(c)?Object.assign({},i,{inst:1}):i);if(er)return xAv(er);{const e2=fgEstNao(c,z);if(e2)return xAv(e2);}", 'troca'))
P.append(("if(xPode(fgEstFlash(c)", "pode=(e,c,z)=>{const i=xInfo(c);if(xPode(i))return false;", "pode=(e,c,z)=>{const i=xInfo(c);if(xPode(fgEstFlash(c)?Object.assign({},i,{inst:1}):i)||fgEstNao(c,z))return false;", 'troca'))
# ativar: CantBeActivated (habilidades e mana)
P.append(("{const e2=fgEstAtv(c,hb);", "const hb=xHabs(c)[j];if(!hb)return;", "const hb=xHabs(c)[j];if(!hb)return;{const e2=fgEstAtv(c,hb);if(e2)return xAv(e2);}", 'troca'))
P.append(("if(fgEstAtv(c,hb))return false;", "function xHabOk(c,hb){if(hb.pw)return false;", "function xHabOk(c,hb){if(hb.pw)return false;if(fgEstAtv(c,hb))return false;", 'troca'))
P.append(("if(c.tap||fgEstMnNao(c))", "function xFontes(e){const f=[];for(const c of e.campo){if(c.tap)continue;", "function xFontes(e){const f=[];for(const c of e.campo){if(c.tap||fgEstMnNao(c))continue;", 'troca'))
# alvo: CantTarget
P.append(("if(fgEstAlvo(c,lado,src))", "function xBlinda(c,lado,src){", "function xBlinda(c,lado,src){if(fgEstAlvo(c,lado,src))return true;", 'troca'))
# vida: CantGainLife
P.append(("/* E18 não ganha vida */", "if(e.__vv!=null&&e.vida>e.__vv){/* E16 dobra vida */",
"/* E18 não ganha vida */if(e.__vv!=null&&e.vida>e.__vv){const z=fgEstJog('CantGainLife',xUid());if(z){xLog(`não pode ganhar vida (${z.q.n}): +${e.vida-e.__vv} ignorado`);e.vida=e.__vv;}}if(e.__vv!=null&&e.vida>e.__vv){/* E16 dobra vida */", 'troca'))
# comprar: CantDraw / grimório vazio
P.append(("function xCmp1(e){/* E18 */", "function xCmp1(e){const c=e.bib.shift();",
"function xCmp1(e){/* E18 */if(e===X.eu){const nc=xNaoCompra();if(nc){xLog(`não pôde comprar (${nc})`);return 0;}}if(!e.bib.length){xBibV(e);return 0;}const c=e.bib.shift();", 'troca'))
P.append(("{if(xCmp1(e))q0++;}", "for(let q=0;q<n;q++)if(e.bib.length){xCmp1(e);q0++;}if(s.rm)it.rem=q0;", "for(let q=0;q<n;q++){if(xCmp1(e))q0++;}if(s.rm)it.rem=q0;", 'troca'))
P.append(("xTT().cmpD=1;", "else if(e.bib.length){const d=e.bib.shift();d.cT=s.turno;e.mao.push(d);t=' e comprou 1';xMilagre(d);}else t=' e não tinha carta pra comprar (grimório vazio = derrota)';",
"else if(xNaoCompra())t=` e não pôde comprar (${xNaoCompra()})`;else if(e.bib.length){const d=e.bib.shift();d.cT=s.turno;e.mao.push(d);xTT().cmpD=1;t=' e comprou 1';xMilagre(d);}else{xBibV(e);t=e.bibV?' e não tinha carta pra comprar: perdeu o jogo (grimório vazio)':' e não tinha carta pra comprar';}", 'troca'))
P.append(("(s.jog||[]).length>2;/* 103.8c */", "const cp=s.turno!==1;", "const cp=s.turno!==1||(s.jog||[]).length>2;/* 103.8c */", 'troca'))
P.append(("||!!p.bibV));", "(p.vida<=0||(p.dc||0)>=21||(p.ven||0)>=10));", "(p.vida<=0||(p.dc||0)>=21||(p.ven||0)>=10||!!p.bibV));", 'troca'))
P.append(("bibV:e.bibV||0,", "dc:e.dc,imp:e.imp,", "dc:e.dc,bibV:e.bibV||0,imp:e.imp,", 'troca'))
P.append(("bibV:a.bibV||0,", "dc:a.dc||0,imp:", "dc:a.dc||0,bibV:a.bibV||0,imp:", 'troca'))
P.append(("p.bibV?'comprou com o grimório vazio'", "${p.vida<=0?'vida '+p.vida:(p.dc||0)>=21?", "${p.bibV?'comprou com o grimório vazio':p.vida<=0?'vida '+p.vida:(p.dc||0)>=21?", 'troca'))
P.append(("o 1º mulligan é grátis", "vai pôr ${e.mull} no fundo", "vai pôr ${xMax()>2?e.mull-1:e.mull} no fundo${xMax()>2&&e.mull===1?' (na mesa de 3+ o 1º mulligan é grátis)':''}", 'troca'))
# xVarre: grimório vazio com anjo, comandante volta (903.9a) e anexos ilegais (704.5m/n)
P.append(("/* E18 sba */", "\n  if(!X.op)return mud;",
r"""
  /* E18 sba */if(e.bibV&&xNaoPerde(e)){e.bibV=0;xLog('não perdeu por comprar com o grimório vazio (não pode perder o jogo)');}
  for(const z of ['cem','exi'])for(const c of e[z].slice()){if(!c.cmd||c.ph||c.cmdN)continue;if(XBOT||c.cmdP===1){e[z].splice(e[z].indexOf(c),1);delete c.cmdP;delete c.exS;delete c.exAte;e.cmdz.push(c);xLog(`${c.n} (comandante) voltou pra zona de comando`);mud=1;}else if(!c.cmdP){c.cmdP=2;setTimeout(()=>{if(!e[z].includes(c))return;if(confirm(`${c.n} (seu comandante) foi pro ${z==='cem'?'cemitério':'exílio'}. Mandar pra zona de comando?`))c.cmdP=1;else c.cmdN=1;if(xVarre())xSobe();xPintaEu();},250);}}
  for(const c of e.campo.slice()){if(!c.an||/^P:/.test(c.an)||c.bst||c.rcf||c.mut||c.fd)continue;const i=xInfo(c);if(!i.aura&&!i.equip)continue;if(!xExiste(c.an))continue;const t=xAchaK(c.an);if(!t||t===c)continue;let ruim='';
    if(i.equip){if(!xCri(t))ruim='não é criatura';else if(xProtDe(t,c))ruim='tem proteção';if(ruim){c.an='';xLog(`${c.n} soltou de ${t.n} (${ruim})`);mud=1;}continue;}
    const ti=xInfo(t);if(i.enc==='creature'&&!xCri(t))ruim='não é mais criatura';else if(i.enc==='land'&&!ti.land)ruim='não é terreno';else if(i.enc==='artifact'&&!/Artifact/.test(ti.tipo||'')&&!t.art)ruim='não é artefato';else if(i.enc==='planeswalker'&&!ti.pw)ruim='não é planeswalker';else if(xProtDe(t,c))ruim='tem proteção';
    if(ruim){xLog(`${c.n} foi pro cemitério: ${t.n} ${ruim} (aura ilegal)`);xMorre(c);mud=1;}}
  if(!X.op)return mud;""", 'troca'))
# 903.9b: comandante que iria pra mão ou grimório pode ir pra zona de comando
P.append(("/* E18 903.9b */", "function xSai(c,z){if(z==='cem')return xMorre(c);",
"function xSai(c,z){if(z==='cem')return xMorre(c);/* E18 903.9b */if(c.cmd&&(z==='bib'||z==='mao')&&(XBOT?z==='bib':confirm(`${c.n} (comandante) iria pra ${z==='mao'?'mão':'o grimório'}. Mandar pra zona de comando?`))){xLog(`${c.n} (comandante) foi pra zona de comando em vez de ${z==='mao'?'mão':'grimório'}`);z='cmdz';}", 'troca'))
# 704.6c: 21 de dano do MESMO comandante (parceiros contam separado)
P.append(("g.cmK[a.c.n]", "if(a.c.cmd)g.cmd+=r;", "if(a.c.cmd){g.cmd+=r;g.cmK=g.cmK||{};g.cmK[a.c.n]=(g.cmK[a.c.n]||0)+r;}", 'troca'))
P.append(("const K0=g.cmK", "if(g.cmd){e.dcm=e.dcm||{};e.dcm[g.de]=(e.dcm[g.de]||0)+g.cmd;e.dc=Math.max(e.dc||0,...Object.values(e.dcm));}",
"if(g.cmd){e.dcm=e.dcm||{};const K0=g.cmK||{'':g.cmd};for(const [n0,v0] of Object.entries(K0)){const kk=n0?g.de+'|'+n0:g.de;e.dcm[kk]=(e.dcm[kk]||0)+v0;}e.dc=Math.max(e.dc||0,...Object.values(e.dcm));}", 'troca'))
# combate: dano pela resistência (Doran) e dano como se não bloqueada (Thorn Elemental)
P.append(("fgEstTou(c)?v.t:v.p", "P:(pvOk(c,u)||c.nCD===(s.turno||0))?0:Math.max(0,v.p),", "P:(pvOk(c,u)||c.nCD===(s.turno||0))?0:Math.max(0,fgEstTou(c)?v.t:v.p),", 'troca'))
P.append(("||fgEstSemB(a)){bate", "if(!bs.length){bate(a,r);deu=r;}", "if(!bs.length||fgEstSemB(a)){bate(a,r);deu=r;}", 'troca'))
# terreno: CantPlayLand
P.append(("/* E18 não joga terreno */", "function xTerMax(){", "function xTerMax(){/* E18 não joga terreno */if(fgEst('CantPlayLand',['Player','ValidCard','Origin']).some(z=>fgJogV(xUid(),z.d.Player||'Player',z.u,z.q)&&(!z.d.ValidCard||z.d.ValidCard==='Land')&&(!z.d.Origin||z.d.Origin==='Hand')))return 0;", 'troca'))


# ---------- E19. Contínuas do Forge (613) que o texto não pegava: bônus/penalidade de P/R e habilidades em criaturas de todos ou dos oponentes
# (Elesh Norn "-2/-2 nos oponentes", Night of Souls' Betrayal, Slivers, Crusade, Bad Moon...). "you control", equipamento, aura e "esta criatura" continuam pelo texto. ----------
P.append(("function fgCont(){", "function fgAplRed(cs,rd){", r"""/* E19 contínuas do Forge (613): cache curto + trava de recursão (Affected com poder chama xPT) */
function fgCont(){const s=X.sala||{},sig=fgCampos().map(([cp])=>cp.map(q=>q.k+(q.fd?'f':'')).join('.')).join(',')+'|'+(s.turno||0)+'|'+(s.vez||'')+'|'+(s.fase||0);const C=X.__fct;if(C&&C.sig===sig&&Date.now()-C.t<150)return C.L;
  const L=[],pv=X.__inCont;X.__inCont=1;try{for(const z of fgEst('Continuous',['Affected','AddPower','AddToughness','AddKeyword','AffectedZone'])){const d=z.d,af=String(d.Affected||'');if(!af||(d.AffectedZone&&d.AffectedZone!=='Battlefield'))continue;
      if(/YouCtrl|Self|EquippedBy|EnchantedBy|AttachedBy|ChosenCard|Remembered|Imprinted|Targeted|ChosenType|ChosenPlayer|wasCast|attacking|blocking/.test(af))continue;if(!/Creature|Sliver/.test(af))continue;
      const num=v=>{if(v==null||v==='')return 0;if(/^[+-]?\d+$/.test(v))return +v;let n=null;try{n=fgConta(v,z.ctx);}catch(er){}return typeof n==='number'?n:null;};const ap=num(d.AddPower),at=num(d.AddToughness);if(ap===null||at===null)continue;
      const kw=String(d.AddKeyword||'').split('&').map(x=>x.trim().toLowerCase()).filter(x=>x&&KWS.includes(x));if(!ap&&!at&&!kw.length)continue;L.push({af,ap,at,kw,ctx:z.ctx,q:z.q});}}finally{X.__inCont=pv;}
  X.__fct={sig,t:Date.now(),L};return L;}
""", 'antes'))
P.append(("/* E19 contínuas */", "  /* bônus de emblema */", "  /* E19 contínuas */if(!X.__inCont&&(xInfo(c).cri||c.tok||xCri(c))){const L=fgCont();if(L.length){X.__inCont=1;try{for(const z of L)if(fgEV(c,z.af,z.ctx)){p+=z.ap;t+=z.at;z.kw.forEach(x=>kw.add(x));}}finally{X.__inCont=0;}}}\n  /* bônus de emblema */", 'troca'))


# ---------- E20. Regras completas, rodada 2: estáticas da própria carta e características definidas (604.3/613: Tarmogoyf, Wild Nacatl, Knight of Malice, Markov Crusader...),
# limite de mão (402.2/514.1: Reliquary Tower, Spellbook), Seedborn Muse (502.3), hexproof/shroud de jogador (702.11d/702.18: Leyline of Sanctity),
# "ataca todo combate se puder" (508.1d), "não pode atacar você" e Propaganda/Ghostly Prison (508.1g/h: pagar pra atacar) ----------
P.append(("function xSelfE(c){", "function fgAplRed(cs,rd){", r"""/* E20 estáticas da própria carta / característica definida (lidas do Forge, avaliadas na hora) */
const XSE=new Map(),XSE_OK=new Set(['AffectedDefined','Affected','CharacteristicDefining','AddPower','AddToughness','AddKeyword','SetPower','SetToughness','AffectedZone']);
function xSelfE(c){if(!c||(c.tok&&!c.cp)||c.fd||c.__se)return null;const st=fgDe(c);if(!st||!st.S)return null;const ck=c.n+(c.face?'|v':'');let L=XSE.get(ck);
  if(L===undefined){L=[];for(const l of st.S){if(!/Mode\$ Continuous/.test(l))continue;const {d}=fgPP(l);if(!(d.AffectedDefined==='Self'||d.CharacteristicDefining==='True'||/^(Card|Creature)\.Self$/.test(d.Affected||'')))continue;
      if(Object.keys(d).some(k=>!FGE_OK.has(k)&&!XSE_OK.has(k)))continue;if(d.AffectedZone&&d.AffectedZone!=='Battlefield')continue;if(!['AddPower','AddToughness','AddKeyword','SetPower','SetToughness'].some(k=>d[k]!=null))continue;L.push(d);}
    if(!L.length)L=null;XSE.set(ck,L);}
  if(!L)return null;const naC=fgCampos().find(([cp])=>cp.includes(c)),u=naC?naC[1]:xUid(),ctx={eu:u,src:c.k,sv:st.sv||{}},vz=(X.sala||{}).vez,o={sp:null,st:null,ap:0,at:0,kw:[]};
  c.__se=1;const av0=fgAv;let av=0;fgAv=()=>{av++;};
  try{for(const d of L){if(!naC&&d.CharacteristicDefining!=='True')continue;if(d.Affected&&!/^(Card|Creature)\.Self$/.test(d.Affected)&&!fgValid(c,d.Affected,ctx))continue;
      if(d.Condition&&!((d.Condition==='PlayerTurn'&&vz===u)||(d.Condition==='NotPlayerTurn'&&vz&&vz!==u)))continue;
      av=0;let cd=null;try{const d2=Object.assign({},d);delete d2.Condition;cd=fgCond(d2,ctx);}catch(er){cd=null;}if(cd!==true||av)continue;
      const num=v=>{if(v==null||v==='')return null;if(/^[+-]?\d+$/.test(v))return +v;let n=null;try{n=fgConta(v,ctx);}catch(er){}return (typeof n==='number'&&!av)?n:null;};
      const sp=num(d.SetPower),sT=num(d.SetToughness),ap=num(d.AddPower),at=num(d.AddToughness);if((d.SetPower!=null&&sp===null)||(d.SetToughness!=null&&sT===null)||(d.AddPower!=null&&ap===null)||(d.AddToughness!=null&&at===null))continue;
      if(sp!==null)o.sp=sp;if(sT!==null)o.st=sT;o.ap+=ap||0;o.at+=at||0;String(d.AddKeyword||'').split('&').map(x=>x.trim().toLowerCase()).filter(x=>x&&KWS.includes(x)).forEach(x=>o.kw.push(x));}}
  finally{fgAv=av0;delete c.__se;}return o;}
/* E20 limite de mão: 7, "no maximum hand size", "maximum hand size is N", "+N" */
function xMaoMax(){const e=X.eu;if(!e)return 7;if(e.semMax)return 1e9;let n=7,ad=0;for(const z of fgEst('Continuous',['Affected','SetMaxHandSize','RaiseMaxHandSize'])){if(!fgJogV(xUid(),z.d.Affected,z.u,z.q))continue;const sm=z.d.SetMaxHandSize,rm=z.d.RaiseMaxHandSize;if(sm==='Unlimited')return 1e9;if(sm!=null&&/^\d+$/.test(sm))n=+sm;if(rm!=null){let v=/^-?\d+$/.test(rm)?+rm:null;if(v===null)try{v=fgConta(rm,z.ctx);}catch(er){}if(typeof v==='number')ad+=v;}}return Math.max(0,n+ad);}
/* E20 jogador com hexproof/shroud (Leyline of Sanctity, Orbs of Warding, Aegis of the Gods) */
function fgPJHex(u){return fgEst('Continuous',['Affected','AddKeyword']).some(z=>{if(!/^(You|Player|Opponent)/.test(z.d.Affected||'')||!fgJogV(u,z.d.Affected,z.u,z.q))return false;const ks=String(z.d.AddKeyword||'').split('&').map(x=>x.trim().toLowerCase());return ks.includes('shroud')||(ks.includes('hexproof')&&u!==xUid());});}
""", 'antes'))
# xPT: base pela característica definida + bônus da própria carta
P.append(("const i=xInfo(c),se=xSelfE(c);", "function xPT(c){const i=xInfo(c);let p=", "function xPT(c){const i=xInfo(c),se=xSelfE(c);let p=", 'troca'))
P.append(("(se&&se.sp!=null?se.sp:i.p)", "c.ani&&c.ani.p!=null?c.ani.p:i.p)+(c.cnt||0)", "c.ani&&c.ani.p!=null?c.ani.p:(se&&se.sp!=null?se.sp:i.p))+(c.cnt||0)", 'troca'))
P.append(("(se&&se.st!=null?se.st:i.t)", "c.ani&&c.ani.t!=null?c.ani.t:i.t)+(c.cnt||0)", "c.ani&&c.ani.t!=null?c.ani.t:(se&&se.st!=null?se.st:i.t))+(c.cnt||0)", 'troca'))
P.append(("/* E20 da própria carta */", "  /* E19 contínuas */", "  /* E20 da própria carta */if(se){p+=se.ap;t+=se.at;se.kw.forEach(x=>kw.add(x));}\n  /* E19 contínuas */", 'troca'))
# limite de mão
P.append(("e.mao.length>xMaoMax()", "e.mao.length>7&&!e.semMax", "e.mao.length>xMaoMax()", 'todas'))
P.append(("e.mao.length-xMaoMax()", "e.mao.length-7", "e.mao.length-xMaoMax()", 'todas'))
# jogador com hexproof/shroud
P.append(("if(!dano&&fgPJHex(u))", "function xPJBloq(u,src,dano){", "function xPJBloq(u,src,dano){if(!dano&&fgPJHex(u))return true;", 'troca'))
# Seedborn Muse: desvira no passo de desvirar dos outros
P.append(("/* E20 Seedborn */", "function xTurno(){const s=X.sala,e=X.eu,me=xUid();if(!s||!e)return;let mud=0;",
"function xTurno(){const s=X.sala,e=X.eu,me=xUid();if(!s||!e)return;let mud=0;/* E20 Seedborn */if(s.turno&&s.vez&&s.vez!==me&&X.__uoT!==s.turno){X.__uoT=s.turno;const L=fgEst('UntapOtherPlayer',['ValidCard']).filter(z=>z.u===me);if(L.length){let n=0;for(const c of e.campo)if(c.tap&&!c.nd&&L.some(z=>fgEV(c,z.d.ValidCard,z.ctx))){c.tap=0;n++;}if(n){xLog(`desvirou ${n} permanente(s) no turno de ${xNomeU(s.vez)} (${L[0].q.n})`);mud=1;}}}", 'troca'))
# ataque: ataca se puder, não pode atacar você, pagar pra atacar
P.append(("/* E20 MustAttack */", "{const me0=xUid(),D=[...new Set(e.campo.filter(c=>c.atk&&/^P:/.test(c.alv||'')).map(c=>c.alv.slice(2)))],OURO=",
r"""/* E20 MustAttack */{const MA=fgEst('MustAttack',['ValidCreature']);if(MA.length)for(const c of e.campo)if(!c.atk&&xPodeAtk(c)&&MA.some(z=>fgEV(c,z.d.ValidCreature,z.ctx))){c.alv='P:'+xOutro();c.atk=xPT(c).kw.has('vigilance')?1:2;if(c.atk===2)c.tap=1;xLog(`${xNomeF(c)} ataca todo combate se puder: atacou`);}}
    /* E20 não pode atacar você / pagar pra atacar (Propaganda, Ghostly Prison) */{const ehVc=z=>/(^|,)You(,|$)/.test(String(z.d.Target||'')),CA=fgEst('CantAttack',['ValidCard','Target']).filter(ehVc),CU=fgEst('CantAttackUnless',['ValidCard','Target','Cost']).filter(z=>ehVc(z)&&/^\{?\d+\}?$/.test(String(z.d.Cost||'').trim()));
      if(CA.length||CU.length){const me1=xUid(),bar=(c,u)=>CA.some(z=>z.u===u&&fgEV(c,z.d.ValidCard,z.ctx));
        for(const c of e.campo.filter(c=>c.atk&&/^P:/.test(c.alv||''))){const u=c.alv.slice(2);if(!bar(c,u))continue;const o=xVivos().filter(w=>w!==me1&&w!==u&&!bar(c,w))[0];if(o){c.alv='P:'+o;xLog(`${xNomeF(c)} não pode atacar ${xNomeU(u)}: atacou ${xNomeU(o)}`);}else{c.atk=0;c.tap=0;c.alv='';xLog(`${xNomeF(c)} não pode atacar ${xNomeU(u)}`);}}
        const porU={};for(const c of e.campo.filter(c=>c.atk&&/^P:/.test(c.alv||''))){const u=c.alv.slice(2);for(const z of CU)if(z.u===u&&fgEV(c,z.d.ValidCard,z.ctx)){const o=porU[u]=porU[u]||{n:0,L:new Set(),q:z.q};o.n+=+String(z.d.Cost).replace(/\D/g,'');o.L.add(c);}}
        for(const [u,o] of Object.entries(porU)){let r=o.n?xPaga(e,xCusto('{'+o.n+'}'),0):{ok:1};if(!r.ok&&XBOT&&o.L.size>1){const per=o.n/o.L.size,LL=[...o.L].sort((x,y)=>xPT(y).p-xPT(x).p);for(let m=LL.length-1;m>=1;m--){const r2=xPaga(e,xCusto('{'+Math.ceil(per*m)+'}'),0);if(r2.ok){for(const c of LL.slice(m)){c.atk=0;c.tap=0;c.alv='';o.L.delete(c);}o.n=Math.ceil(per*m);r=r2;xLog(`${o.q.n}: pagou só por ${m} atacante(s)`);break;}}}if(r.ok&&(XBOT||confirm(`${o.q.n}: pagar {${o.n}} pra atacar ${xNomeU(u)} com ${o.L.size} criatura(s)?`))){const pg=o.n?xAplica(e,r):'';xLog(`pagou {${o.n}} pra atacar ${xNomeU(u)} (${o.q.n})${pg&&pg!=='ok'?' · '+pg:''}`);}else{for(const c of o.L){c.atk=0;c.tap=0;c.alv='';}xLog(`não pagou {${o.n}} (${o.q.n}): ${o.L.size} criatura(s) não atacam ${xNomeU(u)}`);}}}}
    """, 'antes'))


P.append(("/* E20 Tarmogoyf */", "function fgConta(v,ctx,fundo){if(v==null||v==='')return 1;v=String(v).trim().replace(/^\\+/,'');", "function fgConta(v,ctx,fundo){if(v==null||v==='')return 1;v=String(v).trim().replace(/^\\+/,'');/* E20 Tarmogoyf */if(v==='Count$ValidGraveyard Card$CardTypes'){const T=new Set();for(const p of [X.eu,...Object.values(X.ops||{})])for(const c of (p&&p.cem)||[])for(const w of String(xInfo(c).tipo||'').split(/[\\s\u2014-]+/))if(/^(Artifact|Battle|Creature|Enchantment|Instant|Kindred|Tribal|Land|Planeswalker|Sorcery)$/.test(w))T.add(w==='Tribal'?'Kindred':w);return T.size;}", 'troca'))


# ---------- E21. Regras completas, rodada 3: gatilho de entrar no campo desligado (Torpor Orb, Hushwing Gryff, Tocatli Honor Guard) e dobrado
# (Panharmonicon, Yarok, Twinflame Travelers...) (603.2), e "você não pode receber marcadores de veneno" (Melira, Solemnity) ----------
P.append(("const __dis=fgEst('DisableTriggers'", "xTT().ent.push(c);c.etT=(X.sala||{}).turno;xEtbRep(c);xEtbEsc(c);xP3Etb(c);if(!c.tok||c.cp)xGatilho(c);",
"xTT().ent.push(c);c.etT=(X.sala||{}).turno;xEtbRep(c);xEtbEsc(c);xP3Etb(c);const __dis=fgEst('DisableTriggers',['ValidCause','ValidMode','Destination','ValidCard']).find(z=>/ChangesZone/.test(z.d.ValidMode||'ChangesZone')&&(!z.d.Destination||/Battlefield/.test(z.d.Destination))&&fgEV(c,z.d.ValidCause||'Card',z.ctx)&&(!z.d.ValidCard||fgEV(c,String(z.d.ValidCard).replace(/\\+inZoneBattlefield/g,''),z.ctx)));const __PH=__dis?[]:fgEst('Panharmonicon',['ValidMode','ValidCard','ValidCause','Destination']).filter(z=>z.u===xUid()&&/ChangesZone/.test(z.d.ValidMode||'')&&(!z.d.Destination||/Battlefield/.test(z.d.Destination))&&fgEV(c,z.d.ValidCause||'Card',z.ctx));if(__dis){if(xEtbTx(xInfo(c).tx||'',c.n))xLog(`${c.n} entrou sem disparar gatilhos (${__dis.q.n})`);}else if(!c.tok||c.cp){xGatilho(c);if(!xInfo(c).saga&&xEtbTx(xInfo(c).tx||'',c.n))for(const z of __PH)if(fgEV(c,z.d.ValidCard||'Card',z.ctx)){xLog(`${z.q.n}: o gatilho de ${c.n} dispara mais uma vez`);xGatilho(c);}}", 'troca'))
P.append(("X.__phZ=__z,xGatCampo(", "\n  xGatCampo(/Whenever (another |a |an |one or more )?((?:nontoken )?[A-Za-z -]*?)s? (?:enters?(?: the battlefield)? under your control",
"\n  for(const __z of (__dis?[]:[null,...__PH]))X.__phZ=__z,xGatCampo(/Whenever (another |a |an |one or more )?((?:nontoken )?[A-Za-z -]*?)s? (?:enters?(?: the battlefield)? under your control", 'troca'))
P.append(("const __pz=X.__phZ;", "function xGatCampo(re,rot,f,menos,tc){let n=0;", "function xGatCampo(re,rot,f,menos,tc){const __pz=X.__phZ;X.__phZ=null;let n=0;", 'troca'))
P.append(("if(__pz&&!fgEV(c,", "for(const c of X.eu.campo.slice()){if(c===menos||(c.tok&&!c.cp))continue;", "for(const c of X.eu.campo.slice()){if(c===menos||(c.tok&&!c.cp))continue;if(__pz&&!fgEV(c,__pz.d.ValidCard||'Card',__pz.ctx))continue;", 'troca'))
P.append(("/* E21 veneno */", "xGanhouVida(e.vida-e.__vv);}e.__vv=e.vida;",
"xGanhouVida(e.vida-e.__vv);}e.__vv=e.vida;/* E21 veneno */if(e.__vn!=null&&(e.ven||0)>e.__vn){const z=fgEst('CantPutCounter',['ValidPlayer','CounterType','ValidCard']).find(z=>z.d.ValidPlayer&&fgJogV(xUid(),z.d.ValidPlayer,z.u,z.q)&&(!z.d.CounterType||/Poison/i.test(z.d.CounterType)));if(z){xLog(`não pode receber marcadores de veneno (${z.q.n}): +${(e.ven||0)-e.__vn} ignorado`);e.ven=e.__vn;}}e.__vn=e.ven||0;", 'troca'))


# ---------- E22. Regras completas, rodada 4: jogar do topo do grimório (Future Sight, Bolas's Citadel, Courser of Kruphix, Mystic Forge...: MayPlay em Library),
# "não pode ser sacrificado" (Sigarda, Tajuru Preserver, Hithlain Rope: CantSacrifice), "dano não pode ser prevenido" (Leyline of Punishment, Questing Beast: CantPreventDamage),
# habilidade dada a um grupo (Cryptolith Rite, Goldspan Dragon, Great Divide Guide, Slivers: AddAbility) e regra do mundo (704.5k) ----------
P.append(("function xTopoPode(c){", "function fgAplRed(cs,rd){", r"""/* E22 jogar do topo do grimório */
const XTP_OK=['Affected','AffectedZone','MayPlay','MayLookAt','MayPlayLimit','MayPlayAltManaCost','MayPlayWithoutManaCost','MayPlayWithFlash','MayPlayDontGrantZonePermissions'];
function xTopoPode(c){const e=X.eu;if(!e||!c||e.bib[0]!==c)return null;const me=xUid(),T=xTT(),L=[];
  for(const z of fgEst('Continuous',XTP_OK)){if(z.u!==me||z.d.MayPlay!=='True'||!/Library/.test(z.d.AffectedZone||'')||!/TopLibrary/.test(z.d.Affected||''))continue;
    if(z.d.MayPlayLimit&&((T.topo||{})[z.q.k]||0)>=+z.d.MayPlayLimit)continue;
    const sp=String(z.d.Affected).split(',').map(a=>a.trim().replace(/\+TopLibrary\b/,'').replace(/\.TopLibrary\+/,'.').replace(/\.TopLibrary$/,'')).join(',');if(!fgEV(c,sp,z.ctx))continue;
    const am=z.d.MayPlayAltManaCost;if(am&&am!=='PayLife<ConvertedManaCost>')continue;L.push(Object.assign({},z,{alt:am?'vida':'',gr:z.d.MayPlayWithoutManaCost==='True'?1:0,fl:z.d.MayPlayWithFlash==='True'?1:0}));}
  return L.find(z=>z.gr)||L.find(z=>!z.alt)||L[0]||null;}
async function xTopoJoga(c){const e=X.eu,z=xTopoPode(c);if(!z)return xAv('Essa carta do topo não pode ser jogada agora.');const i=xInfo(c),ld=i.land&&!i.cri,mv=xMVc(c);
  if(!ld&&z.alt==='vida'&&!z.gr&&e.vida<mv)return xAv(`${z.q.n}: precisa de ${mv} de vida pra pagar.`);
  if(!ld&&(z.alt||z.gr))c.cuAlt='{0}';if(z.fl)c.semVel=1;try{await xConjura('bib',c.k);}finally{delete c.cuAlt;delete c.semVel;}
  if(e.bib.includes(c))return;const T=xTT();T.topo=T.topo||{};T.topo[z.q.k]=(T.topo[z.q.k]||0)+1;
  if(!ld&&z.alt==='vida'&&!z.gr){e.vida-=mv;xLog(`${z.q.n}: pagou ${mv} de vida em vez da mana de ${c.n}`);}
  xLog(`${ld?'jogou':'conjurou'} ${c.n} do topo do grimório (${z.q.n})`);xSobe();xPintaEu();}
function xTopoHtml(){const e=X.eu,c=e&&e.bib&&e.bib[0];if(!c)return '';const z=xTopoPode(c);if(!z)return '';return `<div class="x1-cmd"><small>Topo do grimório · dá pra jogar (${h(z.q.n)}${z.alt?': paga vida':''})</small>${xC(c,'bib')}</div>`;}
/* E22 não pode ser sacrificado: k = 'op' (efeito de oponente), 'custo' (custo seu), 'ef' (efeito seu) */
function xNaoSac(c,k){for(const z of fgEst('CantSacrifice',['ValidCard','ValidCause','ForCost'])){if(z.d.ForCost==='True'&&k!=='custo')continue;if(z.d.ForCost==='False'&&k==='custo')continue;
    const vc=String(z.d.ValidCause||'');if(/OppCtrl/.test(vc)&&(k!=='op'||!X.eu.campo.includes(c)||z.u!==xUid()))continue;if(/YouCtrl/.test(vc)&&k==='op')continue;
    if(fgEV(c,z.d.ValidCard||'Card',z.ctx))return z;}return null;}
const xSacOk=k=>c=>{const z=xNaoSac(c,k);return !z;};
/* E22 dano não pode ser prevenido */
function fgSemPrev(fc,cb){const L=fgEst('CantPreventDamage',['IsCombat','ValidSource']);if(!L.length)return false;
  if(!fc&&X.__dsn)for(const [cp] of fgCampos()){fc=cp.find(q=>q.n===X.__dsn);if(fc)break;}
  return L.some(z=>(z.d.IsCombat!=='True'||cb)&&(!z.d.ValidSource||(!!fc&&fgEV(fc,z.d.ValidSource,z.ctx))));}
/* E22 habilidade dada a um grupo (AddAbility): vira ani.gan (o mesmo caminho da habilidade dada por efeito) */
const XGS=new Map();
function xGanStD(z){const ks=String(z.d.AddAbility).split('&').map(x=>x.trim()).filter(Boolean),key=z.q.n+'|'+ks.join('&');if(XGS.has(key))return XGS.get(key);const sv=(fgDe(z.q)||{}).sv||{},A=[],MN=[],tx=[];let ok=true;
  for(const nm of ks){const q=fgPP(sv[nm]||'');if(q.k==='AB'&&q.api==='Mana'&&String(q.d.Cost||'').trim()==='T'&&Object.keys(q.d).every(k=>/^(AB|Cost|Produced|Amount|SpellDescription)$/.test(k))&&/^1?$/.test(q.d.Amount||'')){const pr=String(q.d.Produced||'');if(pr==='Any')MN.push('W','U','B','R','G');else if(/^[WUBRGC]$/.test(pr))MN.push(pr);else if(/^Combo [WUBRGC]( [WUBRGC])*$/.test(pr))MN.push(...pr.slice(6).split(' '));else{ok=false;break;}tx.push(fgDescr(q.d,sv));continue;}
    if(q.k!=='AB'||!q.api||q.api==='Mana'||q.d.ActivationZone||q.d.Planeswalker){ok=false;break;}const cu=fgCusto(q.d.Cost);if(cu.nao){ok=false;break;}let st=[];try{st=fgCadeia(q.d,q.api,{eu:z.u,src:z.q.k,sv,ganF:1});}catch(er){st=[{op:'nao'}];}if(!st.length||st.some(o=>o.op==='nao')){ok=false;break;}A.push(sv[nm]);tx.push(fgDescr(q.d,sv));}
  let g=null;if(ok){const vs={},fila=[...A];while(fila.length){const l=fila.shift();for(const w of String(l).match(/[A-Za-z][A-Za-z0-9_]*/g)||[])if(sv[w]!=null&&vs[w]==null){vs[w]=sv[w];fila.push(sv[w]);}}
    g={id:'s'+[...key].reduce((h,ch)=>(h*31+ch.charCodeAt(0))|0,7).toString(36),tx:tx.join('\n'),T:[],A,sv:vs,mn:[...new Set(MN)]};}XGS.set(key,g);return g;}
function xGanStA(){const e=X.eu;if(!e)return 0;const L=fgEst('Continuous',['Affected','AffectedDefined','AddAbility','AddPower','AddToughness','AddKeyword']).filter(z=>z.d.AddAbility&&(z.d.Affected||/^(Equipped|Enchanted)$/.test(z.d.AffectedDefined||''))&&(!z.d.AffectedDefined||/^(Equipped|Enchanted)$/.test(z.d.AffectedDefined)));let mud=0;
  for(const c of e.campo){if(c.fd||(c.ani&&c.ani.gan&&!c.ani.gS)||(c.ani&&c.ani.sem)||(c.tok&&!c.cp))continue;const gs=[];
    for(const z of L){if(z.d.AffectedDefined&&z.q.an!==c.k)continue;if(z.d.Affected&&!fgEV(c,z.d.Affected,z.ctx))continue;const g=xGanStD(z);if(g&&!gs.includes(g))gs.push(g);}
    let g=gs.length===1?gs[0]:gs.length?{id:gs.map(x=>x.id).join('+'),tx:gs.map(x=>x.tx).join('\n'),T:[],A:gs.flatMap(x=>x.A),sv:Object.assign({},...gs.map(x=>x.sv)),mn:[...new Set(gs.flatMap(x=>x.mn))]}:null;
    const cur=c.ani&&c.ani.gS?c.ani.gan:null;if((cur&&cur.id)===(g&&g.id))continue;mud=1;
    if(g)c.ani=Object.assign({kw:[]},c.ani||{},{gan:g,gS:1});else if(c.ani){delete c.ani.gan;delete c.ani.gS;if(Object.keys(c.ani).every(k=>k==='kw'&&!c.ani.kw.length))delete c.ani;}}
  return mud;}
""", 'antes'))
# mana entre aspas ("Creatures you control have "{T}: Add ..."") não é da própria carta
P.append(("/* E22 aspas */", "if(!/\\{T\\}/.test(cu)||", "/* E22 aspas */if(cu.includes('\"'))continue;if(!/\\{T\\}/.test(cu)||", 'troca'))
# habilidade dada + regra do mundo no xVarre
P.append(("/* E22 ganha */", "  /* E18 sba */", r"""  /* E22 ganha */if(xGanStA())mud=1;
  /* E22 mundo 704.5k */{const W=e.campo.filter(c=>!c.fd&&/\bWorld\b/.test(xInfo(c).tipo||''));if(W.length){const all=fgCampos().flatMap(([cp])=>cp.filter(q=>!q.fd&&/\bWorld\b/.test(xInfo(q).tipo||'')));if(all.length>1){const mx=Math.max(...all.map(q=>q.wts||0)),nM=all.filter(q=>(q.wts||0)===mx).length;for(const c of W)if((c.wts||0)<mx||nM>1){xLog(`regra do mundo (704.5k): ${c.n} foi pro cemitério`);xMorre(c);mud=1;}}}}
""", 'antes'))
P.append(("c.wts=Date.now();", "c.etT=(X.sala||{}).turno;xEtbRep(c);", "c.etT=(X.sala||{}).turno;c.wts=Date.now();xEtbRep(c);", 'troca'))
# tela: carta do topo jogável aparece embaixo da mão; limite de mão no rótulo
P.append(("${xTopoHtml()}", "<div class=\"x1-mao\">${e.mao.map(c=>xC(c,'mao')).join('')||'<p class=\"nota\">Mão vazia</p>'}</div>", "<div class=\"x1-mao\">${e.mao.map(c=>xC(c,'mao')).join('')||'<p class=\"nota\">Mão vazia</p>'}</div>${xTopoHtml()}", 'troca'))
P.append(("e.mao.length>xMaoMax()?' · <b", "e.mao.length>7?' · <b class=\"x1-ruim\">passou de 7", "e.mao.length>xMaoMax()?' · <b class=\"x1-ruim\">passou do limite (${xMaoMax()})", 'troca'))
P.append(("o.push(['topoC'", "function xOpcoes(z,c){const e=X.eu,s=X.sala||{},o=[],i=xInfo(c),me=xUid();",
"function xOpcoes(z,c){const e=X.eu,s=X.sala||{},o=[],i=xInfo(c),me=xUid();if(z==='bib'&&c===e.bib[0]){const tz=xTopoPode(c);if(tz)o.push(['topoC',i.land&&!i.cri?'▶ Jogar terreno do topo':`▶ Conjurar do topo ${tz.gr?'de graça':tz.alt?'pagando '+xMVc(c)+' de vida':i.custo?xSym(h(i.custo)):''}`]);}", 'troca'))
P.append(("if(op==='topoC')", "if(op==='cast')return xConjura(z,k);", "if(op==='topoC')return xTopoJoga(c);if(op==='cast')return xConjura(z,k);", 'troca'))
# bot: terreno e mágica do topo
P.append(("/* E22 bot topo */", "if(e.ter<xTerMax()){const ts=e.mao.filter(c=>{const i=xInfo(c);return i.land&&!i.cri;});if(ts.length){await xConjura('mao',ts[0].k);return 1;}}",
"if(e.ter<xTerMax()){const ts=e.mao.filter(c=>{const i=xInfo(c);return i.land&&!i.cri;});if(ts.length){await xConjura('mao',ts[0].k);return 1;}}/* E22 bot topo */{const tp=e.bib[0];if(tp&&e.ter<xTerMax()&&xInfo(tp).land&&!xInfo(tp).cri&&xTopoPode(tp)){await xTopoJoga(tp);if(!e.bib.includes(tp))return 1;}}", 'troca'))
P.append(("...(e.bib[0]&&!xInfo(e.bib[0]).land", "const l=[...e.mao.map(c=>['mao',c]),...e.cmdz.map(c=>['cmdz',c])]", "const l=[...e.mao.map(c=>['mao',c]),...e.cmdz.map(c=>['cmdz',c]),...(e.bib[0]&&!xInfo(e.bib[0]).land&&xTopoPode(e.bib[0])?[['bib',e.bib[0]]]:[])]", 'troca'))
P.append(("if(z==='bib'){const tz=xTopoPode(c);", "const pode=(e,c,z)=>{const i=xInfo(c);if(xPode(fgEstFlash(c)?Object.assign({},i,{inst:1}):i)||fgEstNao(c,z))return false;",
"const pode=(e,c,z)=>{const i=xInfo(c);if(xPode(fgEstFlash(c)?Object.assign({},i,{inst:1}):i)||fgEstNao(c,z))return false;if(z==='bib'){const tz=xTopoPode(c);if(!tz)return false;if(tz.gr)return true;if(tz.alt)return e.vida>xMVc(c)+8;}", 'troca'))
P.append(("if(z==='bib'){const e=X.eu,n=e.bib.length;", "async function solta(z,c,o={}){", "async function solta(z,c,o={}){if(z==='bib'){const e=X.eu,n=e.bib.length;mal=o.mal!=null?o.mal:ehMal(xInfo(c).tx,c.n);X.__bs=1;try{await xTopoJoga(c);}finally{X.__bs=0;mal=0;}return e.bib.length<n;}", 'troca'))
# não pode ser sacrificado
P.append(("e.campo.filter(xSacOk('op')).map(q=>({c:q,lado:'Seu'})));c=e.campo.find(q=>q.k===k&&",
"e.campo.map(q=>({c:q,lado:'Seu'})));c=e.campo.find(q=>q.k===k);}\n    if(!c)c=e.campo.slice().sort((a,b)=>pe(a)-pe(b))[0];xLog(`sacrificou ${c.n} (aniquilador)`)",
"e.campo.filter(xSacOk('op')).map(q=>({c:q,lado:'Seu'})));c=e.campo.find(q=>q.k===k&&!xNaoSac(q,'op'));}\n    if(!c)c=e.campo.filter(xSacOk('op')).sort((a,b)=>pe(a)-pe(b))[0];if(!c){xLog(`aniquilador: nada que possa ser sacrificado`);break;}xLog(`sacrificou ${c.n} (aniquilador)`)", 'troca'))
P.append(("let L=e.campo.filter(ok).filter(xSacOk(", "let L=e.campo.filter(ok);if(!L.length){if(v.descSe", "let L=e.campo.filter(ok).filter(xSacOk(v.de&&v.de!==xUid()?'op':'ef'));if(!L.length){if(v.descSe", 'troca'))
P.append(("const L=e.campo.filter(c=>!S.includes(c)).filter(xSacOk('op'));", "const L=e.campo.filter(c=>!S.includes(c));if(!L.length)break;", "const L=e.campo.filter(c=>!S.includes(c)).filter(xSacOk('op'));if(!L.length)break;", 'troca'))
P.append(("v.tp.includes(x))).filter(xSacOk('op'));", "const L=e.campo.filter(c=>xTiposC(c).some(x=>v.tp.includes(x)));", "const L=e.campo.filter(c=>xTiposC(c).some(x=>v.tp.includes(x))).filter(xSacOk('op'));", 'troca'))
P.append(("!xInfo(c).land&&!xNaoSac(c,'op')).sort((a,b)=>val(a)-val(b))", "const P=e.campo.filter(c=>!xInfo(c).land).sort((a,b)=>val(a)-val(b));if(P.length){xMorre(P[0]);feito.push('sacrificou '+P[0].n)", "const P=e.campo.filter(c=>!xInfo(c).land&&!xNaoSac(c,'op')).sort((a,b)=>val(a)-val(b));if(P.length){xMorre(P[0]);feito.push('sacrificou '+P[0].n)", 'troca'))
P.append(("!(g.cu.sac&&y===c)&&!xNaoSac(y,'custo'))", "const l=e.campo.filter(y=>fgValid(y,x.v,ctx)&&!(g.cu.sac&&y===c)).map(y=>({c:y,lado:'Seu'}));", "const l=e.campo.filter(y=>fgValid(y,x.v,ctx)&&!(g.cu.sac&&y===c)&&!xNaoSac(y,'custo')).map(y=>({c:y,lado:'Seu'}));", 'troca'))
P.append(("L=e.campo.filter(q=>xFiltro(f,q)&&!xNaoSac(q,'custo'));", "L=e.campo.filter(q=>xFiltro(f,q));if(L.length<n)return xAv(`${c.n}: precisa sacrificar", "L=e.campo.filter(q=>xFiltro(f,q)&&!xNaoSac(q,'custo'));if(L.length<n)return xAv(`${c.n}: precisa sacrificar", 'troca'))
P.append(("fgValid(c,s.v||'Permanent',ctx)&&!xNaoSac(c,'ef'))", "const L=e.campo.filter(c=>fgValid(c,s.v||'Permanent',ctx));if(!L.length){xLog(`${nm}: nada pra sacrificar", "const L=e.campo.filter(c=>fgValid(c,s.v||'Permanent',ctx)&&!xNaoSac(c,'ef'));if(!L.length){xLog(`${nm}: nada pra sacrificar", 'troca'))
P.append(("catch(er){return false;}}).filter(xSacOk('ef'))", "case 'sacOu':{const L=e.campo.filter(c=>{try{return fgValid(c,s.v.replace('StrictlyOther','Other'),{eu:me,src:it.k||'',sv:{}});}catch(er){return false;}})", "case 'sacOu':{const L=e.campo.filter(c=>{try{return fgValid(c,s.v.replace('StrictlyOther','Other'),{eu:me,src:it.k||'',sv:{}});}catch(er){return false;}}).filter(xSacOk('ef'))", 'troca'))
P.append(("x!=='Battle')).filter(xSacOk('ef'));", "const L=e.campo.filter(c=>xTiposC(c).some(x=>x!=='Battle'));if(!L.length)return fim();", "const L=e.campo.filter(c=>xTiposC(c).some(x=>x!=='Battle')).filter(xSacOk('ef'));if(!L.length)return fim();", 'troca'))
P.append(("e.campo.filter(art).filter(xSacOk('ef'))", "const L=e.campo.filter(art);if(!L.length){xLog(`${it.nm}: sem artefato pra sacrificar`)", "const L=e.campo.filter(art).filter(xSacOk('ef'));if(!L.length){xLog(`${it.nm}: sem artefato pra sacrificar`)", 'troca'))
P.append(("/* E22 sacV */", "\n        L.forEach(c=>xMorre(c));feito.push(L.length?'sacrificou '+L.map(c=>c.n).join(', '):'nada pra sacrificar');break;}", "\n        /* E22 sacV */{const L0=L.filter(c=>!xNaoSac(c,'ef'));L.length=0;L.push(...L0);}L.forEach(c=>xMorre(c));feito.push(L.length?'sacrificou '+L.map(c=>c.n).join(', '):'nada pra sacrificar');break;}", 'troca'))
# dano não pode ser prevenido
P.append(("if(fgSemPrev(fc,cb))return false;", "if(!fc&&!cb&&X.__dsn)for(const cp of", "if(fgSemPrev(fc,cb))return false;if(!fc&&!cb&&X.__dsn)for(const cp of", 'troca'))
P.append(("function xEscD(tc,tu,n){if(!(n>0))return n;if(fgSemPrev(", "function xEscD(tc,tu,n){if(!(n>0))return n;", "function xEscD(tc,tu,n){if(!(n>0))return n;if(fgSemPrev(null,0))return n;", 'troca'))
P.append(("(xPJBloq(u,a.c.n,1)&&!fgSemPrev(a.c,1))", "if(xPJBloq(u,a.c.n,1)||xPvD(null,u,a.c,1))r=0;", "if((xPJBloq(u,a.c.n,1)&&!fgSemPrev(a.c,1))||xPvD(null,u,a.c,1))r=0;", 'troca'))
P.append(("(!xProtDe(t.c,f.c)||fgSemPrev(f.c,1))", "&&!xProtDe(t.c,f.c)&&!xSurP(t,f)&&!xPvD(t.c,null,f.c,1)", "&&(!xProtDe(t.c,f.c)||fgSemPrev(f.c,1))&&!xSurP(t,f)&&!xPvD(t.c,null,f.c,1)", 'troca'))
P.append(("if(xPJBloq(t.slice(2),'',1)&&!fgSemPrev(", "if(xPJBloq(t.slice(2),'',1)){xLog(`${xNomeU(t.slice(2))} tem proteção: dano prevenido`);return;}", "if(xPJBloq(t.slice(2),'',1)&&!fgSemPrev(null,0)){xLog(`${xNomeU(t.slice(2))} tem proteção: dano prevenido`);return;}", 'troca'))


# ---------- E23. Contas "sua vida/mão/cemitério" pelo DONO da carta + ícones de habilidade nas criaturas (estilo Arena) ----------
# Serra Ascendant (Edigar, 01/12): Count$YourLifeTotal lia X.eu (quem está olhando a mesa). No cliente do oponente, com a vida DELE abaixo de 30, o Serra virava 1/1 sem voar e um goblin sem alcance bloqueava. Agora as contas "Your..." usam o jogador do ctx.eu.
P.append(("function fgEuP(", "function fgConta(v,ctx,fundo){",
"""/* E23 dono da conta: ctx.eu pode ser outro jogador (estática da carta dele vista no meu cliente) */
function fgEuP(ctx){const u=ctx&&ctx.eu;if(u&&X.eu&&u!==xUid()&&X.ops&&X.ops[u])return X.ops[u];return X.eu;}
""", 'antes'))
P.append(("n=fgEuP(ctx).mao.length;", "else if(base==='Count$CardsInYourHand'||base==='Count$InYourHand')n=X.eu.mao.length;", "else if(base==='Count$CardsInYourHand'||base==='Count$InYourHand')n=fgEuP(ctx).mao.length;", 'troca'))
P.append(("n=fgEuP(ctx).cem.length;", "else if(base==='Count$InYourYard')n=X.eu.cem.length;", "else if(base==='Count$InYourYard')n=fgEuP(ctx).cem.length;", 'troca'))
P.append(("n=fgEuP(ctx).vida;", "else if(base==='Count$YourLifeTotal')n=X.eu.vida;", "else if(base==='Count$YourLifeTotal')n=fgEuP(ctx).vida;", 'troca'))
P.append(("filter(t=>fgEuP(ctx).campo.some(", "filter(t=>X.eu.campo.some(c=>new RegExp('\\\\b'+t+'\\\\b')", "filter(t=>fgEuP(ctx).campo.some(c=>new RegExp('\\\\b'+t+'\\\\b')", 'troca'))
P.append(("n=((fgEuP(ctx)||{}).cem||[]).filter(c=>fgValid(c,m[1],ctx))", "n=((X.eu||{}).cem||[]).filter(c=>fgValid(c,m[1],ctx))", "n=((fgEuP(ctx)||{}).cem||[]).filter(c=>fgValid(c,m[1],ctx))", 'troca'))
P.append(("n=((fgEuP(ctx)||{}).mao||[]).filter(c=>fgValid(c,m[1],ctx))", "n=((X.eu||{}).mao||[]).filter(c=>fgValid(c,m[1],ctx))", "n=((fgEuP(ctx)||{}).mao||[]).filter(c=>fgValid(c,m[1],ctx))", 'troca'))
P.append(("(m[1]==='Graveyard'?((fgEuP(ctx)||{}).cem", "(m[1]==='Graveyard'?((X.eu||{}).cem||[]):m[1]==='Hand'?((X.eu||{}).mao||[])", "(m[1]==='Graveyard'?((fgEuP(ctx)||{}).cem||[]):m[1]==='Hand'?((fgEuP(ctx)||{}).mao||[])", 'troca'))
# Ícones: impressa = escuro com borda dourada; ganha (equipamento, aura, lorde, estática, efeito do turno) = verde brilhando, com "pop" quando aparece.
P.append(("b+=xKwChips(c,v,i);", "const kd=[...v.kw].filter(k=>!i.kws.has(k));if(kd.length)b+=`<small class=\"x1-kd\">${kd.map(k=>KPT[k]).join(' · ')}</small>`;", "b+=xKwChips(c,v,i);", 'troca'))
P.append(("/* E23 ícones de habilidade */", "function xC(c,z){",
"""/* E23 ícones de habilidade */const KIC={flying:'🕊️',reach:'🏹',vigilance:'👁️',haste:'⚡',deathtouch:'☠️',lifelink:'❤️',trample:'🦏','first strike':'🗡️','double strike':'⚔️',menace:'👹',defender:'🧱',indestructible:'💎',hexproof:'🛡️',shroud:'🌫️',infect:'☣️',wither:'🥀',fear:'🖤',intimidate:'😠',shadow:'🌑',skulk:'🐾',horsemanship:'🐎',islandwalk:'🧭',swampwalk:'🧭',forestwalk:'🧭',mountainwalk:'🧭',plainswalk:'🧭',unblockable:'👻',nbloq:'🚫'};
const XKWV=new Map(),xKwOrd=k=>{const n=KWS.indexOf(k);return n<0?99:n;};
function xKwChips(c,v,i){const L=[...v.kw].filter(k=>KIC[k]).sort((a,b)=>xKwOrd(a)-xKwOrd(b)),now=Date.now(),ant=XKWV.get(c.k)||{},nv={};
  const h1=L.map(k=>{const g=!i.kws.has(k),t0=ant[k]!=null&&!!ant[k]===g?ant[k]:(g?now:0);nv[k]=t0;const ag=g?now-t0:9e9,nov=ag<1600;
    return `<i class="${g?'g':'n'}${nov?' novo':''}"${nov?` style="animation-delay:-${ag}ms"`:''} title="${KPT[k]||k}${g?' (ganhou)':''}">${KIC[k]}</i>`;}).join('');
  XKWV.set(c.k,nv);return L.length?`<span class="x1-kic" aria-label="${L.map(k=>KPT[k]||k).join(', ')}">${h1}</span>`:'';}
""", 'antes'))
P.append(("/* E23 css ícones */", ".x1-ptb{position:absolute;bottom:4px;right:4px;",
"""/* E23 css ícones */.x1-kic{position:absolute;left:3px;bottom:4px;display:flex;flex-direction:column-reverse;gap:2px;pointer-events:none;z-index:3}
.x1-kic i{font-style:normal;display:grid;place-items:center;width:max(15px,calc(var(--cw,86px)*.24));height:max(15px,calc(var(--cw,86px)*.24));font-size:max(9px,calc(var(--cw,86px)*.14));line-height:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#3a3f4b,#0d0f14);border:1.5px solid #c9a24a;box-shadow:0 1px 3px rgb(0 0 0/.7)}
.x1-kic i.g{background:radial-gradient(circle at 35% 30%,#3fd27a,#0d5a2c);border-color:#a8ffc8;box-shadow:0 0 6px 1px rgb(80 255 150/.75),0 1px 3px rgb(0 0 0/.7)}
.x1-kic i.novo{animation:x1KwPop 1.6s ease-out both}
@keyframes x1KwPop{0%{transform:scale(.2);opacity:0;box-shadow:0 0 0 0 rgb(80 255 150/.9)}25%{transform:scale(1.9);opacity:1;box-shadow:0 0 14px 6px rgb(80 255 150/.9)}55%{transform:scale(1)}100%{transform:scale(1);box-shadow:0 0 6px 1px rgb(80 255 150/.75),0 1px 3px rgb(0 0 0/.7)}}
@media (prefers-reduced-motion:reduce){.x1-kic i.novo{animation:none}}
""", 'antes'))

# ---------- E24. Mesa espelhada (espelho.js): o mesmo cálculo tem que dar igual com a carta do meu lado ou do lado do oponente ----------
# fgDono só procurava no CAMPO do oponente: carta na mão/cemitério/exílio dele virava "minha" (Maro, Tarmogoyf-likes, Knight of the Reliquary, Jarad... 0/0 no cliente do oponente).
P.append(("/* E24 dono em toda zona */", "for(const [cp,u] of xOpCampos())if(cp.includes(c))return u;return xUid();}",
"for(const [cp,u] of xOpCampos())if(cp.includes(c))return u;/* E24 dono em toda zona */for(const u in X.ops||{}){const p=X.ops[u]||{};for(const z of ['mao','cmdz','cem','exi','bib'])if((p[z]||[]).includes(c))return u;}return xUid();}", 'troca'))
# fgConta2 (devoção, exílio, grimório, tipo mais comum...) lia X.eu: Callaphe/Anax/Daxos 0 de devoção no cliente do oponente, Cosmogoyf 0/1.
P.append(("function fgConta2(b,ctx){let m;const e=fgEuP(ctx)", "function fgConta2(b,ctx){let m;const e=X.eu||{campo:[],bib:[],cem:[],mao:[]};", "function fgConta2(b,ctx){let m;const e=fgEuP(ctx)||{campo:[],bib:[],cem:[],mao:[]};", 'troca'))
P.append(("n=(fgEuP(ctx).dgOk)||0", "if(base==='DungeonsCompleted$Amount')n=(X.eu&&X.eu.dgOk)||0;else if(m=base.match(/^DungeonsCompleted\\$Valid Card\\.named(.+)$/)){const nm=m[1];n=((X.eu&&X.eu.dgL)||[])", "if(base==='DungeonsCompleted$Amount')n=(fgEuP(ctx).dgOk)||0;else if(m=base.match(/^DungeonsCompleted\\$Valid Card\\.named(.+)$/)){const nm=m[1];n=((fgEuP(ctx)&&fgEuP(ctx).dgL)||[])", 'troca'))
# Mesão com conferência entre as 4 telas: cada cliente só baixava os scripts do Forge do PRÓPRIO deck (e o bot nunca chama xPinta/xForgeCarrega).
# Carta do oponente ficava sem estática na tela dele: Storm-Kiln Artist 2/2 x 3/2, Wight of the Reliquary 2/2 x 4/4; o bot não via o voo do Serra Ascendant do Edigar.
P.append(("/* E24 carrega na hora */", "const s=FG.get(fgN(c.n));if(!s)return null;return c.face&&s.alt?s.alt:s;}",
"const s=FG.get(fgN(c.n));if(!s){/* E24 carrega na hora */const h0=fgH(fgN(c.n));if(!FGP.has(h0))fgCarrega([c.n]);return null;}return c.face&&s.alt?s.alt:s;}", 'troca'))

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
