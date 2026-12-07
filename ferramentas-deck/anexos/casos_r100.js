// casos_r100.js: lote 100. Linha em branco do cards.json não tapa a carta de verdade (Savage Lands, Inferno, Blink).
// Uso: roda.mjs URL casos_r100.js (modo bot)
(async()=>{const {ok,LG}=T;
 await T.ini(['Savage Lands','Inferno','Blink','Grizzly Bears','Wastes','Colossal Skyturtle','Bronze Guardian']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=9;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 await caso('Savage Lands é terreno de 3 cores que entra virado',async()=>{const c=T.eu('Savage Lands','mao');const i=xInfo(c);
   ok('tipo Land',/Land/.test(i.tipo),i.tipo);ok('texto carregado',/enters tapped/.test(i.tx||''),i.tx);
   await T.conj(c);const q=X.eu.campo.find(x=>x.n==='Savage Lands');
   ok('entrou no campo',!!q,X.eu.campo.map(x=>x.n).join(','));
   ok('entrou virado',!!(q&&q.tap),q&&q.tap);
   ok('dá B, R ou G',q&&[...new Set(xManaC(q)||[])].sort().join('')==='BGR',q&&JSON.stringify(xManaC(q)));});
 await caso('Inferno e Blink têm texto',async()=>{
   ok('Inferno é Instant com 6 de dano',/Instant/.test(xInfo(xCarta('Inferno')).tipo)&&/6 damage/.test(xInfo(xCarta('Inferno')).tx||''),xInfo(xCarta('Inferno')).tipo);
   ok('Blink não é carta em branco',xInfo(xCarta('Blink')).tipo!=='Card',xInfo(xCarta('Blink')).tipo);});
 await caso('Colossal Skyturtle voa e tem ward',async()=>{const c=xCarta('Colossal Skyturtle');const k=xPT(c).kw;
   ok('flying',k.has('flying'),[...k].join(','));ok('ward {2}',xInfo(c).ward==='{2}',xInfo(c).ward);
   const b=xCarta('Bronze Guardian');ok('Bronze Guardian segue com double strike e ward',xPT(b).kw.has('double strike')&&!!xInfo(b).ward,[...xPT(b).kw].join(',')+' '+xInfo(b).ward);});
 await caso('Grizzly Bears segue normal',async()=>{const i=xInfo(xCarta('Grizzly Bears'));ok('2/2',i.p===2&&i.t===2,i.p+'/'+i.t);});
 const R=window.__R;R.push('FIM '+R.filter(x=>x.startsWith('OK')).length+' OK, '+R.filter(x=>x.startsWith('FALHA')).length+' FALHA');
})();
