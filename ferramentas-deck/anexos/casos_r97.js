// casos_r97.js (lote 97: sons gravados CC0 + música + painel de volume; inclui os casos do R0017 do lote 96).
// R0017 (Ultra Magnus põe Verdurous Gearhulk atacando: ETB tem que disparar) + sons do X1 (lote 96).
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
   ['Bolt resolveu: 3 de dano em Grizzly Bears','fogo'],['embaralhou o grimório','embaralha'],['Soul Warden: ganhou 1 de vida','vida'],['gatilho de ataque de Ultra Magnus foi pra pilha','gatilho'],
   ['passou o turno','passa'],['escolheu os bloqueios de A','bloqueio'],['Bot morreu: perdeu o jogo (vida 0)','']];
 for(const [t,k,u] of S)ok('som de "'+t+'" = '+(k||'nada'),tp(t,u)===k,tp(t,u));
 try{const c=xSomCtx();ok('AudioContext criado',!!c,String(c));await new Promise(r=>setTimeout(r,0));for(let i=0;i<40&&Object.keys(XSOM.buf).length<XSOMA.length;i++)await new Promise(r=>T.ST(r,250));
   ok('os '+XSOMA.length+' sons carregaram',Object.keys(XSOM.buf).length===XSOMA.length,XSOMA.filter(n=>!XSOM.buf[n]).join(','));
   let er='',falta=[];for(const k in XSOMS)for(const [f] of XSOMS[k]){const L=XSOMF[f]||[f];for(const q of L)if(!XSOM.buf[q])falta.push(k+':'+q);try{xSomToca(f,.1,1,0);}catch(e){er+=k+': '+e.message+' ';}}
   ok('todo evento tem arquivo e toca sem erro ('+Object.keys(XSOMS).length+' eventos)',!er&&!falta.length,er+' '+falta.join(','));
   ok('nenhum som passa de 3 s',Object.values(XSOM.buf).every(b=>b.duration<3),Object.entries(XSOM.buf).filter(([n,b])=>b.duration>=3).map(([n,b])=>n+' '+b.duration.toFixed(1)).join(','));}catch(e){ok('sons (erro)',false,e.message);}
 for(const u of XSOMM){const d=await new Promise(r=>{const a=new Audio(u);a.addEventListener('loadedmetadata',()=>r(a.duration));a.addEventListener('error',()=>r(-1));T.ST(()=>r(-2),8000);});ok('música '+u+' carrega ('+Math.round(d)+' s)',d>60,d);}
 try{X.cod='BOTTR';X.log=[{t:'velho',ts:1,uid:'eu'}];xSomLog();X.log.push({t:'jogou o terreno Forest',ts:2,uid:'eu'},{t:'conjurou X',ts:3,uid:'eu'});xSomLog();ok('xSomLog anda sem erro e avança o ts',XSOM.ts===3,XSOM.ts);}catch(e){ok('xSomLog (erro)',false,e.message);}
 const sv0=localStorage.getItem('ga_somv'),mv0=localStorage.getItem('ga_musv');localStorage.removeItem('ga_somv');localStorage.removeItem('ga_musv');
 ok('volume padrão: efeitos 35%, música 20%',xSomV()===.35&&xMusV()===.2,xSomV()+' '+xMusV());
 await xBotao('som');const pn=document.getElementById('x1-sompn');ok('botão Som abre o painel com 2 controles',!!pn&&pn.querySelectorAll('input[type=range]').length===2,pn&&pn.outerHTML.slice(0,200));
 if(pn){const i=pn.querySelector('[data-sv="m"]');i.value='0';i.dispatchEvent(new Event('input',{bubbles:true}));ok('música em 0% grava',xMusV()===0,xMusV());
   const j=pn.querySelector('[data-sv="s"]');j.value='10';j.dispatchEvent(new Event('input',{bubbles:true}));ok('efeitos em 10% grava e muda o ganho',xSomV()===.1&&Math.abs(XSOM.g.gain.value-.1)<.001,xSomV()+' '+XSOM.g.gain.value);}
 await xBotao('som');ok('botão Som fecha o painel',!document.getElementById('x1-sompn'));
 if(sv0==null)localStorage.removeItem('ga_somv');else localStorage.setItem('ga_somv',sv0);if(mv0==null)localStorage.removeItem('ga_musv');else localStorage.setItem('ga_musv',mv0);
 ok('página humana (XBOT vazio, som ativo)',!XBOT,XBOT);
 T.R.push('FIM');})();'ok'
