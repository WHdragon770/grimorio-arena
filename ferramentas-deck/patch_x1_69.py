#!/usr/bin/env python3
"""Lote 69 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MM1: Incubate (Amount, Times): op incubar.
MM2: incubar cria ficha Incubadora (artefato, não criatura) com N marcadores +1/+1, Times vezes.
MM3-MM4: botão da Incubadora: pagar {2} e transformar em Phyrexiano 0/0 artefato criatura com os marcadores (Glistening Dawn, Brimaz Blight...).
Reaplicável. Uso: python3 -I patch_x1_69.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_68.py."""
import sys
P = [
 ("/*MM1*/", "/*MJ1*/if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)", "/*MJ1*/if(api==='Incubate')return [{op:'incubar',n:d.Amount||'1',x:/^\\d+$/.test(d.Times||'')?+d.Times:1}];/*MM1*/if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)"),
 ("/*MM2*/", "case 'topoEsc':{", "case 'incubar':{const q=s.x||1;for(let j=0;j<q;j++){xFicha('Incubadora',null,null,[],1,0,1,1);const c=e.campo[e.campo.length-1];if(c&&c.n==='Incubadora')c.cnt=(c.cnt||0)+Math.max(0,n);}xLog(`${it.nm}: ${q>1?q+' Incubadoras':'Incubadora'} com ${n} marcador(es) +1/+1`);feito.push(`incubou ${n}${q>1?' '+q+' vezes':''}`);break;}/*MM2*/\n      case 'topoEsc':{"),
 ("/*MM3*/", "if(c.tok&&c.n==='Comida')o.push(", "if(c.tok&&c.n==='Incubadora'&&c.p==null)o.push(['incub','🧬 Pagar '+SV('2')+': transformar em Phyrexiano (artefato criatura 0/0)']);/*MM3*/if(c.tok&&c.n==='Comida')o.push("),
 ("/*MM4*/", "else if(op==='pista'||op==='comida'){", "else if(op==='incub'){const r=xPaga(e,xCusto('{2}'),0);if(!r.ok)return xAv('Falta mana: '+r.falta.join(', '));const pg=xAplica(e,r);c.n='Phyrexiano';c.p=0;c.t=0;c.art=1;c.img='';xTokImg('Phyrexiano',0,0).then(u=>{if(u&&!c.img){c.img=u;xSobe();xPintaEu();}});xLog(`transformou a Incubadora em Phyrexiano ${c.cnt||0}/${c.cnt||0} · ${pg||'pagou com a mana solta'}`);}/*MM4*/\n  else if(op==='pista'||op==='comida'){"),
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
