// casos_r101.js: lote 101. Prowess no meio da linha de palavras-chave (Riptide Gearhulk: "Double strike, prowess");
// conta do Forge Count$LifeOppsLostThisTurn (Vampire Socialite).
// Uso: roda.mjs URL casos_r101.js (modo bot)
(async()=>{const {ok,LG}=T;
 await T.ini(['Riptide Gearhulk','Pompous Battlemage','Divination','Vampire Socialite','Vampire Nighthawk','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();X.__lop=0;X.__lopT=null;for(const k of 'WUBRGC')X.eu.pool[k]=9;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 for(const nm of ['Riptide Gearhulk','Pompous Battlemage'])
 await caso(nm+': prowess dá +1/+1 ao conjurar mágica que não é criatura',async()=>{const g=T.eu(nm);const p0=xPT(g).p;
   const q=T.eu('Divination','mao');await T.conj(q);await T.pilha(400);const p1=xPT(g).p;
   ok('+1 de poder ('+p0+' -> '+p1+')',p1===p0+1,p0+' -> '+p1);});
 await caso('Vampire Socialite: oponente perdeu vida no turno = +1/+1 nos outros Vampiros',async()=>{const v=T.eu('Vampire Nighthawk');
   xPerdeuOp('a',2);const q=T.eu('Vampire Socialite','mao');await T.conj(q);await T.pilha(1200);
   ok('Nighthawk ganhou 1 marcador',(v.cnt||0)===1,'cnt='+v.cnt+' campo='+X.eu.campo.map(c=>c.n+':'+(c.cnt||0)).join(','));});
 await caso('Vampire Socialite: sem perda de vida no turno, nada',async()=>{const v=T.eu('Vampire Nighthawk');
   const q=T.eu('Vampire Socialite','mao');await T.conj(q);await T.pilha(1200);
   ok('Nighthawk sem marcador',!v.cnt,'cnt='+v.cnt);});
 await caso('perda de outro turno não conta',async()=>{const v=T.eu('Vampire Nighthawk');
   xPerdeuOp('a',3);X.sala.turno++;const q=T.eu('Vampire Socialite','mao');await T.conj(q);await T.pilha(1200);
   ok('Nighthawk sem marcador',!v.cnt,'cnt='+v.cnt);});
 T.R.push('FIM');})();'ok'
