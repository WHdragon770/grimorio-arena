// online_oraculo.mjs: oráculo ONLINE. Partida real no site publicado (2 Chrome headless 9353/9354, contas descartáveis).
// A conjura cada carta da lista EX (gerada pelo casos_oraculo.js com window.__SOEX=1) mirando o B; o B passa a prioridade
// sozinho e o teste confere o estado REAL do B (vida, veneno, mão, campo, cemitério, exílio, virado, P/T do Hill Giant).
// Uso: node.exe online_oraculo.mjs lista_EX.txt saida.txt [progresso.txt] [SITE]
//   lista: linhas "EX Nome\t[json dos efeitos]" (o resto é ignorado). Saída: OK/FALHA/CONFERIR por carta + RESUMO.
import {spawn} from 'child_process';import os from 'os';import path from 'path';import fs from 'fs';
const [LISTA,SAIDA,PROG,SITE0]=process.argv.slice(2);
const SITE=(SITE0||'https://whdragon770.github.io/grimorio-arena/')+'?v='+Date.now();
const CARTAS=fs.readFileSync(LISTA,'utf8').split(/\r?\n/).filter(l=>l.startsWith('EX ')).map(l=>{const [n,j]=l.slice(3).split('\t');return {n,ex:JSON.parse(j)};});
const sl=ms=>new Promise(r=>setTimeout(r,ms));const CH='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const kids=[];const prog=t=>{if(PROG)fs.writeFileSync(PROG,t+'\n');};
async function abre(port){const k=spawn(CH,['--headless=new','--remote-debugging-port='+port,'--user-data-dir='+path.join(os.tmpdir(),'grim_ora_'+port),'--disable-gpu','about:blank'],{stdio:'ignore'});kids.push(k);
 let t;for(let i=0;i<40;i++){try{const l=await (await fetch(`http://127.0.0.1:${port}/json`)).json();t=l.find(x=>x.type==='page');if(t)break;}catch(e){}await sl(500);}
 const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const pend={};
 ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&pend[d.id]){pend[d.id](d);delete pend[d.id];}};
 const cmd=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
 const ev=async(js)=>{const r=await cmd('Runtime.evaluate',{expression:`(async()=>{${js}})()`,awaitPromise:true,returnByValue:true});if(r.result&&r.result.exceptionDetails)return 'EXC '+(r.result.exceptionDetails.exception||{}).description;return r.result&&r.result.result?r.result.result.value:r;};
 return {cmd,ev,ws};}
const R=[];const linha=t=>{R.push(t);console.log(t);fs.appendFileSync(SAIDA,t+'\n');};
const espera=async(p,js,ms=20000)=>{const t0=Date.now();while(Date.now()-t0<ms){const v=await p.ev(js);if(v&&!String(v).startsWith('EXC'))return v;await sl(300);}return null;};
fs.writeFileSync(SAIDA,'');
const A=await abre(9353),B=await abre(9354);const ts=Date.now(),pw='Tst-'+ts+'!x';let cod=null;
// os dois clientes: escolhas sem janela, passam a prioridade sozinhos (A só depois que a carta foi pra pilha)
const AUTO=`window.__pick=null;window.confirm=()=>true;window.prompt=(t,d)=>d==null?'1':String(d);window.xDlgC=async()=>true;window.xDlgP=async(t,d)=>d==null?'1':String(d);
 window.__LOG=[];window.xAv=t=>{__LOG.push('AV '+t);};if(!window.__xl0){window.__xl0=window.xLog;window.xLog=function(t){__LOG.push(String(t));return __xl0.apply(this,arguments);};}
 window.xMarca=async(t,l,mn,mx)=>l.slice(0,mn||mx||1).map(x=>x.k);window.xEscolhe=async(t,l)=>{if(!l.length)return '';const p=(window.__pick&&window.__pick(t,l))||l[0];return p.jog!=null?'P:'+p.jog:p.st?'S:'+p.st.id:p.c.k;};
 clearInterval(window.__pp);window.__pp=setInterval(()=>{try{const s=X.sala;if(s&&(s.pilha||[]).length&&s.pri===xUid()&&!s.rz&&window.__passa)xPassaPri();}catch(e){}},400);return 1;`;
const AUX=['Hill Giant','Sol Ring','Glorious Anthem','Forest','Wastes'];
// estado do B como ele mesmo vê
const ESTB=`const e=X.eu,h=e.campo.find(c=>c.n==='Hill Giant');let pt=null;try{pt=h?xPT(h):null}catch(x){}
 return JSON.stringify({vida:e.vida,ven:+e.ven||0,mao:e.mao.map(c=>c.n),campo:e.campo.map(c=>c.n+(c.tap?'(T)':'')),cem:e.cem.map(c=>c.n),exi:e.exi.map(c=>c.n),bib:e.bib.length,
  hg:h?{k:h.k,p:pt&&pt.p,t:pt&&pt.t,tap:!!h.tap,dmg:h.dmg||h.dn||0}:null});`;
