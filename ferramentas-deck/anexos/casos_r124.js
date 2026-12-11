// casos_r124.js: comandante que sai do campo pra mão pergunta no diálogo do jogo (Zona de comando / Deixar na mão), sem confirm() nativo.
(async()=>{const {ok,LG}=T;
 await T.ini(['Grizzly Bears','Forest']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];resp=true;window.confirm=()=>{nc++;return resp;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));
 await caso('comandante pra mão: sim = zona de comando',async()=>{const g=T.eu('Grizzly Bears');g.cmd=1;xSai(g,'mao');await esp(1500);await esp(300);
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('botões Zona de comando / Deixar na mão',nd.some(([m,o])=>/Grizzly Bears \(comandante\) foi pra mão/.test(m)&&o&&o.sim==='Zona de comando'),JSON.stringify(nd));
   ok('foi pra zona de comando',X.eu.cmdz.some(c=>c.n==='Grizzly Bears')&&!X.eu.mao.some(c=>c.n==='Grizzly Bears'),'cmdz '+X.eu.cmdz.map(c=>c.n)+' mão '+X.eu.mao.map(c=>c.n));});
 await caso('comandante pra mão: não = fica na mão',async()=>{resp=false;const g=T.eu('Grizzly Bears');g.cmd=1;xSai(g,'mao');await esp(1500);await esp(300);
   ok('sem confirm() e ficou na mão',nc===0&&X.eu.mao.some(c=>c.n==='Grizzly Bears')&&!X.eu.cmdz.some(c=>c.n==='Grizzly Bears'),'confirm='+nc+' mão '+X.eu.mao.map(c=>c.n));});
 T.R.push('FIM');
})();
