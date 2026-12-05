#!/usr/bin/env python3
"""Lote 95 de 05/12/2026 (pedido do Edigar): cartas da mão que dá pra jogar AGORA brilham em azul (igual o Arena).
Conta: hora certa (xPode/lampejo/Abeyance/CantBeCast), terreno do turno, redutores de custo do Forge (fgReduz:
ReduceCost/RaiseCost do campo, emblemas e da própria carta), afinidade, delve, convocar, custo alternativo
("You may pay ... rather than"), de graça (emblema/gratisMao/cuAlt), More Than Meets the Eye, verso de MDFC/aventura,
Blitz/Evoke/Overload/Bestow/Mutate/Spectacle/Prowl/Surge/Dash/Warp, mana em pool + fontes desvirada, vida pra phyrexiano.
Reaplicável, depois do lote 94."""
import sys

JS = r"""/*R95a*/
function xJogavel(c){const e=X.eu,s=X.sala||{};if(!e||!c||XBOT)return 0;if(typeof xAcabou==='function'&&xAcabou())return 0;
  const i=xInfo(c),mdb=xMDFC(c),terOk=()=>!xPode({inst:0})&&e.ter<xTerMax();
  if(i.land&&!i.cri)return terOk()?1:0;
  if(mdb&&mdb.land&&terOk())return 1;
  if(e.abeyT!=null&&e.abeyT===(s.turno||0)&&/Instant|Sorcery/.test(i.tipo||''))return 0;
  if(xPode(c.semVel?{inst:1}:fgEstFlash(c)?Object.assign({},i,{inst:1}):i))return 0;if(fgEstNao(c,'mao'))return 0;
  const cvc=c.cuAlt||(c.gratisAte!=null&&c.gratisMao&&(s.turno||0)<=c.gratisAte?'{0}':'');if(e.omni&&!cvc)return 1;
  const rd=fgReduz(c),conv=/^Convoke\b/im.test(i.tx||''),dv=/^Delve\b/im.test(i.tx||'')?e.cem.length:0;
  let afn=0;{const af=String(i.tx||'').match(/^Affinity for (artifacts|creatures|enchantments|lands|[A-Z][a-z]+s)/m);if(af){const w=af[1].replace(/s$/,'');afn=e.campo.filter(q=>new RegExp('\\b'+w+'\\b','i').test(xInfo(q).tipo||'')||(w==='artifact'&&q.art)).length;}}
  const paga=cu=>{if(cu==null)return 0;const cs=fgAplRed(xCusto(cu),rd);cs.g=Math.max(0,cs.g-afn-dv);
    for(const cv of conv?[0,1]:[0]){const r=xPaga(e,cs,0,cv);if(r.ok&&(r.vida||0)<=(e.vida||0))return 1;}return 0;};
  if(paga(cvc||i.custo||''))return 1;
  if(!cvc){const am=String(i.tx||'').match(/^You may pay ((?:\{[^}]+\})+) rather than pay this spell's mana cost\.?$/m);if(am&&paga(am[1]))return 1;}
  {const mt=xMTE(c);if(mt&&paga(mt))return 1;}
  if(mdb&&!mdb.land&&mdb.custo&&paga(mdb.custo))return 1;
  for(const o of xOpcoes('mao',c)){const id=o[0];if(/^alt:/.test(id)&&paga(xKC(c,id.slice(4))))return 1;if(id==='dash'&&paga(xKC(c,'Dash')))return 1;if(id==='warp'&&paga(xKC(c,'Warp')))return 1;}
  return 0;}
function xJogaBrilho(xx){const e=X.eu;if(!xx||!e)return;const sv0=X.__rdVT,mu=X.__mudo;X.__mudo=1;
  try{for(const el of xx.querySelectorAll('[data-xc="mao"]')){const c=(e.mao||[]).find(q=>q.k===el.dataset.k);let ok=0;try{ok=xJogavel(c);}catch(er){ok=0;}el.classList.toggle('x1-podeJ',!!ok);}}
  finally{X.__rdVT=sv0;X.__mudo=mu;}}
"""
CSS = """/*R95c*/#x1 .x1-mao .x1-c.x1-podeJ{box-shadow:0 0 0 3px #3ba0ff,0 0 20px 6px rgb(59 160 255/.9)!important}
"""
P = [
    ("/*R95a*/", "function xCbUI(){", JS + "function xCbUI(){"),
    ("/*R95b*/", "el.classList.toggle('x1-cmdAY',!!(am&&az));}}",
     "el.classList.toggle('x1-cmdAY',!!(am&&az));}/*R95b*/try{xJogaBrilho(xx);}catch(er){}}"),
]

def aplica(s):
    feitos, pulados, falhou = [], [], []
    if "/*R95c*/" not in s:
        i = s.find("</style>")
        if i < 0: falhou.append("R95c (sem </style>)")
        else: s = s[:i] + CSS + s[i:]; feitos.append("/*R95c*/")
    else: pulados.append("/*R95c*/")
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
