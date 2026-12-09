// online_x1.mjs: teste ONLINE real no site publicado. 2 Chrome headless (9351/9352, nada aparece na tela), 2 contas descartáveis (apagadas no fim), partida, vitória pelo pub, Revanche dos 2 lados. Uso: node.exe online_x1.mjs (salas ficam no Firestore: regra não deixa apagar)
import {spawn} from 'child_process';import os from 'os';import path from 'path';
const SITE='https://whdragon770.github.io/grimorio-arena/?v='+Date.now();
const sl=ms=>new Promise(r=>setTimeout(r,ms));const CH='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const kids=[];
async function abre(port){const k=spawn(CH,['--headless=new','--remote-debugging-port='+port,'--user-data-dir='+path.join(os.tmpdir(),'grim_on_'+port),'--disable-gpu','about:blank'],{stdio:'ignore'});kids.push(k);
 let t;for(let i=0;i<40;i++){try{const l=await (await fetch(`http://127.0.0.1:${port}/json`)).json();t=l.find(x=>x.type==='page');if(t)break;}catch(e){}await sl(500);}
 const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const pend={};
 ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&pend[d.id]){pend[d.id](d);delete pend[d.id];}};
 const cmd=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
 const ev=async(js)=>{const r=await cmd('Runtime.evaluate',{expression:`(async()=>{${js}})()`,awaitPromise:true,returnByValue:true});if(r.result&&r.result.exceptionDetails)return 'EXC '+(r.result.exceptionDetails.exception||{}).description;return r.result&&r.result.result?r.result.result.value:r;};
 return {cmd,ev,ws};}
