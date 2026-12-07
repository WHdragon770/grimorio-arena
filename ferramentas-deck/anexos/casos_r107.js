// casos_r107.js: lote 107. Frases que o oráculo deixava "não conferido", testadas no comportamento:
// sem limite de mão (Reliquary Tower), "Whenever you cast an enchantment spell, draw a card" (Argothian Enchantress),
// "Artifact spells you cast cost {1} less" (Foundry Inspector), "this or another creature you control dies, each opponent loses 1"
// (Zulaport Cutthroat), Umbra armor (Boar Umbra).
// Uso: roda.mjs URL casos_r107.js (modo bot)
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Reliquary Tower','Argothian Enchantress','Glorious Anthem','Foundry Inspector','Mind Stone','Zulaport Cutthroat','Boar Umbra','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 await caso('Reliquary Tower: sem limite de mão',async()=>{const m0=xMaoMax();T.eu('Reliquary Tower');const m1=xMaoMax();
  ok('sem a torre = 7',m0===7,m0);ok('com a torre > 7',m1>100,m1);});
 await caso('Argothian Enchantress: encantamento compra 1',async()=>{T.eu('Argothian Enchantress');const q=T.eu('Glorious Anthem','mao');T.mana(4,'W');const m0=X.eu.mao.length;
  await T.conj(q);ok('Anthem no campo',X.eu.campo.some(c=>c.n==='Glorious Anthem'),LG.slice(-2).join(' / '));ok('comprou 1',X.eu.mao.length-(m0-1)===1,'mão '+m0+' -> '+X.eu.mao.length+' LG: '+LG.slice(-3).join(' / '));
  const g=T.eu('Grizzly Bears','mao');T.mana(2,'G');const m1=X.eu.mao.length;await T.conj(g);ok('criatura não compra (controle)',X.eu.mao.length===m1-1,'mão '+m1+' -> '+X.eu.mao.length);});
 await caso('Foundry Inspector: artefato custa 1 a menos',async()=>{T.eu('Foundry Inspector');const q=T.eu('Mind Stone','mao');T.mana(1,'C');
  await T.conj(q);ok('Mind Stone ({2}) saiu com 1 mana',X.eu.campo.some(c=>c.n==='Mind Stone')&&!X.eu.mao.some(c=>c.n==='Mind Stone'),'mão: '+X.eu.mao.map(c=>c.n)+' LG: '+LG.slice(-2).join(' / '));});
 await caso('Zulaport Cutthroat: outra criatura minha morre, oponente perde 1 e eu ganho 1',async()=>{T.eu('Zulaport Cutthroat');const g=T.eu('Grizzly Bears');const v0=X.eu.vida,o0=X.ops.a.vida;
  xMorre(g);await T.pilha(900);const d=EV.filter(e=>e&&e.op==='vida'&&(e.para==='a'||e.para==='*')).reduce((a,e)=>a+(+e.d||0),0);
  ok('oponente perdeu 1',d===-1||o0-X.ops.a.vida===1||EV.some(e=>e&&e.para==='a'&&/vida|perde/.test(e.op)&&Math.abs(+e.d||+e.n||0)===1),'eventos '+JSON.stringify(EV.slice(-4))+' vida op '+o0+'->'+X.ops.a.vida+' LG: '+LG.slice(-3).join(' / '));ok('ganhei 1',X.eu.vida-v0===1,X.eu.vida-v0);});
 await caso('Boar Umbra: umbra morre no lugar da criatura',async()=>{const g=T.eu('Grizzly Bears'),u=T.eu('Boar Umbra');u.an=g.k;
  g.dn=9;const r=xUmbra(g);ok('xUmbra salvou',r===1,r);ok('Grizzly ficou',X.eu.campo.includes(g));ok('Umbra saiu',!X.eu.campo.includes(u));ok('dano tirado',!g.dn,g.dn);});
 T.R.push('FIM');})();
