#!/usr/bin/env python3
"""Oráculo (lote 106): confere Toxic N, "can't be blocked", "can't block and can't be blocked",
"attacks each combat if able", "doesn't untap during your untap step"; Crew N e Enchant land não pedem conferência."""
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
A="  if(/^equip (?:\\{[^}]+\\})+$/i.test(lo))return {t:'nada'};"
B=A+"""
  /*O106*/if((m=lo.match(/^toxic (\\d+)$/)))return {t:'toxic',n:+m[1]};
  if(/^this creature can't be blocked$/.test(lo))return {t:'nbloq'};
  if(/^this creature can't block and can't be blocked$/.test(lo))return {t:'nbloq',nb:1};
  if(/^this creature attacks each combat if able$/.test(lo))return {t:'mustatk'};
  if(/^this (?:artifact|creature|permanent) doesn't untap during your untap step$/.test(lo))return {t:'ndesv'};
  if(/^crew \\d+$|^enchant land$/.test(lo))return {t:'nada'};"""
C="   case 'ward':{"
D="""   /*O106*/case 'toxic':{if(qc&&(xInfo(qc).toxic||0)!==e.n)err.push(`toxic ${e.n}: motor leu ${xInfo(qc).toxic||0}`);break;}
   case 'nbloq':{if(!qc)break;if(!(xPT(qc).kw.has('unblockable')||xBlqErr(qc,h)))err.push('não pode ser bloqueada: Hill Giant bloqueia');if(e.nb&&!(xPT(qc).kw.has('nbloq')||xBlqErr(h,qc)))err.push('não pode bloquear: bloqueia o Hill Giant');break;}
   case 'mustatk':{if(qc&&!fgEst('MustAttack',['ValidCreature']).some(z=>fgEV(qc,z.d.ValidCreature,z.ctx)))err.push('ataca todo combate: motor não obriga');break;}
   case 'ndesv':{if(qc&&!xNaoDesv(qc))err.push('não desvira no passo de desvirar: motor desvira');break;}
"""+C
for a,b in ((A,B),(C,D)):
    if b in s: print("já"); continue
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
# (aplicado à mão no mesmo lote) dor da painland: ex.push({t:'dor'}) + case 'dor' conferindo xDorMana(qc)
