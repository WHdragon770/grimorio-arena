// casos_decks.js: auras, equipamentos e sagas dos 4 decks do Edigar. Cada frase do texto vira um passo na mesa.
(async()=>{const {ok,LG,EV}=T;const R=window.__R;
 await T.ini(['Basilisk Collar','Brotherhood Regalia','Ceremonial Knife','Lightning Greaves','Lizard Blades','Mask of Memory','Mithril Coat','Pip-Boy 3000','Skullclamp',"Tarrian's Soulcleaver",'The Reaver Cleaver','Animate Dead','Burning Anger','Precipitous Drop','Snake Cult Initiation','Withercrown',"Urza's Saga",'Grizzly Bears','Craw Wurm','Hill Giant','Ayli, Eternal Pilgrim','Wastes','Sol Ring','Memnite','Llanowar Elves',"Clive, Ifrit's Dominant",'Lightning Bolt']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const ach=n=>X.eu.campo.find(c=>c.n===n)||{},gD=()=>(window.__golpes||[]).reduce((t,g)=>t+(g.dano||0),0),gM=()=>(window.__golpes||[]).flatMap(g=>g.mortos||[]);
 const tes=()=>X.eu.campo.filter(c=>c.tok&&/Tesouro|Treasure/i.test(c.n)).length,bld=()=>X.eu.campo.filter(c=>c.tok&&/Sangue|Blood/i.test(c.n)).length;

 await caso('Basilisk Collar',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Basilisk Collar');T.mana(2);await T.equipa(q,b);
  ok('Basilisk: equipar {2} anexa e paga',q.an===b.k&&X.eu.pool.C===0,'an='+q.an+' pool='+JSON.stringify(X.eu.pool)+' '+LG.slice(-2));
  ok('Basilisk: toque mortífero e vínculo com a vida',T.kw(b).includes('deathtouch')&&T.kw(b).includes('lifelink'),T.kw(b));
  const w=T.op('Craw Wurm');w.bl=b.k;await T.ataca([b]);await T.dano();ok('Basilisk: matou o Craw Wurm 6/4 com 2 de dano',gM().includes(w.k),JSON.stringify(window.__golpes).slice(0,200));ok('Basilisk: ganhou 2 de vida',X.eu.vida===42,'vida '+X.eu.vida);});

 await caso('Brotherhood Regalia',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Brotherhood Regalia');T.mana(3);await T.equipa(q,b);
  ok('Regalia: equipar {3} numa criatura comum',q.an===b.k&&X.eu.pool.C===0,'an='+q.an+' pool='+JSON.stringify(X.eu.pool));
  const bl=T.op('Hill Giant');ok('Regalia: não pode ser bloqueada',!!xBlqErr(b,bl),xBlqErr(b,bl));
  ok('Regalia: é Assassin',fgEV(b,'Creature.Assassin',{eu:'eu',src:q.k,sv:{}}),xInfo(b).tipo);
  ok('Regalia: ward {2}',/\{2\}/.test(xWardI(b).ward||'')||T.kw(b).some(k=>/ward/.test(k))||(xPT(b).ward||'')==='{2}',JSON.stringify([xInfo(b).ward,T.kw(b)]));
  T.reset();const a=T.eu('Ayli, Eternal Pilgrim'),q2=T.eu('Brotherhood Regalia');T.mana(1);await T.equipa(q2,a);ok('Regalia: equipar lendária custa {1}',q2.an===a.k,'an='+q2.an+' '+LG.slice(-2).join(' / '));});

 await caso('Ceremonial Knife',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Ceremonial Knife');T.mana(2);await T.equipa(q,b);ok('Knife: +1/+0',xPT(b).p===3&&xPT(b).t===2,xPT(b).p+'/'+xPT(b).t);
  await T.ataca([b]);await T.dano();ok('Knife: dano no jogador cria Blood',bld()===1,'blood='+bld()+' '+LG.slice(-3).join(' / '));
  T.reset();const b2=T.eu('Grizzly Bears'),q2=T.eu('Ceremonial Knife');q2.an=b2.k;const w=T.op('Craw Wurm');w.bl=b2.k;await T.ataca([b2]);await T.dano();ok('Knife: dano em criatura também cria Blood',bld()===1,'blood='+bld()+' '+LG.slice(-3).join(' / '));});

 await caso('Lightning Greaves',async()=>{const b=T.eu('Grizzly Bears');b.sk=1;b.ent=X.sala.turno;const q=T.eu('Lightning Greaves');await T.equipa(q,b);ok('Greaves: equipar {0}',q.an===b.k,'an='+q.an);
  X.sala.fase=2;ok('Greaves: ímpeto (ataca no turno que entrou)',xPodeAtk(b),T.kw(b));ok('Greaves: oponente não mira (shroud)',xBlinda(b,'Op','Lightning Bolt'),T.kw(b));});

 await caso('Lizard Blades',async()=>{const z=T.eu('Lizard Blades');ok('Lizard Blades: criatura com golpe duplo',xCri(z)&&T.kw(z).includes('double strike'),T.kw(z));const b=T.eu('Grizzly Bears');T.mana(2);window.__pick=(t,l)=>l.find(x=>x.c===b);
  try{await xReconf(z,0);}catch(e){LG.push('ERRO xReconf '+e.message);}await T.pilha();ok('Lizard Blades: reconfigurar {2} anexa',z.an===b.k,'an='+z.an+' '+LG.slice(-2).join(' / '));ok('Lizard Blades: anexada deixa de ser criatura',!xCri(z));ok('Lizard Blades: equipada ganha golpe duplo',T.kw(b).includes('double strike'),T.kw(b));
  await T.ataca([b]);await T.dano();ok('Lizard Blades: 2/2 golpe duplo = 4 no jogador',gD()===4,'dano '+gD());});

 await caso('Mask of Memory',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Mask of Memory');T.mana(1);await T.equipa(q,b);ok('Mask: equipar {1}',q.an===b.k);const m0=X.eu.mao.length;await T.ataca([b]);await T.dano();ok('Mask: compra 2 e descarta 1 (mão +1)',X.eu.mao.length===m0+1&&X.eu.cem.length===1,'mão '+m0+'->'+X.eu.mao.length+' cem '+X.eu.cem.length+' '+LG.slice(-3).join(' / '));});

 await caso('Mithril Coat',async()=>{const a=T.eu('Ayli, Eternal Pilgrim'),q=T.eu('Mithril Coat','mao');T.mana(3);await T.conj(q,(t,l)=>l.find(x=>x.c===a)||l[0]);
  ok('Mithril: entrou e anexou na lendária',ach('Mithril Coat').an===a.k,'campo='+X.eu.campo.map(c=>c.n)+' an='+q.an+' '+LG.slice(-3).join(' / '));
  ok('Mithril: equipada indestrutível',T.kw(a).includes('indestructible'),T.kw(a));a.dn=9;xVarre();ok('Mithril: dano letal não mata',X.eu.campo.includes(a));
  ok('Mithril: a própria é indestrutível',T.kw(q).includes('indestructible')||xInfo(q).kws.has('indestructible'),[...xInfo(q).kws]);});

 await caso('Pip-Boy 3000',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Pip-Boy 3000');T.mana(2);await T.equipa(q,b);ok('Pip-Boy: equipar {2}',q.an===b.k);const m0=X.eu.mao.length,c0=b.cnt||0;await T.ataca([b]);
  const fez=X.eu.mao.length!==m0||X.eu.cem.length>0||(b.cnt||0)>c0||LG.some(t=>/desvir/i.test(t));ok('Pip-Boy: ao atacar escolheu um modo e fez',fez,LG.slice(-4).join(' / '));});

 await caso('Skullclamp',async()=>{const b=T.eu('Hill Giant'),q=T.eu('Skullclamp');T.mana(1);await T.equipa(q,b);ok('Skullclamp: +1/-1',xPT(b).p===4&&xPT(b).t===2,xPT(b).p+'/'+xPT(b).t);
  const e=T.eu('Llanowar Elves');const m0=X.eu.mao.length;T.mana(1);await T.equipa(q,e);await T.pilha(1200);ok('Skullclamp: 1/1 equipada morre e compra 2',!X.eu.campo.includes(e)&&X.eu.mao.length===m0+2,'mão '+m0+'->'+X.eu.mao.length+' campo='+X.eu.campo.map(c=>c.n)+' '+LG.slice(-3).join(' / '));});

 await caso("Tarrian's Soulcleaver",async()=>{const b=T.eu('Grizzly Bears'),q=T.eu("Tarrian's Soulcleaver");T.mana(2);await T.equipa(q,b);ok('Soulcleaver: vigilância',T.kw(b).includes('vigilance'),T.kw(b));
  const o=T.eu('Llanowar Elves');xMorre(o);await T.pilha(1200);ok('Soulcleaver: outra criatura minha morreu, +1/+1',(b.cnt||0)===1,'cnt='+b.cnt+' '+LG.slice(-3).join(' / '));
  const s=T.eu('Sol Ring');xMorre(s);await T.pilha(1200);ok('Soulcleaver: artefato meu foi pro cemitério, +1/+1',(b.cnt||0)===2,'cnt='+b.cnt);
  await T.ataca([b]);ok('Soulcleaver: atacou sem virar',!b.tap);});

 await caso('The Reaver Cleaver',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('The Reaver Cleaver');T.mana(3);await T.equipa(q,b);ok('Reaver: equipar {3}',q.an===b.k);ok('Reaver: 3/3 atropelar',xPT(b).p===3&&T.kw(b).includes('trample'));await T.ataca([b]);await T.dano();ok('Reaver: 3 Tesouros',tes()===3,'tes='+tes());});

 await caso('Animate Dead',async()=>{const w=T.eu('Craw Wurm','cem'),q=T.eu('Animate Dead','mao');T.mana(1,'B');T.mana(1);await T.conj(q,(t,l)=>l.find(x=>x.c===w)||l[0]);
  ok('Animate Dead: Craw Wurm voltou pro campo',X.eu.campo.includes(w),'campo='+X.eu.campo.map(c=>c.n)+' cem='+X.eu.cem.map(c=>c.n)+' '+LG.slice(-4).join(' / '));
  const ad=ach('Animate Dead'),w2=ach('Craw Wurm');ok('Animate Dead: aura no campo anexada no Wurm',ad.an===w2.k,'an='+ad.an+' wurm='+w2.k);ok('Animate Dead: -1/-0 (5/4)',xPT(w2).p===5&&xPT(w2).t===4,xPT(w2).p+'/'+xPT(w2).t);
  xMorre(ad);await T.pilha(1200);ok('Animate Dead: aura saiu, criatura é sacrificada',!X.eu.campo.some(c=>c.n==='Craw Wurm'),'campo='+X.eu.campo.map(c=>c.n)+' '+LG.slice(-3).join(' / '));});

 await caso('Burning Anger',async()=>{const b=T.eu('Hill Giant'),q=T.eu('Burning Anger','mao');T.mana(1,'R');T.mana(4);await T.conj(q,(t,l)=>l.find(x=>x.c===b)||l[0]);ok('Burning Anger: aura na criatura',ach('Burning Anger').an===b.k,'an='+ach('Burning Anger').an+' '+LG.slice(-3).join(' / '));
  const hs=xHabs(b);const j=hs.findIndex(h=>/damage equal to its power/i.test(h.tx||''));ok('Burning Anger: criatura ganhou "{T}: dano = poder"',j>=0,JSON.stringify(hs.map(h=>h.tx)).slice(0,200));
  if(j>=0){window.__pick=(t,l)=>l.find(x=>x.jog==='a')||l[0];try{await xAtiva(b.k,j);}catch(e){LG.push('ERRO xAtiva '+e.message);}await T.pilha(800);ok('Burning Anger: 3 de dano no oponente',X.ops.a.vida===37||EV.some(v=>v.op==='vida'&&v.d===-3)||EV.some(v=>v.op==='dano'&&v.n===3),'op vida '+X.ops.a.vida+' EV '+JSON.stringify(EV).slice(0,160)+' '+LG.slice(-3).join(' / '));}});

 await caso('Precipitous Drop',async()=>{const w=T.op('Hill Giant'),q=T.eu('Precipitous Drop','mao');T.mana(1,'B');T.mana(2);await T.conj(q,(t,l)=>l.find(x=>x.c===w)||l[0]);
  ok('Precipitous Drop: aura na criatura do oponente',ach('Precipitous Drop').an===w.k,'an='+ach('Precipitous Drop').an+' '+LG.slice(-3).join(' / '));ok('Precipitous Drop: entrou e explorou a masmorra',LG.some(t=>/masmorra/i.test(t)),LG.slice(-4).join(' / '));
  ok('Precipitous Drop: -2/-2 (Hill Giant 1/1)',xPT(w).p===1&&xPT(w).t===1,xPT(w).p+'/'+xPT(w).t);});

 await caso('Snake Cult Initiation',async()=>{const b=T.eu('Grizzly Bears'),q=T.eu('Snake Cult Initiation');q.an=b.k;xVarre();await T.ataca([b]);await T.dano();
  const ven=(window.__golpes||[]).reduce((t,g)=>t+(g.ven||0),0)+EV.filter(v=>v.op==='ven').reduce((t,v)=>t+(v.n||0),0);ok('Snake Cult: venenoso 3 dá 3 de veneno',ven===3,'ven='+ven+' golpes='+JSON.stringify(window.__golpes).slice(0,160));});

 await caso('Withercrown',async()=>{const w=T.op('Craw Wurm'),q=T.eu('Withercrown');q.an=w.k;xVarre();ok('Withercrown: poder base 0 (0/4)',xPT(w).p===0&&xPT(w).t===4,xPT(w).p+'/'+xPT(w).t);
  // a criatura encantada é minha: ganho o gatilho de manutenção
  T.reset();const b=T.eu('Grizzly Bears'),q2=T.eu('Withercrown');q2.an=b.k;xVarre();X.sala.vez='a';xTurno();X.sala.turno=6;X.sala.vez='eu';X.sala.fase=0;try{xTurno();}catch(e){LG.push('ERRO xTurno '+e.message);}await T.pilha(1500);
  ok('Withercrown: na manutenção perde 1 de vida ou sacrifica',X.eu.vida===39||!X.eu.campo.includes(b),'vida '+X.eu.vida+' '+LG.slice(-4).join(' / '));});

 await caso("Urza's Saga",async()=>{const s=T.eu("Urza's Saga",'mao');X.eu.bib.unshift(xCarta('Sol Ring'));X.eu.bib.unshift(xCarta('Memnite'));X.sala.fase=1;try{await xConjura('mao',s.k);}catch(e){LG.push('ERRO '+e.message);}await T.pilha(1200);
  ok("Urza's Saga: entrou com 1 marcador",X.eu.campo.includes(s)&&s.lore===1,'lore='+s.lore+' '+LG.slice(-3).join(' / '));
  ok("Urza's Saga: cap. I dá {T}: Add {C}",xFontes(X.eu).some(f=>f.c===s),JSON.stringify(xFontes(X.eu).map(f=>f.c&&f.c.n)));
  try{await xLore(s);}catch(e){LG.push('ERRO xLore '+e.message);}await T.pilha(1200);const hs=xHabs(s);const j=hs.findIndex(h=>/Construct/i.test(h.tx||''));ok("Urza's Saga: cap. II dá a habilidade do Construct",j>=0,JSON.stringify(hs.map(h=>h.tx)).slice(0,200));
  if(j>=0){T.mana(2);s.tap=0;try{await xAtiva(s.k,j);}catch(e){LG.push('ERRO xAtiva '+e.message);}await T.pilha(1000);const ct=X.eu.campo.find(c=>c.tok&&/Construct/i.test(c.n));ok("Urza's Saga: criou Construct que conta artefatos",!!ct&&xPT(ct).p>=1,ct?xPT(ct).p+'/'+xPT(ct).t:'sem construct '+LG.slice(-3).join(' / '));}
  try{await xLore(s);}catch(e){LG.push('ERRO xLore '+e.message);}await T.pilha(3000);await new Promise(q=>T.ST(q,3500));
  ok("Urza's Saga: cap. III buscou artefato de MV 0/1 pro campo",X.eu.campo.some(c=>c.n==='Sol Ring'||c.n==='Memnite'),'campo='+X.eu.campo.map(c=>c.n)+' '+LG.slice(-4).join(' / '));
  ok("Urza's Saga: depois do cap. III foi sacrificada",!X.eu.campo.includes(s),'campo='+X.eu.campo.map(c=>c.n));});

 R.push('FIM '+R.filter(x=>x.startsWith('OK')).length+' OK, '+R.filter(x=>x.startsWith('FALHA')).length+' FALHA');
})();'rodando'
