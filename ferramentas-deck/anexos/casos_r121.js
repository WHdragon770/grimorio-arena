// casos_r121.js: perguntas da resolução no diálogo do jogo (xDlgC), não no confirm() do navegador. A resolução pausa e retoma do mesmo passo.
// "pagar X?" opcional conta Tesouro.
(async()=>{const {ok,LG}=T;
 await T.ini(['Forest','Wastes','Grizzly Bears']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC;
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=0;nc=0;nd=[];resp=true;window.confirm=()=>{nc++;return resp;};window.xDlgC=async m=>{nd.push(m);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));const it=()=>({id:xId(),nm:'Teste',k:'',al:[]});const bib=()=>{for(let i=0;i<3;i++)T.eu('Forest','bib');};
 await caso('você quer comprar: diálogo do jogo, sim = compra',async()=>{bib();const m0=X.eu.mao.length;
   xFazDepois([{op:'compra',n:1,quem:'eu',opq:1},{op:'vida',n:2,quem:'eu'}].map(o=>({...o})),it());await esp(700);
   ok('não usou confirm() do navegador',nc===0,'confirm='+nc);
   ok('perguntou no diálogo do jogo',nd.some(m=>/você quer comprar/.test(m)),JSON.stringify(nd));
   ok('comprou 1',X.eu.mao.length===m0+1,m0+'→'+X.eu.mao.length+' LG: '+LG.slice(-3).join(' / '));});
 await caso('você quer comprar: não = não compra',async()=>{bib();resp=false;const m0=X.eu.mao.length;
   xFazDepois([{op:'compra',n:1,quem:'eu',opq:1}],it());await esp(700);
   ok('não comprou',X.eu.mao.length===m0&&nc===0,m0+'→'+X.eu.mao.length+' confirm='+nc);
   ok('log "escolheu não comprar"',LG.some(l=>/escolheu não comprar/.test(l)),LG.slice(-2).join(' / '));});
 await caso('pagar {1}? com Tesouro: diálogo + sacrifica',async()=>{bib();xFicha('Tesouro',null,null,[],1,1,1,1);const m0=X.eu.mao.length;
   xFazDepois([{op:'pagaOu',c:'{1}',sw:1,st:[{op:'compra',n:1,quem:'eu'}]}],it());await esp(700);
   ok('não usou confirm()',nc===0,'confirm='+nc);
   ok('pergunta cita o Tesouro',nd.some(m=>/pagar \{1\}\? \(sacrifica 1 Tesouro\)/.test(m)),JSON.stringify(nd));
   ok('Tesouro sacrificado e comprou',!X.eu.campo.some(c=>c.n==='Tesouro')&&X.eu.mao.length===m0+1,X.eu.campo.map(c=>c.n)+' mão '+m0+'→'+X.eu.mao.length+' LG: '+LG.slice(-2).join(' / '));});
 T.R.push('FIM');
})();
