#!/usr/bin/env python3
"""Lote 96 de 05/12/2026 (pedido do Edigar):
- R96a (report R0017): Ultra Magnus, Tactician põe criatura artefato da mão "tapped and attacking" e o gatilho
  de ENTRAR dela não disparava (Verdurous Gearhulk sem os 4 marcadores). Agora chama xEntrou(c) como as outras.
- R96b-g: efeitos sonoros no X1. Tudo sintetizado na hora com WebAudio (nenhum arquivo de som, nada copiado).
  Toca a partir do histórico da partida (X.log, todos os jogadores): terreno, conjurar, entrar, resolver, gatilho,
  ataque, bloqueio, dano (mais forte quando é em você), morte, vida, marcador, compra, início de turno (sua vez =
  sino), passar; vitória/derrota no xFimMostra; clique leve nos botões. Botão 🔊/🔇 Som ao lado do 🐞
  (localStorage ga_som='0' desliga). Bot (XBOT) não toca. Reaplicável, depois do lote 95."""
import sys

JS = r"""/*R96b*/
const XSOM={c:null,g:null,ult:{},cod:'',ts:0};
function xSomOn(){try{return localStorage.getItem('ga_som')!=='0';}catch(er){return true;}}
function xSomCtx(){if(XSOM.c){if(XSOM.c.state==='suspended')XSOM.c.resume().catch(()=>{});return XSOM.c;}
  const A=window.AudioContext||window.webkitAudioContext;if(!A)return null;const c=new A();XSOM.c=c;XSOM.g=c.createGain();XSOM.g.gain.value=.55;
  const k=c.createDynamicsCompressor();XSOM.g.connect(k);k.connect(c.destination);return c;}
function xSomT(f,t,d,o){o=o||{};const c=XSOM.c,os=c.createOscillator(),g=c.createGain();os.type=o.w||'sine';os.frequency.setValueAtTime(f,t);
  if(o.f2)os.frequency.exponentialRampToValueAtTime(o.f2,t+d);const v=o.v==null?.25:o.v;g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(v,t+(o.a||.008));
  g.gain.exponentialRampToValueAtTime(0.0001,t+d);let n=os;if(o.lp){const fl=c.createBiquadFilter();fl.type='lowpass';fl.frequency.value=o.lp;os.connect(fl);n=fl;}
  n.connect(g);g.connect(XSOM.g);os.start(t);os.stop(t+d+.05);}
function xSomR(t,d,o){o=o||{};const c=XSOM.c,n=Math.max(1,Math.floor(c.sampleRate*d)),b=c.createBuffer(1,n,c.sampleRate),a=b.getChannelData(0);
  for(let i=0;i<n;i++)a[i]=Math.random()*2-1;const s=c.createBufferSource();s.buffer=b;const fl=c.createBiquadFilter();fl.type=o.tipo||'lowpass';
  fl.frequency.setValueAtTime(o.f||1000,t);if(o.f2)fl.frequency.exponentialRampToValueAtTime(o.f2,t+d);fl.Q.value=o.q||1;const g=c.createGain();const v=o.v==null?.3:o.v;
  g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(v,t+(o.a||.005));g.gain.exponentialRampToValueAtTime(0.0001,t+d);
  s.connect(fl);fl.connect(g);g.connect(XSOM.g);s.start(t);s.stop(t+d+.05);}
const XSOMS={
  terreno:t=>{xSomT(120,t,.22,{f2:60,v:.55});xSomR(t,.09,{f:380,v:.35});},
  conjura:t=>{[523,659,784].forEach((f,i)=>xSomT(f,t+i*.06,.32,{w:'triangle',v:.16}));xSomT(1568,t+.12,.4,{v:.05});xSomR(t,.35,{tipo:'highpass',f:3000,f2:7000,v:.05});},
  entra:t=>{xSomT(392,t,.45,{v:.22});xSomT(784,t,.35,{v:.07});xSomT(587,t+.09,.5,{v:.2});xSomR(t,.12,{f:500,v:.15});},
  resolve:t=>{xSomT(660,t,.25,{v:.14});xSomT(990,t+.05,.25,{v:.06});},
  gatilho:t=>{xSomT(880,t,.14,{f2:1320,v:.12});xSomT(1320,t+.08,.18,{v:.06});},
  ataque:t=>{xSomR(t,.34,{tipo:'bandpass',f:350,f2:2600,q:1.2,v:.55,a:.03});xSomT(140,t,.25,{f2:90,w:'sawtooth',v:.08,lp:600});},
  bloqueio:t=>{xSomT(220,t,.18,{w:'square',v:.07,lp:1800});xSomT(331,t,.16,{w:'square',v:.05,lp:2200});xSomR(t,.07,{tipo:'highpass',f:2500,v:.25});},
  dano:t=>{xSomR(t,.16,{f:900,v:.55});xSomT(95,t,.22,{f2:45,v:.55});},
  danoEu:t=>{xSomR(t,.22,{f:700,v:.7});xSomT(80,t,.35,{f2:35,v:.7});xSomT(60,t,.3,{w:'sawtooth',v:.12,lp:300});},
  morte:t=>{xSomT(300,t,.55,{f2:70,w:'sawtooth',v:.12,lp:900});xSomR(t,.45,{f:600,f2:120,v:.2});},
  vida:t=>{[523,659,784,1047].forEach((f,i)=>xSomT(f,t+i*.05,.3,{v:.12}));},
  marcador:t=>{xSomT(1200,t,.05,{w:'square',v:.05,lp:3000});xSomT(1600,t+.06,.07,{w:'square',v:.05,lp:3500});},
  compra:t=>{xSomR(t,.08,{tipo:'highpass',f:1800,f2:4500,v:.28});},
  vez:t=>{xSomT(523,t,.7,{v:.2});xSomT(784,t,.7,{v:.1});xSomT(659,t+.16,.8,{v:.2});xSomT(988,t+.16,.8,{v:.09});},
  turno:t=>{xSomT(392,t,.3,{v:.1});},
  passa:t=>{xSomT(330,t,.16,{f2:262,v:.08});},
  vitoria:t=>{[523,659,784,1047,784,1047].forEach((f,i)=>xSomT(f,t+i*.13,i>3?.9:.3,{w:'triangle',v:.2}));xSomT(262,t+.52,1.2,{v:.12});},
  derrota:t=>{[392,311,262,196].forEach((f,i)=>xSomT(f,t+i*.28,.6,{w:'sawtooth',v:.1,lp:900}));},
  clique:t=>{xSomT(1000,t,.035,{v:.05});}
};
function xSom(nm,atraso){if(XBOT||!xSomOn()||!XSOMS[nm])return;const c=xSomCtx();if(!c||c.state!=='running')return;
  const t=c.currentTime+(atraso||0)+.01;if(XSOM.ult[nm]&&t-XSOM.ult[nm]<.08)return;XSOM.ult[nm]=t;try{XSOMS[nm](t);}catch(er){}}
function xSomTipo(t,uid){t=String(t||'');const eu=X.eu&&X.eu.nome,me=uid===xUid();
  if(/VENCE o jogo|morreu: .* o jogo/.test(t))return '';
  if(/começou o turno/.test(t))return me?'vez':'turno';
  if(/^combate:|tomou \d+|de dano|causou \d+/.test(t))return (eu&&(t.includes(eu+' tomou')||/em você\b/.test(t)))?'danoEu':'dano';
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
  if(/comprou/.test(t))return 'compra';
  if(/passou o turno/.test(t))return 'passa';
  return '';}
function xSomLog(){/*R96c*/if(XBOT)return;const L=X.log||[];let mx=0;for(const d of L)if((d.ts||0)>mx)mx=d.ts||0;
  if(XSOM.cod!==X.cod){XSOM.cod=X.cod;XSOM.ts=mx;return;}
  const nv=L.filter(d=>(d.ts||0)>XSOM.ts).sort((a,b)=>(a.ts||0)-(b.ts||0));if(mx>XSOM.ts)XSOM.ts=mx;if(!nv.length)return;
  let i=0;const vis=new Set();for(const d of nv){const k=xSomTipo(d.t,d.uid);if(!k||vis.has(k))continue;vis.add(k);xSom(k,i*.14);if(++i>=3)break;}}
function xSomBotao(){/*R96d*/try{localStorage.setItem('ga_som',xSomOn()?'0':'1');}catch(er){}
  document.querySelectorAll('[data-x="som"]').forEach(b=>b.textContent=xSomOn()?'🔊 Som':'🔇 Som');if(xSomOn())xSom('vez');}
document.addEventListener('pointerdown',ev=>{if(XBOT)return;xSomCtx();const b=ev.target&&ev.target.closest&&ev.target.closest('#x1 button');if(b&&b.dataset.x!=='som')setTimeout(()=>xSom('clique'),0);},{capture:true,passive:true});
"""
P = [
    ("/*R96a*/", "e.campo.push(c);f.push(`pôs ${c.n} virada e atacando`);feito=1;}",
     "e.campo.push(c);f.push(`pôs ${c.n} virada e atacando`);feito=1;/*R96a*/setTimeout(()=>xEntrou(c),450);}"),
    ("/*R96b*/", "function xPintaLog(){", JS + "function xPintaLog(){"),
    ("/*R96e*/", "X.log=q.docs.map(d=>d.data()).reverse();xPintaLog();",
     "X.log=q.docs.map(d=>d.data()).reverse();xPintaLog();/*R96e*/try{xSomLog();}catch(er){}"),
    ("/*R96f*/", "async function xBotao(a){/*R85o*/", "async function xBotao(a){/*R96f*/if(a==='som')return xSomBotao();/*R85o*/"),
    ("/*R96g*/", "xFimMostra(el,ganhei,mortos){X.fimC=X.cod;",
     "xFimMostra(el,ganhei,mortos){/*R96g*/if(X.fimC!==X.cod)xSom(ganhei?'vitoria':'derrota',.3);X.fimC=X.cod;"),
    ("<!--R96h-->", '<button data-x="report" class="x1-bhist" title="Reportar erro">🐞 Reportar</button>',
     '<button data-x="report" class="x1-bhist" title="Reportar erro">🐞 Reportar</button><!--R96h--><button data-x="som" class="x1-bhist" title="Ligar/desligar efeitos sonoros">${xSomOn()?\'🔊\':\'🔇\'} Som</button>'),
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
