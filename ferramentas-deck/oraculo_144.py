#!/usr/bin/env python3
"""Oráculo (lote 144): ativada com custo de sacrificar a si mesmo / pagar vida / 'Activate only during your turn', 'target creature can't be blocked this turn', estáticas 'creatures your opponents control get -N/-N' e 'X you control have <palavra-chave>'."""
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
C=r"(?:\{[^}]+\}|, |Sacrifice this (?:artifact|land|creature|card|enchantment)|Pay \d+ life)"
R=[
(r"/*O139 ativada*/{const ma=x.match(/^((?:\{[^}]+\}|, )+): (.+?)(?:\.? Activate only as a sorcery)?\.?$/);",
 r"/*O139 ativada*/{const ma=x.match(/^("+C+r"+): (.+?)(?:\.? Activate only (?:as a sorcery|during your turn))?\.?$/);"),
(r"filter(y=>/^(?:\{[^}]+\}|, )+: /.test(y)&&",
 r"filter(y=>/^"+C+r"+: /.test(y)&&"),
("  /*O139*/[new RegExp(",
 "  /*O144*/[/^target creature can't be blocked this turn$/i,()=>({t:'nbloqT'})],\n  /*O139*/[new RegExp("),
("  if((m=lo.match(new RegExp(`^equipped creature gets",
 "  /*O144*/if((m=lo.match(new RegExp(`^creatures your opponents control get -${W}\\\\/-${W}$`,'i'))))return {t:'anthemOp',n:nm(m[1]),n2:nm(m[2])};\n  if((m=lo.match(/^(other )?(artifact creatures|artifacts|creatures) you control have ([a-z ,]+)$/))&&m[3].split(/, and |, | and /).every(k=>KWS.includes(k)))return {t:'kwT',outros:!!m[1],tipo:m[2],kw:m[3].split(/, and |, | and /)};\n  if((m=lo.match(new RegExp(`^equipped creature gets"),
("const EST=['kw',","const EST=['anthemOp','kwT','kw',"),
("gp0=xPT(g).p,gt0=xPT(g).t,","gp0=xPT(g).p,gt0=xPT(g).t,hp0=xPT(h).p,ht0=xPT(h).t,"),
("   case 'pump':{",
 "   /*O144*/case 'anthemOp':{const p=xPT(h);if(hp0-p.p!==e.n||ht0-p.t!==e.n2)err.push(`-${e.n}/-${e.n2} nas criaturas do oponente: Hill Giant ficou ${p.p}/${p.t} (era ${hp0}/${ht0})`);break;}\n   case 'kwT':{const c=/artifact/.test(e.tipo)?T.eu('Ornithopter'):g;const k=new Set([...xPT(c).kw].map(x=>String(x).toLowerCase()));const f=e.kw.filter(x=>!k.has(x));if(f.length)err.push(`${e.tipo} sem ${f.join(', ')} (tem: ${[...k].join(', ')})`);break;}\n   case 'nbloqT':{if(!xBlqErr(g,h))err.push(\"não pode ser bloqueada no turno: Hill Giant bloqueia o Grizzly\");break;}\n   case 'pump':{"),
]
for a,b in R:
    if b in s: print("já"); continue
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
# 2ª passada: unblockable vem como kw; ativada que se sacrifica pode sair do campo
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
for a,b in [("case 'nbloqT':{if(!xBlqErr(g,h))","case 'nbloqT':{if(!(xPT(g).kw.has('unblockable')||xBlqErr(g,h)))"),("if(morreu);else if(!inst&&","if(morreu||ex.some(e=>e.atv)&&/Sacrifice this/.test(xInfo(q).tx||''));else if(!inst&&")]:
    if b not in s: s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s)
# 3ª passada: ativar desvira a carta; 'entra virado' confere o estado de antes
s=open(P,encoding="utf-8").read()
for a,b in [("if(qc&&ea){qc.sk=0;qc.sick=false;qc.tap=0;","if(qc&&ea){qc.tap0=qc.tap;qc.sk=0;qc.sick=false;qc.tap=0;"),("case 'virado':{if(qc&&!qc.tap)","case 'virado':{if(qc&&!(qc.tap0!=null?qc.tap0:qc.tap))")]:
    if b not in s: assert s.count(a)==1,a; s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok 3")
# 4ª passada: custo "Pay N life" maior que a vida da mesa (Aetherflux 50)
s=open(P,encoding="utf-8").read()
a="if(qc&&ea){qc.tap0=qc.tap;"; b="if(qc&&ea){{const pl=((xInfo(qc).tx||'').match(/Pay (\\d+) life/)||[])[1];if(pl&&X.eu.vida<=+pl)X.eu.vida=+pl+10;}qc.tap0=qc.tap;"
if b not in s: assert s.count(a)==1; s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok 4")
