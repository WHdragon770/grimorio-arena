#!/usr/bin/env python3
"""Lote 74 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MQ1: Discarded$/Exiled$Card(Power|Toughness|ManaCost) leem a carta paga no custo (mesmo it.sc do Sacrificed$).
MQ2: custo Discard<1/Random> (Pyromancy) = descarte aleatório.
MQ3: custo de descarte guarda a carta descartada (Mercurial Chemister, Pyromancy).
MQ4: custo ExileFromGrave guarda a carta exilada (Necropolis, Dread Defiler).
Reaplicável. Uso: python3 -I patch_x1_74.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_73.py."""
import sys
P = [
 ("/*MQ1*/", "if(m=base.match(/^(?:Sacrificed|TriggerRemembered)\\$Card(Power|Toughness|ManaCost|CMC)$/)){if(fgMods(1,mods)==null){fgAv('conta do Forge ainda não lida: '+v);return null;}return {q:/^Sacrificed/.test(base)",
  "/*MQ1*/if(m=base.match(/^(?:Sacrificed|Discarded|Exiled|TriggerRemembered)\\$Card(Power|Toughness|ManaCost|CMC)$/)){if(fgMods(1,mods)==null){fgAv('conta do Forge ainda não lida: '+v);return null;}return {q:/^(Sacrificed|Discarded|Exiled)/.test(base)"),
 ("/*MQ2*/", "o.ex.push({k:'disc',n:+m[1],v:m[2]==='Hand'?'':m[2],tudo:m[2]==='Hand'});",
  "o.ex.push({k:'disc',n:+m[1],v:m[2]==='Hand'?'':m[2]==='Random'?'Card':m[2],tudo:m[2]==='Hand',rnd:m[2]==='Random'/*MQ2*/});"),
 ("/*MQ3*/", "const a=await xEscolhe(`${c.n}: descarte uma carta`,l);if(!a)return false;const ix=e.mao.findIndex(z=>z.k===a);if(ix<0)return false;const y=e.mao.splice(ix,1)[0];e.cem.push(y);",
  "const a=x.rnd?((l[Math.floor(Math.random()*l.length)]||{c:{}}).c.k||''):await xEscolhe(`${c.n}: descarte uma carta`,l);if(!a)return false;const ix=e.mao.findIndex(z=>z.k===a);if(ix<0)return false;const y=e.mao.splice(ix,1)[0];e.cem.push(y);/*MQ3*/c.__sc=Object.assign({p:0,t:0},xTc(y)||{},{mv:xMVc(y)});"),
 ("/*MQ4*/", "const y=e.cem.splice(ix,1)[0];e.exi.push(y);xLog(`exilou ${y.n} do cemitério (custo de ${c.n})`);",
  "const y=e.cem.splice(ix,1)[0];e.exi.push(y);/*MQ4*/c.__sc=Object.assign({p:0,t:0},xTc(y)||{},{mv:xMVc(y)});xLog(`exilou ${y.n} do cemitério (custo de ${c.n})`);"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
