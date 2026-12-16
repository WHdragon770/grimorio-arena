// roda.mjs: roda casos_*.js num navegador via CDP, igual roda.sh/roda_h.sh, mas em node puro (PC Windows ou Deck).
//   node roda.mjs URL_BASE casos_X.js [casos_Y.js ...] [--h] [--ns lista.txt] [--espera 150]
//   --h        página humana (sem ?bot=1), igual roda_h.sh
//   --partida  começa uma partida de verdade contra o bot, espera a minha vez e roda o caso direto (sem base.js), ex.: casos_r95.js
//   --lote N   com --ns, recarrega a página a cada N cartas (padrão 100, não estoura a memória)
//   --saida F  grava todas as linhas em F (com --ns o terminal só mostra FALHA)
//   --soex     liga window.__SOEX (casos_oraculo.js só exporta 'EX nome\tjson' das cartas que mexem no oponente, entrada do online_oraculo.mjs)
//   --ns F     lista de cartas (1 por linha, # = comentário) vira window.__NS antes do caso (usado pelo casos_oraculo.js)
//   CDP_PORT   porta do navegador (padrão 9335). Se não tiver navegador nela, abre um headless (Chrome/Brave/Chromium).
// Saída: as linhas OK/FALHA de cada caso + "RESUMO casos=N ok=N falha=N". Código de saída 1 se tiver FALHA, ERRO JS ou caso sem FIM.
import fs from 'node:fs';import path from 'node:path';import {spawn} from 'node:child_process';import os from 'node:os';import {fileURLToPath} from 'node:url';
const D=path.dirname(fileURLToPath(import.meta.url));
const A=process.argv.slice(2);let SOEX=false,H=false,PT=false,NS=null,W=150,LT=100,SAI=null;const CS=[];let U=null;
for(let i=0;i<A.length;i++){if(A[i]==='--h')H=true;else if(A[i]==='--partida'){PT=true;H=true;}else if(A[i]==='--ns')NS=A[++i];else if(A[i]==='--espera')W=+A[++i];else if(A[i]==='--lote')LT=+A[++i];else if(A[i]==='--saida')SAI=A[++i];else if(A[i]==='--soex')SOEX=true;else if(!U)U=A[i].replace(/\/$/,'');else CS.push(A[i]);}
if(!U||!CS.length){console.log('uso: node roda.mjs URL casos.js [...] [--h] [--ns lista.txt]');process.exit(2);}
const P=+(process.env.CDP_PORT||9335);const sl=ms=>new Promise(r=>setTimeout(r,ms));
const ler=f=>fs.readFileSync(fs.existsSync(f)?f:path.join(D,f),'utf8');
let j=null;try{j=await (await fetch(`http://127.0.0.1:${P}/json`)).json();}catch{}
let filho=null;
if(!j){const cand=[process.env.CHROME||'','C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe','C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe','/usr/bin/brave-browser','/usr/bin/chromium','/usr/bin/google-chrome','/usr/bin/chromium-browser'].filter(f=>fs.existsSync(f));
 if(!cand.length){console.log('sem navegador na porta '+P+' e nenhum pra abrir');process.exit(2);}
 filho=spawn(cand[0],['--headless=new','--remote-debugging-port='+P,'--user-data-dir='+path.join(os.tmpdir(),'roda_cdp_'+P),'--disable-gpu',...(process.env.CI?['--no-sandbox','--disable-dev-shm-usage']:[]),'about:blank'],{stdio:'ignore'});
 for(let i=0;i<60&&!j;i++){await sl(250);try{j=await (await fetch(`http://127.0.0.1:${P}/json`)).json();}catch{}}}
