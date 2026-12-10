// casos_r116.js: O116 (gatilho de manutenção / fim do turno no oráculo). Cartas que o oráculo pegou com o gatilho sem efeito.
(async()=>{const {ok,LG}=T;
 await T.ini(['Sandwurm Convergence','Deadpool, Trading Card','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=0;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const fim=async()=>{X.sala.vez=xUid();xGatFimT();await T.pilha(1200);};
 const upk=async()=>{X.sala.vez=xUid();xGatManut();await T.pilha(1200);};
 await caso('Sandwurm Convergence fim do turno',async()=>{T.eu('Sandwurm Convergence');const n0=X.eu.campo.length;await fim();
   const w=X.eu.campo.filter(c=>/Wurm/.test(c.n)||/Wurm/.test(xInfo(c).tipo||''));ok('Sandwurm: cria Wurm 5/5 no fim do turno',w.length===1&&xPT(w[0]).p===5,X.eu.campo.length-n0+' '+LG.slice(-3).join(' / '));});
 await caso('Deadpool manutenção',async()=>{T.eu('Deadpool, Trading Card');const v0=X.eu.vida;await upk();
   ok('Deadpool: perde 3 na manutenção',v0-X.eu.vida===3,(v0-X.eu.vida)+' '+LG.slice(-3).join(' / '));});
 T.R.push('FIM');
})();
