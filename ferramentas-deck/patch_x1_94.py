#!/usr/bin/env python3
"""Lote 94 de 05/12/2026 (report R0016 + pedido da vidência):
R94a-d (R0016): Knockout Maneuver / dano ou luta com fonte = alvo da parte anterior (Forge DamageSource$ ParentTarget|Targeted,
    Fight Defined$ ParentTarget). O motor usava a própria mágica como fonte (já no cemitério) e dizia "quem ia lutar saiu".
    Agora o passo marca pt:1 e a fonte é o alvo do passo anterior (ultA).
R94e-h (vidência): janela de vidência/olhar o topo/vigiar estilo Arena: duas faixas (Topo e Fundo/Cemitério),
    ◀ ▶ ou arrastar muda a ordem do topo (a 1ª fica em cima), Confirmar aplica tudo de uma vez (fechar também aplica o que está na tela).
Reaplicável, depois do lote 93."""
import sys

P = []
# ---------- R0016 ----------
P += [("/*R94a*/", "case 'Fight':if(d.Defined==='ParentTarget'&&al)return put({op:'luta',al},[]);",
       "case 'Fight':/*R94a*/if(d.Defined==='ParentTarget'&&al)return put({op:'luta',al,pt:1},[]);")]
P += [("/*R94b*/", "return put({op:'morde',al},[]);return nao('fonte');}",
       "return put({op:'morde',al,pt:1/*R94b*/},[]);return nao('fonte');}")]
P += [("/*R94c*/", "const pa=xPrecisaAlvo(s),t=pa?(it.al||[])[j++]",
       "/*R94c*/const ultA=ult;const pa=xPrecisaAlvo(s),t=pa?(it.al||[])[j++]")]
P += [("/*R94d*/", ":(it._f||it.k),cf=xAchaK(f),cg=t.startsWith('P:')?null:xAchaK(t);if(!cf){feito.push('quem ia lutar saiu');break;}",
       ":(it._f||(s.pt&&ultA&&!/^[PS]:/.test(ultA)&&ultA!==t?ultA:'')||it.k)/*R94d*/,cf=xAchaK(f),cg=t.startsWith('P:')?null:xAchaK(t);if(!cf){feito.push('quem ia lutar saiu');break;}")]

