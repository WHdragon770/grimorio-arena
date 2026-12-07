// casos_r99.js: lote 99. "this Class/Case/Room/Vehicle/Equipment" no texto do Forge vira o nome da carta (fgEfeitos).
// Alchemist's Talent tem que criar 2 Tesouros virados ao entrar. Uso: roda.mjs URL casos_r99.js (modo bot)
(async()=>{const {ok,LG}=T;
 await T.ini(["Alchemist's Talent",'Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=9;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const tes=()=>X.eu.campo.filter(q=>/Treasure|Tesouro/.test(q.n));
 await caso("Alchemist's Talent entra",async()=>{const c=T.eu("Alchemist's Talent",'mao');await T.conj(c);
   ok('Talent no campo',X.eu.campo.some(q=>q.n==="Alchemist's Talent"),LG.slice(-4).join(' / '));
   ok('criou exatamente 2 Tesouros',tes().length===2,'tesouros='+tes().length+' | '+LG.slice(-6).join(' / '));
   ok('Tesouros entraram virados',tes().length===2&&tes().every(q=>q.tap),JSON.stringify(tes().map(q=>q.tap)));});
 await caso('Grizzly Bears não cria Tesouro',async()=>{const c=T.eu('Grizzly Bears','mao');await T.conj(c);
   ok('nenhum Tesouro',tes().length===0,'tesouros='+tes().length);});
 const R=window.__R;R.push('FIM '+R.filter(x=>x.startsWith('OK')).length+' OK, '+R.filter(x=>x.startsWith('FALHA')).length+' FALHA');
})();
