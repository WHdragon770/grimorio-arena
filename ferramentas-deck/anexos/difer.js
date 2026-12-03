// difer.js: roda o mesmo roteiro em cada carta (window.__NS) e guarda o log por carta em window.__D. Comparar 2 versões.
window.__D={};(async()=>{const {LG}=T;const NS=window.__NS;const AUX=['Grizzly Bears','Muscle Sliver','Llanowar Elves','Ornithopter','Wastes','Memnite'];
 await T.ini([...NS,...AUX]);
 for(const n of NS){T.reset();const out=[];try{
  const cs=[T.eu('Grizzly Bears'),T.eu('Muscle Sliver'),T.eu('Llanowar Elves'),T.eu('Ornithopter')];const q=T.eu(n);xVarre();
  out.push('pt:'+cs.map(c=>xPT(c).p+'/'+xPT(c).t+'['+[...xPT(c).kw].sort().join(',')+']').join(' '));out.push('tx:'+cs.map(c=>(xInfo(c).tx||'').length).join(','));
  X.sala.vez='a';xTurno();X.sala.turno=6;X.sala.vez='eu';X.sala.fase=0;xTurno();await T.pilha(1200);
  const at=cs.filter(c=>X.eu.campo.includes(c)&&xCri(c));await T.ataca(at);await T.dano();
  const v=X.eu.campo.find(c=>c.n==='Llanowar Elves');if(v){xMorre(v);await T.pilha(1200);}
 }catch(e){LG.push('ERRO '+e.message);}
 const L=LG.filter(t=>/gatilho|resolveu|⚠|ERRO|ainda não|perdeu|destru|sacrific|criou/i.test(t)).map(t=>t.replace(/\b[a-z0-9]{8}\b/g,'#'));
 window.__D[n]=out.concat(L,['campo:'+X.eu.campo.map(c=>c.n).sort().join(','),'vida:'+X.eu.vida+' mão:'+X.eu.mao.length]);}
 window.__D.__fim=1;})();'rodando'
