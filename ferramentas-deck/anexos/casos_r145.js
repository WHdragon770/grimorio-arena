// casos_r145.js: "Whenever you gain life" dispara 1 vez por ganho (Cliffhaven Vampire): +60 de uma vez = oponente perde 1; +1 cinco vezes = perde 5.
(async()=>{const {ok,LG,EV}=T;
 await T.ini(['Cliffhaven Vampire','Grizzly Bears']);
 const perda=()=>-EV.filter(e=>e&&(e.para==='a'||e.para==='*')&&e.op==='vida').reduce((s,e)=>s+(+e.d||0),0);
 T.reset();T.eu('Cliffhaven Vampire');xSobe();await T.pilha(800);EV.splice(0);
 X.eu.vida+=60;xSobe();await T.pilha(1500);
 ok('ganhou 60 de uma vez: oponente perde 1',perda()===1,'perdeu '+perda()+' | '+LG.slice(-3).join(' / '));
 EV.splice(0);
 for(let i=0;i<5;i++){X.eu.vida+=1;xSobe();}
 await T.pilha(2500);
 ok('ganhou 1 cinco vezes: oponente perde 5',perda()===5,'perdeu '+perda()+' | '+LG.slice(-5).join(' / '));
 T.R.push('FIM');
})().catch(e=>{T.R.push('FALHA exceção: '+e.message);T.R.push('FIM');});
