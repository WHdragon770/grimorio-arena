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
p.write_text(s)