function julga(ex,s,mag){const err=[],conf=[];const naoCampo=n=>!s.campo.some(x=>x.replace('(T)','')===n);
 const opPerm=['Hill Giant','Sol Ring','Glorious Anthem','Forest'];
 for(const e of ex){switch(e.t){
  case 'danoJ':if(40-s.vida!==e.n)err.push(`${e.n} no jogador: vida ${s.vida}`);break;
  case 'danoC':/* Hill Giant 4/4 com o Glorious Anthem */if(e.n>=4){if(!naoCampo('Hill Giant'))err.push(`${e.n} de dano: Hill Giant vivo (${JSON.stringify(s.hg)})`);}else if(!s.hg)err.push(`${e.n} de dano não mata 4/4, mas Hill Giant saiu`);else if(!(s.hg.dmg>0))conf.push(`${e.n} de dano: Hill Giant sem dano marcado (${JSON.stringify(s.hg)})`);break;
  case 'desc':{const d=3-s.mao.filter(n=>n==='Wastes').length;if(d!==Math.min(e.n,3))err.push(`descartar ${e.n}: descartou ${d}`);break;}
  case 'destroi':/* Patron of the Vein destrói e depois exila do cemitério */if(!opPerm.some(n=>naoCampo(n)&&(s.cem.includes(n)||s.exi.includes(n))))err.push('destruir: nada do B foi pro cemitério');break;
  case 'exila':if(!opPerm.some(n=>s.exi.includes(n)))err.push('exilar: nada do B no exílio');break;
  case 'volta':if(!opPerm.some(n=>s.mao.includes(n)))err.push('voltar pra mão: nada do B voltou');break;
  case 'encolhe':if(e.n2>=4){if(!naoCampo('Hill Giant'))err.push(`-${e.n}/-${e.n2}: Hill Giant vivo ${s.hg&&s.hg.p+'/'+s.hg.t}`);}else if(!s.hg)err.push(`-${e.n}/-${e.n2} não mata, mas Hill Giant saiu`);else if(4-s.hg.p!==e.n||4-s.hg.t!==e.n2)err.push(`-${e.n}/-${e.n2}: ficou ${s.hg.p}/${s.hg.t}`);break;
  case 'sacOp':if(!naoCampo('Hill Giant'))err.push('sacrificar: Hill Giant continua no campo');break;
  case 'millOp':{const d=5-s.bib;if(d!==e.n)err.push(`moer ${e.n}: grimório foi de 5 pra ${s.bib}`);break;}
  case 'anula':if(s.mao.length!==3||!s.cem.includes(mag))err.push(`anular: ${mag} ${s.cem.includes(mag)?'no cemitério':'não foi pro cemitério'}, mão do B ${s.mao.length} (comprou se >3)`);break;
  case 'veneno':if(s.ven!==e.n)err.push(`${e.n} veneno: ficou ${s.ven}`);break;
  case 'vira':if(!(s.hg&&s.hg.tap))err.push('virar: Hill Giant desvirado');break;
  /*ON3 efeitos em massa: chegam no B por mensagem, não por alvo*/
  case 'sacCada':if(!naoCampo('Hill Giant')||!s.cem.includes('Hill Giant'))err.push('cada jogador sacrifica: Hill Giant do B não foi pro cemitério');break;
  case 'tudo':{const zona={destroi:'cem',exila:'exi',volta:'mao'}[e.acao];const fica=opPerm.filter(n=>!e.alvos.includes(n));
   for(const n of e.alvos)if(!naoCampo(n)||!s[zona].includes(n))err.push(`${e.acao} todos: ${n} do B não foi pra ${zona}`);
   for(const n of fica)if(naoCampo(n))err.push(`${e.acao} todos: ${n} do B saiu e não devia`);break;}
  case 'descCada':{const d=3-s.mao.filter(n=>n==='Wastes').length;if(d!==Math.min(e.n,3))err.push(`cada jogador descarta ${e.n}: B descartou ${d}`);break;}
  case 'compraCada':{const d=5-s.bib;if(d!==e.n)err.push(`cada jogador compra ${e.n}: B comprou ${d}`);break;}
  case 'perdeCada':if(40-s.vida!==e.n)err.push(`cada jogador perde ${e.n}: B ficou com ${s.vida}`);break;
  default:if(e.hostil)conf.push(`efeito "${e.t}" sem conferência online`);}}
 return {err,conf};}
