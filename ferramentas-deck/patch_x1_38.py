#!/usr/bin/env python3
"""Lote de 02/12/2026 (7) do Claude do Deck no X1 (grimorio-arena). Achado pelo teste novo "efeito por carta"
(ferramentas/anexos: cada aura/equipamento/saga dos 4 decks do Edigar jogada frase por frase na mesa).
L1: estática que dá habilidade/gatilho (AddAbility/AddTrigger) era ignorada calada quando tinha AddSVar, SetPower,
    AddType... (Burning Anger, Withercrown). Agora vale, e AddTrigger também vira gatilho da criatura (ani.gan.T):
    o texto entra no xInfo da criatura e o script do Forge resolve com a criatura como fonte.
L2: gatilho "Whenever this creature deals combat damage, ..." (sem "to a player") dispara com qualquer dano de
    combate (Ceremonial Knife). Gatilho dado pelo equipamento não dispara 2x (texto igual = um só).
L3: custo de equipar por tipo ("Equip legendary creature {1}" + "Equip {3}", Brotherhood Regalia): antes cobrava {1}
    de qualquer criatura. Agora o custo é escolhido depois do alvo.
L4: ward dado por equipamento/aura ("Equipped creature has ward {2}").
L5: venenoso N (próprio ou dado por aura: Snake Cult Initiation) dá N de veneno no dano de combate ao jogador.
L6: "has base power N" (Withercrown) e "base power and toughness N/M" dados por aura/equipamento.
L7: gatilho com custo "Draw<N/You>" (Mask of Memory: "you may draw two cards. If you do, discard a card"): antes só
    descartava. Agora pergunta se compra; se não comprar, não descarta.
L8: gatilho com "ABILITY" + Charm (Pip-Boy 3000) não achava o script e escolhia 2 modos num "choose one".
L9: habilidade ganha por Animate (Urza's Saga cap. II) ao resolver repetia o "ganha" em vez de criar o Construct.
L10: filtro ManaCost0/ManaCost1 (Urza's Saga cap. III) não existia: a busca nunca achava nada.
L11: gatilho de dano de combate de criatura que morreu no mesmo combate (Ceremonial Knife bloqueada) ainda dispara:
     texto e anexos são lidos antes das mortes. Gatilho dado igual (só muda o lembrete entre parênteses) não repete.
L12: bot num "choose one" marcava todos os modos bons (Pip-Boy fazia 2 modos). Agora no máximo o número pedido.
L13: tipo dado por equipamento/aura ("is an Assassin in addition to its other types") vale no fgTem.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_38.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_37.py."""
import sys

HELP = r'''/*L4 L5 L6 ajudantes dos anexos*/
function xAnxTx(c){const o=[];try{for(const [a] of xAnx(c.k))o.push(xNorm(xInfo(a).tx||'',a.n));}catch(e){}return o;}
function xWardI(c){const i=xInfo(c);if(i.ward||i.wardv)return i;for(const t of xAnxTx(c)){const m=t.match(/(?:Equipped|Enchanted) creature (?:gets [^\n]*? and )?has [^\n"]*?\bward ((?:\{[^}]+\})+)/i);if(m)return Object.assign({},i,{ward:m[1]});}return i;}
function xPoisA(c){let n=0;const m=String(xInfo(c).tx||'').match(/^Poisonous (\d+)/im);if(m)n+=+m[1];for(const t of xAnxTx(c)){const q=t.match(/(?:Equipped|Enchanted) creature [^\n"]*?\bpoisonous (\d+)/i);if(q)n+=+q[1];}return n;}
function xBaseA(c){let r=null;for(const t of xAnxTx(c)){let m=t.match(/(?:Equipped|Enchanted) creature (?:has|gets) base power and toughness (\d+)\/(\d+)/i);if(m){r={p:+m[1],t:+m[2]};continue;}m=t.match(/(?:Equipped|Enchanted) creature has base power (\d+)(?: and toughness (\d+))?/i);if(m)r=Object.assign(r||{},{p:+m[1]},m[2]!=null?{t:+m[2]}:{});}return r;}
'''

