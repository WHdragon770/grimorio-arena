#!/usr/bin/env python3
"""Oráculo (lote 139): habilidade ativada "{custo}: efeito" (ativa e confere), "this creature or another creature dies", "target player loses N life"."""
P="anexos/casos_oraculo.js"; s=open(P,encoding="utf-8").read()
R=[
("  /*O138*/[/^proliferate$/i,",
 "  /*O139*/[new RegExp(`^target (?:player|opponent) loses ${W} life$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],\n  /*O138*/[/^proliferate$/i,"),
("const md=x.match(/^When (?:this creature|this card) dies, (.+)$/i);",
 "const md=x.match(/^When(?:ever)? (?:this creature|this card)(?: or another creature)? dies, (.+)$/i);"),
("if(rs.length&&rs.every(Boolean)&&!rs.some(r=>r.hostil)){cmb.push(...rs.map(r=>Object.assign(r,{morre:1})));continue;}}}",
 "if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{morre:1})));continue;}}}/*O139 ativada*/{const ma=x.match(/^((?:\\{[^}]+\\}|, )+): (.+?)(?:\\.? Activate only as a sorcery)?\\.?$/);if(ma&&!/\\bAdd\\b/.test(ma[2])){const fs=fatia(ma[2]);const rs=fs.map(f=>{const r=REG.find(([re])=>re.test(f));return r&&!VAGO.test(f)?r[1](f.match(r[0])):null;});const ja=(L||[]).slice(0,(L||[]).indexOf(x)).filter(y=>/^(?:\\{[^}]+\\}|, )+: /.test(y)&&!/:[^\\n]*\\bAdd\\b/.test(y)).length;if(rs.length&&rs.every(Boolean)){cmb.push(...rs.map(r=>Object.assign(r,{atv:1,j:ja})));continue;}}}"),
("nsabe.push(cmb[0].morre?","nsabe.push(cmb[0].atv?'habilidade ativada junto com outro efeito':cmb[0].morre?"),
("if(qc&&ex.some(e=>e.morre)){try{xMorre(qc);}",
 "/*O139 ativa*/{const ea=ex.find(e=>e.atv);if(qc&&ea){qc.sk=0;qc.sick=false;qc.tap=0;for(const k of 'WUBRGC')T.mana(8,k);X.sala.vez=xUid();X.sala.fase=1;X.sala.pilha=[];window.__pick=(t,l)=>ex.some(e=>e.hostil)?(l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0]):(l.find(x=>x.c===g)||l[0]);try{await xAtiva(qc.k,ea.j);}catch(er){LG.push('ERRO ativa '+er.message);}await T.pilha(1200);window.__pick=null;}}\n  if(qc&&ex.some(e=>e.morre)){window.__pick=(t,l)=>l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l[0];try{xMorre(qc);}"),
("morreu=1;await T.pilha(1500);","morreu=1;await T.pilha(1500);window.__pick=null;"),
]
for a,b in R:
    if b in s: print("já"); continue
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(P,"w",encoding="utf-8").write(s); print("ok")
