#!/usr/bin/env python3
"""Lote 76 de 03/12/2026 do Claude do PC (Edigar) no X1.
MS1: botão "🐞 Reportar" ao lado do Histórico (lateral + topo deitado). Pede a nota do jogador e salva um .txt com
     nota + estado da mesa + histórico completo da partida (desde que entrou na sala) + erros de JS.
     PC: pasta escolhida 1x (File System Access, handle no IndexedDB 'ga_rep'); sem suporte: download. Cópia em localStorage ga_reports (20).
MS2: xLog guarda tudo em X.__rl (o X.log do Firestore só tem 80). MS3: erros de JS em window.__repE.
Reaplicável. Uso: python3 -I patch_x1_76.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_75.py."""
import sys
REP = r"""/*MS1*/window.__repE=window.__repE||[];window.addEventListener('error',ev=>{window.__repE.push(new Date().toLocaleTimeString()+' '+(ev.message||'')+' @'+String(ev.filename||'').split('/').pop()+':'+(ev.lineno||''));if(window.__repE.length>40)window.__repE.shift();});window.addEventListener('unhandledrejection',ev=>{window.__repE.push(new Date().toLocaleTimeString()+' promise: '+String((ev.reason&&(ev.reason.stack||ev.reason.message))||ev.reason).split('\n').slice(0,2).join(' | ').slice(0,300));if(window.__repE.length>40)window.__repE.shift();});
function xRepEstado(){const s=X.sala||{},me=xUid(),nm=c=>c&&(c.n||c.nm)||'?',pc=c=>{let pt='';try{if(xInfo(c).cri){const v=xPT(c);pt=` ${v.p}/${v.t}`;}}catch(er){}const mk=Object.entries(c.mk||{}).filter(([k,v])=>v).map(([k,v])=>k+':'+v);return nm(c)+pt+(c.tap?' (virada)':'')+(c.cnt?` [+1/+1 x${c.cnt}]`:'')+(mk.length?` {${mk.join(', ')}}`:'')+(c.tok?' (ficha)':'');},ls=a=>Array.isArray(a)?a.map(nm).join(', '):String(a??'');
  const L=[`Turno ${s.turno||0} · fase ${s.fase||0} · vez: ${s.vez===me?'minha':(((X.ops||{})[s.vez]||{}).nome||s.vez||'-')}`];const e=X.eu||{};
  L.push(`EU (${e.nome||''}) vida ${e.vida} · veneno ${e.ven||0} · grimório ${(e.bib||[]).length}`,'  mão: '+ls(e.mao),'  campo: '+(e.campo||[]).map(pc).join(' | '),'  cemitério: '+ls(e.cem),'  exílio: '+ls(e.exi),'  comando: '+ls(e.cmdz));
  for(const [u,o] of Object.entries(X.ops||{})){if(!o)continue;L.push(`OP ${o.nome||u} vida ${o.vida} · mão ${o.nm??''} · grimório ${o.nb??''}`,'  campo: '+(o.campo||[]).map(pc).join(' | '),'  cemitério: '+ls(o.cem),'  exílio: '+ls(o.exi));}
  L.push('pilha: '+((s.pilha||[]).map(p=>(p.nm||'?')+(p.tx?': '+String(p.tx).slice(0,100):'')).join(' / ')||'vazia'));return L.join('\n');}
async function xRepPasta(pede){if(!window.showDirectoryPicker||!window.indexedDB)return null;const db=await new Promise((r,j)=>{const q=indexedDB.open('ga_rep',1);q.onupgradeneeded=()=>q.result.createObjectStore('h');q.onsuccess=()=>r(q.result);q.onerror=()=>j(q.error);});
  const op=(m,f)=>new Promise(r=>{try{const t=db.transaction('h',m).objectStore('h'),q=f(t);q.onsuccess=()=>r(q.result);q.onerror=()=>r(null);}catch(er){r(null);}});
  let h=await op('readonly',t=>t.get('d'));if(h){let p=await h.queryPermission({mode:'readwrite'});if(p!=='granted')p=await h.requestPermission({mode:'readwrite'});if(p==='granted')return h;}
  if(!pede)return null;h=await window.showDirectoryPicker({id:'ga_rep',mode:'readwrite',startIn:'documents'});await op('readwrite',t=>t.put(h,'d'));return h;}
async function xReport(){const s=X.sala||{},q='🐞 O que deu errado? (carta, o que você fez, o que devia acontecer)';const nota=String((xDlgN()?prompt(q,''):await xDlgP(q,''))||'').trim();if(!nota)return null;
  const d=new Date(),z=n=>String(n).padStart(2,'0'),dt=`${d.getFullYear()}-${z(d.getMonth()+1)}-${z(d.getDate())}_${z(d.getHours())}h${z(d.getMinutes())}`,nome=`report_${dt}_${String(X.cod||'sem-sala').replace(/[^\w-]/g,'')}.txt`;
  const rl=(X.__rl&&X.__rl.cod===X.cod?X.__rl.L:[]),lg=rl.length?rl:(X.log||[]).map(l=>({h:new Date(l.ts||0).toLocaleTimeString(),n:l.nome,t:l.t}));
  const txt=['GRIMÓRIO ARENA · REPORT DO X1',`Quando: ${d.toLocaleString()} · sala ${X.cod||'-'}${xEsBot(X.cod)?' (treino contra bot)':''} · página de ${document.lastModified}`,'','== O QUE ACONTECEU (nota do jogador) ==',nota,'','== MESA AGORA ==',xRepEstado(),'',`== HISTÓRICO DA PARTIDA (${lg.length} linhas) ==`,...lg.map(l=>`${l.h||''} ${l.n?'['+l.n+'] ':''}${l.t}`),'','== ERROS DE JS ==',...((window.__repE||[]).length?window.__repE:['nenhum']),'',navigator.userAgent].join('\n');
  try{const A=JSON.parse(localStorage.getItem('ga_reports')||'[]');A.push({nome,txt:txt.slice(0,60000)});localStorage.setItem('ga_reports',JSON.stringify(A.slice(-20)));}catch(er){}
  let onde='';try{const h=await xRepPasta(1);if(h){const fh=await h.getFileHandle(nome,{create:true}),w=await fh.createWritable();await w.write(txt);await w.close();onde='pasta '+h.name;}}catch(er){window.__repE.push('report pasta: '+er.message);}
  if(!onde){try{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:'text/plain;charset=utf-8'}));a.download=nome;document.body.appendChild(a);a.click();a.remove();onde='downloads';}catch(er){}}
  try{const u=window.firebase&&firebase.auth&&firebase.auth().currentUser;if(u&&!XBOT)xDB().collection('usuarios').doc(u.uid).collection('reports').add({nome,txt:txt.slice(0,900000),ts:Date.now()}).catch(()=>{});}catch(er){}
  xAv(`🐞 Report salvo (${nome}) em ${onde||'memória do navegador'}.`);return {nome,txt,onde};}
function xSaiLocal(){"""
P = [
 ("/*MS1*/", "function xSaiLocal(){", REP),
 ("/*MS2*/", "function xLog(t){if(!X.cod)return;",
  "function xLog(t){if(!X.cod)return;/*MS2*/try{if(!X.__rl||X.__rl.cod!==X.cod)X.__rl={cod:X.cod,L:[]};X.__rl.L.push({h:new Date().toLocaleTimeString(),n:X.eu?X.eu.nome:'',t:String(t)});if(X.__rl.L.length>3000)X.__rl.L.shift();}catch(er){}"),
 ("/*MS3*/", "async function xBotao(a){const e=X.eu,s=X.sala||{},me=xUid();",
  "async function xBotao(a){const e=X.eu,s=X.sala||{},me=xUid();/*MS3*/if(a==='report')return xReport();"),
 ("/*MS4*/", '<button data-x="hist" class="x1-bhist">📜 Histórico</button>',
  '<button data-x="hist" class="x1-bhist">📜 Histórico</button><button data-x="report" class="x1-bhist" title="Reportar erro">🐞 Reportar</button><!--/*MS4*/-->'),
 ("/*MS5*/", '<aside class="x1-lat"><small>Histórico da partida</small>',
  '<aside class="x1-lat"><small class="x1-lath">Histórico da partida <button data-x="report" class="x1-brep" title="Reportar erro com o histórico">🐞 Reportar</button></small><!--/*MS5*/-->'),
 ("/*MS6*/", ".x1-lat>small{color:var(--fraco);padding-left:4px}",
  ".x1-lat>small{color:var(--fraco);padding-left:4px}/*MS6*/.x1-lath{display:flex;align-items:center;justify-content:space-between;gap:8px}.x1-brep{font-size:12px;padding:2px 10px;margin:2px 0}"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
