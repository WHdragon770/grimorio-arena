#!/usr/bin/env python3
"""Lote de 02/12/2026 (6) do Claude do Deck no X1 (grimorio-arena), print do Edigar: The Reaver Cleaver não funcionava.
K1: 'Equipped creature gets +1/+1 and has trample and "Whenever..."' não dava atropelar (a leitura da palavra-chave
    parava no 'and "'). Agora para também antes de uma habilidade entre aspas.
K2: dano de combate num planeswalker fica anotado no atacante (a.hpw), pra gatilho "to a player or planeswalker".
K3: gatilho de dano de combate DADO por equipamento/aura entre aspas ('Equipped creature has "Whenever this creature
    deals combat damage to a player, ..."'): Reaver Cleaver, Curious Obsession, Sticky Fingers, Power Fist, Sixth Sense,
    Thief's Knife e mais ~14. Antes nunca disparava. Também "to a player or planeswalker" no gatilho da própria criatura.
K4: rótulo "Parada — o efeito não entra na conta" em equipamento/aura que dá poder (o simulador já contava, m.eqB).
K6: o gatilho dado usa o script do Forge do equipamento (AddTrigger): "create that many Treasure tokens" e
    "put that many +1/+1 counters on it" contam o dano, com a criatura como fonte.
K7: habilidade/gatilho dado (FGG) com texto parecido: escolhe o script mais específico ("draw a card" do Combat Research
    não pega mais o "draw a card, then discard a card" do Assassin Gauntlet).
K5: tradução do painel tenta de novo uma vez antes de dizer "Não deu pra traduzir agora".
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_37.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_36.py."""
import sys

SELF0 = "   for(const a of A)if(a.hp){const m=xNorm(xInfo(a.c).tx,a.c.n).match(/(?:Whenever this (?:card|creature) deals|and whenever (?:it|this card) deals) combat damage to a player, ([^\\n]+)/i);if(m)setTimeout(()=>xGatTx(a.c,m[1],'dano de combate',{dano:a.hp,p:xPT(a.c).p,td:'P:'+a.hu}),500);"
SELF1 = r'''   /*K3 gatilho dado*/for(const a of A)if(a.hp||a.hpw){const cs=[];{const m=xNorm(xInfo(a.c).tx,a.c.n).match(/(?:Whenever this (?:card|creature) deals|and whenever (?:it|this card) deals) combat damage to a player( or (?:a )?planeswalker)?, ([^\n]+)/i);if(m)cs.push([m[1],m[2],'dano de combate']);}
    for(const q of fgTodos())if(q.an===a.c.k&&q!==a.c)for(const m of (xGanTrg(q),xNorm(xInfo(q).tx,q.n)).matchAll(/(?:Equipped|Enchanted) creature [^\n]*?"Whenever this creature deals combat damage to a player( or (?:a )?planeswalker)?, ([^"\n]+)"/gi))cs.push([m[1],m[2],a.c.n+' ('+q.n+')']);
    for(const [pw,tx,nm] of cs){const n=(a.hp||0)+(pw?(a.hpw||0):0);if(n>0)setTimeout(()=>xGatTx(a.c,tx,nm,{dano:n,p:xPT(a.c).p,td:'P:'+(a.hu||xDefDe(a.c)||xOutro()),tk:a.c.k,tku:xUid()}),500);}}
   for(const a of A)if(a.hp){'''

BATE = "const bate=(a,r)=>{const al=a.c.alv,u=xDefDe(a.c)||xOutro();if(al&&!String(al).startsWith('P:')&&xDonoK(al)){const g=gp(xDonoK(al));g.pw[al]=(g.pw[al]||0)+r;"
ROT = "  if(m.cri||m.tok||m.uin)return{k:'Ameaça'"
GTRG = r'''/*K6 gatilho dado: script do Forge do equipamento/aura (AddTrigger) fica visível pro fgEfeitos, com a criatura como fonte */
function xGanTrg(q){try{const f=fgDe(q),id='gt|'+q.n;if(!f||FGG.has(id))return;const T=[];for(const l of f.S||[]){const m=String(l).match(/AddTrigger\$ ([\w&, ]+?)(?: \||$)/);if(m)for(const nm of m[1].split(/[&,]/))if(f.sv&&f.sv[nm.trim()])T.push(f.sv[nm.trim()]);}if(T.length)FGG.set(id,{id,T,A:[],sv:f.sv||{}});}catch(e){}}
'''
TRD = "    catch(x){const e=el();if(e)e.innerHTML='<span class=\"fraca\">Não deu pra traduzir agora.</span>';}};"

P = [
 ('| and ")/);/*K1 aspas*/', r'''(?:\.|\n|$| as long| and (?:is|can))/);''', r'''(?:\.|\n|$| as long| and (?:is|can)| and ")/);/*K1 aspas*/''', 'troca'),
 ('/*K2 pw*/', BATE, BATE + '/*K2 pw*/if(r>0)a.hpw=(a.hpw||0)+r;', 'troca'),
 ('/*K3 gatilho dado*/', SELF0, SELF1, 'troca'),
 ('/*K4 equip*/', ROT, "  /*K4 equip*/if(m.eqB&&!m.cri)return{k:'Ameaça',d:`a criatura equipada/encantada ganha +${m.eqB} de poder`};\n", 'antes'),
 ('/*K6 gatilho dado', 'function xDano(){', GTRG, 'antes'),
 ('/*K7 SG*/', 't=nr(tx);if(t.length<5)return null;', "t=nr(tx);if(t.length<5)return null;/*K7 SG*/if(SG.length>1){const lm=s=>{let b=1e9;try{for(const p of fgPartes(s)){const d=nr(p.desc);if(d.length>4&&(t.includes(d)||d.includes(t)))b=Math.min(b,t.includes(d)?0:d.length);}}catch(e){}return b;};const sc=new Map(SG.map(s=>[s,lm(s)]));SG.sort((a,b)=>sc.get(a)-sc.get(b));}", 'troca'),
 ('/*K5 trad*/', TRD, "    catch(x){/*K5 trad*/if(!gg.n){gg.n=1;setTimeout(gg,1500);return;}const e=el();if(e)e.innerHTML='<span class=\"fraca\">Não deu pra traduzir agora.</span>';}};", 'troca'),
]

def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s:
            if modo == 'troca' and anc in s and anc not in novo:
                falhou.append(('SUSPEITA (marca já existe mas a âncora da troca continua): '+marca, s.count(anc)))
            pulados.append(marca); continue
        if s.count(anc) != 1:
            falhou.append((marca, s.count(anc))); continue
        if modo in ('antes', 'depois') and anc.strip() and anc.strip() in novo:
            falhou.append(('TEXTO NOVO REPETE A ÂNCORA (modo '+modo+'): '+marca, 1)); continue
        if modo == 'antes': s = s.replace(anc, novo + anc)
        elif modo == 'depois': s = s.replace(anc, anc + '\n' + novo)
        else: s = s.replace(anc, novo)
        feitos.append(marca)
        if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
    return s, feitos, pulados, falhou

if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m in a: print('  ', m[:90])
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
    if x: sys.exit(1)
