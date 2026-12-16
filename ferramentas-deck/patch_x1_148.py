#!/usr/bin/env python3
"""Lote 148. X148a: 'Artifact creature spells you cast have affinity for artifacts' (Mycosynth Golem) dá afinidade às criaturas artefato."""
import sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'index.html';s=p.read_text()
def r(a,b,n=1):
    global s
    k=s.count(a)
    if k!=n:sys.exit(f'achou {k}x: {a[:80]}')
    s=s.replace(a,b)
r("function xMorre(c){","/*X148a afinidade dada (Mycosynth Golem)*/function xAfnDada(c){const t=String(xInfo(c).tipo||'');if(!/Artifact/.test(t)||!/Creature/.test(t))return null;const e=X.eu;return e&&e.campo.some(q=>!q.fd&&/^Artifact creature spells you cast have affinity for artifacts/im.test(String(xInfo(q).tx||'')))?[0,'artifacts']:null;}function xMorre(c){")
r("const af=i.tx.match(/^Affinity for (artifacts|creatures|enchantments|lands|[A-Z][a-z]+s)/m);","const af=i.tx.match(/^Affinity for (artifacts|creatures|enchantments|lands|[A-Z][a-z]+s)/m)||xAfnDada(c);")
r("const af=String(i.tx||'').match(/^Affinity for (artifacts|creatures|enchantments|lands|[A-Z][a-z]+s)/m);","const af=String(i.tx||'').match(/^Affinity for (artifacts|creatures|enchantments|lands|[A-Z][a-z]+s)/m)||xAfnDada(c);")
# X148b: ChangeZoneAll com RememberChanged lembra as cartas movidas (Wake the Past: elas ganham haste)
r("return [{op:'zonas',og,ds,v,quem,emb:d.Shuffle==='True'||d.RandomOrder==='True'?1:0}];}","return [{op:'zonas',og,ds,v,quem,emb:d.Shuffle==='True'||d.RandomOrder==='True'?1:0,lemb:d.RememberChanged?1:0}];}")
r("if(typeof zn==='number'){it.rem=zn;delete it.lemb;}","if(typeof zn==='number'){it.rem=zn;/*X148b*/if(s.lemb)it.lemb=(X.__znL||[]).slice();else delete it.lemb;}")
r("function xZonas(v){const e=X.eu,ok=c=>{try{return fgValid(c,v.v,{eu:xUid(),src:'',sv:{}});}catch(er){return false;}};let n=0;","function xZonas(v){const e=X.eu,ok=c=>{try{return fgValid(c,v.v,{eu:xUid(),src:'',sv:{}});}catch(er){return false;}};let n=0;X.__znL=[];")
r("else{const L=e[v.og].filter(ok);e[v.og]=e[v.og].filter(c=>!L.includes(c));n=L.length;","else{const L=e[v.og].filter(ok);e[v.og]=e[v.og].filter(c=>!L.includes(c));n=L.length;X.__znL=L.map(c=>c.k);")
# X148c: Candlekeep Sage: comandante criatura entra ou sai = compra 1
r("function xEntrou(c){if(!X.eu.campo.includes(c))return;","function xEntrou(c){if(!X.eu.campo.includes(c))return;xCandle(c,'entrou');")
r("function xMorre(c){","/*X148c Candlekeep Sage*/function xCandle(c,q){const e=X.eu;if(!e||!c||!c.cmd)return;if(!/Creature/.test(String(xInfo(c).tipo||'')))return;if(q==='saiu'){if(c.__cds)return;c.__cds=1;}else c.__cds=0;const n=e.campo.filter(a=>a!==c&&!a.fd&&/Commander creatures you own have \"When this creature enters or leaves the battlefield, draw a card\\.\"/i.test(String(xInfo(a).tx||''))).length;for(let j=0;j<n;j++)setTimeout(()=>xGatTx(c,'draw a card.',q==='saiu'?'comandante saiu do campo':'comandante entrou',{tk:c.k}),360);}function xMorre(c){")
r("/* F15 sai do campo (morre) */{","/* F15 sai do campo (morre) */xCandle(c,'saiu');{")
r("/* F15 sai do campo (exílio/mão/grimório) */{","/* F15 sai do campo (exílio/mão/grimório) */xCandle(c,'saiu');{")
# X148d: "{T}: Add {W} or {B}. Activate only if you control a Swamp" (Tainted Field): sem o tipo, essas cores saem
r("const i=xInfo(c),mn=xManaC(c);if(!mn&&!i.cri){","const i=xInfo(c);let mn=xManaC(c);/*X148d*/{const mc=String(i.tx||'').match(/\\{T\\}: Add ((?:\\{[WUBRG]\\}(?: or )?)+)\\. Activate only if you control an? (Plains|Island|Swamp|Mountain|Forest)\\b/i);if(mn&&mc&&!e.campo.some(q=>new RegExp('\\\\b'+mc[2]+'\\\\b').test(String(xInfo(q).tipo||'')))){const tir=mc[1].match(/[WUBRG]/g)||[];mn=mn.filter(o=>!tir.some(t=>String(o).includes(t)));if(!mn.length)mn=null;}}if(!mn&&!i.cri){")
# X148e: custo SubCounter<X/tipo> (Arcee: "Remove one or more +1/+1 counters"): X escolhido até os marcadores que tem
r("    else if(m=p.match(/^(Add|Sub)Counter<(\\d+)\\/([A-Z0-9]+)(?:\\/[^>]*)?>$/)){","    /*X148e*/else if(m=p.match(/^SubCounter<X\\/([A-Z0-9]+)(?:\\/[^>]*)?>$/)){o.ex.push({k:'mk',n:'X',neg:1,t:m[1]});o.rot.push(`−X marcador ${m[1].toLowerCase()}`);}\n    else if(m=p.match(/^(Add|Sub)Counter<(\\d+)\\/([A-Z0-9]+)(?:\\/[^>]*)?>$/)){")
r("else if(q.k==='exG')mx=Math.min(mx,e.cem.filter(y=>V(y,q.v)).length);}","else if(q.k==='exG')mx=Math.min(mx,e.cem.filter(y=>V(y,q.v)).length);/*X148e*/else if(q.k==='mk'&&q.neg)mx=Math.min(mx,q.t==='P1P1'?(c.cnt||0):((c.mk||{})[FGMK[q.t]||q.t.toLowerCase()]||0));}")
r("for(const x0 of g.cu.ex){const x=x0.n==='X'?Object.assign({},x0,{n:hb.xv||0}):x0;/*U1e*/","for(const x0 of g.cu.ex){const x=x0.n==='X'?Object.assign({},x0,{n:(x0.neg?-1:1)*(hb.xv||0)}):x0;/*U1e*//*X148e neg*/")
# X148e2: com SubCounter<X> o XMin1 só diz X >= 1, não é mana {X}
r("o.ex.push({k:'mk',n:'X',neg:1,t:m[1]});o.rot.push(`−X marcador ${m[1].toLowerCase()}`);}","o.ex.push({k:'mk',n:'X',neg:1,t:m[1]});o.rot.push(`−X marcador ${m[1].toLowerCase()}`);if(/\\bXMin1\\b/.test(String(s))){o.mana=o.mana.replace('{X}','');o.rot=o.rot.filter(z=>z!=='{X} (X ≥ 1)');o.rot.push('(X ≥ 1)');}}")
p.write_text(s)
