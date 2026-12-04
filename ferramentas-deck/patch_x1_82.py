#!/usr/bin/env python3
"""Lote 82 de 03/12/2026: reports R0005, R0006 e R0007 + automático até a fase clicada.
MZ1-MZ3 (R0005): a lista da vidência/olhar o topo/vigiar guarda as cartas reveladas (X.lst.ks). Antes ela
     descontava 1 a cada clique e, quando chegava a 0, caía no modo "grimório inteiro" e mostrava a ordem toda.
     Agora some cada carta que já tem destino e a janela fecha quando todas têm.
MZ4-MZ8 (R0006 + pedido): automático até uma fase. Clicar numa fase da barra abre "Automático até <fase>"
     pra cada jogador (sua vez / vez do bot). O ⏩ normal = até a etapa Final do turno atual.
     Trava igual ao Arena: quem tem automático pra fase do oponente publica sala.para.<uid>={vez,f,t,ts,ok};
     o jogador da vez (bot ou pessoa) não avança essa fase enquanto a trava vale (xSegura); quem parou aperta
     ▶ Continuar. Trava antes de chegar vale 30 s sem batimento (renova a cada 10 s); depois de chegar, 3 min.
     Causa do R0006: o ⏩ ligado no turno do bot não via a etapa Final do bot (o bot passa em ~300 ms, o laço
     olha a cada 700 ms) e seguia jogando o turno da pessoa até a Final dela. Agora o bot espera na Final e,
     se mesmo assim virar o seu turno, o automático para na sua Principal 1.
MZ9 (R0007): bloqueio por clique (sua criatura fica azul, clique no atacante bloqueia), setas de bloqueio
     (atacante → bloqueador) e brilho do comandante: azul = dá pelo custo cheio, amarelo = só pelo custo do
     texto (More Than Meets the Eye / Ninjutsu de comandante), azul + amarelo = os dois.
Reaplicável, depois do patch_x1_81.py."""
import sys
AUTO_VELHO = """/* AUTO: passa sozinho até a etapa Final (botão ⏩) */
setInterval(()=>{try{if(!X.auto)return;const s=X.sala||{},me=xUid(),P=s.pilha||[],f=s.fase||0;if(!s.turno){X.auto=0;return;}
  if(XV.tp||XV.fila.length||document.querySelector('.x1-modal,.x1-esc,dialog[open]'))return;
  const k=(s.turno||0)+'.'+f+'.'+s.vez;
  if(!P.length&&f>=4&&k!==X.autoI){X.auto=0;xLog('⏸ etapa Final: sua prioridade');xPintaFase();return;}
  if(P.length){if(s.pri===me&&!s.rz)xPassaPri();return;}
  if(s.vez!==me||s.cb)return;
  if(f===2)return xBotao('atkok');if(f<4)return xBotao('fase');}catch(er){}},700);"""
