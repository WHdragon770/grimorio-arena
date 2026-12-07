// casos_r105.js: lote 105. Botão Sair do fim de partida (painel e barra) tira o painel de vitória da tela.
// Uso: roda.mjs URL casos_r105.js (modo bot)
(async()=>{const {ok}=T;await T.ini(['Grizzly Bears']);
 const tem=()=>document.querySelectorAll('.x1-fim,.x1-fimbar').length;
 const monta=()=>{const el=document.createElement('div');el.className='x1-fim win';el.innerHTML='<div><b>VITÓRIA</b><small>x</small><button type="button">Fechar</button></div>';xFimMostra(el,true,[]);if(!el.isConnected)document.body.appendChild(el);return el;};
 const h0=location.hash;
 try{const el=monta();ok('painel apareceu',tem()>0,'');el.querySelector('[data-f=sair]').click();await new Promise(r=>setTimeout(r,300));
  ok('Sair do painel: painel sumiu',tem()===0,'sobrou '+tem()+' elemento(s)');ok('tirou a classe x1-acabou',!document.body.classList.contains('x1-acabou'),'');}catch(e){ok('painel (erro)',false,e.message);}
 history.replaceState(null,'',h0||'#');
 try{const el=monta();el.querySelector('[data-f=ver]').click();ok('Ver a mesa: virou barra',!!document.querySelector('.x1-fimbar'),'');document.querySelector('.x1-fimbar [data-f=sair]').click();await new Promise(r=>setTimeout(r,300));
  ok('Sair da barra: tudo sumiu',tem()===0,'sobrou '+tem());}catch(e){ok('barra (erro)',false,e.message);}
 history.replaceState(null,'',h0||'#');
 T.R.push('FIM');})();
