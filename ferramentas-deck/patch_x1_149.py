#!/usr/bin/env python3
"""Lote 149. X149a: 'Whenever this creature or another X enters' dispara também quando ela mesma entra (Markov Enforcer).
X149b: Exotic Orchard dá só as cores que os terrenos do oponente produzem."""
import sys,pathlib
p=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parent.parent/'index.html';s=p.read_text()
def r(a,b,n=1):
    global s
    k=s.count(a)
    if k!=n:sys.exit(f'achou {k}x: {a[:80]}')
    s=s.replace(a,b)
r("function xEntrou(c){if(!X.eu.campo.includes(c))return;xCandle(c,'entrou');","function xEntrou(c){if(!X.eu.campo.includes(c))return;xCandle(c,'entrou');/*X149a ela mesma ou outra*/{const mo=xNormC(c).match(/^Whenever this (?:creature|permanent|artifact|enchantment) or another [^\\n,]*? enters(?: the battlefield)?, ([^\\n]+)$/im);if(mo)setTimeout(()=>{if(X.eu.campo.includes(c))xGatTx(c,mo[1],'entrou',Object.assign({},xTc(c)||{},{tk:c.k}));},200);}")
r("function xManaC(c){const i=xInfo(c);","/*X149b Exotic Orchard*/function xManaOrch(c){const L=[];for(const [cp] of xOpCampos())for(const q of cp){if(!xInfo(q).land||/any colou?r that a land an opponent controls could produce/i.test(xInfo(q).tx||''))continue;for(const m of (xManaC(q)||[]))for(const k of String(m))if('WUBRG'.includes(k)&&!L.includes(k))L.push(k);}return L.length?L:null;}function xManaC(c){const i=xInfo(c);if(i.land&&/^\\{T\\}: Add one mana of any colou?r that a land an opponent controls could produce\\.?$/im.test(i.tx||''))return xManaOrch(c);")
r("function xFontF(c){const m=String(xInfo(c).tx||'').match(","function xFontF(c){/*X149c Cabal Coffers: {N},{T}: Add {B} for each Swamp*/{const q=String(xInfo(c).tx||'').match(/^\\{(\\d+)\\}, \\{T\\}: Add \\{([WUBRGC])\\} for each (Plains|Island|Swamp|Mountain|Forest) you control\\.?\\s*$/m);if(q){const dn=[X.eu,...Object.values(X.ops||{})].find(p=>p&&(p.campo||[]).includes(c))||X.eu;const k=dn.campo.filter(z=>new RegExp('\\\\b'+q[3]+'\\\\b').test(String(xInfo(z).tipo||''))).length;return k?{n:+q[1],s:q[2].repeat(k)}:null;}}const m=String(xInfo(c).tx||'').match(")
r("if(!mn&&!i.cri){const fl=xFontF(c);","if((!mn||/^\\{\\d+\\}, \\{T\\}: Add \\{[WUBRGC]\\} for each /m.test(i.tx||''))&&!i.cri){const fl=xFontF(c);if(!fl&&mn&&/ for each (?:Plains|Island|Swamp|Mountain|Forest) you control/.test(i.tx||''))continue;")
r("/* F25 se tiver vida */{","/*X149d se controlar N ou mais*/{const ic=String(m).match(/^if you control (\\w+) or more (artifacts|creatures|lands|enchantments), /i);if(ic&&X.eu){const n=+ic[1]||xN(ic[1])||0,tp={artifacts:'art',creatures:'cri',lands:'land',enchantments:'enc'}[ic[2].toLowerCase()];const v=X.eu.campo.filter(z=>{const f=xInfo(z);return tp==='cri'?(f.cri||xCri(z)):tp==='enc'?/Enchantment/.test(f.tipo||''):!!f[tp]||(tp==='art'&&/Artifact/.test(f.tipo||''));}).length;if(v<n){xLog(`${c.n}: você controla ${v} (precisa de ${n}) — não disparou`);return;}}}/* F25 se tiver vida */{")
p.write_text(s)