AUTO_NOVO = r"""/* AUTO: passa sozinho até a fase escolhida (botão ⏩ = etapa Final; clique numa fase = até ela) */
/*MZ4*/function xAutoNome(A){return A?`${FASES[A.f]} (${A.u===xUid()?'sua vez':'vez de '+xNomeU(A.u)})`:'';}
function xAutoLiga(u,f,def){const s=X.sala||{},me=xUid();if(!s.turno)return;const t=s.turno||0,tMin=(s.vez===u&&(s.fase||0)<f)?t:t+1;
  X.auto=1;X.autoA={u,f,t0:t,tMin,def:def?1:0};if(u!==me)xSala({['para.'+me]:{vez:u,f,t:tMin,ts:Date.now(),ok:0}});else if(((s.para||{})[me]))xSala({['para.'+me]:null});
  xLog('⏩ automático até '+xAutoNome(X.autoA));xPintaFase();}
function xAutoDesl(){const s=X.sala||{},me=xUid();X.auto=0;X.autoA=null;const p=(s.para||{})[me];if(p&&!p.ok)xSala({['para.'+me]:null});xPintaFase();}
function xSegue(){const s=X.sala||{},me=xUid();if((s.para||{})[me])xSala({['para.'+me]:null});xPintaFase();}
/* quem está segurando a fase atual do jogador da vez (trava do automático de outro jogador) */
function xSegura(){const s=X.sala||{},me=xUid(),P=s.para||{};if(!s.turno||s.vez!==me)return '';for(const u in P){const p=P[u];if(!p||u===me||p.vez!==me||(s.turno||0)<p.t||(s.fase||0)!==p.f)continue;
  if(Date.now()-(p.ts||0)>(p.ok?200000:30000))continue;if(!xPub(u)||xMorto(xPub(u)))continue;return u;}return '';}
setInterval(()=>{try{const s=X.sala||{},me=xUid(),pm=(s.para||{})[me];
  if(pm){if(!s.turno)xSala({['para.'+me]:null});else if(pm.ok){if(s.vez!==pm.vez||(s.fase||0)!==pm.f)xSala({['para.'+me]:null});else if(Date.now()-(pm.ts||0)>180000){xLog('▶ seguiu sozinho (3 min parado)');xSegue();}}
    else if(!X.auto)xSala({['para.'+me]:null});else if(Date.now()-(pm.ts||0)>10000)xSala({['para.'+me]:Object.assign({},pm,{ts:Date.now()})});}
  if(!X.auto)return;const P=s.pilha||[],f=s.fase||0;if(!s.turno){X.auto=0;X.autoA=null;return;}
  if(!X.autoA){const v=s.vez;X.autoA={u:f>=4?xProx(v):v,f:4,t0:s.turno,tMin:f>=4?s.turno+1:s.turno,def:1};}const A=X.autoA;
  if(XV.tp||XV.fila.length||document.querySelector('.x1-modal,.x1-esc,dialog[open]'))return;
  if(!P.length&&!s.cb&&s.vez===A.u&&(s.turno||0)>=A.tMin&&f>=A.f){X.auto=0;X.autoA=null;
    if(A.u!==me){if(A.def&&!xTemResposta()){xSegue();xLog('⏩ '+xAutoNome(A)+': nada pra responder, seguiu');return;}
      xSala({['para.'+me]:{vez:A.u,f:A.f,t:A.tMin,ts:Date.now(),ok:1}});}
    xLog('⏸ parou em '+xAutoNome(A)+(A.u!==me?': aperte ▶ Continuar':''));xPintaFase();return;}
  if(s.vez===me&&A.u!==me&&(s.turno||0)>A.t0){if(!P.length&&!s.cb&&f===0)return xBotao('fase');if(!P.length){X.auto=0;X.autoA=null;xLog('⏸ sua vez: automático parou na '+FASES[f]);xPintaFase();}return;}
  if(P.length){if(s.pri===me&&!s.rz)xPassaPri();return;}
  if(s.vez!==me||s.cb)return;
  if(f===2)return xBotao('atkok');if(f<4)return xBotao('fase');
  if(!(A.u===me&&(s.turno||0)>=A.tMin))return xBotao('passa');}catch(er){}},700);
/* clicar numa fase da barra: automático até ela (sua vez ou do oponente) */
document.addEventListener('click',ev=>{const li=ev.target.closest('#x1 .x1-fs li[data-fz]');if(!li)return;const s=X.sala||{};if(!s.turno||xMorto(X.eu||{}))return;ev.stopPropagation();
  const f=+li.dataset.fz,me=xUid(),L=[],j=s.jog||[];let u=s.vez;for(let q=0;q<j.length&&u;q++){if(!L.includes(u))L.push(u);u=xProx(u);}
  const o=L.map(u=>[`fz:${f}:${u}`,`⏩ ${FASES[f]} · ${u===me?'sua vez':'vez de '+h(xNomeU(u))}`]);if(X.auto)o.push(['auto','⏸ Parar o automático']);
  const r=li.getBoundingClientRect();xMenuAbre('Automático até…',o,'livre','',r.left,r.bottom+4);},true);"""
