// casos_r109.js: lote 109. Mais ETBs da lista "ETB com X/escolha/condição":
// Goblin Recruiter (Goblins no topo), Farhaven Elf (Forest/Wastes virado no campo), Animate Dead (volta criatura -1/-0).
// + Bojuka Bog (exila o cemitério do oponente), Herald of the Pantheon (encantamento 1 a menos + 1 de vida),
// Sea Gate Restoration (compra = mão + 1), Kami of Transience (+1/+1 ao conjurar encantamento).
// + Butcher of Malakir (oponente sacrifica), Grand Abolisher (no turno do dono, oponente não conjura), Plundering Barbarian (modal).
// Uso: roda.mjs URL casos_r109.js (modo bot)
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Goblin Recruiter','Goblin Matron','Goblin Ringleader','Farhaven Elf','Forest','Animate Dead','Hill Giant','Grizzly Bears','Bojuka Bog','Herald of the Pantheon','Glorious Anthem','Sea Gate Restoration','Kami of Transience','Butcher of Malakir','Grand Abolisher','Giant Growth','Plundering Barbarian','Mind Stone','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const mana=()=>{for(const k of 'WUBRGC')T.mana(9,k);};
 const bib=ns=>{X.eu.bib.length=0;for(const n of ns)T.eu(n,'bib');};
 await caso('Goblin Recruiter: Goblins no topo',async()=>{bib(['Wastes','Goblin Matron','Grizzly Bears','Goblin Ringleader','Wastes']);const q=T.eu('Goblin Recruiter','mao');mana();const m0=X.eu.mao.length;
  await T.conj(q);await T.pilha(900);const t=X.eu.bib.slice(0,2).map(c=>c.n).sort().join(',');
  ok('2 Goblins no topo',t==='Goblin Matron,Goblin Ringleader','bib: '+X.eu.bib.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));ok('mão sem Goblin',!X.eu.mao.some(c=>/Goblin (Matron|Ringleader)/.test(c.n)),X.eu.mao.map(c=>c.n));});
 await caso('Farhaven Elf: básico virado no campo',async()=>{bib(['Wastes','Grizzly Bears','Forest','Wastes']);const q=T.eu('Farhaven Elf','mao');mana();
  await T.conj(q);await T.pilha(900);const f=X.eu.campo.find(c=>/^(Forest|Wastes)$/.test(c.n));ok('básico no campo',!!f,'campo: '+X.eu.campo.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));ok('básico virado',!!(f&&f.tap),f&&f.tap);ok('Grizzly ficou no grimório',X.eu.bib.some(c=>c.n==='Grizzly Bears'));});
 await caso('Animate Dead: Hill Giant volta 2/3',async()=>{const h=T.eu('Hill Giant','cem');const q=T.eu('Animate Dead','mao');mana();
  await T.conj(q,(t,l)=>l.find(x=>x.c&&x.c.n==='Hill Giant')||l[0]);await T.pilha(1200);const g=X.eu.campo.find(c=>c.n==='Hill Giant');
  ok('Hill Giant no campo',!!g,'campo: '+X.eu.campo.map(c=>c.n)+' cem: '+X.eu.cem.map(c=>c.n)+' LG: '+LG.slice(-3).join(' / '));
  if(g){const p=xPT(g);ok('Hill Giant 2/3',p.p===2&&p.t===3,p.p+'/'+p.t);}ok('Animate Dead no campo',X.eu.campo.some(c=>c.n==='Animate Dead'));});
 await caso('Bojuka Bog: exila o cemitério do oponente',async()=>{T.op('Hill Giant','cem');T.op('Grizzly Bears','cem');const q=T.eu('Bojuka Bog','mao');
  X.eu.ter=0;try{await xConjura('mao',q.k);}catch(e){LG.push('ERRO '+e.message);}await T.pilha(900);
  const ev=EV.filter(e=>e&&(e.para==='a'||e.para==='*')).map(e=>e.op+(e.o?':'+e.o:''));ok('evento exilar cemitério',EV.some(e=>e&&e.para==='a'&&e.op==='zonas'&&e.og==='cem'&&e.ds==='exi'),JSON.stringify(EV.slice(-3))+' LG: '+LG.slice(-2).join(' / '));
  ok('Bog virado',!!(X.eu.campo.find(c=>c.n==='Bojuka Bog')||{}).tap);});
 await caso('Herald of the Pantheon: Anthem por {W}{W} e ganha 1',async()=>{T.eu('Herald of the Pantheon');const q=T.eu('Glorious Anthem','mao');T.mana(2,'W');const v0=X.eu.vida;
  await T.conj(q);await T.pilha(900);ok('Anthem no campo com 2 mana',X.eu.campo.some(c=>c.n==='Glorious Anthem'),'mão: '+X.eu.mao.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));ok('ganhei 1',X.eu.vida-v0===1,X.eu.vida-v0);});
 await caso('Sea Gate Restoration: mão 2 + 1 = compra 3',async()=>{bib(['Wastes','Wastes','Wastes','Wastes','Wastes','Wastes']);T.eu('Grizzly Bears','mao');T.eu('Hill Giant','mao');const q=T.eu('Sea Gate Restoration','mao');mana();
  await T.conj(q);await T.pilha(900);ok('mão 5 (2 + 3 compradas)',X.eu.mao.length===5,'mão '+X.eu.mao.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));});
 await caso('Kami of Transience: +1/+1 ao conjurar encantamento',async()=>{const k=T.eu('Kami of Transience');const q=T.eu('Glorious Anthem','mao');mana();
  await T.conj(q);await T.pilha(900);ok('Kami com 1 marcador',((k.mk||{}).P1P1||k.cnt||0)===1,JSON.stringify(k.mk)+' cnt='+k.cnt+' LG: '+LG.slice(-2).join(' / '));});
 await caso('Butcher of Malakir: minha criatura morre, oponente sacrifica',async()=>{T.eu('Butcher of Malakir');const g=T.eu('Grizzly Bears');T.op('Hill Giant');
  xMorre(g);await T.pilha(900);ok('evento sacrificar',EV.some(e=>e&&(e.para==='a'||e.para==='*')&&e.op==='sacr'),JSON.stringify(EV.slice(-3))+' LG: '+LG.slice(-2).join(' / '));});
 await caso('Grand Abolisher do oponente: não conjuro no turno dele',async()=>{T.op('Grand Abolisher');const g=T.eu('Grizzly Bears');const q=T.eu('Giant Growth','mao');mana();
  X.sala.vez='a';X.sala.pri='eu';window.__pick=(t,l)=>l.find(x=>x.c===g)||l[0];try{await xConjura('mao',q.k);}catch(e){LG.push('ERRO '+e.message);}await T.pilha(600);
  ok('Giant Growth ficou na mão',X.eu.mao.includes(q),'LG: '+LG.slice(-2).join(' / '));
  X.sala.vez='eu';const q2=T.eu('Giant Growth','mao');await T.conj(q2,(t,l)=>l.find(x=>x.c===g)||l[0]);ok('no meu turno conjura (controle)',!X.eu.mao.includes(q2),LG.slice(-2).join(' / '));});
 await caso('Plundering Barbarian: escolhe um modo',async()=>{const m=T.op('Mind Stone');const q=T.eu('Plundering Barbarian','mao');mana();
  await T.conj(q,(t,l)=>l.find(x=>x.c===m)||l[0]);await T.pilha(900);const des=EV.some(e=>e&&e.k===m.k&&/destr/.test(String(e.o||e.op))),tes=X.eu.campo.some(c=>/Treasure/.test(c.n));
  ok('destruiu Mind Stone ou criou Treasure',des||tes,'campo '+X.eu.campo.map(c=>c.n)+' '+JSON.stringify(EV.slice(-2))+' LG: '+LG.slice(-2).join(' / '));});
 T.R.push('FIM');})();