EQUIPA0 = "const cs=xCusto(i.eq),r=xPaga(e,cs,0);if(!r.ok)return xAv(`Falta mana pra equipar: ${r.falta.join(', ')}.`);"
EQUIPA1 = ("/*L3 custo por alvo*/const cuDe=t=>{if(cuE||!(i.eqV||[]).length||!t)return i.eq;const v=i.eqV.find(v=>{try{return xFiltro(v.f.replace(/\\bcreature\\b/i,'').trim(),t);}catch(er){return false;}});return v?v.cu:i.eq;};"
           "if(![...new Set(l.map(x=>cuDe(x.c)))].some(cu=>xPaga(e,xCusto(cu),0).ok))return xAv(`Falta mana pra equipar (${[...new Set(l.map(x=>cuDe(x.c)))].join(' ou ')}).`);"
           "let r={ok:1},cs=null;")
# depois da escolha: recalcula o custo pro alvo escolhido
EQ_ESC0 = "if(!a||!e.campo.includes(c))return;const pg=xAplica(e,r);c.an=a;"
EQ_ESC1 = "if(!a||!e.campo.includes(c))return;/*L3b*/const cuA=cuDe(xAchaK(a));i.eq=cuA;r=xPaga(e,xCusto(cuA),0);if(!r.ok)return xAv(`Falta mana pra equipar (${cuA}): ${r.falta.join(', ')}.`);const pg=xAplica(e,r);c.an=a;"

