// casos_oraculo.js: lê o TEXTO de cada carta (window.__NS), calcula o número que TEM que acontecer e confere na mesa.
// Não basta "mudou alguma coisa": Lightning Bolt tem que tirar exatamente 3, Divination comprar exatamente 2.
// Rodar: node roda.mjs URL casos_oraculo.js --ns lista.txt [--lote 120]
// Resultado por carta:
//   OK     todas as frases do texto foram entendidas e bateram com a mesa
//   FALHA  esperado x visto não bate, ou o motor avisou (⚠/ERRO/ainda não) -> BUG, corrigir antes de publicar
//   PARCIAL o que foi entendido bateu, mas tem frase que o oráculo não sabe conferir -> precisa de caso escrito à mão
//   MANUAL  carta com X, escolha, condição ou modo: o oráculo não arrisca -> precisa de caso escrito à mão
// Só PARCIAL/MANUAL não reprovam; a lista deles é o que falta cobrir com casos_rNN.js.
window.__ORA={};(async()=>{const {ok,LG,EV}=T;const NS=window.__NS||[];
 const AUX=['Ornithopter','Darksteel Relic','Hill Giant','Grizzly Bears','Wastes','Forest','Sol Ring','Glorious Anthem','Divination'];await T.ini([...new Set([...NS,...AUX])]);
 const NUM={a:1,an:1,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10};
 const nm=s=>s==null?null:/^\d+$/.test(s)?+s:NUM[s.toLowerCase()]??null;
 const W='(a|an|one|two|three|four|five|six|seven|eight|nine|ten|\\d+)';
 // frase -> {tipo, n, alvo} ; null = não sei conferir
 const TUDO=(n,ti)=>{const T0={'Hill Giant':'creature','Grizzly Bears':'creature','Sol Ring':'artifact','Glorious Anthem':'enchantment','Forest':'land'}[n];if(/nonland/.test(ti)&&T0==='land')return false;if(/nonartifact/.test(ti)&&T0==='artifact')return false;return /permanents/.test(ti)||ti.includes(T0+'s');};
 const REG=[
  /*O144*/[/^target creature can't be blocked this turn$/i,()=>({t:'nbloqT'})],/*O146b*/[new RegExp(`^MKS ${W}$`,'i'),m=>({t:'mkS',n:nm(m[1])})],
  /*O139*/[new RegExp(`^target (?:player|opponent) loses ${W} life$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],
  /*O138*/[/^proliferate$/i,()=>({t:'prolif'})],[/^(?:you )?take the initiative$/i,()=>({t:'ini'})],[/^(?:you )?venture into the dungeon$/i,()=>({t:'vent'})],
  /*O116*/[new RegExp(`^(?:ELA|this (?:creature|enchantment|artifact|card|land)) deals ${W} damage to you$`,'i'),m=>({t:'perde',n:nm(m[1])})],
  [new RegExp(`^(?:you )?draws? ${W} cards?$`,'i'),m=>({t:'compra',n:nm(m[1])})],
  [new RegExp(`^(?:you )?gain ${W} life$`,'i'),m=>({t:'vida',n:nm(m[1])})],
  [new RegExp(`^ELA deals ${W} damage to (any target|target player or planeswalker|target opponent|target player|each opponent)$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],
  [new RegExp(`^ELA deals ${W} damage to target creature(?: or planeswalker)?$`,'i'),m=>({t:'danoC',n:nm(m[1]),hostil:1})],
  [new RegExp(`^each opponent loses ${W} life$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],
  [new RegExp(`^target (?:player|opponent) discards ${W} cards?$`,'i'),m=>({t:'desc',n:nm(m[1]),hostil:1})],
  [/^destroy target (?:(?:nonland |nonblack |nonartifact |artifact |noncreature )?(?:creature|permanent|artifact|enchantment|land|planeswalker)(?:,? (?:or|and\/or) |, )?)+(?: an opponent controls| that player controls)?$/i,()=>({t:'destroi',hostil:1})],
  [new RegExp(`^you lose ${W} life$`,'i'),m=>({t:'perde',n:nm(m[1])})],
  [/^exile target (?:nonland permanent|permanent|creature|artifact|enchantment|creature an opponent controls)$/i,()=>({t:'exila',hostil:1})],
  [/^return target (?:creature|nonland permanent|creature an opponent controls|creature that player controls) to its owner'?s hand$/i,()=>({t:'volta',hostil:1})],
  [new RegExp(`^target creature gets \\+${W}\\/\\+${W} until end of turn$`,'i'),m=>({t:'pump',n:nm(m[1]),n2:nm(m[2])})],
  [new RegExp(`^put ${W} \\+1\\/\\+1 counters? on target creature(?: you control)?$`,'i'),m=>({t:'mk',n:nm(m[1])})],
  [/^exile target (?:artifact|creature|enchantment|planeswalker|nonland permanent)(?:,? (?:or|and\/or) (?:artifact|creature|enchantment|planeswalker))+$/i,()=>({t:'exila',hostil:1})],
  [new RegExp(`^target creature(?: an opponent controls)? gets -${W}\\/-${W} until end of turn$`,'i'),m=>({t:'encolhe',n:nm(m[1]),n2:nm(m[2]),hostil:1})],
  [new RegExp(`^(?:each|target) opponent sacrifices ${W} creatures?(?: of their choice)?$`,'i'),m=>({t:'sacOp',n:nm(m[1]),hostil:1})],
  [new RegExp(`^target (?:player|opponent) mills ${W} cards?$`,'i'),m=>({t:'millOp',n:nm(m[1]),hostil:1})],
  [new RegExp(`^(?:you )?mills? ${W} cards?$`,'i'),m=>({t:'mill',n:nm(m[1])})],
  [new RegExp(`^(?:each|target) opponent gets ${W} poison counters?$`,'i'),m=>({t:'veneno',n:nm(m[1]),hostil:1})],
  [/^tap target creature(?: an opponent controls)?$/i,()=>({t:'vira',hostil:1})],
  [new RegExp(`^return ${W} lands? you control to (?:its|their) owner'?s hand$`,'i'),m=>({t:'voltaTer',n:nm(m[1])})],
  [new RegExp(`^each player sacrifices ${W} (?:nontoken )?creatures?(?: or planeswalkers?)?(?: of their choice)?$`,'i'),()=>({t:'sacCada'})],
  [/^counter target (?:noncreature |instant or sorcery |instant |sorcery )?spell$/i,()=>({t:'anula',hostil:1})],
  [/^search your library for (?:a|an) card,? put (?:that card|it) into your hand,? then shuffle$/i,()=>({t:'compra',n:1})],
  /*O114 tutor por tipo e vidência*/[/^(?:you may )?search your library for (a|an|up to (?:one|two|three)) ((?:basic |non)?[A-Za-z]+) cards?(?: with mana value (\d+)(?: or (\d+))?( or less| or greater)?)?,? reveal (?:it|them|that card|those cards),?(?: and)? put (?:it|them|that card|those cards) into your hand,? then shuffle$/i,m=>({t:'tutor',n:/up to/i.test(m[1])?nm(m[1].split(' ')[2]):1,tipo:m[2],mv:m[3]!=null?[+m[3],m[4]!=null?+m[4]:null,(m[5]||'').trim()]:null})],
  [new RegExp(`^scry ${W}$`,'i'),m=>({t:'scry',n:nm(m[1])})],
  /*O116*/[new RegExp(`^surveil ${W}$`,'i'),m=>({t:'scry',n:nm(m[1]),lg:'vigiar'})],
  /*O114b tutor pro campo / pro topo*/[/^(?:you may )?search your library for (a|an|up to (?:one|two|three)) ((?:basic )?[A-Za-z]+) cards?,? put (?:it|them|that card|those cards) onto the battlefield( tapped)?,? then shuffle$/i,m=>({t:'tutor',n:/up to/i.test(m[1])?nm(m[1].split(' ')[2]):1,tipo:m[2],mv:null,z:'campo',tap:!!m[3]})],
  [/^(?:you may )?search your library for (?:a|an) ((?:basic )?[A-Za-z]+) card,? reveal it,? then shuffle and put that card on top$/i,m=>({t:'tutor',n:1,tipo:m[1],mv:null,z:'topo'})],
  /*O112 efeitos em massa*/[/^(destroy|exile) all ((?:nonland |nonartifact )?(?:artifacts|creatures|enchantments|lands|permanents|planeswalkers)(?:(?:,| and|, and) (?:artifacts|creatures|enchantments|lands|planeswalkers))*)( your opponents control)?$/i,m=>({t:'tudo',acao:m[1].toLowerCase()==='destroy'?'destroi':'exila',tipos:m[2].toLowerCase(),soOp:!!m[3],alvos:['Hill Giant','Sol Ring','Glorious Anthem','Forest'].filter(n=>TUDO(n,m[2].toLowerCase()))})],
  [/^return all ((?:nonland )?(?:artifacts|creatures|enchantments|permanents)) to their owners'? hands$/i,m=>({t:'tudo',acao:'volta',tipos:m[1].toLowerCase(),soOp:false,alvos:['Hill Giant','Sol Ring','Glorious Anthem','Forest'].filter(n=>TUDO(n,m[1].toLowerCase()))})],
  [new RegExp(`^each player draws ${W} cards?$`,'i'),m=>({t:'compraCada',n:nm(m[1])})],
  [new RegExp(`^each player discards ${W} cards?$`,'i'),m=>({t:'descCada',n:nm(m[1])})],
  [new RegExp(`^each player loses ${W} life$`,'i'),m=>({t:'perdeCada',n:nm(m[1])})],
  [new RegExp(`^create ${W} (?:tapped )?(?:\\d+\\/\\d+ )?[\\w ,'-]*?(?:creature )?tokens?(?: with [\\w ,'-]+)?$`,'i'),m=>({t:'ficha',n:nm(m[1])})],
 ];
 const VAGO=/target (?:\w+ )*spell|\bX\b|for each|instead|\bif\b|unless|choose|\bmay\b|kicker|buyback|entwine|overload|rather than|spree|•|then|where|equal to|until your next|copy|cast|search|scry|surveil|look at|reveal|this way/i;
 const fatia=corpo=>corpo.split(/\.\s+|\.$/).flatMap(s=>s.split(/,? and (?=you (?:gain|draw|lose) )/i)).map(s=>s.trim().replace(/\.$/,'').replace(/^you may /i,'').replace(/^(?:this [a-z]+|this card|it) (deals)/i,'ELA $1')).filter(Boolean);
 // linhas de permanente que dá pra conferir sem frase de efeito
 const KWS=['flying','first strike','double strike','deathtouch','haste','hexproof','indestructible','lifelink','menace','reach','trample','vigilance','defender','shroud','intimidate','fear','prowess','infect','wither','skulk','shadow','horsemanship','flanking','changeling','banding'];
 const COR={W:'W',U:'U',B:'B',R:'R',G:'G',C:'C'};
 const linhaPerm=(x)=>{let m;const lo=x.toLowerCase().replace(/\.$/,'');
  if(lo.split(/, | and /).every(k=>KWS.includes(k)||/^ward (?:\{[^}]+\})+$/.test(k)||k==='flash'))return {t:'kw',kw:lo.split(/, | and /).map(k=>k.replace(/ .*\{.*/,'')).filter(k=>k!=='flash')};
  if((m=x.match(/^\{T\}: Add ((?:\{[WUBRGC]\})+)\.?$/)))return {t:'mana',cs:m[1].match(/[WUBRGC]/g),lista:1};
  if((m=x.match(/^\{T\}: Add \{([WUBRGC])\} or \{([WUBRGC])\}\.?$/)))return {t:'mana',cs:[m[1],m[2]]};
  if((m=x.match(/^\{T\}: Add \{([WUBRGC])\}, \{([WUBRGC])\}, or \{([WUBRGC])\}\.?$/)))return {t:'mana',cs:[m[1],m[2],m[3]]};
  if(/^\{T\}: Add (?:one|two|three) mana of any (?:one )?colou?r\.?$/i.test(x))return {t:'mana',cs:['W','U','B','R','G']};
  if(/^this (?:card|land|artifact|creature|permanent) enters tapped\.?$/i.test(x))return {t:'virado'};
  if((m=lo.match(new RegExp(`^(other )?creatures you control get \\+${W}\\/\\+${W}$`,'i'))))return {t:'anthem',n:nm(m[2]),n2:nm(m[3])};
  /*O144*/if((m=lo.match(new RegExp(`^creatures your opponents control get -${W}\\/-${W}$`,'i'))))return {t:'anthemOp',n:nm(m[1]),n2:nm(m[2])};
  if((m=lo.match(/^(other )?(artifact creatures|artifacts|creatures) you control have ([a-z ,]+)$/))&&m[3].split(/, and |, | and /).every(k=>KWS.includes(k)))return {t:'kwT',outros:!!m[1],tipo:m[2],kw:m[3].split(/, and |, | and /)};
  if((m=lo.match(new RegExp(`^equipped creature gets \\+${W}\\/\\+${W}$`,'i'))))return {t:'equip',n:nm(m[1]),n2:nm(m[2])};
  if(/^equip (?:\{[^}]+\})+$/i.test(lo))return {t:'nada'};
  /*O107*/if(/^you have no maximum hand size$/.test(lo))return {t:'semmax'};
  if(/^(?:umbra|totem) armor$/.test(lo))return {t:'nada'};
  /*O106*/if((m=lo.match(/^toxic (\d+)$/)))return {t:'toxic',n:+m[1]};
  if(/^this creature can't be blocked$/.test(lo))return {t:'nbloq'};
  if(/^this creature can't block and can't be blocked$/.test(lo))return {t:'nbloq',nb:1};
  if(/^this creature attacks each combat if able$/.test(lo))return {t:'mustatk'};
  if(/^this (?:artifact|creature|permanent) doesn't untap during your untap step$/.test(lo))return {t:'ndesv'};
  if(/^crew \d+$|^enchant land$/.test(lo))return {t:'nada'};
  if(/^(?:flash|this spell can't be countered)$/i.test(lo))return {t:'nada'};
  if(/^enchant creature$/i.test(lo))return {t:'nada'};
  if((m=lo.match(new RegExp(`^enchanted creature gets \\+${W}\\/\\+${W}(?: and has ([a-z ,]+?))?$`,'i'))))return {t:'aura',n:nm(m[1]),n2:nm(m[2]),kw:m[3]?m[3].split(/, and |, | and /).filter(k=>KWS.includes(k)):[]};
  if((m=x.match(/^\{T\}: Add ((?:\{[WUBRGC]\})+|\{[WUBRGC]\} or \{[WUBRGC]\})\. This (?:land|artifact|card) deals 1 damage to you\.?$/)))return {t:'mana',cs:m[1].match(/[WUBRGC]/g),dor:1};
  if(/^as this (?:land|card) enters, you may pay 2 life\. if you don't, it enters tapped$/i.test(lo))return {t:'shock'};
  if((m=lo.match(new RegExp(`^this (?:land|card) enters tapped unless you (?:have ${W} or more opponents|control ${W} or more (other |basic )?lands)$`,'i')))){
   // mesa: 1 oponente; eu controlo 1 Forest (básica) além da carta
   const tem=m[1]!=null?1:(m[3]?1:2);const pre=nm(m[1]||m[2]);return {t:tem>=pre?'desvirado':'virado'};}
  /*O115 checkland / fastland / "N or more other Islands": mesa tem só 1 Forest*/
  if((m=lo.match(/^this (?:land|card) enters tapped unless you control (?:an? (plains|island|swamp|mountain|forest)(?: or an? (plains|island|swamp|mountain|forest))?|(two|three) or (?:fewer|more) other (lands|plains|islands|swamps|mountains|forests))$/))){
   if(m[1])return {t:(m[1]==='forest'||m[2]==='forest')?'desvirado':'virado'};
   const fewer=/fewer/.test(lo);const n=nm(m[3]);const tem=/^(lands|forests)$/.test(m[4])?1:0;return {t:(fewer?tem<=n:tem>=n)?'desvirado':'virado'};}
  return null;};
 const frases=(c)=>{const i=xInfo(c);const nome=c.n.split(',')[0];
  const L=String(i.tx||'').replace(/\([^)]*\)/g,'').split(/\n+/).map(x=>x.replace(/\s+/g,' ').trim()).filter(Boolean).filter(x=>!/^(?:Devoid|Convoke|Delve|Flash|Split second|Storm|Rebound|Improvise|Affinity for \w+|(?:\w+ )?(?:\w+)?cycling ?(?:\{[^}]+\})+|Flashback ?(?:\{[^}]+\})+|(?:Commander )?Ninjutsu ?(?:\{[^}]+\})+)$/i.test(x)).map(x=>x.split(nome).join('this card'));
  const inst=/Instant|Sorcery/.test(i.tipo||'');let corpo=null;
  if(inst)corpo=L.join(' ');else{const m=L.map(x=>x.match(/^When (?:this [a-z]+|this card) enters(?: the battlefield)?, (.+)$/i)).find(Boolean);corpo=m?m[1]:null;}
  if(!corpo)return {inst,fr:null,L};
  return {inst,fr:fatia(corpo),L};};
 const linha=(n,st,det)=>{T.R.push((st==='FALHA'?'FALHA ':st==='OK'?'OK    ':st.padEnd(6)+' ')+n+(det?' | '+det:''));window.__ORA[n]=st;};
 for(const n of NS){T.reset();try{
  const c0=xCarta(n);const {inst,fr,L}=frases(c0);
  const ex=[],cmb=[];let vago=false,nsabe=[];
  if(fr)for(const f of fr){if(/^(this spell can't be countered|it can't be regenerated|they can't be regenerated)$/i.test(f))continue;const r=REG.find(([re])=>re.test(f));if(r){ex.push(r[1](f.match(r[0])));continue;}if(VAGO.test(f)){vago=true;break;}nsabe.push(f);}
  if(inst){
   if(!fr){linha(n,'MANUAL','mágica sem texto pra conferir');continue;}
   if(vago){linha(n,'MANUAL','texto com X/escolha/condição: '+fr.join('. ').slice(0,120));continue;}
   if(!ex.length){linha(n,'MANUAL','não sei conferir: '+nsabe.join('. ').slice(0,120));continue;}
  }else{
   const i0=xInfo(c0);if(!i0.tipo||i0.tipo==='Card'){linha(n,'FALHA','carta sem dados no banco (tipo "'+i0.tipo+'", sem texto): o jogo trata como carta em branco');continue;}
   if(vago){ex.length=0;nsabe=['ETB com X/escolha/condição'];}
   for(const x of (L||[])){if(/^When (?:this [a-z]+|this card) enters(?: the battlefield)?, /i.test(x))continue;/*O113b dano de combate*/{const mc=x.match(/^Whenever (this creature|this card|a creature you control|an? [A-Z]\w+ you control) deals combat damage to a player, (.+)$/i);const qm=mc&&(/^this|^a creature/i.test(mc[1])?(/^a creature/i.test(mc[1])?'g':'q'):(new RegExp('\\b'+mc[1].split(' ')[1]+'\\b').test(xInfo(c0).tipo||'')&&xInfo(c0).cri?'q':null));if(mc&&qm){const fs=fatia(mc[2].replace(/\bthat player\b(?! controls)/gi,'target opponent').replace(/^target opponent loses/i,'each opponent loses'));const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{cmb:qm})));continue;}}}/*O138 morre*/{const md=x.match(/^When(?:ever)? (?:this creature|this card)(?: or another creature)? dies, (.+)$/i);if(md){const fs=fatia(md[1]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{morre:1})));continue;}}}/*O139 ativada*/{const ma=x.match(/^((?:\{[^}]+\}|, |Sacrifice this (?:artifact|land|creature|card|enchantment)|Pay \d+ life)+): (.+?)(?:\.? Activate only (?:as a sorcery|during your turn))?\.?$/);if(ma&&!/\bAdd\b/.test(ma[2])){const fs=fatia(ma[2]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});const ja=(L||[]).slice(0,(L||[]).indexOf(x)).filter(y=>/^(?:\{[^}]+\}|, |Sacrifice this (?:artifact|land|creature|card|enchantment)|Pay \d+ life)+: /.test(y)&&!/:[^\n]*\bAdd\b/.test(y)).length;if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{atv:1,j:ja})));continue;}}}/*O146 gatilho genérico*/{/*O146b*/const x2=x.replace(/^[A-Z][\w' ,-]+ — (?=Whenever)/,'');const mw=x2.match(/^Whenever (another creature you control dies|a creature you control dies|another creature(?: you control)? enters|another nontoken artifact creature or Vehicle you control enters|you gain life|you cast (?:a |an )?(creature |noncreature |)spell|you discard (?:a card|one or more cards)|this (?:creature|card) attacks), (.+)$/i);if(mw){const k=mw[1].toLowerCase();const ev=/dies/.test(k)?'morreO':/gain life/.test(k)?'vida':/artifact creature or vehicle/.test(k)?'entraA':/enters/.test(k)?'entra':/discard/.test(k)?'desc':/attacks/.test(k)?'atk':mw[2]==='noncreature '?'conjN':'conjC';const nmC=String(c0.n||'').split(',')[0];const fs=fatia(mw[3].replace(/\bthat (?:much|many)\b/gi,'1').replace(new RegExp('\\b'+nmC.replace(/[^\w ]/g,'.')+'\\b','g'),'this creature').replace(/ and (?:it|this (?:creature|card)) deals /i,'. ELA deals ').replace(/^put (\w+) \+1\/\+1 counters? on this (?:creature|card)\.?$/i,'MKS $1'));const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{ev})));continue;}}}/*O116 gatilho de manutenção / fim do turno*/{const mf=x.match(/^At the beginning of (your upkeep|your end step|each end step), (.+)$/i);if(mf){const fs=fatia(mf[2]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&(!VAGO.test(f)||/^(?:scry|surveil) \w+$/i.test(f))?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)&&!rs.some(r=>r.hostil)){cmb.push(...rs.map(r=>Object.assign(r,{fase:/upkeep/i.test(mf[1])?'manut':'fim'})));continue;}}}const r=linhaPerm(x);if(r){if(r.t!=='nada')ex.push(r);if(r.dor)ex.push({t:'dor'});}else nsabe.push(x);}
   const tl=(L||[]).join(' ');
   if(i0.land&&!/Add \{|Add (?:one|two|three) mana|Add \w+ mana/i.test(tl)){const B={Plains:'W',Island:'U',Swamp:'B',Mountain:'R',Forest:'G'};const cs=Object.keys(B).filter(k=>new RegExp('\\b'+k+'\\b').test(i0.tipo)).map(k=>B[k]);if(cs.length)ex.push({t:'mana',cs});}
   if(i0.cri&&!/\bget|gets|power|toughness|counter|fabricate|modular|graft|bloodthirst|riot|evolve|amplify|sunburst|devour|unleash|outlast|adapt|\+\d|-\d|\*|enters with|equal to|as long as|base|copy of/i.test(tl)&&!/\*/.test(String(i0.p)+String(i0.t)))ex.push({t:'pt',n:+i0.p,n2:+i0.t});
  }
  /*O113b*/if(cmb.length){const EST=['anthemOp','kwT','kw','prolif','ini','vent','mana','virado','desvirado','anthem','equip','semmax','toxic','nbloq','mustatk','ndesv','ward','pt','cicla','dor','shock'];if(vago||ex.some(e=>!EST.includes(e.t)))nsabe.push(cmb[0].atv?'habilidade ativada junto com outro efeito':cmb[0].morre?'gatilho de morrer junto com outro efeito':cmb[0].fase?'gatilho de fase junto com outro efeito':cmb[0].ev?'gatilho junto com outro efeito':'dano de combate junto com outro efeito');else ex.push(...cmb);}
  /*O113 cycling/ninjutsu: o motor tem que ler o mesmo custo do texto*/{const tx=String(xInfo(c0).tx||'');let m;
   if((m=tx.match(/^Cycling ((?:\{[^}]+\})+)/m)))ex.push({t:'cicla',v:m[1],f:()=>xCiclo(c0)});
   if((m=tx.match(/^((?:Basic )?[A-Z][a-z]+)cycling ((?:\{[^}]+\})+)/m))&&m[1]!=='C')ex.push({t:'cicla',v:m[2]+' '+m[1].toLowerCase(),f:()=>{const r=xTCiclo(c0);return r?r.join(' '):'';}});
   if((m=tx.match(/^(Commander )?Ninjutsu ((?:\{[^}]+\})+)/m)))ex.push({t:'cicla',v:m[2],f:()=>{const r=xNinja(c0);return r?r[0]:'';},nm:'ninjutsu'});}
  /*ON1 online_oraculo: só exporta o que o oponente tem que sofrer*/if(window.__SOEX){const hx=ex.filter(e=>!e.cmb).filter(e=>e.hostil||['encolhe','sacOp','millOp','veneno','vira','desc','tudo','compraCada','descCada','perdeCada','sacCada'].includes(e.t));if(hx.length&&!vago)T.R.push('EX '+n+'\t'+JSON.stringify(hx));continue;}
  const h=T.op('Hill Giant'),g=T.eu('Grizzly Bears');/*O138*/if(ex.some(e=>e.t==='prolif'))g.mk={P1P1:1};let morreu=0;const opA=T.op('Sol Ring'),opE=T.op('Glorious Anthem'),opL=T.op('Forest');T.eu('Forest');const opKs=[h,opA,opE,opL].map(c=>c.k);for(let i=0;i<3;i++)T.op('Wastes','mao');
  const fake=ex.some(e=>e.t==='anula')?{id:xId(),de:'a',tipo:'mag',c:xCarta('Divination'),an:null,al:[],x:0,nm:'Divination',img:''}:null;if(fake)X.sala.pilha.push(fake);const bo0=X.ops.a.bib.length;
  /*O114*/if(ex.some(e=>e.t==='tutor'))for(const nb of ['Wastes','Hill Giant','Glorious Anthem','Sol Ring','Mind Stone',"Commander's Sphere",'Hedron Archive','Wurmcoil Engine','Llanowar Elves','Goblin Ringleader','Vampire Nighthawk','Forest','Grizzly Bears','Wastes'])T.eu(nb,'bib');const mh0=new Set(X.eu.mao),cpS0=new Set(X.eu.campo);const q=T.eu(n,'mao');for(const k of 'WUBRGC')T.mana(8,k);const hostil=ex.some(e=>e.hostil)||/*O118*//damage to enchanted creature/i.test(xInfo(q).tx||'');
  const m0=X.eu.mao.length,v0=X.eu.vida,cp0=X.eu.campo.length,gp0=xPT(g).p,gt0=xPT(g).t,hp0=xPT(h).p,ht0=xPT(h).t,mk0=((g.mk||{}).P1P1||0);
  await T.conj(q,(t,l)=>hostil?(l.find(x=>x.st&&fake&&x.st.id===fake.id)||l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l.find(x=>x.c&&opKs.includes(x.c.k))||l[0]):(l.find(x=>x.c===g)||l[0]));
  if(!inst)await T.pilha(1200);
  const qc=X.eu.campo.find(c=>c.k===q.k);let eqA=null,eqD=null;
  if(qc&&ex.some(e=>e.t==='equip')){eqA=xPT(g);for(const k of 'WUBRGC')T.mana(8,k);await T.equipa(qc,g);eqD=xPT(g);}
  /*O118 bestow: concede no Grizzly pra conferir o Enchanted creature gets*/if(qc&&!qc.an&&ex.some(e=>e.t==='aura')&&/^Bestow\b/m.test(xInfo(qc).tx||'')){window.__pick=(t,l)=>l.find(x=>x.c===g)||l[0];try{await xConcede(qc);}catch(er){LG.push('ERRO bestow '+er.message);}window.__pick=null;}
  /*O113b ataca sozinho, sem bloqueio*/{const ce=ex.find(e=>e.cmb);const at=ce&&(ce.cmb==='g'?g:qc);if(at){at.sk=0;at.sick=false;X.sala.vez=xUid();X.sala.fase=3;at.atk=1;at.alv='P:a';try{xDano();}catch(er){LG.push('ERRO combate '+er.message);}await T.pilha(1500);at.atk=0;}}
  /*O116 dispara a manutenção / o fim do turno como o jogo faz*/{const fe=ex.find(e=>e.fase);if(fe&&qc){X.sala.vez=xUid();try{fe.fase==='manut'?xGatManut():xGatFimT();}catch(er){LG.push('ERRO fase '+er.message);}await T.pilha(1500);}}
  /*O146 provoca o evento*//*O146c*/for(const we of [...new Map(ex.filter(e=>e.ev).map(e=>[e.ev,e])).values()]){if(qc){if(/\bClass\b/.test(xInfo(qc).tipo||''))qc.cl=9;qc.mkS0=(qc.cnt||0)+((qc.mk||{}).P1P1||0);X.sala.vez=xUid();X.sala.fase=1;X.sala.pilha=[];const pk=(t,l)=>ex.some(e=>e.hostil)?(l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0]):(l.find(x=>x.c===g)||l[0]);window.__pick=pk;try{if(we.ev==='morreO'){const b=T.eu('Grizzly Bears');xMorre(b);}else if(we.ev==='vida'){X.eu.vida+=1;xSobe();}else if(we.ev==='desc'){const b=T.eu('Wastes','mao');X.eu.mao.splice(X.eu.mao.indexOf(b),1);X.eu.cem.push(b);xDescartou(1);}else if(we.ev==='atk'){qc.sk=0;qc.sick=false;X.sala.fase=3;qc.atk=1;qc.alv='P:a';await xAtkOk([qc]);qc.atk=0;}else{const b=T.eu(we.ev==='conjN'?'Darksteel Relic':we.ev==='entraA'?'Ornithopter':'Grizzly Bears','mao');for(const k of 'WUBRGC')T.mana(8,k);await T.conj(b,pk);}}catch(er){LG.push('ERRO evento '+er.message);}await T.pilha(1800);window.__pick=null;}}/*O138 mata a carta pro gatilho de morrer*//*O139 ativa*/{const ea=ex.find(e=>e.atv);if(qc&&ea){{const pl=((xInfo(qc).tx||'').match(/Pay (\d+) life/)||[])[1];if(pl&&X.eu.vida<=+pl)X.eu.vida=+pl+10;}qc.tap0=qc.tap;qc.sk=0;qc.sick=false;qc.tap=0;for(const k of 'WUBRGC')T.mana(8,k);X.sala.vez=xUid();X.sala.fase=1;X.sala.pilha=[];window.__pick=(t,l)=>ex.some(e=>e.hostil)?(l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0]):(l.find(x=>x.c===g)||l[0]);try{await xAtiva(qc.k,ea.j);}catch(er){LG.push('ERRO ativa '+er.message);}await T.pilha(1200);window.__pick=null;}}
  if(qc&&ex.some(e=>e.morre)){window.__pick=(t,l)=>l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0];try{xMorre(qc);}catch(er){LG.push('ERRO morre '+er.message);}morreu=1;await T.pilha(1500);window.__pick=null;if(X.eu.campo.includes(qc))LG.push('AVISO morrer: carta continuou no campo');}
  const ruins=T.ruins(),err=[];const evs=EV.filter(e=>e&&e.para==='a');
  const somaVida=EV.filter(e=>e&&(e.para==='a'||e.para==='*')&&e.op==='vida').reduce((s,e)=>s+(+e.d||0),0);
  const fichasN=X.eu.campo.filter(c=>c!==g&&c!==q&&c.tok).length;
  {const ms=ex.filter(e=>e.t==='mana');if(ms.length>1){const j=ex.indexOf(ms[0]);ex.splice(0,ex.length,...ex.filter(e=>e.t!=='mana'));ex.splice(j,0,{t:'mana',cs:ms.flatMap(e=>[...e.cs])});}}
  for(const kw of ex.filter(e=>e.t==='kw'))if(kw.kw.includes('ward')){kw.kw=kw.kw.filter(x=>x!=='ward');ex.push({t:'ward'});}
  for(const e of ex){switch(e.t){
   /*O114*/case 'tutor':{const nv=e.z==='campo'?X.eu.campo.filter(c=>!cpS0.has(c)&&c!==q&&c.n!==n):e.z==='topo'?X.eu.bib.slice(0,1).filter(c=>c.n!=='Wastes'):X.eu.mao.filter(c=>!mh0.has(c)&&c!==q);if(e.z==='campo'&&nv.some(c=>!!c.tap!==e.tap))err.push(`entrou ${e.tap?'desvirado':'virado'}: `+nv.map(c=>c.n));const ok1=c=>{const i=xInfo(c),tp=String(i.tipo||''),v=xMVc(c);const tw=e.tipo.toLowerCase().split(' ');if(!tw.every(w=>w.startsWith('non')?!new RegExp('\\b'+w.slice(3),'i').test(tp):new RegExp('\\b'+w+'\\b','i').test(tp)))return false;if(!e.mv)return true;const [a,b2,o]=e.mv;return o==='or less'?v<=a:o==='or greater'?v>=a:(v===a||v===b2);};if(nv.length<1||nv.length>e.n||!nv.every(ok1))err.push(`buscar ${e.n} ${e.tipo}${e.mv?' vm '+e.mv.filter(x=>x!=null).join(' '):''}: veio ${nv.map(c=>c.n+'('+xMVc(c)+')').join(',')||'nada'}`);break;}
   /*O138*/case 'prolif':{const d=((g.mk||{}).P1P1||0)-mk0;if(d!==1)err.push(`proliferar: Grizzly com 1 marcador +1/+1 ganhou ${d}`);break;}
   case 'ini':{if(!(X.sala.ini&&X.sala.ini.u===xUid()))err.push('pegar a iniciativa: sala.ini='+JSON.stringify(X.sala.ini||null));if(!LG.some(l=>/entrou em/.test(l)))err.push('iniciativa: não entrou na Cidade Subterrânea');break;}
   case 'vent':{if(!LG.some(l=>/entrou em/.test(l)))err.push('aventurar na masmorra: não entrou em sala nenhuma');break;}
   case 'scry':{const lg=e.lg||'vidência';if(!LG.some(l=>new RegExp(lg+' '+e.n+'\\b').test(l)))err.push(`${lg} ${e.n} não apareceu no log`);break;}
   case 'compra':{const d=X.eu.mao.length-(m0-1);if(d!==e.n)err.push(`comprar ${e.n}: comprou ${d}`);break;}
   case 'vida':{const d=X.eu.vida-v0;if(d<e.n)err.push(`ganhar ${e.n} de vida: ganhou ${d}`);break;}
   case 'danoJ':{if(somaVida!==-e.n)err.push(`${e.n} no oponente: evento de vida ${somaVida}`);break;}
   case 'danoC':{const ev=evs.find(v=>v.k===h.k);const dn=ev&&(ev.n||ev.d||(ev.x&&ev.x.n));if(!ev)err.push(`${e.n} de dano no Hill Giant: nenhum evento na criatura`);else if(dn!=null&&Math.abs(dn)!==e.n)err.push(`${e.n} de dano: evento com ${dn}`);break;}
   case 'desc':{const ev=evs.find(v=>v.op==='descOp');if(!ev||ev.n!==e.n)err.push(`descartar ${e.n}: ${ev?ev.n:'nenhum evento'}`);break;}
   case 'destroi':case 'exila':case 'volta':{const re={destroi:/destr/,exila:/exil/,volta:/volta|mao|mão/}[e.t];const ev=evs.find(v=>opKs.includes(v.k)&&re.test(String(v.o||v.op)));if(!ev)err.push(`${e.t} permanente do oponente: eventos ${JSON.stringify(evs.map(v=>v.o||v.op))}`);break;}
   case 'perde':{const d=v0-X.eu.vida;if(d!==e.n)err.push(`perder ${e.n} de vida: perdeu ${d}`);break;}
   /*O144*/case 'anthemOp':{const p=xPT(h);if(hp0-p.p!==e.n||ht0-p.t!==e.n2)err.push(`-${e.n}/-${e.n2} nas criaturas do oponente: Hill Giant ficou ${p.p}/${p.t} (era ${hp0}/${ht0})`);break;}
   case 'kwT':{const c=/artifact/.test(e.tipo)?T.eu('Ornithopter'):g;const k=new Set([...xPT(c).kw].map(x=>String(x).toLowerCase()));const f=e.kw.filter(x=>!k.has(x));if(f.length)err.push(`${e.tipo} sem ${f.join(', ')} (tem: ${[...k].join(', ')})`);break;}
   case 'nbloqT':{if(!(xPT(g).kw.has('unblockable')||xBlqErr(g,h)))err.push("não pode ser bloqueada no turno: Hill Giant bloqueia o Grizzly");break;}
   /*O144*/case 'anthemOp':{const p=xPT(h);if(hp0-p.p!==e.n||ht0-p.t!==e.n2)err.push(`-${e.n}/-${e.n2} nas criaturas do oponente: Hill Giant ficou ${p.p}/${p.t} (era ${hp0}/${ht0})`);break;}
   case 'kwT':{const c=/artifact/.test(e.tipo)?T.eu('Ornithopter'):g;const k=new Set([...xPT(c).kw].map(x=>String(x).toLowerCase()));const f=e.kw.filter(x=>!k.has(x));if(f.length)err.push(`${e.tipo} sem ${f.join(', ')} (tem: ${[...k].join(', ')})`);break;}
   case 'nbloqT':{if(!xBlqErr(g,h))err.push("não pode ser bloqueada no turno: Hill Giant bloqueia o Grizzly");break;}
   case 'pump':{const p=xPT(g);if(p.p-gp0!==e.n||p.t-gt0!==e.n2)err.push(`+${e.n}/+${e.n2}: ficou ${p.p}/${p.t} (era ${gp0}/${gt0})`);break;}
   /*O146b*/case 'mkS':{const qq=X.eu.campo.find(c=>c.k===q.k);const d=qq?(qq.cnt||0)+((qq.mk||{}).P1P1||0)-(qq.mkS0||0):-1;if(d!==e.n)err.push(`${e.n} marcador(es) +1/+1 na própria carta: pôs ${d}`);break;}case 'mk':{const d=((g.mk||{}).P1P1||(g.mk||{})['+1/+1']||0)-mk0;if(d!==e.n)err.push(`${e.n} marcador(es) +1/+1: pôs ${d}`);break;}
   case 'encolhe':{if(evs.some(v=>v.k===h.k&&v.o==='pump'&&v.x&&v.x.p===-e.n&&v.x.t===-e.n2))break;/* pro oponente vai por evento */const vivo=X.ops.a.campo.includes(h);const p=xPT(h);if(vivo&&(3-p.p!==e.n||3-p.t!==e.n2))err.push(`-${e.n}/-${e.n2} no Hill Giant: ficou ${p.p}/${p.t}`);if(!vivo&&e.n2<3)err.push(`-${e.n}/-${e.n2} não mata 3/3, mas Hill Giant saiu do campo`);break;}
   /*O112 massa: meu lado na mesa + mensagem pro oponente (para a/*); o online confere o outro cliente*/case 'tudo':case 'compraCada':case 'descCada':case 'perdeCada':{
    const msg=EV.filter(v=>v&&(v.para==='a'||v.para==='*'));if(!msg.length&&!(e.t==='tudo'&&e.alvos.length===0))err.push(e.t+': nenhuma mensagem pro oponente');
    if(e.t==='tudo'&&!e.soOp){const z={destroi:'cem',exila:'exi',volta:'mao'}[e.acao];for(const [c,n] of [[g,'Grizzly Bears'],[X.eu.campo.find(c=>c.n==='Forest')||X.eu[z].find(c=>c.n==='Forest'),'Forest']]){const deve=TUDO(n,e.tipos),fora=!X.eu.campo.some(c=>c.n===n);if(deve&&!fora)err.push(`${e.acao} todos: meu ${n} ficou no campo`);if(!deve&&fora)err.push(`${e.acao} todos: meu ${n} saiu e não devia`);}}
    if(e.t==='tudo'&&e.soOp&&!X.eu.campo.includes(g))err.push('só do oponente: meu Grizzly saiu');
    if(e.t==='compraCada'){const d=X.eu.mao.length-(m0-1);if(d!==e.n)err.push(`cada jogador compra ${e.n}: eu comprei ${d}`);}
    if(e.t==='perdeCada'){const d=v0-X.eu.vida;if(d!==e.n)err.push(`cada jogador perde ${e.n}: perdi ${d}`);}
    break;}
   /*O113*/case 'cicla':{const v=e.f();if(v!==e.v)err.push(`${e.nm||'cycling'} ${e.v}: motor leu "${v}"`);break;}
   case 'sacCada':{nsabe.push('cada jogador sacrifica: a parte do oponente vai por mensagem pro cliente dele');break;}
   case 'sacOp':{const es=evs.filter(v=>v.op==='sacr');if(es.length){const n=es.reduce((a,v)=>a+(+v.n||0),0);if(n!==e.n)err.push(`oponente sacrificar ${e.n}: evento pede ${n}`);break;}const d=1-X.ops.a.campo.filter(c=>xInfo(c).cri).length;if(d!==Math.min(e.n,1))err.push(`oponente sacrificar ${e.n}: sacrificou ${d}`);break;}
   case 'millOp':{const es=evs.filter(v=>v.op==='mill');if(es.length){const n=es.reduce((a,v)=>a+(+v.n||0),0);if(n!==e.n)err.push(`oponente moer ${e.n}: evento pede ${n}`);break;}const d=X.ops.a.cem.filter(c=>c.n==='Wastes').length;if(d!==e.n)err.push(`oponente moer ${e.n}: moeu ${d}`);break;}
   case 'mill':{const d=X.eu.cem.filter(c=>c.n==='Wastes').length;if(d!==e.n)err.push(`moer ${e.n}: moeu ${d}`);break;}
   case 'veneno':{const d=(+X.ops.a.ven||0)+evs.filter(v=>v.op==='ven').reduce((a,v)=>a+(+v.n||0),0);if(d!==e.n)err.push(`${e.n} veneno no oponente: ficou ${d}`);break;}
   case 'vira':{if(!h.tap)err.push('virar criatura do oponente: Hill Giant desvirado');break;}
   case 'voltaTer':{const d=X.eu.mao.filter(c=>xInfo(c).land).length;if(d!==e.n)err.push(`voltar ${e.n} terreno(s) pra mão: voltou ${d}`);break;}
   case 'kw':{if(!qc){break;}const k=new Set([...xPT(qc).kw].map(x=>String(x).toLowerCase()));const f=e.kw.filter(x=>!k.has(x)&&x!=='prowess'/* prowess o motor lê pelo texto (casos_r101) */);if(f.length)err.push('sem palavra-chave: '+f.join(', ')+' (tem: '+[...k].join(', ')+')');break;}
   case 'mana':{if(!qc)break;const U=a=>{const b=[...[...a].join('')];return e.lista?b.sort().join(''):[...new Set(b)].sort().join('');};const v=U(xManaC(qc)||[]);const w=U(e.cs);const nAdd=(xInfo(qc).tx.match(/^[^\n]*:[^\n]*\bAdd\b/gim)||[]).length;if(v!==w&&nAdd>ex.filter(x=>x.t==='mana').length&&[...new Set([...w])].every(k=>v.includes(k)))nsabe.push(`mana: tem outra linha de Add (motor dá ${v})`);else if(v!==w)err.push(`mana: texto dá ${w}, motor dá ${v||'nada'}`);break;}
   /*O107*/case 'semmax':{if(qc&&xMaoMax()<100)err.push('sem limite de mão: motor diz '+xMaoMax());break;}
   case 'dor':{if(qc&&!xDorMana(qc))err.push('mana colorida devia dar 1 de dano: motor não lê');break;}
   /*O106*/case 'toxic':{if(qc&&(xInfo(qc).toxic||0)!==e.n)err.push(`toxic ${e.n}: motor leu ${xInfo(qc).toxic||0}`);break;}
   case 'nbloq':{if(!qc)break;if(!(xPT(qc).kw.has('unblockable')||xBlqErr(qc,h)))err.push('não pode ser bloqueada: Hill Giant bloqueia');if(e.nb&&!(xPT(qc).kw.has('nbloq')||xBlqErr(h,qc)))err.push('não pode bloquear: bloqueia o Hill Giant');break;}
   case 'mustatk':{if(qc&&!fgEst('MustAttack',['ValidCreature']).some(z=>fgEV(qc,z.d.ValidCreature,z.ctx)))err.push('ataca todo combate: motor não obriga');break;}
   case 'ndesv':{if(qc&&!xNaoDesv(qc))err.push('não desvira no passo de desvirar: motor desvira');break;}
   case 'ward':{if(qc&&!xInfo(qc).ward)err.push('sem ward');break;}
   case 'pt':{if(!qc)break;const p=xPT(qc);if(p.p!==e.n||p.t!==e.n2)err.push(`entrou ${p.p}/${p.t}, impresso ${e.n}/${e.n2}`);break;}
   case 'anula':{const na=(X.sala.pilha||[]).some(p=>p.id===fake.id);const d=bo0-X.ops.a.bib.length;if(na||d!==0)err.push(`anular Divination do oponente: ${na?'continua na pilha':'oponente comprou '+d}`);break;}
   case 'desvirado':{if(qc&&qc.tap)err.push('não devia entrar virado: entrou virado');break;}
   case 'shock':{const d=v0-X.eu.vida;if(qc&&qc.tap&&d===0)break;/* recusou pagar: ok também */if(d!==2||(qc&&qc.tap))err.push(`pagar 2 de vida e entrar desvirado: perdeu ${d}, virado=${!!(qc&&qc.tap)}`);break;}
   case 'aura':{if(!X.eu.campo.includes(g)){nsabe.push('aura: Grizzly saiu do campo');break;}const p=xPT(g);if(p.p-gp0!==e.n||p.t-gt0!==e.n2)err.push(`aura +${e.n}/+${e.n2}: Grizzly ${gp0}/${gt0} -> ${p.p}/${p.t}`);const k=new Set([...p.kw].map(x=>String(x).toLowerCase()));const f=e.kw.filter(x=>!k.has(x));if(f.length)err.push('aura não deu: '+f.join(', '));break;}
   case 'virado':{if(qc&&!(qc.tap0!=null?qc.tap0:qc.tap))err.push('entra virado: entrou desvirado');break;}
   case 'anthem':{const p=xPT(g);if(p.p-gp0!==e.n||p.t-gt0!==e.n2)err.push(`+${e.n}/+${e.n2} nas minhas criaturas: Grizzly ficou ${p.p}/${p.t} (era ${gp0}/${gt0})`);break;}
   case 'equip':{if(!eqA)break;if(eqD.p-eqA.p!==e.n||eqD.t-eqA.t!==e.n2)err.push(`equipado +${e.n}/+${e.n2}: Grizzly ${eqA.p}/${eqA.t} -> ${eqD.p}/${eqD.t}`);break;}
   case 'ficha':{if(fichasN!==e.n)err.push(`criar ${e.n} ficha(s): criou ${fichasN}`);break;}}}
  if(inst&&X.eu.mao.includes(q))err.push('mágica ficou na mão (não conjurou)');
  if(morreu||ex.some(e=>e.atv)&&/Sacrifice this/.test(xInfo(q).tx||''));else if(!inst&&!X.eu.campo.some(c=>c.k===q.k)&&/sacrific|return [^.\n]*to (?:its|their) owner's hand|exile up to|\bfight|behold|venture|additional cost/i.test(xInfo(q).tx||''))nsabe.push('saiu do campo pelo próprio texto ('+LG.slice(-1).join('')+')');
  else if(!inst&&!X.eu.campo.some(c=>c.k===q.k))err.push('permanente não entrou no campo (campo: '+X.eu.campo.map(c=>c.n).join(',')+' | mão: '+X.eu.mao.map(c=>c.n).join(',')+' | pilha '+(X.sala.pilha||[]).length+' | log: '+LG.slice(-2).join(' / ')+')');
  if(ruins.length)err.push('motor avisou: '+ruins.join(' / ').slice(0,160));
  if(err.length)linha(n,'FALHA',err.join(' ; ')+' || texto: '+(fr||L||[]).join('. ').slice(0,140)+' || log: '+LG.slice(-5).join(' / ').slice(0,300)+' || ev: '+JSON.stringify(EV.slice(-4)).slice(0,300));
  else if(!ex.length)linha(n,'MANUAL','entrou sem aviso; não sei conferir: '+nsabe.join('. ').slice(0,120));
  else linha(n,nsabe.length?'PARCIAL':'OK',nsabe.length?'não conferido: '+nsabe.join('. ').slice(0,120):ex.map(e=>e.t+(e.n!=null?' '+e.n:'')).join(', '));
 }catch(e){linha(n,'FALHA','erro no teste: '+e.message+' '+String(e.stack).split('\n')[1]);}}
 const cnt=s=>Object.values(window.__ORA).filter(v=>v===s).length;
 T.R.push(`FIM oraculo OK=${cnt('OK')} FALHA=${cnt('FALHA')} PARCIAL=${cnt('PARCIAL')} MANUAL=${cnt('MANUAL')}`);})();'ok'
