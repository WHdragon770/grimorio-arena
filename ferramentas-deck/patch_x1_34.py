#!/usr/bin/env python3
"""Lote de 02/12/2026 (3) do Claude do Deck no X1 (grimorio-arena): clique igual ao MTG Arena, pedido do Edigar.
H1-H2: clique esquerdo não abre mais a carta grande (só segurar ou botão direito, que já abrem o zoom com as habilidades).
H3: clicar 2 vezes rápido conjura (mão/comando) ou vira pra mana (campo); o menu do clique simples espera 230 ms
    (antes o menu abria embaixo do mouse e o 2º clique caía nele, então o duplo clique não funcionava).
H4-H5: segurar e arrastar a carta da mão pra cima (pro campo) conjura; soltar na mão devolve.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_34.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_33.py."""
import sys
H5 = r'''/* H5 arrastar: segurar e arrastar a carta da mão pra cima (pro campo) conjura, igual ao Arena */
(()=>{const st=document.createElement('style');st.textContent=`#x1 [data-xc]{user-select:none;-webkit-user-select:none;-webkit-user-drag:none}#x1 [data-xc] img{-webkit-user-drag:none}
.x1-mao [data-xc],#x1 [data-xc="cmdz"]{touch-action:pan-x}
.x1-arr{position:fixed!important;z-index:96!important;pointer-events:none;margin:0!important;transform:translate(-50%,-60%) scale(1.15) rotate(-3deg);transition:transform .12s,filter .12s;filter:drop-shadow(0 14px 22px rgb(0 0 0/.6))}
.x1-arr.ok{transform:translate(-50%,-60%) scale(1.28);filter:drop-shadow(0 0 16px #f2c46a) drop-shadow(0 14px 22px rgb(0 0 0/.6))}
.x1-arrv{opacity:.25}
#x1-eu .x1-campo.x1-alvo{outline:3px dashed #f2c46a;outline-offset:-4px;box-shadow:inset 0 0 40px rgb(242 196 106/.25)}`;document.head.appendChild(st);
  let d=null,eng=0;
  const lim=()=>{let t=1e9;document.querySelectorAll('#x1 [data-xc="mao"],#x1 [data-xc="cmdz"]').forEach(c=>{t=Math.min(t,c.getBoundingClientRect().top);});return t<1e9?t-8:innerHeight*.7;},campo=()=>document.querySelector('#x1-eu .x1-campo');
  document.addEventListener('dragstart',ev=>{if(ev.target.closest&&ev.target.closest('#x1 [data-xc]'))ev.preventDefault();},true);
  document.addEventListener('pointerdown',ev=>{if(ev.button!==0||XBOT)return;const c=ev.target.closest('#x1 [data-xc="mao"],#x1 [data-xc="cmdz"]');d=c?{c,z:c.dataset.xc,k:c.dataset.k,x:ev.clientX,y:ev.clientY,id:ev.pointerId,g:null}:null;});
  document.addEventListener('pointermove',ev=>{if(!d||ev.pointerId!==d.id)return;
    if(!d.g){if(Math.hypot(ev.clientX-d.x,ev.clientY-d.y)<12)return;try{xZoomCancela();}catch(er){}clearTimeout(X.__mTm);const m=$('#x1-menu');if(m)m.hidden=true;
      const r=d.c.getBoundingClientRect(),g=d.c.cloneNode(true);g.removeAttribute('data-xc');g.classList.add('x1-arr');g.style.width=r.width+'px';g.style.height=r.height+'px';document.body.appendChild(g);d.g=g;d.c.classList.add('x1-arrv');}
    ev.preventDefault();d.g.style.left=ev.clientX+'px';d.g.style.top=ev.clientY+'px';const ok=ev.clientY<lim();d.g.classList.toggle('ok',ok);const f=campo();if(f)f.classList.toggle('x1-alvo',ok);});
  const fim=ev=>{if(!d||ev.pointerId!==d.id)return;const D=d;d=null;if(!D.g)return;const ok=ev.type==='pointerup'&&ev.clientY<lim();D.g.remove();D.c.classList.remove('x1-arrv');const f=campo();if(f)f.classList.remove('x1-alvo');
    eng=1;setTimeout(()=>{eng=0;},80);if(!ok)return;const e=X.eu,q=e&&e[D.z]&&e[D.z].find(x=>x.k===D.k);if(q&&xOpcoes(D.z,q).some(o=>o[0]==='cast'))xAcao(D.z,D.k,'cast');};
  document.addEventListener('pointerup',fim);document.addEventListener('pointercancel',fim);
  document.addEventListener('click',ev=>{if(eng){eng=0;ev.stopPropagation();ev.preventDefault();}},true);})();
'''
XD = r'''/* H3 xDuplo */function xDuplo(z,k,m){const mn=$('#x1-menu');if(mn)mn.hidden=true;const e=X.eu;if(!e)return;
  if(z==='mao'||z==='cmdz'){const q=e[z]&&e[z].find(x=>x.k===k);if(!q||!xOpcoes(z,q).some(o=>o[0]==='cast'))return;m.classList.add('x1-joga');setTimeout(()=>{xAcao(z,k,'cast');setTimeout(()=>m.classList.remove('x1-joga'),250);},160);return;}
  if(z==='campo'){const q=e.campo.find(x=>x.k===k);if(!q)return;const i=xInfo(q);if(!q.tap&&xManaC(q)&&!i.sacMana&&xManaC(q).length===1&&!(i.cri&&q.sk))return xAcao('campo',q.k,'mn:'+xManaC(q)[0]);xAcao('campo',q.k,'tap');}}
'''
P = []