P = [
 ('/*L4 L5 L6 ajudantes', 'function xDano(){', HELP, 'antes'),
 # L1 ganha: AddTrigger + campos extras
 ("/*L1 ganha*/", "function xGanStD(z){const ks=String(z.d.AddAbility).split('&').map(x=>x.trim()).filter(Boolean),key=z.q.n+'|'+ks.join('&');",
  "function xGanStD(z){/*L1 ganha*/const ks=(z.d.AddAbility?String(z.d.AddAbility).split('&'):[]).map(x=>x.trim()).filter(Boolean),key=z.q.n+'|'+ks.join('&')+'|T:'+(z.d.AddTrigger||'');", 'troca'),
 ("/*L1b*/", "  let g=null;if(ok){const vs={},fila=[...A];",
  "  /*L1b*/const TT=[];for(const nm of String(z.d.AddTrigger||'').split('&').map(x=>x.trim()).filter(Boolean)){const l=sv[nm];if(!l)continue;TT.push(l);const td=(fgPP(l).d||{}).TriggerDescription;if(td)tx.push(String(td).replace(/ORIGINALHOST/g,z.q.n));}if(!A.length&&!MN.length&&!TT.length)ok=false;\n  let g=null;if(ok){const vs={},fila=[...A,...TT];", 'troca'),
 ("T:TT,A,sv:vs/*L1c*/", "tx:tx.join('\\n'),T:[],A,sv:vs,mn:[...new Set(MN)]};}XGS.set(key,g);return g;}",
  "tx:tx.join('\\n'),T:TT,A,sv:vs/*L1c*/,src:TT.length?[z.q.n]:[],mn:[...new Set(MN)]};}XGS.set(key,g);return g;}", 'troca'),
 ("/*L1d*/", "const L=fgEst('Continuous',['Affected','AffectedDefined','AddAbility','AddPower','AddToughness','AddKeyword'])",
  "const L=fgEst('Continuous',['Affected','AffectedDefined','AddAbility','AddPower','AddToughness','AddKeyword',/*L1d*/'AddTrigger','AddSVar','SetPower','SetToughness','AddType','RemoveType','Description','AddHiddenKeyword'])", 'troca'),
 ("(z.d.AddAbility||z.d.AddTrigger)/*L1e*/", ".filter(z=>z.d.AddAbility&&(z.d.Affected||", ".filter(z=>(z.d.AddAbility||z.d.AddTrigger)/*L1e*/&&(z.d.Affected||", 'troca'),
 ("T:gs.flatMap(x=>x.T||[])/*L1f*/", "{id:gs.map(x=>x.id).join('+'),tx:gs.map(x=>x.tx).join('\\n'),T:[],", "{id:gs.map(x=>x.id).join('+'),tx:gs.map(x=>x.tx).join('\\n'),T:gs.flatMap(x=>x.T||[])/*L1f*/,src:gs.flatMap(x=>x.src||[]),", 'troca'),
 # L2 gatilho de dano de combate sem "to a player" + sem repetir
 ("/*L2a*/", "/(?:Whenever this (?:card|creature) deals|and whenever (?:it|this card) deals) combat damage to a player( or (?:a )?planeswalker)?, ([^\\n]+)/i);if(m)cs.push([m[1],m[2],'dano de combate']);}",
  "/(?:Whenever this (?:card|creature) deals|and whenever (?:it|this card) deals) combat damage( to a player(?: or (?:a )?planeswalker)?)?, ([^\\n]+)/i);/*L2a*/if(m)cs.push([m[1]?(/planeswalker/i.test(m[1])?1:0):2,m[2],'dano de combate']);}", 'troca'),
 ("/*L2b*/", "/(?:Equipped|Enchanted) creature [^\\n]*?\"Whenever this creature deals combat damage to a player( or (?:a )?planeswalker)?, ([^\"\\n]+)\"/gi))cs.push([m[1],m[2],a.c.n+' ('+q.n+')']);",
  "/(?:Equipped|Enchanted) creature [^\\n]*?\"Whenever this creature deals combat damage( to a player(?: or (?:a )?planeswalker)?)?, ([^\"\\n]+)\"/gi))/*L2b*/if(!cs.some(x=>x[1].trim()===m[2].trim()))cs.push([m[1]?(/planeswalker/i.test(m[1])?1:0):2,m[2],a.c.n+' ('+q.n+')']);", 'troca'),
 ("/*L2c*/", "for(const [pw,tx,nm] of cs){const n=(a.hp||0)+(pw?(a.hpw||0):0);if(n>0)",
  "for(const [pw,tx,nm] of cs){/*L2c*/const n=pw===2?((a.hp||0)+(a.hpw||0)||(a.deuCb?1:0)):(a.hp||0)+(pw?(a.hpw||0):0);if(n>0)", 'troca'),
 ("if(a.hp||a.hpw||a.deuCb){/*L2d*/", "/*K3 gatilho dado*/for(const a of A)if(a.hp||a.hpw){", "/*K3 gatilho dado*/for(const a of A)if(a.hp||a.hpw||a.deuCb){/*L2d*/", 'troca'),
 # L3 equipar por tipo
 ("o.eqV=", "const em=tx.match(/\\bEquip(?:\\s+[a-z ]+?)?\\s*((?:\\{[^}]+\\})+)/);o.eq=em?em[1]:(o.equip?'{0}':'');",
  "const em=tx.match(/^Equip\\s*((?:\\{[^}]+\\})+)/m)||tx.match(/\\bEquip(?:\\s+[a-z ]+?)?\\s*((?:\\{[^}]+\\})+)/);o.eq=em?em[1]:(o.equip?'{0}':'');o.eqV=[...tx.matchAll(/^Equip ([a-z][a-z ]*?) ((?:\\{[^}]+\\})+)/gm)].map(m=>({f:m[1],cu:m[2]}));", 'troca'),
 ("/*L3 custo por alvo*/", EQUIPA0, EQUIPA1, 'troca'),
 ("/*L3b*/", EQ_ESC0, EQ_ESC1, 'troca'),
 # L4 ward
 ("const i=xWardI(c);/*L4*/", "const i=xInfo(c);if(!i.ward&&!i.wardv)continue;", "const i=xWardI(c);/*L4*/if(!i.ward&&!i.wardv)continue;", 'troca'),
 # L5 venenoso
 ("+xPoisA(c)/*L5*/", "tox:(ii.toxic||0)+(c.toxT||0)", "tox:(ii.toxic||0)+(c.toxT||0)+xPoisA(c)/*L5*/", 'troca'),
 # L6 poder base
 ("/*L6 base*/", "let p=(c.ptF?c.ptF[0]:c.ani&&c.ani.p!=null?c.ani.p:(se&&se.sp!=null?se.sp:i.p))",
  "/*L6 base*/const bA=c.ptF?null:xBaseA(c);let p=(c.ptF?c.ptF[0]:bA&&bA.p!=null?bA.p:c.ani&&c.ani.p!=null?c.ani.p:(se&&se.sp!=null?se.sp:i.p))", 'troca'),
 ("bA&&bA.t!=null?bA.t:/*L6t*/", "t=(c.ptF?c.ptF[1]:c.ani&&c.ani.t!=null?c.ani.t:(se&&se.st!=null?se.st:i.t))",
  "t=(c.ptF?c.ptF[1]:bA&&bA.t!=null?bA.t:/*L6t*/c.ani&&c.ani.t!=null?c.ani.t:(se&&se.st!=null?se.st:i.t))", 'troca'),
 # L7 Draw<N/You> como custo de gatilho
 ("/*L7 compra custo*/", "if(M.length){const ctx={eu:xUid(),src:k||'',sv:s.sv||{}};X.__ctxTV=ctx;return M.flatMap(p=>fgTrigVida(p,fgCadeia(p.d,p.api,ctx)));}",
  "if(M.length){const ctx={eu:xUid(),src:k||'',sv:s.sv||{}};X.__ctxTV=ctx;return M.flatMap(p=>{const r=fgTrigVida(p,fgCadeia(p.d,p.api,ctx));/*L7 compra custo*/const dm=String(p.d.Cost||'').match(/^Draw<(\\d+)\\/You>$/);if(dm&&Array.isArray(r)&&!r.some(o=>o.op==='nao'))return [{op:'compra',n:+dm[1],quem:'eu',opq:1},...r.map(o=>Object.assign({},o,{seOpq:1}))];return r;});}", 'troca'),
 ("/*L7b*/", "if(s.opq&&!XBOT){const tx={sacrEu:", "/*L7b*/if(s.seOpq&&X.__naoOpq===it.id){feito.push('não comprou, não descarta');continue;}if(s.opq&&!XBOT){const tx={sacrEu:", 'troca'),
 ("X.__naoOpq=it.id;/*L7c*/", "feito.push('escolheu não '+tx);continue;}}", "X.__naoOpq=it.id;/*L7c*/feito.push('escolheu não '+tx);continue;}}", 'troca'),
 # L8 ABILITY/Charm no gatilho + L9 habilidades dadas por Animate viram partes
 ("/*L8 L9*/", "desc:(p.d.TriggerDescription||'')+' '+fgDescr(q.d,s.sv)});}return o;}",
  "desc:/*L8 L9*/(q.api==='Charm'?String(p.d.TriggerDescription||'').replace(/,?\\s*ABILITY\\s*$/,', choose one —')+' '+(q.d.Choices||'').split(',').map(x=>fgDescr(fgPP((s.sv||{})[x.trim()]||'').d,s.sv)).join(' '):(p.d.TriggerDescription||'')+' '+fgDescr(q.d,s.sv))});}\n  for(const p of o.slice())for(const ab of String((p.d||{}).Abilities||'').split(',').map(x=>x.trim()).filter(Boolean)){const q=fgPP((s.sv||{})[ab]||'');if(q.api&&q.api!=='Mana')o.push({tipo:'AB',d:q.d,api:q.api,desc:fgDescr(q.d,s.sv),sub:1});}return o;}", 'troca'),
 ("/*L9b*/", "let M=P.filter(p=>t.includes(p.nd));", "let M=P.filter(p=>t.includes(p.nd));/*L9b*/M=M.filter(p=>!p.sub||!M.some(q=>q!==p&&!q.sub&&q.nd.includes(p.nd)));", 'troca'),
 # L10 ManaCostN
 ("/*L10*/", "if(p==='Equipped')return fgTodos().some(q=>q.an===c.k&&xInfo(q).equip);",
  "/*L10*/{const mc=p.match(/^ManaCost(\\d+)$/);if(mc)return String(xInfo(c).custo||'').replace(/\\s/g,'')==='{'+mc[1]+'}';}if(p==='Equipped')return fgTodos().some(q=>q.an===c.k&&xInfo(q).equip);", 'troca'),
 # L11 foto do texto antes das mortes do combate (gatilho de quem morreu no combate ainda dispara)
 ("/*L11 foto*/", "for(const a of A){if(a.morto)a.c.__atk=1;", "/*L11 foto*/for(const a of A){try{a.txS=xNorm(xInfo(a.c).tx,a.c.n);a.ganS=(a.c.ani&&a.c.ani.gan&&a.c.ani.gan.src)||[];a.anxS=fgTodos().filter(q=>q.an===a.c.k&&q!==a.c).map(q=>{xGanTrg(q);return [q,xNorm(xInfo(q).tx,q.n)];});}catch(er){}}\n  for(const a of A){if(a.morto)a.c.__atk=1;", 'troca'),
 ("(a.txS||xNorm(xInfo(a.c).tx,a.c.n))/*L11b*/", "if(a.hp||a.hpw||a.deuCb){/*L2d*/const cs=[];{const m=xNorm(xInfo(a.c).tx,a.c.n).match(", "if(a.hp||a.hpw||a.deuCb){/*L2d*/const cs=[];{const m=(a.txS||xNorm(xInfo(a.c).tx,a.c.n))/*L11b*/.match(", 'troca'),
 ("/*L11c*/", "for(const q of fgTodos())if(q.an===a.c.k&&q!==a.c)for(const m of (xGanTrg(q),xNorm(xInfo(q).tx,q.n)).matchAll(", "/*L11c*/for(const [q,qtx] of (a.anxS||fgTodos().filter(q=>q.an===a.c.k&&q!==a.c).map(q=>[q,(xGanTrg(q),xNorm(xInfo(q).tx,q.n))])))for(const m of qtx.matchAll(", 'troca'),
 ("/*L11d*/", "if(!cs.some(x=>x[1].trim()===m[2].trim()))", "/*L11d*/if(!(a.ganS||[]).includes(q.n)&&!cs.some(x=>{const nz=y=>String(y).replace(/\\([^)]*\\)/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');return nz(x[1])===nz(m[2]);}))", 'troca'),
 # L12 bot: "escolha um" marcava todos os modos bons
 ("/*L12*/", "slice(0,Math.max(mn,it.filter(o=>o.on).length)));", "slice(0,/*L12*/Math.min(mx,Math.max(mn,it.filter(o=>o.on).length))));", 'troca'),
 # L13 tipo dado por anexo ("is an Assassin in addition to its other types": Brotherhood Regalia)
 ("+xTipoA(c)/*L13*/", "return new RegExp('\\\\b'+w+'\\\\b').test((i.tipo||'')+(c.tok?' '+c.n:''));}", "return new RegExp('\\\\b'+w+'\\\\b').test((i.tipo||'')+(c.tok?' '+c.n:'')+xTipoA(c)/*L13*/);}", 'troca'),
 ("function xTipoA(", "function xWardI(c){", "function xTipoA(c){let r='';for(const t of xAnxTx(c)){const m=t.match(/(?:Equipped|Enchanted) creature [^\\n\"]*?\\bis an? ([A-Z][a-z]+(?: [A-Z][a-z]+)*) in addition to its other types/);if(m)r+=' '+m[1];}return r;}\n", 'antes'),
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
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:70])
    if x: sys.exit(1)
