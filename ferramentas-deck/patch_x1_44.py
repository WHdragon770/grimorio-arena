#!/usr/bin/env python3
"""Lote 5 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck. Custos de habilidade que faltavam no fgCusto:
S1: mana híbrida sem barra ("WU", "RW", "GU"...) = {W/U}; "XMin1" = {X}.
S2: Return<1/CARDNAME> (volta esta pra mão), Return<N/Tipo> (devolva N permanentes seus desse tipo),
    ExileFromGrave<N/Tipo> (exile N do seu cemitério), Exile<N/Tipo> (exile N permanentes seus desse tipo).
S3: texto reescrito (kicker, presente, bargain, spree, overload: nf=1) não avisa mais "trecho sem script".
S4: fgHabs cortava o custo até o 1º ":" mesmo dentro do lembrete ("Sacrifice this token: Add one mana...");
    agora o corte não passa de "(" nem de aspas.
S5: kicker pago e o script do Forge já lê Kicked (Condition$ Kicked, Count$Kicked): resolve pelo script com c.kick,
    sem reescrever o texto (Rite of Replication, Colossal Growth, Galadriel's Dismissal, Orim's Chant).
Reaplicável. Uso: python3 -I patch_x1_44.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_43.py."""
import sys
P = [
 ("/*S1*/", "else if(/^[WUBRG]P$/.test(p)){", "/*S1*/else if(/^([WUBRG])(?!\\1)([WUBRG])$/.test(p)){const y='{'+p[0]+'/'+p[1]+'}';o.mana+=y;o.rot.push(y);}else if(p==='XMin1'){o.mana+='{X}';o.rot.push('{X} (X ≥ 1)');}else if(/^[WUBRG]P$/.test(p)){", 'troca'),
 ("/*S2a*/", "else if(m=p.match(/^Exile<1\\/(CARDNAME|NICKNAME)>$/)){o.ex.push({k:'exi'});o.rot.push('exile esta');}", "else if(m=p.match(/^Exile<1\\/(CARDNAME|NICKNAME)>$/)){o.ex.push({k:'exi'});o.rot.push('exile esta');}/*S2a*/else if(m=p.match(/^Return<1\\/(CARDNAME|NICKNAME)>$/)){o.ex.push({k:'volS'});o.rot.push('devolva esta pra mão');}else if(m=p.match(/^Return<(\\d+)\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'volt',n:+m[1],v:m[2]});o.rot.push(`devolva ${m[1]} ${m[3]||m[2]} seu pra mão`);}else if(m=p.match(/^ExileFromGrave<(\\d+)\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'exG',n:+m[1],v:m[2]});o.rot.push(`exile ${m[1]} ${m[3]||m[2]} do seu cemitério`);}else if(m=p.match(/^Exile<(\\d+)\\/([^/>]+)(?:\\/([^>]+))?>$/)){o.ex.push({k:'exP',n:+m[1],v:m[2]});o.rot.push(`exile ${m[1]} ${m[3]||m[2]} seu`);}", 'troca'),
 ("/*S2b*/", "    else if(x.k==='exi'){}}", "    /*S2b*/else if(x.k==='volS'){const ix=e.campo.indexOf(c);if(ix<0)return false;e.campo.splice(ix,1);if(!c.tok)e.mao.push(xReset(c));xLog(`${c.n} voltou pra mão (custo)`);}\n    else if(x.k==='volt'||x.k==='exP'){for(let q=0;q<x.n;q++){const l=e.campo.filter(y=>fgValid(y,x.v,ctx)).map(y=>({c:y,lado:'Seu'}));if(!l.length){xAv(`${c.n}: falta ${x.v} pra pagar o custo`);return false;}let a;if(XBOT){const l2=l.slice().sort((p,r)=>(p.c===c?1:0)-(r.c===c?1:0)||(p.c.tap?0:1)-(r.c.tap?0:1)||xMVc(p.c)-xMVc(r.c));a=l2[0].c.k;}else a=await xEscolhe(`${c.n}: ${x.k==='volt'?'devolva pra mão':'exile'} ${x.v}`,l);if(!a)return false;const y=e.campo.find(z=>z.k===a);if(!y)return false;e.campo.splice(e.campo.indexOf(y),1);if(x.k==='volt'){if(!y.tok)e.mao.push(xReset(y));xLog(`devolveu ${y.n} pra mão (custo de ${c.n})`);}else{if(!y.tok)e.exi.push(xReset(y));xLog(`exilou ${y.n} (custo de ${c.n})`);}}}\n    else if(x.k==='exG'){for(let q=0;q<x.n;q++){const l=e.cem.filter(y=>fgValid(y,x.v,ctx)).map(y=>({c:y,lado:'Cemitério'}));if(!l.length){xAv(`${c.n}: falta ${x.v} no cemitério pra pagar o custo`);return false;}const a=XBOT?l[0].c.k:await xEscolhe(`${c.n}: exile do cemitério (${q+1}/${x.n})`,l);if(!a)return false;const ix=e.cem.findIndex(z=>z.k===a);if(ix<0)return false;const y=e.cem.splice(ix,1)[0];e.exi.push(y);xLog(`exilou ${y.n} do cemitério (custo de ${c.n})`);}}\n    else if(x.k==='exi'){}}", 'troca'),
 ("/*S3*/", "/*Q3*/&&!/^(Kicker", "/*Q3*/&&/*S3*/!nf&&!/^(Kicker", 'troca'),
 ("/*S4*/", ".replace(/^.*?:\\s*/,m=>/[{}]|Sacrifice|Discard|Pay|Tap|Remove|Exile/i.test(m)?'':m)", ".replace(/^[^(\":]*?:\\s*/,/*S4*/m=>/[{}]|Sacrifice|Discard|Pay|Tap|Remove|Exile/i.test(m)?'':m)", 'troca'),
 ("/*S5a*/", "let tk=kc?xKick(i.tx,kick):i.tx;", "/*S5a*/const kF=kc&&/Kicked/.test(JSON.stringify(FG.get(fgN(c.n))||''));let tk=kc&&!kF?xKick(i.tx,kick):i.tx;", 'troca'),
 ("/*S5b*/", "(kc||tkM)&&!i.perm?{tx:tk,nf:1}", "(kc&&!kF/*S5b*/||tkM)&&!i.perm?{tx:tk,nf:1}", 'troca'),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append((marca, s.count(anc))); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read(); s, a, p, x = aplica(s)
    if x:
        for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m)
        sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam 0')
