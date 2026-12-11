// casos_r123.js: Dredge na compra do turno pergunta no diálogo do jogo (Dragar / Não dragar), não no confirm() nativo.
(async()=>{const {ok,LG}=T;
 await T.ini(['Golgari Thug','Forest','Grizzly Bears']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];resp=true;window.confirm=()=>{nc++;return resp;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));const prep=()=>{X.eu.bib.length=0;for(let i=0;i<6;i++)T.eu('Forest','bib');T.eu('Golgari Thug','cem');};
 await caso('Dredge: sim = draga',async()=>{prep();const m0=X.eu.mao.length;
   const t=typeof xCompraDe==='function'?xCompraDe(X.eu,X.sala):(xDraga()?' e dragou':'');await esp(800);
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('botões Dragar/Não dragar',nd.some(([m,o])=>/Dragar Golgari Thug\?/.test(m)&&o&&o.sim==='Dragar'),JSON.stringify(nd));
   ok('Thug na mão e moeu 4',X.eu.mao.some(c=>c.n==='Golgari Thug')&&X.eu.bib.length===2,'mão '+X.eu.mao.map(c=>c.n)+' bib '+X.eu.bib.length);});
 await caso('Dredge: não = compra normal',async()=>{prep();resp=false;const m0=X.eu.mao.length;
   if(typeof xCompraDe==='function')xCompraDe(X.eu,X.sala);else if(!xDraga()){X.eu.mao.push(X.eu.bib.shift());}await esp(800);
   ok('sem confirm() e comprou 1 Forest',nc===0&&X.eu.mao.length===m0+1&&X.eu.bib.length===5,'confirm='+nc+' mão '+m0+'→'+X.eu.mao.length+' bib '+X.eu.bib.length);
   ok('log da compra',LG.some(l=>/etapa de compra: comprou 1/.test(l)),LG.slice(-2).join(' / '));});
 T.R.push('FIM');
})();
