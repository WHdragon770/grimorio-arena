// casos_r106.js: lote 106. Habilidades estáticas da própria criatura que o oráculo ainda não conferia:
// "can't be blocked" (Slither Blade), "can't block and can't be blocked" (Tormented Soul),
// "attacks each combat if able" (Anje's Ravager), Toxic N (Blightbelly Rat).
// Uso: roda.mjs URL casos_r106.js (modo bot)
(async()=>{const {ok,LG}=T;
 await T.ini(['Slither Blade','Tormented Soul',"Anje's Ravager",'Blightbelly Rat','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 await caso('Slither Blade não pode ser bloqueada',async()=>{const a=T.eu('Slither Blade'),b=T.op('Grizzly Bears');
  ok('Grizzly não bloqueia a Slither',!!(xPT(a).kw.has('unblockable')||xBlqErr(a,b)),'kw='+[...xPT(a).kw]);
  const g=T.eu('Grizzly Bears'),h=T.op('Grizzly Bears');ok('Grizzly bloqueia Grizzly (controle)',!xBlqErr(g,h),xBlqErr(g,h));});
 await caso('Tormented Soul não bloqueia nem é bloqueada',async()=>{const a=T.eu('Tormented Soul'),b=T.op('Grizzly Bears');
  ok('Grizzly não bloqueia a Soul',!!(xPT(a).kw.has('unblockable')||xBlqErr(a,b)),'kw='+[...xPT(a).kw]);
  ok('Soul não bloqueia o Grizzly',!!(xPT(a).kw.has('nbloq')||xBlqErr(b,a)),'kw='+[...xPT(a).kw]);});
 await caso("Anje's Ravager ataca todo combate",async()=>{const r=T.eu("Anje's Ravager"),g=T.eu('Grizzly Bears');r.sk=0;g.sk=0;T.op('Wastes');
  const s=X.sala;s.vez=xUid();s.fase=2;s.cb=0;try{await xBotao('atkok');}catch(e){LG.push('ERRO '+e.message);}await T.pilha(600);
  ok('Ravager atacou sozinho',!!r.atk,'atk='+r.atk+' LG: '+LG.slice(-3).join(' / '));ok('Grizzly não foi obrigado (controle)',!g.atk,'atk='+g.atk);});
 await caso('Blightbelly Rat tem toxic 1',async()=>{const r=T.eu('Blightbelly Rat');ok('toxic 1',(xInfo(r).toxic||0)===1,'toxic='+xInfo(r).toxic);});
 T.R.push('FIM');})();
