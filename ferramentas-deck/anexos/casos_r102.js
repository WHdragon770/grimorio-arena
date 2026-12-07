// casos_r102.js: lote 102. Gatilho Charm com MinCharmNum$ 0 ("choose up to one —", Ertai Resurrected) acha o script.
// Herald of the Forgotten: conta TriggeredCardController$ValidGraveyard + filtro withCycling/withTypeCycling.
// Uso: roda.mjs URL casos_r102.js (modo bot)
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Herald of the Forgotten','Drannith Healer','Ash Barrens','Ertai Resurrected','Hill Giant','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=9;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 await caso('Ertai Resurrected: ETB destrói criatura do oponente pelo script',async()=>{const h=T.op('Hill Giant');T.eu('Grizzly Bears');
   const q=T.eu('Ertai Resurrected','mao');await T.conj(q,(t,l)=>l.find(x=>x.c&&x.c.k===h.k)||l[0]);await T.pilha(1200);
   const ev=EV.find(v=>v.para==='a'&&v.k===h.k&&/destr/.test(String(v.o||v.op)));
   ok('destruiu o Hill Giant (evento)',!!ev,JSON.stringify(EV).slice(0,300)+' LG: '+LG.slice(-4).join(' / '));});
 await caso('Herald of the Forgotten: volta do cemitério as permanentes com cycling',async()=>{const a=T.eu('Drannith Healer','cem'),b=T.eu('Ash Barrens','cem'),g=T.eu('Grizzly Bears','cem');
   const q=T.eu('Herald of the Forgotten','mao');await T.conj(q,(t,l)=>l.find(x=>x.c&&(x.c.k===a.k||x.c.k===b.k)&&!X.eu.campo.includes(x.c))||l[0]);await T.pilha(1200);
   const nc=X.eu.campo.map(c=>c.n);
   ok('Drannith Healer voltou',nc.includes('Drannith Healer'),nc.join(',')+' LG: '+LG.slice(-3).join(' / '));
   ok('Ash Barrens voltou',nc.includes('Ash Barrens'),nc.join(','));
   ok('Grizzly ficou no cemitério',X.eu.cem.some(c=>c.k===g.k),X.eu.cem.map(c=>c.n).join(','));});
 T.R.push('FIM');})();'ok'
