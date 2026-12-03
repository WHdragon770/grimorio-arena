#!/usr/bin/env python3
"""Lote de 03/12/2026 do Claude do PC (Edigar) no X1, continuando a LACUNAS.md do Deck (topo da lista).
N1: condição de ativação/efeito com conta que só se sabe na hora ({q:'entT'|'cmpT'|'dscT'}) virava null
    = "condição de ativação ainda não lida" (Idol of Oblivion: "só se você criou ficha neste turno").
    Novo fgHora() resolve na hora; usado no CheckSVar e no ConditionCheckSVar do fgCond.
N2: custo PayLife<X> (War Room) não era lido. fgCusto aceita PayLife<SVar>; fgNV() resolve pela SVar da carta
    na hora de checar (fgPodeHab) e de pagar (fgPagaEx).
N4: filtro tokenCreated (ficha criada) = c.tok; com N1 o Idol of Oblivion compra só se criou ficha no turno.
N3: conta Count$ColorsColorIdentity = cores da identidade do(s) comandante(s) (carta com c.cmd em qualquer zona).
N5: Hideaway (Mosswort Bridge, Windbrisk Heights...): com a condição NÃO cumprida (poder < 10, < 3 atacantes) o Play
    caía em "ainda não faz"; agora sai jogaHide com nc:1 e só registra "condição não cumprida". Cumprida = jogaHide, como já era.
Reaplicável. Uso: python3 -I patch_x1_40.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_39.py."""
import sys
HELP = r"""/*N1h*/function fgHora(n,ctx){if(!n||typeof n!=='object')return n;try{if(n.q==='entT')return xTT().ent.filter(c=>{try{return fgValid(c,n.v,ctx);}catch(er){return false;}}).length;if(n.q==='cmpT')return xTT().cmp||0;if(n.q==='dscT')return xTT().dsc||0;}catch(er){}return n;}
function fgNV(x,ctx){if(typeof x.n==='number')return x.n;const sv=(ctx&&ctx.sv)||{};let v=null;try{v=fgHora(fgConta(sv[x.n]!=null?sv[x.n]:x.n,ctx),ctx);}catch(er){}return typeof v==='number'?v:0;}
function fgCI(){const S=new Set();const e=X.eu;for(const z of ['cmdz','campo','mao','cem','exi','bib'])for(const c of e[z]||[])if(c.cmd){const i=xInfo(c);for(const m of String((i.custo||'')+' '+(i.tx||'')).matchAll(/\{([^}]+)\}/g))for(const k of m[1])if('WUBRG'.includes(k))S.add(k);}return S.size;}
"""
P = [
 ("/*N1h*/", "function fgCond(d,ctx,pre){", HELP + "function fgCond(d,ctx,pre){", 'troca'),
 ("/*N1a*/", "const n=fgConta(d.ConditionCheckSVar,ctx);if(n==null", "const n=/*N1a*/fgHora(fgConta(d.ConditionCheckSVar,ctx),ctx);if(n==null", 'troca'),
 ("/*N1b*/", "const n=fgConta(d.CheckSVar,ctx);if(n==null", "const n=/*N1b*/fgHora(fgConta(d.CheckSVar,ctx),ctx);if(n==null", 'troca'),
 ("/*N2a*/", "o.rot.push(`pague ${m[1]} de vida`);}", "o.rot.push(`pague ${m[1]} de vida`);}\n    /*N2a*/else if(m=p.match(/^PayLife<([A-Za-z]\\w*)>$/)){o.ex.push({k:'vida',n:m[1]});o.rot.push('pague vida (X)');}", 'troca'),
 ("/*N2b*/", "if(x.k==='vida'&&e.vida<x.n)", "if(x.k==='vida'&&e.vida</*N2b*/fgNV(x,ctx))", 'troca'),
 ("/*N2c*/", "else if(x.k==='vida'){e.vida-=x.n;}", "else if(x.k==='vida'){e.vida-=/*N2c*/fgNV(x,ctx);}", 'troca'),
 ("/*N4*/", "if(p==='token')return !!c.tok;if(p==='nonToken')", "if(p==='token')return !!c.tok;/*N4*/if(p==='tokenCreated')return !!c.tok;if(p==='nonToken')", 'troca'),
 ("/*N5*/", "||fgCond(d,ctx,'Condition')===true))return [{op:'jogaHide'", "||/*N5*/fgCond(d,ctx,'Condition')===false||fgCond(d,ctx,'Condition')===true))return fgCond(d,ctx,'Condition')===false&&Object.keys(d).some(k=>k.startsWith('Condition'))?[{op:'jogaHide',nc:1}]:[{op:'jogaHide'", 'troca'),
 ("/*N5b*/", "case 'jogaHide':{", "case 'jogaHide':{/*N5b*/if(s.nc){feito.push('condição não cumprida: não joga a carta escondida');break;}", 'troca'),
 ("/*N3*/", "/* E20 Tarmogoyf */", "/*N3*/if(v==='Count$ColorsColorIdentity')return fgCI();/* E20 Tarmogoyf */", 'troca'),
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
