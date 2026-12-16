#!/usr/bin/env python3
"""Oráculo (lote 138): proliferate, take the initiative, venture into the dungeon e gatilho "When this creature dies, ..." (mata a carta e confere)."""
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
R=[
("  /*O116*/[new RegExp(`^(?:ELA|this",
 "  /*O138*/[/^proliferate$/i,()=>({t:'prolif'})],[/^(?:you )?take the initiative$/i,()=>({t:'ini'})],[/^(?:you )?venture into the dungeon$/i,()=>({t:'vent'})],\n  /*O116*/[new RegExp(`^(?:ELA|this"),
("/*O116 gatilho de manutenção / fim do turno*/{",
 "/*O138 morre*/{const md=x.match(/^When (?:this creature|this card) dies, (.+)$/i);if(md){const fs=fatia(md[1]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)&&!rs.some(r=>r.hostil)){cmb.push(...rs.map(r=>Object.assign(r,{morre:1})));continue;}}}/*O116 gatilho de manutenção / fim do turno*/{"),
("const EST=['kw',","const EST=['kw','prolif','ini','vent',"),
("nsabe.push(cmb[0].fase?","nsabe.push(cmb[0].morre?'gatilho de morrer junto com outro efeito':cmb[0].fase?"),
("const h=T.op('Hill Giant'),g=T.eu('Grizzly Bears');",
 "const h=T.op('Hill Giant'),g=T.eu('Grizzly Bears');/*O138*/if(ex.some(e=>e.t==='prolif'))g.mk={P1P1:1};let morreu=0;"),
("  const ruins=T.ruins(),err=[];",
 "  /*O138 mata a carta pro gatilho de morrer*/if(qc&&ex.some(e=>e.morre)){try{xMorre(qc);}catch(er){LG.push('ERRO morre '+er.message);}morreu=1;await T.pilha(1500);if(X.eu.campo.includes(qc))LG.push('AVISO morrer: carta continuou no campo');}\n  const ruins=T.ruins(),err=[];"),
("   case 'scry':{",
 "   /*O138*/case 'prolif':{const d=((g.mk||{}).P1P1||0)-mk0;if(d!==1)err.push(`proliferar: Grizzly com 1 marcador +1/+1 ganhou ${d}`);break;}\n   case 'ini':{if(!(X.sala.ini&&X.sala.ini.u===xUid()))err.push('pegar a iniciativa: sala.ini='+JSON.stringify(X.sala.ini||null));if(!LG.some(l=>/entrou em/.test(l)))err.push('iniciativa: não entrou na Cidade Subterrânea');break;}\n   case 'vent':{if(!LG.some(l=>/entrou em/.test(l)))err.push('aventurar na masmorra: não entrou em sala nenhuma');break;}\n   case 'scry':{"),
("  if(!inst&&!X.eu.campo.some(c=>c.k===q.k)&&/sacrific",
 "  if(morreu);else if(!inst&&!X.eu.campo.some(c=>c.k===q.k)&&/sacrific"),
]
for a,b in R:
    if b in s: print("já"); continue
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
