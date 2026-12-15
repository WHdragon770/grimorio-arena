// casos_r132.js: exilar mágicas da pilha (exiSV) escolhe num xMarca só, sem confirm() nativo; as escolhidas saem da pilha da sala e vão pro exílio.
(async()=>{const {ok}=T;
 await T.ini(['Grizzly Bears','Lightning Bolt','Shock']);
 let nc=0,nm=[],esc=null;const c0=window.confirm,m0=window.xMarca;
 const caso=async(n,f)=>{T.reset();nc=0;nm=[];window.confirm=()=>{nc++;return true;};window.xMarca=async(t,it,a,b)=>{nm.push([t,it.map(o=>o.rot)]);return esc(it);};
   try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}window.confirm=c0;window.xMarca=m0;T.fecha(n);};
 const esp=ms=>new Promise(r=>setTimeout(r,ms));
 await caso('exiSV: escolhe só o Shock',async()=>{const me=xUid();
   const b=T.eu('Lightning Bolt','mao'),sh=T.eu('Shock','mao');X.eu.mao=X.eu.mao.filter(q=>q!==b&&q!==sh);
   X.sala.pilha=[{id:'p1',tipo:'mag',nm:'Lightning Bolt',c:b,de:me},{id:'p2',tipo:'mag',nm:'Shock',c:sh,de:me}];
   esc=it=>[it.find(o=>/Shock/.test(o.rot)).k];
   xFazDepois([{op:'exiSV'}],{nm:'Desvio',id:'z9',k:''});for(let i=0;i<5;i++)await esp(300);
   ok('sem confirm()',nc===0,'confirm='+nc);
   ok('1 xMarca com as 2 mágicas',nm.length===1&&nm[0][1].length===2,JSON.stringify(nm));
   ok('Shock saiu da pilha, Bolt ficou',(X.sala.pilha||[]).map(p=>p.id).join()==='p1',JSON.stringify((X.sala.pilha||[]).map(p=>p.id)));
   ok('Shock no exílio',X.eu.exi.includes(sh)&&!X.eu.exi.includes(b),X.eu.exi.map(c=>c.n).join());});
 T.R.push('FIM');
})();
