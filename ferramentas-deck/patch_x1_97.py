#!/usr/bin/env python3
"""Lote 97 de 05/12/2026 (pedido do Edigar: "som alto e parece do Windows, não de MTG; põe uma musiquinha de fundo").
- R97a: troca os bipes sintetizados do lote 96 por sons gravados CC0 (pasta som/, créditos em som/CREDITOS.txt):
  carta na mesa (terreno), carta deslizando (conjurar/comprar), embaralhar, espada (ataque), metal (bloqueio),
  lâmina (dano), fogo (dano de mágica), gema (gatilho/marcador/resolver), brilho de magia (entrar/vida/sua vez),
  morte, livro (turno). Cada evento escolhe uma variação aleatória.
- Música de fundo (som/musica1.ogg orquestral, som/musica2.ogg medieval) alternando, só dentro da partida do X1.
- Volume: botão 🔊 Som abre painel com Efeitos (padrão 35%) e Música (padrão 20%); localStorage ga_somv / ga_musv.
  Sem o clique dos botões do lote 96. XBOT não toca. Reaplicável, depois do lote 96."""
import sys

INI = "/*R96b*/\nconst XSOM="
FIM = "if(b&&b.dataset.x!=='som')setTimeout(()=>xSom('clique'),0);},{capture:true,passive:true});\n"