P.append(("/* H1 sem insp */", "xMenuAbre(h(c.n),xOpcoes(z,c),z,k,x,y);/* G2 insp */if(!document.body.classList.contains('x1-gira')){xInsp(c,x);xInspMenu();}}",
"xMenuAbre(h(c.n),xOpcoes(z,c),z,k,x,y);/* H1 sem insp */}", 'troca'))
P.append(("/* H2 op */", "if(q){/* G2 insp op */if(document.body.classList.contains('x1-gira')){if(!q.tok||q.cp)abreFicha(q.n);}else xInsp(q,ev.clientX);}return;}",
"if(q){/* H2 op */if(document.body.classList.contains('x1-gira')&&(!q.tok||q.cp))abreFicha(q.n);}return;}", 'troca'))
P.append(("/* H3 clique */", "ev.stopPropagation();const r=c.getBoundingClientRect();xMenu(z,c.dataset.k,ev.clientX||r.left,ev.clientY||r.bottom);return;}",
"ev.stopPropagation();/* H3 clique */const r=c.getBoundingClientRect(),k=c.dataset.k,mx=ev.clientX||r.left,my=ev.clientY||r.bottom;clearTimeout(X.__mTm);if(ev.detail>2)return;if(ev.detail===2){xDuplo(z,k,c);return;}if(z==='mao'||z==='cmdz'||z==='campo')X.__mTm=setTimeout(()=>xMenu(z,k,mx,my),230);else xMenu(z,k,mx,my);return;}", 'troca'))
P.append(("/* H3 dbl1 */", "el.addEventListener('dblclick',ev=>{const c=ev.target.closest('[data-xc]');if(!c)return;const z=c.dataset.xc;",
"el.addEventListener('dblclick',ev=>{/* H3 dbl1 */return;const c=ev.target.closest('[data-xc]');if(!c)return;const z=c.dataset.xc;", 'troca'))
P.append(("/* H3 dbl2 */", "el.addEventListener('dblclick',ev=>{{const m=ev.target.closest('[data-xc=\"mao\"],[data-xc=\"cmdz\"]');",
"el.addEventListener('dblclick',ev=>{/* H3 dbl2 */if(ev.target.closest('[data-xc]'))ev.preventDefault();return;{const m=ev.target.closest('[data-xc=\"mao\"],[data-xc=\"cmdz\"]');", 'troca'))
P.append(("/* H3 xDuplo */", "function xLista(z,tit,n,busca){", XD, 'antes'))
P.append(("window.xZoomCancela", "  const SEL='#x1 [data-xc],#x1 [data-xf],#x1-dlg [data-xc]';",
"\n  /* H4 */window.xZoomCancela=()=>{clearTimeout(tm);rc=0;if(ov)ov.hidden=true;};", 'depois'))
P.append(("/* H5 arrastar", "/* jogar de lado (paisagem) no celular */", H5, 'antes'))


def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s:
            if modo == 'troca' and anc in s and anc not in novo:
                falhou.append(('SUSPEITA (marca já existe mas a âncora da troca continua): '+marca, s.count(anc)))
            pulados.append(marca); continue
        if modo == 'todas':
            if not s.count(anc): falhou.append((marca, 0)); continue
            s = s.replace(anc, novo); feitos.append(marca)
            if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
            continue
        if s.count(anc) != 1:
            falhou.append((marca, s.count(anc))); continue
        if modo in ('antes', 'depois') and anc.strip() and anc.strip() in novo:
            falhou.append(('TEXTO NOVO REPETE A ÂNCORA (modo '+modo+'): '+marca, 1)); continue
        if modo == 'antes': s = s.replace(anc, novo + anc)
        elif modo == 'depois': s = s.replace(anc, anc + novo)
        else: s = s.replace(anc, novo)
        feitos.append(marca)
        if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
    return s, feitos, pulados, falhou


if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
