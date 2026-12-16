# O146: gatilho genérico "Whenever <evento>, <efeito conhecido>" disparado de verdade na mesa
import sys
p='anexos/casos_oraculo.js'; s=open(p,encoding='utf-8').read()
if '/*O146 gatilho' in s: print('ja O146')
else:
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

# --- O146b ---
s=open(p,encoding='utf-8').read()
if '/*O146b' not in s:
  old="/*O146 gatilho genérico*/{const mw=x.match(/^Whenever (another creature(?: you control)? enters|"
  assert s.count(old)==1
  s=s.replace(old,"/*O146 gatilho genérico*/{/*O146b*/const x2=x.replace(/^[A-Z][\\w' ,-]+ — (?=Whenever)/,'');const mw=x2.match(/^Whenever (another creature you control dies|a creature you control dies|another creature(?: you control)? enters|")
  old2="const ev=/gain life/.test(k)?'vida'"
  s=s.replace(old2,"const ev=/dies/.test(k)?'morreO':/gain life/.test(k)?'vida'")
  old3="const fs=fatia(mw[3]);"
  assert s.count(old3)==1
  s=s.replace(old3,"const nmC=String(c0.n||'').split(',')[0];const fs=fatia(mw[3].replace(/\\bthat (?:much|many)\\b/gi,'1').replace(new RegExp('\\\\b'+nmC.replace(/[^\\w ]/g,'.')+'\\\\b','g'),'this creature').replace(/ and (?:it|this (?:creature|card)) deals /i,'. ELA deals ').replace(/^put (\\w+) \\+1\\/\\+1 counters? on this (?:creature|card)$/i,'MKS $1'));")
  REGa="/*O144*/[/^target creature can't be blocked this turn$/i,()=>({t:'nbloqT'})],"
  assert s.count(REGa)==1
  s=s.replace(REGa,REGa+"/*O146b*/[new RegExp(`^MKS ${W}$`,'i'),m=>({t:'mkS',n:nm(m[1])})],")
  EXa="/*O146 provoca o evento*/{const we=ex.find(e=>e.ev);if(qc&&we){"
  s=s.replace(EXa,EXa+"if(/\\bClass\\b/.test(xInfo(qc).tipo||''))qc.cl=9;qc.mkS0=((qc.mk||{}).P1P1||0);")
  s=s.replace("if(we.ev==='vida'){","if(we.ev==='morreO'){const b=T.eu('Grizzly Bears');xMorre(b);}else if(we.ev==='vida'){")
  CK="case 'mk':{"
  assert s.count(CK)==1
  s=s.replace(CK,"/*O146b*/case 'mkS':{const qq=X.eu.campo.find(c=>c.k===q.k);const d=qq?((qq.mk||{}).P1P1||0)-(qq.mkS0||0):-1;if(d!==e.n)err.push(`${e.n} marcador(es) +1/+1 na própria carta: pôs ${d}`);break;}"+CK)
  s=s.replace("const AUX=['Hill Giant','Grizzly Bears',","const AUX=['Ornithopter','Darksteel Relic','Hill Giant','Grizzly Bears',")
  open(p,'w',encoding='utf-8').write(s); print('O146b ok')

# --- O146c: dispara cada evento diferente da carta; MKS aceita ponto final ---
s=open(p,encoding='utf-8').read()
if '/*O146c' not in s:
  a="/*O146 provoca o evento*/{const we=ex.find(e=>e.ev);if(qc&&we){"
  assert s.count(a)==1
  s=s.replace(a,"/*O146 provoca o evento*//*O146c*/for(const we of [...new Map(ex.filter(e=>e.ev).map(e=>[e.ev,e])).values()]){if(qc){")
  b="on this (?:creature|card)$/i,'MKS $1')"
  assert s.count(b)==1
  s=s.replace(b,"on this (?:creature|card)\\.?$/i,'MKS $1')")
  open(p,'w',encoding='utf-8').write(s); print('O146c ok')