JS = r"""/*R96b*//*R97a*/
const XSOM={c:null,g:null,ult:{},cod:'',ts:0,buf:{},carr:0,gest:0,mus:null,mi:0};
const XSOMF={terreno:['terreno1','terreno2','terreno3','terreno4'],conjura:['conjura1','conjura2','conjura3'],compra:['compra1','compra2','compra3'],
  passa:['passa1','passa2'],ataque:['ataque1','ataque2','ataque3'],dano:['dano1','dano2','dano3'],bloqueio:['bloqueio1','bloqueio2','bloqueio3'],
  gema:['gema1','gema2','gema3'],feitico:['feitico1','feitico2'],fogo:['fogo1','fogo2'],magia:['magia2','magia3','magia6']};
const XSOMA=['terreno1','terreno2','terreno3','terreno4','conjura1','conjura2','conjura3','compra1','compra2','compra3','passa1','passa2','embaralha',
  'magia1','magia2','magia3','magia4','magia5','magia6','magia7','ataque1','ataque2','ataque3','espada','dano1','dano2','dano3','bloqueio1','bloqueio2','bloqueio3',
  'morte','pedra','gema1','gema2','gema3','feitico1','feitico2','fogo1','fogo2','livro'];
const XSOMM=['som/musica1.ogg','som/musica2.ogg'];
/* evento → camadas [arquivo ou grupo, volume, velocidade, atraso] */
const XSOMS={terreno:[['terreno',.9]],conjura:[['conjura',.8],['feitico',.3,1,.1]],entra:[['terreno',.7],['magia',.3,1,.06]],resolve:[['gema',.3]],
  gatilho:[['gema',.35,1.15]],ataque:[['espada',.35],['ataque',.8,1,.12]],bloqueio:[['bloqueio',.55]],dano:[['dano',.7]],
  danoEu:[['dano',.8],['pedra',.5,.85,.04]],fogo:[['fogo',.6]],morte:[['morte',.45]],vida:[['magia5',.55]],marcador:[['gema',.35,1.35]],
  compra:[['compra',.7]],embaralha:[['embaralha',.6]],vez:[['livro',.45],['magia1',.35,1,.12]],turno:[['livro',.3]],passa:[['passa',.55]],
  vitoria:[['magia4',.8],['espada',.45,1,.4]],derrota:[['morte',.55,.75],['pedra',.55,.6,.25]]};
function xSomV(){try{const v=localStorage.getItem('ga_somv');if(v==null)return localStorage.getItem('ga_som')==='0'?0:.35;return Math.max(0,Math.min(1,+v||0));}catch(er){return .35;}}
function xMusV(){try{const v=localStorage.getItem('ga_musv');return v==null?.2:Math.max(0,Math.min(1,+v||0));}catch(er){return .2;}}
function xSomOn(){return xSomV()>0||xMusV()>0;}
function xSomCtx(){if(XSOM.c){if(XSOM.c.state==='suspended')XSOM.c.resume().catch(()=>{});return XSOM.c;}
  const A=window.AudioContext||window.webkitAudioContext;if(!A)return null;const c=new A();XSOM.c=c;XSOM.g=c.createGain();XSOM.g.gain.value=xSomV();XSOM.g.connect(c.destination);
  xSomCarrega();return c;}
function xSomCarrega(){if(XSOM.carr||!XSOM.c)return;XSOM.carr=1;const c=XSOM.c;
  for(const n of XSOMA)fetch('som/'+n+'.ogg').then(r=>r.ok?r.arrayBuffer():null).then(a=>a&&new Promise((ok,no)=>c.decodeAudioData(a,ok,no))).then(b=>{if(b)XSOM.buf[n]=b;}).catch(()=>{});}
function xSomToca(nm,vol,rate,atraso){const c=XSOM.c,L=XSOMF[nm]||[nm],f=L[Math.floor(Math.random()*L.length)],b=XSOM.buf[f];if(!b)return;
  const s=c.createBufferSource();s.buffer=b;s.playbackRate.value=rate||1;const g=c.createGain();g.gain.value=vol==null?.7:vol;s.connect(g);g.connect(XSOM.g);s.start(c.currentTime+(atraso||0)+.01);}
function xSom(nm,atraso){if(XBOT||!xSomV()||!XSOMS[nm])return;const c=xSomCtx();if(!c||c.state!=='running')return;
  const t=c.currentTime+(atraso||0);if(XSOM.ult[nm]&&t-XSOM.ult[nm]<.08)return;XSOM.ult[nm]=t;
  for(const [f,v,r,d] of XSOMS[nm])try{xSomToca(f,v,r,(atraso||0)+(d||0));}catch(er){}}
function xMusTick(){if(XBOT)return;const quer=!!(X.cod&&XSOM.gest&&xMusV()>0&&document.visibilityState==='visible'&&String(location.hash).includes(X.cod));
  let m=XSOM.mus;if(!quer){if(m&&!m.paused)m.pause();return;}
  if(!m){m=XSOM.mus=new Audio(XSOMM[XSOM.mi%XSOMM.length]);m.preload='auto';m.addEventListener('ended',()=>{XSOM.mi++;m.src=XSOMM[XSOM.mi%XSOMM.length];m.play().catch(()=>{});});}
  m.volume=xMusV()*.5;if(m.paused)m.play().catch(()=>{});}
setInterval(()=>{try{xMusTick();}catch(er){}},1500);
document.addEventListener('visibilitychange',()=>{try{xMusTick();}catch(er){}});
function xSomTipo(t,uid){t=String(t||'');const eu=X.eu&&X.eu.nome,me=uid===xUid();
  if(/VENCE o jogo|morreu: .* o jogo/.test(t))return '';
  if(/começou o turno/.test(t))return me?'vez':'turno';
  if(/^combate:|tomou \d+|de dano|causou \d+/.test(t))return (eu&&(t.includes(eu+' tomou')||/em você\b/.test(t)))?'danoEu':/resolveu:/.test(t)?'fogo':'dano';
  if(/atacou/.test(t))return 'ataque';
  if(/bloque/.test(t))return 'bloqueio';
  if(/morreu|destruí|destruiu|foi pro cemitério|sacrificou/.test(t))return 'morte';
  if(/ganhou \d+ de vida|ganhou \d+\b/.test(t))return 'vida';
  if(/jogou o terreno/.test(t))return 'terreno';
  if(/^conjurou|\bconjurou\b/.test(t))return 'conjura';
  if(/entrou no campo/.test(t))return 'entra';
  if(/resolveu/.test(t))return 'resolve';
  if(/foi pra pilha|gatilho/.test(t))return 'gatilho';
  if(/marcador/.test(t))return 'marcador';
  if(/embaralh/.test(t))return 'embaralha';
  if(/comprou/.test(t))return 'compra';
  if(/passou o turno/.test(t))return 'passa';
  return '';}
function xSomLog(){/*R96c*/if(XBOT)return;const L=X.log||[];let mx=0;for(const d of L)if((d.ts||0)>mx)mx=d.ts||0;
  if(XSOM.cod!==X.cod){XSOM.cod=X.cod;XSOM.ts=mx;return;}
  const nv=L.filter(d=>(d.ts||0)>XSOM.ts).sort((a,b)=>(a.ts||0)-(b.ts||0));if(mx>XSOM.ts)XSOM.ts=mx;if(!nv.length)return;
  let i=0;const vis=new Set();for(const d of nv){const k=xSomTipo(d.t,d.uid);if(!k||vis.has(k))continue;vis.add(k);xSom(k,i*.18);if(++i>=3)break;}}
function xSomRotulo(){document.querySelectorAll('[data-x="som"]').forEach(b=>b.textContent=(xSomOn()?'🔊':'🔇')+' Som');}
function xSomBotao(){/*R96d*/let p=document.getElementById('x1-sompn');if(p){p.remove();return;}
  p=document.createElement('div');p.id='x1-sompn';const pc=v=>Math.round(v*100);
  p.innerHTML=`<b>Som</b><label>Efeitos <span data-v="s">${pc(xSomV())}%</span><input type="range" min="0" max="100" step="5" value="${pc(xSomV())}" data-sv="s"></label>
    <label>Música <span data-v="m">${pc(xMusV())}%</span><input type="range" min="0" max="100" step="5" value="${pc(xMusV())}" data-sv="m"></label>
    <small>Sons e músicas livres (CC0) do OpenGameArt</small>`;
  document.body.appendChild(p);const b=document.querySelector('[data-x="som"]');if(b){const r=b.getBoundingClientRect();p.style.top=Math.round(r.bottom+6)+'px';p.style.left=Math.max(6,Math.round(Math.min(r.left,innerWidth-230)))+'px';}
  p.addEventListener('input',ev=>{const i=ev.target.closest('input');if(!i)return;const v=(+i.value)/100;try{localStorage.setItem(i.dataset.sv==='s'?'ga_somv':'ga_musv',String(v));}catch(er){}
    p.querySelector(`[data-v="${i.dataset.sv}"]`).textContent=i.value+'%';if(i.dataset.sv==='s'&&XSOM.g)XSOM.g.gain.value=v;xMusTick();xSomRotulo();});
  p.addEventListener('change',ev=>{const i=ev.target.closest('input');if(i&&i.dataset.sv==='s')xSom('conjura');});
  setTimeout(()=>document.addEventListener('pointerdown',function fe(ev){if(!p.isConnected)return document.removeEventListener('pointerdown',fe,true);if(!p.contains(ev.target)&&!(ev.target.closest&&ev.target.closest('[data-x="som"]'))){p.remove();document.removeEventListener('pointerdown',fe,true);}},true),0);}
document.addEventListener('pointerdown',()=>{if(XBOT)return;XSOM.gest=1;xSomCtx();try{xMusTick();}catch(er){}},{capture:true,passive:true});
"""
CSS = """/*R97b*/#x1-sompn{position:fixed;z-index:200;background:#1d1a14;color:#eee;border:1px solid #b8913a;border-radius:10px;padding:10px 12px;width:210px;box-shadow:0 6px 24px #000a;font-size:14px}
#x1-sompn b{display:block;margin-bottom:6px;color:#e8c56a}#x1-sompn label{display:block;margin:6px 0}#x1-sompn label span{float:right}#x1-sompn input{width:100%}#x1-sompn small{opacity:.6;font-size:11px}
"""

def aplica(s):
    feitos, pulados, falhou = [], [], []
    if "/*R97a*/" in s: pulados.append("/*R97a*/")
    else:
        i, j = s.find(INI), s.find(FIM)
        if s.count(INI) != 1 or s.count(FIM) != 1 or j < i: falhou.append(f"R97a (início {s.count(INI)}x, fim {s.count(FIM)}x)")
        else: s = s[:i] + JS + s[j + len(FIM):]; feitos.append("/*R97a*/")
    if "/*R97b*/" in s: pulados.append("/*R97b*/")
    else:
        k = s.find("</style>")
        if k < 0: falhou.append("R97b (sem </style>)")
        else: s = s[:k] + CSS + s[k:]; feitos.append("/*R97b*/")
    return s, feitos, pulados, falhou

if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
