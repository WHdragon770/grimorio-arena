// casos_r113.js: lote 113. Gatilho "Whenever a <Subtipo> you control deals combat damage to a player"
// sem a palavra creature (Ingenious Infiltrator: Ninja ataca sem bloqueio = compra 1; Grizzly não é Ninja = não compra).
// Uso: roda.mjs URL casos_r113.js (modo bot)
(async()=>{const {ok}=T;
 await T.ini(['Ingenious Infiltrator','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const ataca=async c=>{c.sk=0;c.sick=false;X.sala.vez=xUid();X.sala.fase=3;c.atk=1;c.alv='P:a';xDano();await T.pilha(1500);c.atk=0;};
 const bib=()=>{X.eu.bib.length=0;for(let i=0;i<5;i++)T.eu('Wastes','bib');};
 await caso('Ingenious Infiltrator: Ninja deu dano de combate = compra 1',async()=>{bib();const q=T.eu('Ingenious Infiltrator','campo');const m0=X.eu.mao.length;await ataca(q);ok('comprou 1',X.eu.mao.length===m0+1,'mão '+m0+' -> '+X.eu.mao.length);});
 await caso('Ingenious Infiltrator: Grizzly (não Ninja) não compra',async()=>{bib();T.eu('Ingenious Infiltrator','campo');const g=T.eu('Grizzly Bears','campo');const m0=X.eu.mao.length;await ataca(g);ok('não comprou',X.eu.mao.length===m0,'mão '+m0+' -> '+X.eu.mao.length);});
 T.R.push('FIM');
})();
