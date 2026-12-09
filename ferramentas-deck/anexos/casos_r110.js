// casos_r110.js: lote 110. R0018 botão Equipar mostra o custo de lendária ({1}) além do {3}; R0019 vitória aparece quando o oponente morre pelo pub (sem mudar a sala) + Revanche no online.
// Uso: roda.mjs URL casos_r110.js (--partida)
(async()=>{const R=[];const ok=(n,c,i)=>R.push((c?'OK    ':'FALHA ')+n+(c?'':' | '+(i||'')));await fgCarrega(['Brotherhood Regalia','Bonesplitter','Grizzly Bears']);await new Promise(r=>setTimeout(r,2500));
 const T={eu:n=>{const c=Object.assign(xCarta(n),{sk:0});X.eu.campo.push(c);return c;}};
 const W=ms=>new Promise(r=>setTimeout(r,ms));
 try{const c=T.eu('Brotherhood Regalia');const o=xOpcoes('campo',c).find(x=>x[0]==='eq');const r=o?o[1]:'';
  ok('Regalia: botão mostra {3}',r.includes(xSym('{3}')),r);ok('Regalia: botão mostra {1} de lendária',r.includes(xSym('{1}'))&&/lendária/.test(r),r);
  const b=T.eu('Bonesplitter');X.eu.campo=X.eu.campo.filter(q=>q!==c&&q!==b);const ob=xOpcoes('campo',b).find(x=>x[0]==='eq');X.eu.campo=X.eu.campo.filter(q=>q.n!=='Brotherhood Regalia'&&q.n!=='Bonesplitter');ok('Bonesplitter: só {1}, sem variante',ob&&ob[1].includes(xSym('{1}'))&&!/lendária|·/.test(ob[1]),ob&&ob[1]);}catch(e){ok('equip (erro)',false,e.message);}
 try{const s=X.sala||{},me=xUid(),op=Object.keys(X.ops||{})[0];
  ok('tem sala com 2 jogadores',!!op&&(s.jog||[]).length>=2,JSON.stringify(s.jog));
  X.fimF=0;document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());
  await __xmk.collection('x1').doc(X.cod).collection('pub').doc(op).update({vida:-11});await W(2600);
  const tela=document.querySelectorAll('.x1-fim,.x1-cena,.x1-fimbar').length;ok('oponente morreu pelo pub: tela de vitória apareceu',tela>0,'elementos '+tela+' fimF='+X.fimF);
  const f=document.querySelector('.x1-fim');ok('painel tem Jogar de novo/Revanche',!!(f&&f.querySelector('[data-f=novo]')),f?f.innerHTML.slice(0,200):'sem painel');
  ok('sem revanche no online quando é bot (rótulo)',!f||!/Revanche/.test(f.innerHTML),'');}catch(e){ok('fim (erro)',false,e.message);}
 document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());document.body.classList.remove('x1-acabou');
 try{const c0=X.cod,db=xDB(),me0=xUid();X.revA='';await xRevanche();await W(400);const d=(await db.collection('x1').doc(c0).get()).data()||{};
  ok('Revanche: sala velha guarda o código da nova',!!d.rev&&d.revDe===me0&&d.rev!==c0,JSON.stringify({rev:d.rev,revDe:d.revDe}));
  ok('Revanche: foi pra sala nova',location.hash==='#x1/'+d.rev,location.hash);
  const n=(await db.collection('x1').doc(d.rev).get()).data()||{};ok('Revanche: sala nova tem só eu, esperando o outro',(n.jog||[]).length===1&&n.jog[0]===me0,JSON.stringify(n.jog));}catch(e){ok('revanche (erro)',false,e.message);}
 R.push('FIM ok='+R.filter(t=>/^OK/.test(t)).length+' falha='+R.filter(t=>/^FALHA/.test(t)).length);return R.join('\n');})()
