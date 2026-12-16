# O146: gatilho genérico "Whenever <evento>, <efeito conhecido>" disparado de verdade na mesa
import sys
p='anexos/casos_oraculo.js'; s=open(p,encoding='utf-8').read()
if '/*O146' in s: print('ja'); sys.exit()
a="/*O116 gatilho de manutenção / fim do turno*/"
assert s.count(a)==1
PARSE=r"""/*O146 gatilho genérico*/{const mw=x.match(/^Whenever (another creature(?: you control)? enters|another nontoken artifact creature or Vehicle you control enters|you gain life|you cast (?:a |an )?(creature |noncreature |)spell|you discard (?:a card|one or more cards)|this (?:creature|card) attacks), (.+)$/i);if(mw){const k=mw[1].toLowerCase();const ev=/gain life/.test(k)?'vida':/artifact creature or vehicle/.test(k)?'entraA':/enters/.test(k)?'entra':/discard/.test(k)?'desc':/attacks/.test(k)?'atk':mw[2]==='noncreature '?'conjN':'conjC';const fs=fatia(mw[3]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{ev})));continue;}}}"""
s=s.replace(a,PARSE+a)
b="/*O138 mata a carta pro gatilho de morrer*/"
assert s.count(b)==1
EXE=r"""/*O146 provoca o evento*/{const we=ex.find(e=>e.ev);if(qc&&we){X.sala.vez=xUid();X.sala.fase=1;X.sala.pilha=[];const pk=(t,l)=>ex.some(e=>e.hostil)?(l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0]):(l.find(x=>x.c===g)||l[0]);window.__pick=pk;try{if(we.ev==='vida'){X.eu.vida+=1;xSobe();}else if(we.ev==='desc'){const b=T.eu('Wastes','mao');X.eu.mao.splice(X.eu.mao.indexOf(b),1);X.eu.cem.push(b);xDescartou(1);}else if(we.ev==='atk'){qc.sk=0;qc.sick=false;X.sala.fase=3;qc.atk=1;qc.alv='P:a';await xAtkOk([qc]);qc.atk=0;}else{const b=T.eu(we.ev==='conjN'?'Darksteel Relic':we.ev==='entraA'?'Ornithopter':'Grizzly Bears','mao');for(const k of 'WUBRGC')T.mana(8,k);await T.conj(b,pk);}}catch(er){LG.push('ERRO evento '+er.message);}await T.pilha(1800);window.__pick=null;}}"""
s=s.replace(b,EXE+b)
s=s.replace("cmb[0].fase?'gatilho de fase junto com outro efeito'","cmb[0].fase?'gatilho de fase junto com outro efeito':cmb[0].ev?'gatilho junto com outro efeito'")
open(p,'w',encoding='utf-8').write(s); print('ok')
