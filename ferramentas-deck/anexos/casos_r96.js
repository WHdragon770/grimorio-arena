// casos_r96.js: R0017 (Ultra Magnus põe Verdurous Gearhulk atacando: ETB tem que disparar) + sons do X1 (lote 96).
// Uso: roda_h.sh PORTA URL casos_r96.js (página SEM ?bot=1: no bot o som fica mudo)
(async()=>{const {ok,LG}=T;
 const MAG='Ultra Magnus, Tactician // Ultra Magnus, Armored Carrier';
 await T.ini([MAG,'Ultra Magnus, Tactician','Verdurous Gearhulk','Leonin Abunas','Grizzly Bears','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=0;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const mk=c=>{const m=c.mk||{};return (m.P1P1||0)+(m['+1/+1']||0);};
 await caso('R0017 Magnus + Gearhulk',async()=>{let mg;try{mg=T.eu(MAG);}catch(e){mg=T.eu('Ultra Magnus, Tactician');}
   const ab=T.eu('Leonin Abunas'),gh=T.eu('Verdurous Gearhulk','mao');
   ok('Magnus tem o gatilho de ataque',/tapped and attacking/i.test(xAtqTx(mg)||''),xAtqTx(mg));
   window.__pick=(t,l)=>l.find(x=>x.c===gh)||l.find(x=>x.c===mg)||l[0];
   await T.ataca([mg,ab]);await T.pilha(1500);
   ok('Gearhulk entrou atacando',X.eu.campo.includes(gh)&&gh.atk,JSON.stringify({no:X.eu.campo.includes(gh),atk:gh.atk}));
   const tot=X.eu.campo.reduce((s,c)=>s+xPT(c).p,0)-(7+2+4);
   ok('ETB do Gearhulk distribuiu 4 marcadores +1/+1',tot===4,'total='+tot+' | '+LG.slice(-6).join(' / '));
   ok('log mostra o gatilho de entrar',LG.some(t=>/Verdurous Gearhulk/.test(t)&&/marcador|resolveu/.test(t)),LG.slice(-6).join(' / '));});
 // sons
 const tp=(t,u)=>xSomTipo(t,u||'eu');
 const S=[['eu começou o turno 3: desvirou tudo e comprou 1','vez'],['A começou o turno 4: desvirou tudo','turno','a'],['jogou o terreno Forest','terreno'],
   ['conjurou Sol Ring · virou Forest','conjura'],['Sol Ring resolveu e entrou no campo','entra'],['Opt resolveu: vidência 1','resolve'],
   ['atacou com Leonin Abunas 2/5 (total 2)','ataque'],['combate: A tomou 9','dano'],['combate: T tomou 3','danoEu'],['Grizzly Bears morreu','morte'],
   ['Bolt resolveu: 3 de dano em Grizzly Bears','dano'],['Soul Warden: ganhou 1 de vida','vida'],['gatilho de ataque de Ultra Magnus foi pra pilha','gatilho'],
   ['passou o turno','passa'],['escolheu os bloqueios de A','bloqueio'],['Bot morreu: perdeu o jogo (vida 0)','']];
 for(const [t,k,u] of S)ok('som de "'+t+'" = '+(k||'nada'),tp(t,u)===k,tp(t,u));
 try{const c=xSomCtx();ok('AudioContext criado',!!c,String(c));let er='';for(const k in XSOMS){try{XSOMS[k](c.currentTime+.01);}catch(e){er+=k+': '+e.message+' ';}}ok('todos os sons montam sem erro ('+Object.keys(XSOMS).length+')',!er,er);}catch(e){ok('sons (erro)',false,e.message);}
 try{X.cod='BOTTR';X.log=[{t:'velho',ts:1,uid:'eu'}];xSomLog();X.log.push({t:'jogou o terreno Forest',ts:2,uid:'eu'},{t:'conjurou X',ts:3,uid:'eu'});xSomLog();ok('xSomLog anda sem erro e avança o ts',XSOM.ts===3,XSOM.ts);}catch(e){ok('xSomLog (erro)',false,e.message);}
 const on0=xSomOn();await xBotao('som');ok('botão Som alterna',xSomOn()!==on0,xSomOn());await xBotao('som');ok('botão Som volta',xSomOn()===on0,xSomOn());
 ok('página humana (XBOT vazio, som ativo)',!XBOT,XBOT);
 T.R.push('FIM');})();'ok'
