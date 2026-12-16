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
p.write_text(s)