# ---------- vidência ----------
VID_JS = r"""/*R94e*/
function xVidSt(L,l){const vig=/^Vigiar/.test(L.tit),dest=vig?'cem':'fundo';if(!L.o)L.o={topo:l.map(c=>c.k),[dest]:[],dest,vig};
  const ok=new Set(l.map(c=>c.k));L.o.topo=L.o.topo.filter(k=>ok.has(k));L.o[dest]=L.o[dest].filter(k=>ok.has(k));
  for(const c of l)if(!L.o.topo.includes(c.k)&&!L.o[dest].includes(c.k))L.o.topo.push(c.k);return L.o;}
function xVidPinta(L,dl,l){const o=xVidSt(L,l),C=k=>l.find(c=>c.k===k),dR=o.vig?'Cemitério':'Fundo',nT=o.topo.length,nD=o[o.dest].length;
  const cart=(k,i,z,len)=>`<div class="x1-li x1-vd" draggable="true" data-vk="${h(k)}"><button class="x1-c" data-vt="${h(k)}" title="Ver texto">${xFace(C(k))}</button>
    ${z==='topo'?`<small class="x1-vn">${i+1}º${i===0?' · em cima':''}</small>`:''}<div class="x1-ds">${z==='topo'?`<button data-vm="${h(k)}|-1"${i?'':' disabled'} title="Mais pra cima">◀</button><button data-vm="${h(k)}|1"${i<len-1?'':' disabled'} title="Mais pra baixo">▶</button><button data-vz="${h(k)}|${o.dest}">${o.vig?'🪦':'⬇'} ${dR}</button>`:`<button data-vz="${h(k)}|topo">⬆ Topo</button>`}</div></div>`;
  dl.innerHTML=`<div class="b-dlgtop"><h3>${h(L.tit)} <small class="fraca">(${l.length})</small></h3><button class="b-x" data-xfecha aria-label="Fechar">✕</button></div>
   <p class="nota">Escolha o que vai pro ${o.vig?'cemitério':'fundo'}. No topo, ◀ ▶ (ou arraste a carta) muda a ordem: a 1ª fica em cima. Depois ✔ Confirmar.</p>
   <div class="x1-vzt">⬆ Topo do grimório <small class="fraca">(${nT})</small></div><div class="x1-lg x1-vz" data-vzona="topo">${o.topo.map((k,i)=>cart(k,i,'topo',nT)).join('')||'<p class="nota">Nenhuma.</p>'}</div>
   <div class="x1-vzt">${o.vig?'🪦 Cemitério':'⬇ Fundo do grimório'} <small class="fraca">(${nD})</small></div><div class="x1-lg x1-vz" data-vzona="${o.dest}">${o[o.dest].map((k,i)=>cart(k,i,o.dest,nD)).join('')||'<p class="nota">Nenhuma.</p>'}</div>
   <div class="b-edpe"><button class="prim" data-vok>✔ Confirmar</button></div>`;
  if(!dl.dataset.vdd){dl.dataset.vdd=1;let arr='';
    dl.addEventListener('dragstart',ev=>{const d=ev.target.closest&&ev.target.closest('.x1-vd');if(!d||!X.lst||!X.lst.o)return;arr=d.dataset.vk;try{ev.dataTransfer.setData('text/plain',arr);ev.dataTransfer.effectAllowed='move';}catch(e){}});
    dl.addEventListener('dragover',ev=>{if(arr&&ev.target.closest&&ev.target.closest('.x1-vz'))ev.preventDefault();});
    dl.addEventListener('drop',ev=>{const z=ev.target.closest&&ev.target.closest('.x1-vz');if(!arr||!z||!X.lst||!X.lst.o)return;ev.preventDefault();const o=X.lst.o,k=arr;arr='';
      const alvo=ev.target.closest('.x1-vd'),dz=z.dataset.vzona;for(const q of ['topo',o.dest])o[q]=o[q].filter(x=>x!==k);let i=o[dz].length;
      if(alvo&&alvo.dataset.vk!==k){const r=alvo.getBoundingClientRect();i=o[dz].indexOf(alvo.dataset.vk)+(ev.clientX>r.left+r.width/2?1:0);}o[dz].splice(Math.max(0,i),0,k);o.mud=1;xListaPinta();});
    dl.addEventListener('dragend',()=>{arr='';});}}
function xVidClick(b){const L=X.lst;if(!L||!L.o)return false;const o=L.o;if(b.dataset.xfecha!=null){xVidAplica(L);return false;}
  if(b.dataset.vt!=null){const c=X.eu.bib.find(q=>q.k===b.dataset.vt);if(c)abreFicha(c.n);return true;}
  if(b.dataset.vm){const [k,d]=b.dataset.vm.split('|'),i=o.topo.indexOf(k),j=i+(+d);if(i<0||j<0||j>=o.topo.length)return true;o.topo.splice(i,1);o.topo.splice(j,0,k);o.mud=1;xListaPinta();return true;}
  if(b.dataset.vz){const [k,z]=b.dataset.vz.split('|');for(const q of ['topo',o.dest])o[q]=o[q].filter(x=>x!==k);o[z].push(k);o.mud=1;xListaPinta();return true;}
  if(b.dataset.vok!=null){xVidAplica(L);const dl=$('#x1-dlg');if(dl&&dl.open)dl.close();return true;}
  return false;}
function xVidAplica(L){if(!L||!L.o||L.feito)return;L.feito=1;const e=X.eu;if(!e)return;const o=L.o;
  const pega=k=>{const i=e.bib.findIndex(c=>c.k===k);return i<0?null:e.bib.splice(i,1)[0];};
  const T=o.topo.map(pega).filter(Boolean),D=o[o.dest].map(pega).filter(Boolean);e.bib.unshift(...T);
  if(o.vig){for(const c of D){xReset(c);e.cem.push(c);}}else e.bib.push(...D);
  const qm=/^Vid/.test(L.tit)?'vidência':o.vig?'vigiar':'olhou o topo';
  if(o.mud||D.length)xLog(`${qm}: ${T.length} no topo${T.length>1&&o.mud?' (na ordem escolhida)':''}${D.length?(o.vig?` · pro cemitério: ${D.map(c=>c.n).join(', ')}`:` · ${D.length} pro fundo`):''}`);
  else xLog(`${qm}: deixou ${T.length} no topo`);
  try{xVarre();}catch(e){}xSobe();xPintaEu();xPintaOp();if(L.fim){const f=L.fim;L.fim=null;f();}}
"""
VID_CSS = """/*R94f*/#x1-dlg .x1-vzt{margin:10px 2px 4px;font-weight:700;color:var(--ouro,#e8c56a)}#x1-dlg .x1-vz{min-height:64px;border:1px dashed rgba(255,255,255,.18);border-radius:10px;padding:6px}
#x1-dlg .x1-vd{cursor:grab}#x1-dlg .x1-vd .x1-vn{display:block;text-align:center;font-weight:700}#x1-dlg .x1-vd .x1-ds button[disabled]{opacity:.35}
"""
P += [("/*R94e*/", "function xListaPinta(){", VID_JS + "function xListaPinta(){")]
# R94g: lista do topo (vidência/olhar/vigiar) usa a janela nova
P += [("/*R94g*/", "if(L.ks&&!l.length){X.lst=null;dl.close();return;}",
       "if(L.ks&&!l.length){/*R94g*/if(L.fim){const f=L.fim;L.fim=null;f();}X.lst=null;dl.close();return;}if(L.n&&!L.busca&&L.z==='bib'){xVidPinta(L,dl,l);return;}")]
