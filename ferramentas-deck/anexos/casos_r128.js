// casos_r128.js: exila do topo e pode conjurar (exiJogaJa) e pôr carta do grimório opcional (lembZ) perguntam no diálogo do jogo, sem confirm() nativo.
(async()=>{const {ok}=T;
 await T.ini(['Grizzly Bears','Forest']);
 let nc=0,nd=[],resp=true;const c0=window.confirm,d0=window.xDlgC;
 const caso=async(n,f)=>{T.reset();nc=0;nd=[];resp=true;window.confirm=()=>{nc++;return resp;};window.xDlgC=async(m,o)=>{nd.push([m,o]);return resp;};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xDlgC=d0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));const roda=async(st)=>{xFazDepois(st,{nm:'Teste',k:''});for(let i=0;i<6;i++)await esp(400);};
 await caso('exiJogaJa: conjurar',async()=>{X.eu.bib.length=0;T.eu('Grizzly Bears','bib');await roda([{op:'exiJogaJa',n:1,st:[]}]);const c=X.eu.exi.find(q=>q.n==='Grizzly Bears');
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('botões Conjurar / Não conjurar',nd.length===1&&/exila Grizzly Bears/.test(nd[0][0])&&nd[0][1].sim==='Conjurar'&&nd[0][1].nao==='Não conjurar',JSON.stringify(nd));
   ok('exilada e liberada',!!c&&c.jogaAte!=null&&X.eu.bib.length===0,'exi '+X.eu.exi.map(q=>q.n)+' jogaAte '+(c&&c.jogaAte));});
 await caso('exiJogaJa: não conjurar',async()=>{resp=false;X.eu.bib.length=0;T.eu('Grizzly Bears','bib');await roda([{op:'exiJogaJa',n:1,st:[]}]);const c=X.eu.exi.find(q=>q.n==='Grizzly Bears');
   ok('exilada sem liberar, uma pergunta',nc===0&&nd.length===1&&!!c&&c.jogaAte==null,'confirm='+nc+' nd='+nd.length+' jogaAte '+(c&&c.jogaAte));});
 await caso('lembZ topo pra mão: sim',async()=>{X.eu.bib.length=0;T.eu('Grizzly Bears','bib');await roda([{op:'lembZ',topo:1,opc:1,z:'mao'}]);
   ok('sem confirm(), botão Pôr na mão, foi pra mão',nc===0&&nd.length===1&&nd[0][1].sim==='Pôr na mão'&&X.eu.mao.some(c=>c.n==='Grizzly Bears'),'confirm='+nc+' '+JSON.stringify(nd)+' mão '+X.eu.mao.map(c=>c.n));});
 await caso('lembZ topo pra mão: não',async()=>{resp=false;X.eu.bib.length=0;T.eu('Grizzly Bears','bib');await roda([{op:'lembZ',topo:1,opc:1,z:'mao'}]);
   ok('ficou no grimório',nc===0&&X.eu.bib.some(c=>c.n==='Grizzly Bears')&&!X.eu.mao.some(c=>c.n==='Grizzly Bears'),'confirm='+nc+' bib '+X.eu.bib.map(c=>c.n));});
 T.R.push('FIM');
})();
