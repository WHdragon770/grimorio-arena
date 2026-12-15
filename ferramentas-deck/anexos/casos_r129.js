// casos_r129.js: dois dados "X é um e Y é o outro" perguntam no diálogo do jogo, sem confirm() nativo e sem rolar de novo na volta do perg.
(async()=>{const {ok}=T;
 await T.ini(['Grizzly Bears','Forest']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC,r0=Math.random;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];resp=true;window.confirm=()=>{nc++;return resp;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}Math.random=r0;window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));
 const seq=a=>{let i=0;Math.random=()=>i<a.length?a[i++]:0.5;};
 const roda=async()=>{const v0=X.eu.vida;seq([0.72,0.12,0.52,0.52]);xFazDepois([{op:'dado',q:2,f:20,esc:1,br:[],v:1},{op:'ganha',n:{q:'X'}}],{nm:'Dados',k:''});for(let i=0;i<6;i++)await esp(400);return X.eu.vida-v0;};
 await caso('X/Y: X é o maior',async()=>{const g=await roda();
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('botões X é 15, Y é 3 / X é 3, Y é 15',nd.length===1&&/tirou 15 e 3/.test(nd[0][0])&&nd[0][1].sim==='X é 15, Y é 3'&&nd[0][1].nao==='X é 3, Y é 15',JSON.stringify(nd));
   ok('ganhou 15 (não rolou de novo)',g===15,'ganhou '+g);});
 await caso('X/Y: X é o menor',async()=>{resp=false;const g=await roda();
   ok('ganhou 3, sem confirm()',nc===0&&nd.length===1&&g===3,'confirm='+nc+' nd='+nd.length+' ganhou '+g);});
 T.R.push('FIM');
})();
