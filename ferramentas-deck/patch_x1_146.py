#!/usr/bin/env python3
"""Lote 146: 3 bugs do motor.
X146a descarte filtrado por tipo (Surly Badgersaur) + vários gatilhos de descarte na mesma carta
X146b custo opcional PayLife<N> em gatilho (Zhentarim Bandit)
X146c modal "that hasn't been chosen this turn" (Monument to Endurance)"""
import sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'index.html';s=p.read_text()
def r(a,b):
    global s
    n=s.count(a)
    if n!=1:sys.exit(f'achou {n}x: {a[:80]}')
    s=s.replace(a,b)
# X146a
r("""const m=xNormC(c).match(/Whenever you discard (a|one or more) cards?, ([^\\n]+)/i);if(m){/*Q4*/const DD=X.eu.cem.slice(-q);for(let j=0;j<(m[1]==='a'?q:1);j++)xGatTx(c,m[2],'descarte',m[1]==='a'&&DD[j]?{tk:DD[j].k}:undefined);}""",
"""/*X146a*/for(const m of xNormC(c).matchAll(/Whenever you discard (a|an|one or more) ((?:non)?[a-z]+(?:, (?:non)?[a-z]+)* )?cards?, ([^\\n]+)/gi)){const f=(m[2]||'').trim().toLowerCase(),DD=X.eu.cem.slice(-q),L=f?DD.filter(d=>{const tp=String(xInfo(d).tipo||'').toLowerCase();return f.split(/,\\s*/).every(w=>w.startsWith('non')?!tp.includes(w.slice(3)):tp.includes(w));}):DD,um=/^one or more$/i.test(m[1]);for(let j=0;j<(um?(L.length?1:0):L.length);j++)xGatTx(c,m[3],'descarte',!um&&L[j]?{tk:L[j].k}:undefined);}""")
# X146b
r("""function fgCustoK(uc,ctx){uc=String(uc||'').trim();let m;""","""function fgCustoK(uc,ctx){uc=String(uc||'').trim();let m;/*X146b*/if(m=uc.match(/^PayLife<(\\d+)>$/))return {t:'vida',n:+m[1]};""")
r("""C=(K.t==='descR'||K.t==='mill'||K.t==='energia')?[]""","""C=(K.t==='descR'||K.t==='mill'||K.t==='energia'||K.t==='vida')?[]""")
r("""const pode=K.t==='energia'?""","""const pode=K.t==='vida'?e.vida>=K.n:K.t==='energia'?""")
r("""mill:'moer',energia:'pagar energia:'}[K.t]""","""mill:'moer',energia:'pagar energia:',vida:'pagar vida:'}[K.t]""")
r("""if(quer){if(K.t==='mill'){""","""if(quer){if(K.t==='vida'){e.vida-=K.n;}else if(K.t==='mill'){""")
# X146c
r("""(?: that hasn't been chosen)?(?: at random)?""","""(?: that hasn't been chosen(?: this turn)?)?(?: at random)?""")
r("""L.push({op:'modal',n:qt[1],min:qt[0],""","""L.push({op:'modal',nr:/hasn't been chosen this turn/.test(mm[0].slice(0,60))?1:0,n:qt[1],min:qt[0],""")
r("""  if(XBOT&&!it.some(o=>o.on))it.forEach(""","""  /*X146c*/const TT=xTT(),usd=md.nr?((TT.mdU=TT.mdU||{})[nome]=TT.mdU[nome]||[]):null;if(usd){for(let q=it.length-1;q>=0;q--)if(usd.includes(+it[q].k))it.splice(q,1);if(!it.length){xLog(`${nome}: todos os modos já foram escolhidos neste turno`);return [];}}
  if(XBOT&&!it.some(o=>o.on))it.forEach(""")
r("""X.modosUlt=v&&v.map(Number).sort((a,b)=>a-b);return X.modosUlt;}""","""X.modosUlt=v&&v.map(Number).sort((a,b)=>a-b);if(usd&&X.modosUlt)usd.push(...X.modosUlt);return X.modosUlt;}""")
p.write_text(s)