P = [
 # R0005: vidência mostrava o grimório inteiro
 ("/*MZ1*/", "function xLista(z,tit,n,busca){X.lst={z,tit,n:n||0,busca:!!busca};",
  "function xLista(z,tit,n,busca){X.lst={z,tit,n:n||0,busca:!!busca};/*MZ1*/if(n&&z==='bib'&&X.eu)X.lst.ks=X.eu.bib.slice(0,n).map(c=>c.k);"),
 ("/*MZ2*/", "const l=op?((X.op||{})[L.z.slice(2)]||[]):L.n?X.eu.bib.slice(0,L.n):X.eu[L.z];",
  "const l=op?((X.op||{})[L.z.slice(2)]||[]):/*MZ2*/L.ks?L.ks.map(k=>X.eu.bib.find(c=>c.k===k)).filter(Boolean):L.n?X.eu.bib.slice(0,L.n):X.eu[L.z];if(L.ks&&!l.length){X.lst=null;dl.close();return;}"),
 ("/*MZ3*/", "if(z==='bib'&&X.lst&&X.lst.n)X.lst.n=Math.max(0,X.lst.n-1);",
  "if(z==='bib'&&X.lst&&X.lst.n){/*MZ3*/if(X.lst.ks)X.lst.ks=X.lst.ks.filter(q=>q!==c.k);else X.lst.n=Math.max(0,X.lst.n-1);}"),
 # R0006 + automático até a fase clicada
 ("/*MZ4*/", AUTO_VELHO, AUTO_NOVO),
 ("/*MZ5*/", "if(a==='auto'){X.auto=X.auto?0:1;X.autoI=(s.turno||0)+'.'+(s.fase||0)+'.'+s.vez;if(X.auto)xLog('⏩ automático até a etapa Final');return xPintaFase();}",
  "if(a==='auto'){/*MZ5*/if(X.auto){xAutoDesl();xLog('⏸ automático desligado');return;}const f0=s.fase||0;return xAutoLiga(f0>=4?xProx(s.vez):s.vez,4,1);}\n  if(String(a).startsWith('fz:')){const [,f,u]=String(a).split(':');return xAutoLiga(u,+f,0);}if(a==='segue')return xSegue();\n  if((a==='fase'||a==='passa'||a==='atkok')&&xVez()){const sg=xSegura();if(sg){if(!XBOT)xAv(`Esperando ${xNomeU(sg)}: ele parou nesta fase (igual ao Arena). Quando ele apertar Continuar, segue.`);return;}}"),
 ("/*MZ6*/", "}return;}if(X.fim)return;",
  "}return;}if(X.fim)return;/*MZ6*/if(s.vez===xUid()&&xSegura())return;"),
 ("/*MZ7*/", "if(!xMorto(e)||xMax()<3)ac+=`<button class=\"x1-auto${X.auto?' on':''}\" data-x=\"auto\" title=\"Igual ao Encerrar turno do Arena: passa prioridade e fases sozinho, deixa os efeitos resolverem e para na etapa Final (sua ou do oponente). Bloqueio e escolhas obrigatórias ainda perguntam.\">${X.auto?'⏸ Automático (parar)':'⏩ Deixar acontecer'}</button>`;",
  "/*MZ7*/{const pm=(s.para||{})[me],sg=eu&&xSegura();if(pm&&pm.ok&&s.vez===pm.vez&&(s.fase||0)===pm.f)ac='<button class=\"prim\" data-x=\"segue\">▶ Continuar</button>'+ac;\n    if(sg)dica=`⏸ <b>${h(xNomeU(sg))}</b> parou nesta fase. Espere ele apertar Continuar.`;}\n  if(!xMorto(e)||xMax()<3)ac+=`<button class=\"x1-auto${X.auto?' on':''}\" data-x=\"auto\" title=\"Igual ao Arena: passa prioridade e fases sozinho e para na etapa Final. Pra parar em outra fase (sua ou do oponente), clique no nome da fase aqui em cima.\">${X.auto?'⏸ Parar ('+h(xAutoNome(X.autoA)||'etapa Final')+')':'⏩ Deixar acontecer'}</button>`;"),
 ("/*MZ8*/", "<ol class=\"x1-fs\">${FASES.map((n,j)=>`<li class=\"${j===f?'on':j<f?'ja':''}\">${n}</li>`).join('')}</ol>",
  "<ol class=\"x1-fs\">${FASES.map((n,j)=>`<li data-fz=\"${j}\" title=\"Clique: automático até ${n}\" class=\"${j===f?'on':j<f?'ja':''}${X.auto&&X.autoA&&X.autoA.f===j&&X.autoA.u===s.vez&&(s.turno||0)>=X.autoA.tMin?' alvo':''}\">${n}</li>`).join('')}</ol>${''/*MZ8*/}"),
 # R0007: bloqueio por clique, setas de bloqueio, brilho do comandante
 ("/*MZ9*/", "function xSetas(){let sv=document.getElementById('x1-setas');",
  r"""/*MZ9*/(()=>{const st=document.createElement('style');st.textContent=`
#x1-setasc{position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:61;overflow:visible}
#x1-setasc>path{fill:none;stroke-width:4;stroke-linecap:round;stroke-dasharray:12 7;animation:x1seta .9s linear infinite;filter:drop-shadow(0 0 5px rgb(0 0 0/.6))}
#x1 .x1-c.x1-selb{outline:3px solid #3ba0ff;outline-offset:2px;box-shadow:0 0 18px #3ba0ff!important}
#x1 .x1-c.x1-blqA{outline:3px dashed #e5484d;outline-offset:2px;cursor:crosshair}
#x1 .x1-c.x1-cmdA{box-shadow:0 0 0 3px #3ba0ff,0 0 18px 2px #3ba0ff!important;animation:x1cmdB 1.4s ease-in-out infinite alternate}
#x1 .x1-c.x1-cmdY{box-shadow:0 0 0 3px #ffcc33,0 0 18px 2px #ffcc33!important;animation:x1cmdB 1.4s ease-in-out infinite alternate}
#x1 .x1-c.x1-cmdAY{box-shadow:0 0 0 3px #3ba0ff,0 0 0 6px #ffcc33,0 0 22px 3px #ffcc33!important;animation:x1cmdB 1.4s ease-in-out infinite alternate}
@keyframes x1cmdB{to{filter:brightness(1.18)}}
#x1 .x1-fs li[data-fz]{cursor:pointer}#x1 .x1-fs li[data-fz]:hover{text-decoration:underline}
#x1 .x1-fs li.alvo{outline:2px solid #3ba0ff;outline-offset:2px;border-radius:6px}
@media (prefers-reduced-motion:reduce){#x1-setasc>path,#x1 .x1-c.x1-cmdA,#x1 .x1-c.x1-cmdY,#x1 .x1-c.x1-cmdAY{animation:none}}`;document.head.appendChild(st);})();
function xCbUI(){const xx=document.getElementById('x1'),s=X.sala||{},e=X.eu,me=xUid(),E=v=>CSS.escape(String(v));let sv=document.getElementById('x1-setasc');
  if(!xx||!e||!xx.getClientRects().length){if(sv)sv.remove();return;}
  if(s.cb!=='blq'||xVez())X.selB='';
  xx.querySelectorAll('.x1-selb,.x1-blqA').forEach(q=>q.classList.remove('x1-selb','x1-blqA'));
  if(X.selB){const c=e.campo.find(q=>q.k===X.selB);const el=c&&xx.querySelector(`[data-xc="campo"][data-k="${E(c.k)}"]`);if(!el)X.selB='';else{el.classList.add('x1-selb');
    for(const o of xOpcoes('campo',c))if(/^bl:/.test(o[0])){const a=xx.querySelector(`[data-xc^="op"][data-k="${E(o[0].slice(3))}"]`);if(a)a.classList.add('x1-blqA');}}}
  /* setas de bloqueio: do atacante até quem bloqueia */
  const ps=[];const pe=(k,op)=>xx.querySelector(op?`[data-xc^="op"][data-k="${E(k)}"]`:`[data-xc="campo"][data-k="${E(k)}"]`);
  if(s.cb==='blq'||s.cb==='dano'){for(const c of e.campo)if(c.bl)ps.push([pe(c.bl,1),pe(c.k,0),'#3ba0ff']);
    for(const [u,p] of Object.entries(X.ops||{}))for(const c of (p&&p.campo)||[])if(c.bl)ps.push([pe(c.bl,0),pe(c.k,1),'#e5484d']);}
  let d='';for(const [a,b,cor] of ps){if(!a||!b||!a.getClientRects().length||!b.getClientRects().length)continue;const ra=a.getBoundingClientRect(),rb=b.getBoundingClientRect(),x1=ra.left+ra.width/2,y1=ra.top+ra.height/2,x2=rb.left+rb.width/2,y2=rb.top+rb.height/2,cx=(x1+x2)/2+Math.max(30,Math.abs(y1-y2)*.15),cy=(y1+y2)/2;
    d+=`<path d="M${x1},${y1} Q${cx},${cy} ${x2},${y2}" style="stroke:${cor}" marker-end="url(#x1-ptc${cor==='#3ba0ff'?'a':'v'})"/>`;}
  if(d){if(!sv){sv=document.createElementNS('http://www.w3.org/2000/svg','svg');sv.id='x1-setasc';document.body.appendChild(sv);}
    sv.innerHTML=`<defs><marker id="x1-ptca" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" style="fill:#3ba0ff"/></marker><marker id="x1-ptcv" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" style="fill:#e5484d"/></marker></defs>${d}`;}else if(sv)sv.remove();
  /* comandante: azul = custo cheio, amarelo = custo do texto, os dois = azul e amarelo */
  for(const el of xx.querySelectorAll('[data-xc="cmdz"]')){const c=(e.cmdz||[]).find(q=>q.k===el.dataset.k);let az=0,am=0;
    if(c&&!XBOT){const sv0=X.__rdVT;try{const i=xInfo(c),er=xPode(fgEstFlash(c)?Object.assign({},i,{inst:1}):i);if(!er&&!fgEstNao(c,'cmdz')&&!(i.land&&!i.cri)){const rd=fgReduz(c),imp=(c.ti||0)*2;
        az=xPaga(e,fgAplRed(xCusto(i.custo),rd),imp).ok?1:0;const mt=xMTE(c);if(mt&&xPaga(e,fgAplRed(xCusto(mt),rd),imp).ok)am=1;}
      const nj=xNinja(c);if(!am&&nj&&nj[1]&&xOpcoes('cmdz',c).some(o=>o[0]==='ninja')&&xPaga(e,xCusto(nj[0]),(c.ti||0)*2).ok)am=1;}catch(er){}X.__rdVT=sv0;}
    el.classList.toggle('x1-cmdA',!!(az&&!am));el.classList.toggle('x1-cmdY',!!(am&&!az));el.classList.toggle('x1-cmdAY',!!(am&&az));}}
/* bloquear com 2 cliques: sua criatura (fica azul) e depois o atacante */
document.addEventListener('click',ev=>{try{const s=X.sala||{};if(s.cb!=='blq'||xVez()||!X.eu)return;
  const mc=ev.target.closest('#x1 [data-xc="campo"]');
  if(mc){const c=X.eu.campo.find(q=>q.k===mc.dataset.k);if(!c)return;if(X.selB===c.k){X.selB='';xCbUI();return;}
    if(!xOpcoes('campo',c).some(o=>/^bl:/.test(o[0]))&&!c.bl)return;ev.stopPropagation();ev.preventDefault();X.selB=c.k;xCbUI();return;}
  const oc=ev.target.closest('#x1 [data-xc^="op"]');
  if(oc&&X.selB){const c=X.eu.campo.find(q=>q.k===X.selB);if(!c)return;ev.stopPropagation();ev.preventDefault();const k=oc.dataset.k;X.selB='';
    if(c.bl===k)xAcao('campo',c.k,'blx');else if(xOpcoes('campo',c).some(o=>o[0]==='bl:'+k))xAcao('campo',c.k,'bl:'+k);else xAv('Essa carta não está atacando você.');xCbUI();}}catch(er){}},true);
function xSetas(){try{xCbUI()}catch(e){}let sv=document.getElementById('x1-setas');"""),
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
