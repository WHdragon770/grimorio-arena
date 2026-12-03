#!/usr/bin/env python3
"""Lote 79 de 03/12/2026 do Claude do PC (Edigar) no X1.
MV1: Seek com RememberFound + ChangeZone Hand->Battlefield Defined$ Remembered (Worldweave, Spirited Simulacrum,
Cabaretti Revels, Buxton, Wildgrove Summoner, Routeway Moose...): a carta achada vai direto pro campo (virada se Tapped$ True).
MV3: X dinâmico no filtro do Seek (Cabaretti, Buxton, Artillery Enthusiast) vira § e é resolvido com rv() na hora.
MV2: execução do op seek com cp (campo) e tap.
Reaplicável, depois do patch_x1_78.py."""
import sys
P = [
 ("/*MV1*/", "case 'Seek':{if(d.Destination&&d.Destination!=='Hand')return nao('Seek pra outra zona');",
  "case 'Seek':{if(d.Destination&&d.Destination!=='Hand')return nao('Seek pra outra zona');/*MV1*/if(d.RememberFound==='True'&&d.SubAbility&&!Object.keys(d).some(k=>/^(Imprint|Condition|Unless|Defined|Optional)/.test(k))){const sb=fgPP((ctx.sv||{})[d.SubAbility]||''),sd=sb.d||{};if(sb.api==='ChangeZone'&&sd.Origin==='Hand'&&sd.Destination==='Battlefield'&&sd.Defined==='Remembered'&&!Object.keys(sd).some(k=>!/^(DB|Origin|Destination|Defined|Tapped|SubAbility|SpellDescription|StackDescription)$/.test(k))&&(!sd.SubAbility||fgPP((ctx.sv||{})[sd.SubAbility]||'').api==='Cleanup')){const d2=Object.assign({},d);delete d2.RememberFound;delete d2.SubAbility;const r=fgPasso0(d2,'Seek',ctx);if(r.length===1&&r[0].op==='seek'){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility];return [Object.assign(r[0],{cp:1,tap:sd.Tapped==='True'?1:0})];}return r;}}"),
 ("/*MV2*/", "e.bib.splice(e.bib.indexOf(c),1);e.mao.push(c);P.push(c.n);}",
  "e.bib.splice(e.bib.indexOf(c),1);/*MV2*/if(s.cp){c.tap=s.tap?1:0;e.campo.push(c);xEntrou(c);}else e.mao.push(c);P.push(c.n);}"),
 ("/*MV2b*/", "feito.push(P.length?`buscou (seek) ${P.join(', ')}`",
  "feito.push(P.length?`buscou (seek) ${P.join(', ')}${s.cp/*MV2b*/?' e pôs no campo'+(s.tap?' virada':''):''}`"),
 ("/*MV3*/", "let v=String(d.Type||'Card'),ok=true;v=v.replace(/(cmc|power|toughness)(EQ|LE|GE|LT|GT|NE)([A-Za-z]\\w*)/g,(m0,a,b,c)=>{const q=fgConta(c,ctx);if(typeof q!=='number'){ok=false;return m0;}return a+b+q;});",
  "let v=String(d.Type||'Card'),ok=true;const xv=[]/*MV3*/;v=v.replace(/(cmc|power|toughness)(EQ|LE|GE|LT|GT|NE)([A-Za-z]\\w*)/g,(m0,a,b,c)=>{const q=fgConta(c,ctx);if(typeof q!=='number'){if(q&&typeof q==='object'){xv.push(q);return a+b+'§'+(xv.length-1);}ok=false;return m0;}return a+b+q;});"),
 ("/*MV3b*/", "!fgSpecOk(v,ctx))return nao('filtro do Seek');const n=d.Num==null?1:N('Num');if(n==null)return nao('número');return [{op:'seek',v,n}];",
  "!fgSpecOk(v.replace(/§\\d+/g,'0')/*MV3b*/,ctx))return nao('filtro do Seek');const n=d.Num==null?1:N('Num');if(n==null)return nao('número');return [Object.assign({op:'seek',v,n},xv.length?{xv}:{})];"),
 ("/*MV3c*/", "case 'seek':{const q=Math.max(0,+n||0),L=e.bib.filter(c=>{try{return fgValid(c,s.v,",
  "case 'seek':{const vS=s.xv/*MV3c*/?s.v.replace(/§(\\d+)/g,(m0,i)=>+rv(s.xv[+i])||0):s.v,q=Math.max(0,+n||0),L=e.bib.filter(c=>{try{return fgValid(c,vS,"),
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
