#!/usr/bin/env python3
"""Lote 63 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MG1: ChangeZone Graveyard -> Battlefield GainControl com ValidTgts Creature.OppOwn/OppCtrl (até 1 ou um por oponente): op roubaCem.
MG2: roubaCem escolhe nos cemitérios dos oponentes (xMarca; bot pega a de maior valor de mana), traz pro seu campo e lembra (RememberChanged) pros subs
(Puppeteer Clique: ímpeto + exila no fim; Sepulchral Primordial).
Reaplicável. Uso: python3 -I patch_x1_63.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_62.py."""
import sys
P = [
 ("/*MG1*/", "og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&d.RememberChanged&&(d.Defined==='Enchanted'", "og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&/^Creature\\.Opp(Own|Ctrl)$/.test(d.ValidTgts||'')&&!d.Defined&&(!d.TargetMax||d.TargetMax==='1'||String((ctx.sv||{})[d.TargetMax]||'').trim()==='PlayerCountOpponents$Amount'))return [{op:'roubaCem',n:d.TargetMax&&d.TargetMax!=='1'?Math.max(1,Object.keys(X.ops||{}).length):1,opc:d.TargetMin==='0'?1:0,lemb:d.RememberChanged?1:0}];/*MG1*/if(og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&d.RememberChanged&&(d.Defined==='Enchanted'"),
 ("/*MG2*/", "case 'reanima':{", "case 'roubaCem':{const L=[];for(const [u,o] of Object.entries(X.ops||{}))for(const c of (o.cem||[]))if(xInfo(c).cri)L.push({c,lado:'Cemitério de '+xNomeU(u),u});if(!L.length){feito.push('nenhuma criatura no cemitério do oponente');break;}\n        const pega=ks=>{const sel=[];for(const k of ks){const x=L.find(q=>q.c.k===k);if(!x)continue;const c=JSON.parse(JSON.stringify(x.c));c.dono0=x.u;xEvia({op:'cemTira',k:x.c.k,z:'campo',nm:it.nm,para:x.u});c.tap=0;c.sk=1;c.vCem=(X.sala||{}).turno||0;e.campo.push(c);sel.push(c);xLog(`${it.nm}: ${c.n} veio do ${x.lado.toLowerCase()} pro seu campo`);setTimeout(()=>xEntrou(c),450);}return sel;};\n        if(XBOT||(L.length<=s.n&&!s.opc)){const ks=L.slice().sort((a,b)=>xMVc(b.c)-xMVc(a.c)).slice(0,s.n).map(x=>x.c.k),sel=pega(ks);if(s.lemb)it.lemb=[...(it.lemb||[]),...sel];feito.push(`pegou ${sel.map(c=>c.n).join(', ')} do cemitério do oponente`);xVarre();break;}\n        {const res=st.slice(si+1),al2=(it.al||[]).slice(j);setTimeout(async()=>{const v=await xMarca(`${it.nm}: quais criaturas vêm pro seu campo? (até ${s.n})`,L.map(x=>({k:x.c.k,c:x.c,rot:x.c.n+' ('+x.lado+')'})),s.opc?0:1,s.n);const sel=pega(v||[]);const it2=Object.assign({},it,{al:al2});if(s.lemb)it2.lemb=[...(it.lemb||[]),...sel];if(res.length)xFazDepois(res,it2);else{xVarre();xSobe();xPintaEu();}},200);return rest;}}/*MG2*/\n      case 'reanima':{"),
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