# R94j: vidência no meio da mágica (Opt: vidência 1, compra 1) espera a escolha antes de seguir; antes comprava primeiro
P += [("/*R94j*/", "setTimeout(()=>xLista('bib','Vidência '+n+': mande pro topo ou pro fundo',n),300);feito.push('vidência '+n);break;",
       "/*R94j*/{const res=st.slice(si+1),al2=(it.al||[]).slice(j);if(res.length){feito.push('vidência '+n);const seg=()=>xFazDepois(res,Object.assign({},it,{al:al2}));setTimeout(()=>{xLista('bib','Vidência '+n+': mande pro topo ou pro fundo',n);if(X.lst&&X.lst.o&&!X.lst.feito)X.lst.fim=seg;else seg();},300);xLog(`${it.nm} resolveu: ${feito.join(' · ')}`);return rest;}}setTimeout(()=>xLista('bib','Vidência '+n+': mande pro topo ou pro fundo',n),300);feito.push('vidência '+n);break;")]
# R94h: cliques da janela nova; fechar aplica o que está na tela
P += [("/*R94h*/", "dl.addEventListener('close',()=>{X.lst=null;});dl.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;\n    if(b.dataset.xfecha!=null)return dl.close();",
       "dl.addEventListener('close',()=>{/*R94h*/xVidAplica(X.lst);X.lst=null;});dl.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;\n    if(xVidClick(b))return;if(b.dataset.xfecha!=null)return dl.close();")]
# R94i: lista nova a cada xLista (não herda ordem de uma vidência anterior)
P += [("/*R94i*/", "function xLista(z,tit,n,busca){X.lst={z,tit,n:n||0,busca:!!busca};",
       "function xLista(z,tit,n,busca){/*R94i*/if(X.lst&&X.lst.o)xVidAplica(X.lst);X.lst={z,tit,n:n||0,busca:!!busca};")]

def aplica(s):
    feitos, pulados, falhou = [], [], []
    PP = list(P)
    if "/*R94f*/" not in s:
        i = s.find("</style>")
        if i < 0: falhou.append("R94f (sem </style>)")
        else: s = s[:i] + VID_CSS + s[i:]; feitos.append("/*R94f*/")
    else: pulados.append("/*R94f*/")
    for marca, anc, novo in PP:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou

if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
