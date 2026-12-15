// casos_r130.js: "dano de combate como se não tivesse sido bloqueada" (Thorn Elemental) pergunta no diálogo do jogo antes do dano, sem confirm() nativo.
(async()=>{const {ok}=T;
 await T.ini(['Thorn Elemental','Craw Wurm']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];window.confirm=()=>{nc++;return resp;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 for(const r of [true,false])await caso('Thorn Elemental bloqueado, resposta '+r,async()=>{resp=r;
   const a=T.eu('Thorn Elemental'),w=T.op('Craw Wurm');w.bl=a.k;const v0=xPub(xOutro()).vida;await T.ataca([a]);await xSemBPerg();await T.dano();
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('1 diálogo com botões',nd.length===1&&nd[0][1].sim==='Dano no jogador',JSON.stringify(nd).slice(0,200));
   ok('marcou __acu.v='+(r?1:0),a.__acu&&a.__acu.v===(r?1:0),JSON.stringify(a.__acu));});
 T.R.push('FIM');
})();
