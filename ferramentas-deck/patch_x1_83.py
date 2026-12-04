#!/usr/bin/env python3
"""Lote 83 de 03/12/2026: relógio de turno igual ao Arena (números PROVISÓRIOS, trocar pelos do log do Arena).
RL1-RL2: o pub leva e.rl={tx,sem,rel,ate,ropeT,perdeu,av5} (tempo extra, turnos sem estopim, cronômetro, fim do estopim).
RL3: ampulheta ⌛N no placar de cada jogador (title = tempo extra + cronômetro).
RL4: laço do relógio (só online; na mesa contra o bot só com localStorage ga_rltest=1):
  - quem precisa agir (xRelQuem): pilha → quem tem a prioridade; bloqueio → defensores que faltam; fase travada pelo
    automático (sala.para ok) → quem travou; senão o jogador da vez.
  - cada decisão nova dá RL_DEC (60 s); clique na mesa estende pra pelo menos RL_ACAO (25 s); estopim nos últimos RL_ROPE (20 s),
    queimando em volta do avatar (todos veem pelo pub: rl.ate).
  - acabou: com tempo extra gasta 1 (+RL_EXT 30 s, aviso "Tempo extra usado"); sem tempo extra passa sozinho
    (pilha: passa a prioridade; bloqueio: segue sem bloquear; dano: causa; seu turno: passa o turno inteiro, descarta ao acaso
    acima do limite). Com janela de escolha aberta espera (o cronômetro continua).
  - começa com RL_TX0 (1) tempo extra; +1 a cada 3 turnos seus sem estopim (máx RL_TXMAX 3).
  - cronômetro da partida RL_TOT (30 min) por jogador, só corre quando é você que precisa agir; aviso com 5 min;
    zerou = perde (vida 0).
Reaplicável, depois do patch_x1_82.py."""
import sys
RL = r"""/*RL4*/const RL_DEC=60000,RL_ROPE=20000,RL_EXT=30000,RL_ACAO=25000,RL_TOT=30*60000,RL_TX0=1,RL_TXMAX=3;
function xRelOn(){try{return !XBOT&&!!X.cod&&(!xEsBot(X.cod)||!!localStorage.getItem('ga_rltest'));}catch(er){return false;}}
function xRelQuem(){const s=X.sala||{};if(!s.turno)return [];const P=s.pilha||[],v=xVivos();if(P.length)return s.rz?[]:[s.pri];
  if(s.cb==='blq'){const at=u=>Object.values(X.ops||{}).concat([X.eu]).some(p=>p&&(p.campo||[]).some(c=>c.atk&&xDefDe(c)===u));return (s.def||(s.jog||[]).filter(u=>u!==s.vez)).filter(u=>!(s.bq||[]).includes(u)&&v.includes(u)&&at(u));}
  const pa=s.para||{};for(const u in pa){const p=pa[u];if(p&&p.ok&&p.vez===s.vez&&p.f===(s.fase||0))return [u];}return [s.vez];}
function xMMSS(ms){ms=Math.max(0,ms);const m=Math.floor(ms/60000),s=Math.floor(ms/1000)%60;return m+':'+String(s).padStart(2,'0');}
function xAmpChip(e){if(!xRelOn()||!e||!e.rl)return '';const r=e.rl;return `<span class="x1-pt x1-amp" title="Tempo extra: ${r.tx||0} · cronômetro da partida: ${xMMSS(r.rel)}"><b>⌛${r.tx||0}</b><small>${xMMSS(r.rel)}</small></span>`;}
function xRelPassa(){const s=X.sala||{},me=xUid(),P=s.pilha||[];
  if(P.length){if(s.pri===me&&!s.rz)xPassaPri();return;}
  if(s.cb==='blq'&&s.vez!==me)return xBotao('blqok');
  if(s.cb==='dano'&&s.vez===me)return xBotao('dano');
  const pm=(s.para||{})[me];if(pm&&pm.ok)return xSegue();
  if(s.vez===me){X.rlPassa=s.turno;if(X.auto)xAutoDesl();}}
document.addEventListener('pointerdown',ev=>{try{if(!ev.isTrusted||!ev.target.closest('#x1,dialog'))return;if(!X.rlFim||!xRelQuem().includes(xUid()))return;
  X.rlFim=Math.max(X.rlFim,Date.now()+RL_ACAO);}catch(er){}},true);
setInterval(()=>{try{const now=Date.now(),s=X.sala||{},me=xUid(),e=X.eu;const ult=X.rlUlt||now;X.rlUlt=now;
  if(!xRelOn()||!e||!s.turno||X.fimF||xMorto(e)){X.rlK='';return;}
  if(!e.rl)e.rl={tx:RL_TX0,sem:0,rel:RL_TOT,ate:0};const r=e.rl;
  /* fim do meu turno: +1 tempo extra a cada 3 turnos sem estopim */
  if(X.rlVez===me&&s.vez!==me&&X.rlT){if(r.ropeT===X.rlT)r.sem=0;else if(++r.sem>=3){r.sem=0;if(r.tx<RL_TXMAX){r.tx++;xLog(`⌛ +1 tempo extra (3 turnos sem estopim): agora ${r.tx}`);}}xSobe();}
  if(s.vez===me)X.rlT=s.turno;X.rlVez=s.vez;
  /* tempo acabou e sem tempo extra: passa o turno inteiro */
  if(X.rlPassa===s.turno&&s.vez===me&&!(s.pilha||[]).length&&!s.cb&&!document.querySelector('dialog[open]')&&now-(X.rlPT||0)>900){X.rlPT=now;const f=s.fase||0;
    if(f===2)xBotao('atkok');else if(f<4)xBotao('fase');else{while(e.mao.length>xMaoMax()){const c=e.mao.splice(Math.floor(Math.random()*e.mao.length),1)[0];e.cem.push(xReset(c));xLog(`descartou ${c.n} (o tempo acabou)`);}X.rlPassa=0;xBotao('passa');}return;}
  if(!xRelQuem().includes(me)){X.rlK='';if(r.ate){r.ate=0;xSobe();}return;}
  const k=[s.turno,s.vez,s.fase,(s.pilha||[]).length,s.pri,s.cb,(s.bq||[]).join()].join('|');if(X.rlK!==k){X.rlK=k;X.rlFim=now+RL_DEC;if(r.ate){r.ate=0;xSobe();}}
  /* cronômetro da partida */
  r.rel=Math.max(0,(r.rel==null?RL_TOT:r.rel)-Math.min(2000,now-ult));if(!X.rlPub||now-X.rlPub>15000){X.rlPub=now;xSobe();}
  if(r.rel<=5*60000&&!r.av5){r.av5=1;xAv('Menos de 5 minutos no seu cronômetro da partida. Se acabar, você perde.');xLog('⌛ menos de 5 min no cronômetro da partida');}
  if(r.rel<=0&&!r.perdeu){r.perdeu=1;e.vida=0;xLog('⌛ o cronômetro da partida acabou: perdeu');xSobe();xTudo();return;}
  const rest=X.rlFim-now;
  if(rest<=RL_ROPE&&r.ate!==X.rlFim){r.ate=X.rlFim;r.ropeT=s.vez===me?s.turno:r.ropeT;xSobe();}
  if(rest>RL_ROPE&&r.ate){r.ate=0;xSobe();}
  if(rest<=0){if(document.querySelector('dialog[open]'))return;
    if((r.tx||0)>0){r.tx--;X.rlFim=now+RL_EXT;r.ate=0;r.ropeT=s.vez===me?s.turno:r.ropeT;xLog(`⏳ tempo extra usado (sobra${r.tx===1?'':'m'} ${r.tx})`);xAv('⏳ TEMPO EXTRA USADO');xSobe();}
    else{X.rlFim=now+RL_EXT;r.ate=0;xLog('⌛ o tempo acabou: passou automático');xSobe();xRelPassa();}}}catch(er){console.log('relogio',er);}},250);
/* estopim queimando em volta do avatar de quem está sem tempo (o meu e o dos outros, pelo pub) */
setInterval(()=>{try{if(!xRelOn())return;if(X.fimF){document.querySelectorAll('#x1 .x1-rope').forEach(q=>q.remove());return;}const now=Date.now(),me=xUid(),E=v=>CSS.escape(String(v));
  const L=[[me,X.eu,document.querySelector('#x1-eu .x1-av')]];for(const [u,p] of Object.entries(X.ops||{}))L.push([u,p,document.querySelector(`#x1-op [data-u="${E(u)}"] .x1-av`)||(u===xOutro()?document.querySelector('#x1-op .x1-av'):null)]);
  const q=xRelQuem();for(const [u,p,av] of L){if(!av)continue;let rp=av.querySelector('.x1-rope');const ate=p&&p.rl&&p.rl.ate,r=ate?ate-now:0;
    if(!ate||r<=0||r>RL_ROPE+1500||!q.includes(u)){if(rp)rp.remove();continue;}
    if(!rp){rp=document.createElement('span');rp.className='x1-rope';rp.innerHTML='<span class="x1-rpr"></span><em></em>';av.appendChild(rp);}
    rp.style.setProperty('--rp',Math.max(0,Math.min(1,r/RL_ROPE)).toFixed(3));rp.lastChild.textContent=Math.ceil(r/1000);}}catch(er){}},200);
(()=>{const st=document.createElement('style');st.textContent=`
#x1 .x1-av .x1-rope{position:absolute;inset:-10px;pointer-events:none}
#x1 .x1-av .x1-rpr{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,#ffb347 0,#ff5a1f calc(var(--rp)*360deg),rgb(255 255 255/.08) calc(var(--rp)*360deg));-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));filter:drop-shadow(0 0 6px #ff5a1f);animation:x1rope .35s ease-in-out infinite alternate}
#x1 .x1-av .x1-rope em{position:absolute;top:-14px;right:-14px;font-style:normal;font-weight:800;font-size:13px;background:#ff5a1f;color:#1b0f08;border-radius:10px;padding:1px 6px;z-index:2}
@keyframes x1rope{to{filter:drop-shadow(0 0 12px #ffb347)}}
#x1 .x1-amp b{color:#ffcc66}
@media (prefers-reduced-motion:reduce){#x1 .x1-av .x1-rpr{animation:none}}`;document.head.appendChild(st);})();
"""
P = [
 ("/*RL1*/", "mm:e.mm||[],/* G4 pub rev */", "mm:e.mm||[],rl:e.rl||null,/*RL1*//* G4 pub rev */"),
 ("/*RL2*/", "tvO:a.tvO||0,mm:a.mm||[]};}", "tvO:a.tvO||0,mm:a.mm||[],rl:a.rl||null/*RL2*/};}"),
 ("/*RL3*/", "${xDgChip(e,u)}${xPoolH(e.pool,meu)}</div>", "${xDgChip(e,u)}${typeof xAmpChip==='function'?xAmpChip(e)/*RL3*/:''}${xPoolH(e.pool,meu)}</div>"),
 ("/*RL4*/", "/*MZ9*/(()=>{const st=", RL + "/*MZ9*/(()=>{const st="),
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
