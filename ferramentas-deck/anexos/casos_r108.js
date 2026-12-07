// casos_r108.js: lote 108. ETBs com conta (o oráculo marca "ETB com X/escolha/condição"):
// Gray Merchant of Asphodel (devoção ao preto), Craterhoof Behemoth (+X/+X e atropelar, X = criaturas),
// Filigree Angel (3 de vida por artefato), Champion of Dusk (compra X e perde X, X = vampiros).
// + buscas: Goblin Ringleader (4 do topo, Goblins pra mão), Ranger of Eos (até 2 criaturas MV<=1), Elvish Harbinger (Elfo no topo),
// Noxious Gearhulk (destrói e ganha vida = resistência).
// Uso: roda.mjs URL casos_r108.js (modo bot)
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Gray Merchant of Asphodel','Craterhoof Behemoth','Filigree Angel','Champion of Dusk','Mind Stone','Grizzly Bears','Vampire Nighthawk','Goblin Ringleader','Goblin Matron','Goblin Recruiter','Ranger of Eos','Llanowar Elves','Elvish Harbinger','Noxious Gearhulk','Hill Giant','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const mana=()=>{for(const k of 'WUBRGC')T.mana(9,k);};
 const perdeOp=()=>EV.filter(e=>e&&e.op==='vida'&&(e.para==='a'||e.para==='*')).reduce((a,e)=>a+(+e.d||0),0);
 await caso('Gray Merchant: devoção 2 + Nighthawk (BB) = 4',async()=>{T.eu('Vampire Nighthawk');const q=T.eu('Gray Merchant of Asphodel','mao');mana();const v0=X.eu.vida;
  await T.conj(q,(t,l)=>l.find(x=>x.jog==='a')||l[0]);await T.pilha(900);
  ok('oponente perdeu 4',perdeOp()===-4,'eventos '+perdeOp()+' LG: '+LG.slice(-2).join(' / '));ok('ganhei 4',X.eu.vida-v0===4,X.eu.vida-v0);});
 await caso('Craterhoof: +3/+3 e atropelar com 3 criaturas',async()=>{const g=T.eu('Grizzly Bears');T.eu('Grizzly Bears');const q=T.eu('Craterhoof Behemoth','mao');mana();
  await T.conj(q);await T.pilha(900);const p=xPT(g);ok('Grizzly 5/5',p.p===5&&p.t===5,p.p+'/'+p.t+' LG: '+LG.slice(-2).join(' / '));ok('Grizzly com atropelar',p.kw.has('trample'),[...p.kw]);});
 await caso('Filigree Angel: 3 de vida por artefato (2)',async()=>{T.eu('Mind Stone');const q=T.eu('Filigree Angel','mao');mana();const v0=X.eu.vida;
  await T.conj(q);await T.pilha(900);ok('ganhei 6',X.eu.vida-v0===6,X.eu.vida-v0+' LG: '+LG.slice(-2).join(' / '));});
 await caso('Champion of Dusk: 2 vampiros = compra 2 e perde 2',async()=>{T.eu('Vampire Nighthawk');const q=T.eu('Champion of Dusk','mao');mana();const v0=X.eu.vida,m0=X.eu.mao.length;
  await T.conj(q);await T.pilha(900);ok('comprou 2',X.eu.mao.length-(m0-1)===2,'mão '+m0+' -> '+X.eu.mao.length+' LG: '+LG.slice(-2).join(' / '));ok('perdeu 2',v0-X.eu.vida===2,v0-X.eu.vida);});
 const bib=ns=>{X.eu.bib.length=0;for(const n of ns)T.eu(n,'bib');};
 await caso('Goblin Ringleader: Goblins dos 4 do topo pra mão',async()=>{bib(['Goblin Matron','Wastes','Goblin Recruiter','Wastes','Grizzly Bears']);const q=T.eu('Goblin Ringleader','mao');mana();
  await T.conj(q);await T.pilha(900);const mn=X.eu.mao.map(c=>c.n);ok('Matron e Recruiter na mão',mn.includes('Goblin Matron')&&mn.includes('Goblin Recruiter'),'mão: '+mn+' LG: '+LG.slice(-2).join(' / '));
  ok('Wastes não vieram',!mn.includes('Wastes'),mn);ok('Grizzly (5ª) virou o topo',(X.eu.bib[0]||{}).n==='Grizzly Bears','bib: '+X.eu.bib.map(c=>c.n));});
 await caso('Ranger of Eos: até 2 criaturas MV<=1',async()=>{bib(['Wastes','Llanowar Elves','Grizzly Bears','Llanowar Elves','Wastes']);const q=T.eu('Ranger of Eos','mao');mana();
  await T.conj(q);await T.pilha(900);const mn=X.eu.mao.map(c=>c.n);ok('2 Llanowar na mão',mn.filter(n=>n==='Llanowar Elves').length===2,'mão: '+mn+' LG: '+LG.slice(-2).join(' / '));ok('Grizzly (MV 2) ficou',!mn.includes('Grizzly Bears'),mn);});
 await caso('Elvish Harbinger: Elfo no topo',async()=>{bib(['Wastes','Grizzly Bears','Llanowar Elves','Wastes']);const q=T.eu('Elvish Harbinger','mao');mana();
  await T.conj(q);await T.pilha(900);ok('Llanowar no topo',(X.eu.bib[0]||{}).n==='Llanowar Elves','bib: '+X.eu.bib.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));ok('não foi pra mão',!X.eu.mao.some(c=>c.n==='Llanowar Elves'));});
 await caso('Noxious Gearhulk: destrói Hill Giant e ganha 3',async()=>{const h=T.op('Hill Giant');const q=T.eu('Noxious Gearhulk','mao');mana();const v0=X.eu.vida;
  await T.conj(q,(t,l)=>l.find(x=>x.c===h)||l[0]);await T.pilha(900);
  ok('destruiu o Hill Giant',EV.some(e=>e&&e.k===h.k&&/destr/.test(String(e.o||e.op))),JSON.stringify(EV.slice(-3)));ok('ganhei 3',X.eu.vida-v0===3,X.eu.vida-v0+' LG: '+LG.slice(-2).join(' / '));});
 T.R.push('FIM');})();
