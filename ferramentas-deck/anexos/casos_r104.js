// casos_r104.js: lote 104. "This artifact/creature doesn't untap during your untap step" (Basalt Monolith,
// Grim Monolith, Mana Vault, Battered Golem): a carta não desvira no passo de desvirar; o resto desvira.
// Uso: roda.mjs URL casos_r104.js (modo bot)
(async()=>{const {ok,LG}=T;
 await T.ini(['Basalt Monolith','Grim Monolith','Battered Golem','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const desvira=async()=>{X.sala.vez='a';xTurno();X.sala.turno=(X.sala.turno||1)+5;X.sala.vez='eu';X.sala.fase=0;try{xTurno();}catch(e){LG.push('ERRO xTurno '+e.message);}await T.pilha(800);};
 for(const n of ['Basalt Monolith','Grim Monolith','Battered Golem'])
  await caso(n+': não desvira no passo de desvirar',async()=>{const m=T.eu(n),g=T.eu('Grizzly Bears');m.tap=1;g.tap=1;await desvira();
   ok(n+' continua virado',!!m.tap,'tap='+m.tap+' LG: '+LG.slice(-3).join(' / '));
   ok('Grizzly Bears desvirou (controle)',!g.tap,'tap='+g.tap);});
 T.R.push('FIM');})();
