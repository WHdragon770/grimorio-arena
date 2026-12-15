// casos_r131.js: Delina (d20 repete com 15+) pergunta no diálogo do jogo, sem confirm() nativo; cada "Repetir" rola de novo e cria outra cópia.
(async()=>{const {ok}=T;
 await T.ini(['Grizzly Bears']);
 let nc=0,nd=[],resp=[];const c0=window.confirm,d0=window.xDlgC,r0=Math.random;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];window.confirm=()=>{nc++;return true;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp.shift()||false;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}Math.random=r0;window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));
 const seq=a=>{Math.random=()=>a[0];};
 const roda=async(rs)=>{const g=T.eu('Grizzly Bears');const n0=X.eu.campo.length;seq(rs);xFazDepois([{op:'delina',fixT:g.k}],{nm:'Delina',k:'',tc:{}});for(let i=0;i<6;i++)await esp(400);return X.eu.campo.filter(q=>q.cp&&q.n==='Grizzly Bears').length;};
 await caso('Delina: 17, repetir, 17, parar',async()=>{resp=[true,false];const q=await roda([0.82,0.77]);
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('2 perguntas (Repetir/Parar)',nd.length===2&&nd[0][1].sim==='Repetir'&&/tirou 17/.test(nd[0][0])&&/tirou 17/.test(nd[1][0]),JSON.stringify(nd).slice(0,250));
   ok('2 cópias',q===2,'cópias '+q);});
 await caso('Delina: 5 na 1ª, sem pergunta',async()=>{resp=[];const q=await roda([0.2]);
   ok('nenhuma pergunta, 1 cópia',nc===0&&nd.length===0&&q===1,'confirm='+nc+' nd='+nd.length+' cópias '+q);});
 T.R.push('FIM');
})();
