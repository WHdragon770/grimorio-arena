#!/usr/bin/env python3
"""Lote 81 de 03/12/2026: retorno do report pro jogador.
MX1: cada report leva um token (tk) guardado no navegador (ga_rep_meus).
MX2: o site consulta GA_REP_URL?a=meus&t=tk1,tk2 ao abrir e a cada 10 min; quando o status muda
     (vendo / corrigido / sem_problema) mostra um aviso com a explicação. Receptor antigo = nada aparece.
Reaplicável, depois do patch_x1_80.py."""
import sys
P = [
 ("/*MX1*/", "let onde='';/*MT1*/const env=await xRepEnvia({nome,nota,cod:X.cod||'',txt,ua:navigator.userAgent});",
  "let onde='';/*MX1*/const tk=Array.from(crypto.getRandomValues(new Uint8Array(12)),b=>b.toString(16).padStart(2,'0')).join('');try{const M=xRepMeus();M.push({tk,nota:nota.slice(0,80),ts:Date.now(),vis:''});localStorage.setItem('ga_rep_meus',JSON.stringify(M.slice(-30)));}catch(er){}/*MT1*/const env=await xRepEnvia({nome,nota,cod:X.cod||'',txt,ua:navigator.userAgent,tk});"),
 ("/*MX2*/", "setTimeout(()=>{if(xRepFila().length)xRepEnvia(null);},8000);",
  """setTimeout(()=>{if(xRepFila().length)xRepEnvia(null);},8000);
/*MX2*/function xRepMeus(){try{return JSON.parse(localStorage.getItem('ga_rep_meus')||'[]');}catch(er){return [];}}
const XREP_ST={vendo:['👀','foi visto e está sendo resolvido'],corrigido:['✅','foi resolvido! Seu problema foi finalizado'],sem_problema:['ℹ️','foi analisado: não era erro do jogo']};
async function xRepChecaR(){if(!GA_REP_URL)return;const M=xRepMeus().filter(m=>m.tk&&!/^(corrigido|sem_problema)\\|/.test(m.vis||''));if(!M.length)return;
  let d;try{d=await (await fetch(GA_REP_URL+'?a=meus&t='+M.map(m=>m.tk).join(','))).json();}catch(er){return;}if(!d||!Array.isArray(d.meus))return;
  const T=xRepMeus();let mud=0;for(const r of d.meus){const m=T.find(x=>x.tk===r.tk);if(!m||!XREP_ST[r.status])continue;const vv=r.status+'|'+(r.resp||'');if(m.vis===vv)continue;m.vis=vv;mud=1;xRepAviso(r,m);}
  if(mud)try{localStorage.setItem('ga_rep_meus',JSON.stringify(T));}catch(er){}}
function xRepAviso(r,m){const [ic,tx]=XREP_ST[r.status],dv=document.createElement('div');dv.className='x1-repav';dv.setAttribute('role','alert');
  dv.style.cssText='position:fixed;right:16px;bottom:16px;z-index:99999;max-width:min(420px,calc(100vw - 32px));background:#1c1a16;color:#f1e9d6;border:1px solid #b8913a;border-radius:12px;padding:16px 18px;box-shadow:0 8px 28px rgba(0,0,0,.5);font-size:15px;line-height:1.45';
  dv.innerHTML=`<div style="font-weight:700;margin-bottom:6px">${ic} Seu report ${h(r.id||'')} ${h(tx)}</div><div style="opacity:.75;font-size:13px;margin-bottom:8px">Você escreveu: “${h(m.nota||'')}”</div>${r.resp?`<div style="margin-bottom:10px">${h(r.resp)}</div>`:''}<button style="background:#b8913a;color:#1c1a16;border:0;border-radius:8px;padding:6px 14px;font-weight:700;cursor:pointer">Ok</button>`;
  dv.querySelector('button').onclick=()=>dv.remove();document.querySelectorAll('.x1-repav').forEach((o,i)=>{o.style.bottom=(16+(i+1)*14)+'px';});document.body.appendChild(dv);}
if(!XBOT){setTimeout(xRepChecaR,6000);setInterval(xRepChecaR,600000);}"""),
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