try{
 for(const p of [A,B])await p.cmd('Page.navigate',{url:SITE+'#x1'});
 for(const p of [A,B])if(!await espera(p,'return !!(typeof CT!=="undefined"&&CT.db&&typeof xCria=="function")',90000))throw new Error('site não carregou: '+await p.ev('return location.href+" CT="+typeof CT+" xCria="+typeof window.xCria+" "+document.title'));
 for(const [p,n] of [[A,'a'],[B,'b']]){const r=await p.ev(`const r=await CT.auth.createUserWithEmailAndPassword('claude.teste.${n}.${ts}@example.com','${pw}');await r.user.updateProfile({displayName:'Teste ${n.toUpperCase()}'});return r.user.uid;`);if(!r||String(r).startsWith('EXC'))throw new Error('conta '+n+': '+r);}
 for(const p of [A,B])await espera(p,'return CT.u&&CT.u.uid');
 const dk=`BK.lst.push({id:'tdeck',nome:'Teste',cmd:'Ghalta, Primal Hunger',c:[['Forest',60],['Grizzly Bears',39]]});return 1;`;await A.ev(dk);await B.ev(dk);
 await A.ev(`location.hash='#x1';await new Promise(r=>setTimeout(r,800));await xCria(2);return 1;`);
 cod=await espera(A,'return X.cod&&X.sala?X.cod:0');if(!cod)throw new Error('A não criou sala');
 await B.ev(`location.hash='#x1/${cod}';return 1;`);if(!await espera(B,`return X.cod==='${cod}'&&X.sala&&X.sala.jog.length===2?1:0`))throw new Error('B não entrou');
 for(const p of [A,B]){await espera(p,'return X.sala?1:0');await p.ev(`await new Promise(r=>setTimeout(r,1500));xComeca('tdeck');return 1;`);}
 await A.ev(`await new Promise(r=>setTimeout(r,1500));xBotao('sorteia');return 1;`);
 if(!await espera(A,'return (X.sala||{}).turno||0',25000))throw new Error('partida não começou');
 const ua=await A.ev('return xUid()'),ub=await B.ev('return xUid()');
 for(const p of [A,B]){await p.ev(AUTO);await p.ev(`await fgCarrega(${JSON.stringify(AUX)});return 1;`);}
 await B.ev('window.__passa=1;return 1;');
 let nOk=0,nF=0,nC=0,i=0;
 for(const {n,ex} of CARTAS){i++;prog(`${i} ${CARTAS.length} ${n}`);
  try{
   // B: mesa padrão e publica
   const kb=await B.ev(`const e=X.eu;e.vida=40;e.ven=0;e.campo=${JSON.stringify(AUX.slice(0,4))}.map(n=>xCarta(n));e.mao=[0,1,2].map(()=>xCarta('Wastes'));e.cem=[];e.exi=[];e.bib=[0,1,2,3,4].map(()=>xCarta('Wastes'));xSobe();return JSON.stringify(e.campo.map(c=>c.k));`);
   const ks=await espera(A,`const o=X.ops['${ub}'];/* espera as chaves NOVAS: mesa velha igual enganava (Pongify mirava o Hill Giant antigo) */if(!o||o.vida!==40||JSON.stringify(o.campo.map(c=>c.k))!==${JSON.stringify(kb)}||o.campo.some(c=>c.tap)||o.cem.length||o.exi.length)return 0;return JSON.stringify(o.campo.map(c=>c.k));`,10000);
   if(!ks){linha(`CONFERIR ${n} | A não viu a mesa do B resetada`);nC++;continue;}
   // A: minha vez, fase principal, pilha limpa, carta na mão, mana sobrando
   const anula=ex.some(e=>e.t==='anula');
   /* Dispel só anula instantânea */const mag=/^Dispel$/.test(n)?'Opt':'Divination';
   if(anula){/* a contramágica já na mão do A com mana: senão o site passa a prioridade dele sozinho (sem resposta) e a mágica do B resolve */await A.ev(`window.__passa=0;await fgCarrega([${JSON.stringify(n)}]);X.eu.mao=[xCarta(${JSON.stringify(n)})];for(const k of 'WUBRGC')X.eu.pool[k]=8;return 1;`);
    // B conjura ${mag} no turno dele; A responde com a carta
    const rb=await B.ev(`window.__passa=0;await fgCarrega(['${mag}']);const s=X.sala;s.vez=xUid();s.fase=1;s.pilha=[];s.pri=xUid();xSala({vez:s.vez,fase:1,pilha:[],pri:s.pri});const q=xCarta('${mag}');X.eu.mao.push(q);for(const k of 'WUBRGC')X.eu.pool[k]=8;await xConjura('mao',q.k);return 'ok';`);
    const vis=await espera(A,`const s=X.sala;return (s.pilha||[]).some(i=>i.nm==='${mag}'||(i.c&&i.c.n==='${mag}'))&&s.pri===xUid()?1:0`,10000);
    if(rb!=='ok'||!vis){await B.ev('window.__passa=1;return 1');linha(`CONFERIR ${n} | Mágica do B não chegou na pilha com prioridade do A (${rb})`);nC++;continue;}}
   const r=await A.ev(`window.__passa=0;await fgCarrega([${JSON.stringify(n)}]);const s=X.sala;if(!${anula}){s.vez=xUid();s.fase=1;s.pilha=[];s.pri=xUid();xSala({vez:s.vez,fase:1,pilha:[],pri:s.pri});}
    const e=X.eu;e.campo=e.campo.filter(c=>xInfo(c).land);e.vida=40;const q=(${anula}&&e.mao.find(c=>c.n===${JSON.stringify(n)}))||xCarta(${JSON.stringify(n)});e.mao=[q];for(const k of 'WUBRGC')e.pool[k]=8;
    const ks=${ks},ub='${ub}';window.__pick=(t,l)=>l.find(x=>x.st&&(x.st.nm==='${mag}'||(x.st.c&&x.st.c.n==='${mag}')))||l.find(x=>x.jog===ub)||l.find(x=>x.c&&x.c.n==='Hill Giant'&&ks.includes(x.c.k))||l.find(x=>x.c&&ks.includes(x.c.k))||l.find(x=>x.c&&X.ops[ub].campo.includes(x.c))||l[0];
    __LOG.length=0;await xConjura('mao',q.k);window.__passa=1;return 'ok';`);
   await B.ev('window.__passa=1;return 1');
   if(process.env.DBG)console.log('POS',n,await A.ev(`const P=X.sala.pilha||[];return JSON.stringify({p:P.map(i=>({nm:i.nm,al:i.al,de:i.de===xUid()})),ex:P.flatMap(i=>i.al||[]).map(k=>[k,xExiste(k)]),op:X.ops['${ub}'].campo.map(c=>c.n+':'+c.k)})`));
   if(r!=='ok'){linha(`CONFERIR ${n} | conjurar: ${r}`);nC++;continue;}
   // espera a pilha esvaziar e ficar quieta 2,5 s
   let quieto=0;const t0=Date.now();while(Date.now()-t0<20000&&quieto<5){const v=await A.ev(`return ((X.sala||{}).pilha||[]).length`);quieto=v===0?quieto+1:0;await sl(500);}
   if(process.env.DBG)console.log('EVS',await A.ev(`return JSON.stringify((X.sala.ev||[]).slice(-6).map(v=>Object.assign({},v,{c:v.c&&v.c.n})))`));const sb=JSON.parse(await B.ev(ESTB));const {err,conf}=julga(ex,sb,mag);
   const av=await A.ev(`return __LOG.slice(0,6).join(' / ')`),bv=await B.ev(`const t=__LOG.slice(-6).join(' / ');__LOG.length=0;return t`);
   if(err.length){nF++;linha(`FALHA  ${n} | ${err.join('; ')} | B=${JSON.stringify(sb)}${av?' | logA: '+av:''}${bv?' | logB: '+bv:''}`);}
   else if(conf.length){nC++;linha(`CONFERIR ${n} | ${conf.join('; ')}`);}
   else{nOk++;linha(`OK     ${n}`);}
  }catch(e){nC++;linha(`CONFERIR ${n} | erro do teste: ${e.message}`);}
 }
 linha(`RESUMO cartas=${CARTAS.length} ok=${nOk} falha=${nF} conferir=${nC}`);
 prog(`FIM online: ${nOk} OK, ${nF} FALHA, ${nC} conferir`);
}catch(e){linha('ERRO '+e.stack);prog('ERRO '+e.message);}
finally{if(cod){try{await A.ev(`try{await CT.db.collection('x1').doc('${cod}').delete()}catch(e){}return 1`);}catch(e){}}
 for(const p of [A,B]){try{console.log(await p.ev(`try{await CT.auth.currentUser.delete();return 'conta apagada'}catch(e){return e.code||String(e)}`));}catch(e){}}
 kids.forEach(k=>k.kill());process.exit(0);}