const R=[];const ok=(n,c,i)=>{R.push((c?'OK    ':'FALHA ')+n+(c?'':' | '+(i||'')));console.log(R[R.length-1]);};
const espera=async(p,js,ms=20000)=>{const t0=Date.now();while(Date.now()-t0<ms){const v=await p.ev(js);if(v&&!String(v).startsWith('EXC'))return v;await sl(300);}return null;};
const A=await abre(9351),B=await abre(9352);const ts=Date.now(),pw='Tst-'+ts+'!x';
try{
 for(const [p,n] of [[A,'a'],[B,'b']]){await p.cmd('Page.navigate',{url:SITE+'#x1'});}
 for(const p of [A,B])ok('site carregou e auth pronto',!!await espera(p,'return !!(window.CT&&CT.auth&&typeof xCria=="function")',40000),'');
 for(const [p,n] of [[A,'A'],[B,'B']]){const r=await p.ev(`const r=await CT.auth.createUserWithEmailAndPassword('claude.teste.${n.toLowerCase()}.${ts}@example.com','${pw}');await r.user.updateProfile({displayName:'Teste ${n}'});return r.user.uid;`);ok('conta '+n+' criada',r&&!String(r).startsWith('EXC'),r);}
 for(const p of [A,B])ok('logado',!!await espera(p,'return CT.u&&CT.u.uid'),'');
 const dk=`BK.lst.push({id:'tdeck',nome:'Teste',cmd:'Ghalta, Primal Hunger',c:[['Forest',60],['Grizzly Bears',39]]});`;
 await A.ev(dk);await B.ev(dk);
 await A.ev(`location.hash='#x1';await new Promise(r=>setTimeout(r,800));await xCria(2);return 1;`);
 const cod=await espera(A,'return X.cod&&X.sala?X.cod:0');ok('A criou sala',!!cod,cod);
 await B.ev(`location.hash='#x1/${cod}';return 1;`);ok('B entrou',!!await espera(B,`return X.cod==='${cod}'&&X.sala&&X.sala.jog.length===2?1:0`),'');
 for(const p of [A,B]){await espera(p,'return X.sala?1:0');const r=await p.ev(`await new Promise(r=>setTimeout(r,1500));xComeca('tdeck');return X.eu?X.eu.mao.length:'sem eu';`);ok('começou com 7',r===7,r);}
 // partida precisa ter turno: espera os dois prontos e o turno começar (ou força pelo dono)
 await A.ev(`await new Promise(r=>setTimeout(r,1500));xBotao('sorteia');return 1;`);
 const tn=await espera(A,'return (X.sala||{}).turno||0',25000);ok('partida começou (turno)',!!tn,JSON.stringify(await A.ev('return X.sala')).slice(0,300));
 console.log('RAW', await A.ev('return JSON.stringify({t:X.sala.turno,v:X.sala.vez,jog:X.sala.jog,ops:Object.keys(X.ops)})'));
 global.__ctx={A,B,cod};
 // B morre: vida -5 e publica
 const sv=await A.ev('return X.sala.turno+"|"+(X.sala.ts||"")');
 await sl(3000);const sv2=await A.ev('return JSON.stringify([X.sala.turno,X.sala.vez,X.sala.fase,X.sala.ts])');await B.ev('X.eu.vida=-5;xSobe();return 1;');
 const t0=Date.now();const tela=await espera(A,`return document.querySelector('.x1-fim,.x1-cena')?1:0`,8000);
 ok('A vê a tela de vitória sem recarregar',!!tela,'');console.log('  em',Date.now()-t0,'ms; sala antes',sv2,'depois',await A.ev('return JSON.stringify([X.sala.turno,X.sala.vez,X.sala.fase,X.sala.ts])'));
 const pa=await espera(A,`const f=document.querySelector('.x1-fim');return f&&f.querySelector('[data-f=novo]')?f.innerText:0`,6000);ok('A tem painel com Revanche',!!pa&&/Revanche/.test(pa),pa);
 const pb=await espera(B,`const f=document.querySelector('.x1-fim');return f?f.innerText:0`,8000);ok('B vê a derrota',!!pb&&/DERROTA/.test(pb),pb);
 await A.ev(`document.querySelector('.x1-fim [data-f=novo]').click();return 1;`);
 const cod2=await espera(A,`return X.cod&&X.cod!=='${cod}'&&X.sala?X.cod:0`);ok('A foi pra sala nova',!!cod2,cod2);
 const rb=await espera(B,`const b=document.querySelector('.x1-fim [data-f=novo],.x1-fimbar [data-f=novo]');return b&&/Entrar na revanche/.test(b.textContent)?b.textContent:0`,10000);ok('B recebe "Entrar na revanche"',!!rb,await B.ev(`const b=document.querySelector('[data-f=novo]');return b?b.textContent:'sem botao'`));
 await B.ev(`document.querySelector('.x1-fim [data-f=novo],.x1-fimbar [data-f=novo]').click();return 1;`);
 ok('B entrou na mesma sala nova',!!await espera(B,`return X.cod==='${cod2}'&&X.sala&&X.sala.jog.length===2?1:0`),await B.ev('return X.cod'));
 ok('sem tela de fim velha na sala nova (A e B)',!(await A.ev(`return document.querySelectorAll('.x1-fim,.x1-fimbar').length`))&&!(await B.ev(`return document.querySelectorAll('.x1-fim,.x1-fimbar').length`)),'');
 // limpeza: salas e contas
 for(const c of [cod,cod2])if(c){const r=await A.ev(`try{await CT.db.collection('x1').doc('${c}').delete();return 'ok'}catch(e){return e.code}`);console.log('apagar sala',c,r);}
}catch(e){ok('erro',false,e.stack);}
finally{for(const p of [A,B]){const r=await p.ev(`try{await CT.auth.currentUser.delete();return 'conta apagada'}catch(e){return e.code||String(e)}`);console.log(r);}
 console.log('FIM ok='+R.filter(t=>t.startsWith('OK')).length+' falha='+R.filter(t=>t.startsWith('FALHA')).length);kids.forEach(k=>k.kill());process.exit(0);}