const pg=j.find(x=>x.type==='page');const ws=new WebSocket(pg.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const pend={};const errs=[];
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m.result||m.error);delete pend[m.id];}if(m.method==='Runtime.exceptionThrown')errs.push(JSON.stringify(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text).slice(0,300));};
const cmd=(method,params={})=>new Promise(r=>{pend[++id]=r;ws.send(JSON.stringify({id,method,params}));});
const ev=async x=>{const r=await cmd('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true});return r.exceptionDetails?'EXC '+(r.exceptionDetails.exception?.description||'').slice(0,300):r.result?.value;};
await cmd('Runtime.enable');await cmd('Network.enable');await cmd('Network.setCacheDisabled',{cacheDisabled:true});
let ok=0,fa=0,semFim=0;
const NSL=NS?fs.readFileSync(NS,'utf8').split(/\r?\n/).map(x=>x.trim()).filter(x=>x&&!x.startsWith('#')):null;
const JOBS=[];for(const c of CS){if(NSL)for(let i=0;i<NSL.length;i+=LT)JOBS.push([c,NSL.slice(i,i+LT)]);else JOBS.push([c,null]);}
const TUDO=[];let parc=0,man=0;
for(const [c,ns] of JOBS){errs.length=0;
 await cmd('Page.navigate',{url:`${U}/index.html?${H?'':'bot=1&'}t=${Date.now()}`});await sl(10000);
 let r='';
 if(PT){await ev(`location.hash='x1';BK.lst=[{id:'d1',nome:'Verde',cmd:'Llanowar Elves',c:[['Forest',60],['Grizzly Bears',39]]}];pintaX1();1`);
  for(let t=0;t<3;t++){await ev(`xBotao('bot')`);await sl(3000);await ev(`xBotao('comecar')`);let k=false;for(let i=0;i<40&&!k;i++){await sl(1000);k=await ev('!!(X.eu&&X.sala)');}if(k)break;}
  await ev(`xBotao('sorteia')`);await sl(5000);
  for(let i=0;i<60;i++){if(await ev("!!(X.sala&&X.sala.vez===xUid()&&!(X.sala.pilha||[]).length)"))break;await sl(1000);}
  r=String(await ev(ler(c))||'');}
 else{const b=await ev(ler('base.js'));if(b!=='base ok'){console.log(`FALHA ${c}: base.js não carregou | ${b}`);fa++;continue;}
 if(ns)await ev('window.__NS='+JSON.stringify(ns));if(SOEX)await ev('window.__SOEX=1');
 await ev(ler(c));
 for(let i=0;i<(ns?Math.max(W,ns.length*6):W)/3;i++){await sl(3000);r=await ev("window.__R.join('\\n')")||'';if(/^FIM/m.test(r))break;}}
 const L=r.split('\n').filter(Boolean);const o=L.filter(x=>x.startsWith('OK')).length,f=L.filter(x=>x.startsWith('FALHA')).length;ok+=o;fa+=f;
 const fim=/^FIM/m.test(r);if(!fim)semFim++;
 TUDO.push(...L);parc+=L.filter(x=>x.startsWith('PARCIAL')).length;man+=L.filter(x=>x.startsWith('MANUAL')).length;
 console.log(`== ${path.basename(c)}${ns?' ('+ns.length+' cartas)':''}: ${o} OK, ${f} FALHA${fim?'':' , NÃO TERMINOU (sem FIM)'}${errs.length?' , '+errs.length+' ERRO JS':''}`);
 L.filter(x=>ns?x.startsWith('FALHA'):!x.startsWith('OK')&&x!=='FIM').forEach(x=>console.log('  '+x));errs.slice(0,4).forEach(x=>console.log('  ERRO JS '+x));if(errs.length)fa++;}
if(SAI)fs.writeFileSync(SAI,TUDO.join('\n')+'\n');
console.log(`RESUMO casos=${CS.length} ok=${ok} falha=${fa} sem_fim=${semFim}${NSL?' parcial='+parc+' manual='+man:''}`);
try{if(filho)await cmd('Browser.close');}catch{}ws.close();if(filho)filho.kill();process.exit(fa||semFim?1:0);
