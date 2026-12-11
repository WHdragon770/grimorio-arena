// casos_r119.js: lote 119. Role anexada à própria criatura (AttachedTo$ Self: Cursed Courtier, Faunsbane Troll) e Role nova substitui a antiga (Wicked substituída faz o oponente perder 1).
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Cursed Courtier','Faunsbane Troll','Redtooth Genealogist','Grizzly Bears','Forest','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=9;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 await caso('Cursed Courtier entra com Cursed Role nele mesmo',async()=>{const q=T.eu('Cursed Courtier','mao');await T.conj(q);await T.pilha(1500);
   const c=X.eu.campo.find(x=>x.n==='Cursed Courtier');ok('entrou',!!c);ok('tem a Cursed Role',c&&c.role==='cursed',c&&c.role);
   ok('fica 1/1',c&&xPT(c).p===1&&xPT(c).t===1,c&&JSON.stringify(xPT(c)));});
 await caso('Faunsbane Troll entra com Monster Role nele mesmo',async()=>{const q=T.eu('Faunsbane Troll','mao');await T.conj(q);await T.pilha(1500);
   const c=X.eu.campo.find(x=>x.n==='Faunsbane Troll');ok('tem a Monster Role',c&&c.role==='monster',c&&c.role);
   ok('5/5 com atropelar',c&&xPT(c).p===5&&xPT(c).t===5&&[...xPT(c).kw].map(String).some(k=>/trample/i.test(k)),c&&JSON.stringify(xPT(c)));});
 await caso('Redtooth: Royal vai na outra criatura e tira a Wicked antiga, oponente perde 1',async()=>{const g=T.eu('Grizzly Bears');g.role='wicked';const v0=X.ops.a.vida;EV.length=0;
   const q=T.eu('Redtooth Genealogist','mao');window.__modo=['DBToken'];await T.conj(q,(t,l)=>l.find(x=>x.c===g)||l[0]);await T.pilha(1500);
   const perdeu=EV.filter(e=>e.op==='vida'&&e.para==='a').reduce((s,e)=>s+(+e.d||0),0);const rg=X.eu.campo.find(x=>x.n==='Redtooth Genealogist');ok('Grizzly ganhou a Royal',g.role==='royal',g.role);ok('Genealogist sem Role (é another)',rg&&!rg.role,rg&&rg.role);
   ok('oponente perdeu 1 pela Wicked substituída',perdeu===-1,perdeu+' | LG: '+LG.slice(-4).join(' / '));});
 T.R.push('FIM');
})();
