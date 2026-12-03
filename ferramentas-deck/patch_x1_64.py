#!/usr/bin/env python3
"""Lote 64 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MH1: Token Comida + StoreSVar + Repeat com UnlessCost ExileFromGrave<3/Card> (Insatiable Frugivore): op frugi.
MH2: frugi cria Comida e, enquanto quiser e tiver 3 no cemitério, exila 3 e cria outra (bot: até 3 vezes, exila as de menor mana).
Reaplicável. Uso: python3 -I patch_x1_64.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_63.py."""
import sys
P = [
 ("/*MH1*/", "if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)", "if(api==='Token'&&d.TokenScript==='c_a_food_sac'&&d.SubAbility){const s1=fgPP((ctx.sv||{})[d.SubAbility]||'');const s2=s1.api==='StoreSVar'&&s1.d.SubAbility?fgPP((ctx.sv||{})[s1.d.SubAbility]||''):{};const s3=s2.api==='Repeat'&&s2.d.RepeatSubAbility?fgPP((ctx.sv||{})[s2.d.RepeatSubAbility]||''):{};if(s3.api==='Token'&&s3.d.TokenScript==='c_a_food_sac'&&/^ExileFromGrave<(\\d+)\\/Card>$/.test(s3.d.UnlessCost||'')&&s3.d.UnlessSwitched==='True'){ctx.pula=[].concat(ctx.pula||[],[d.SubAbility,s1.d.SubAbility,s2.d.RepeatSubAbility],s3.d.SubAbility?[s3.d.SubAbility]:[]);return [{op:'frugi',x:+s3.d.UnlessCost.match(/\\d+/)[0]}];}}/*MH1*/if(api==='Token'&&d.PumpKeywords&&!ctx.__tpk)"),
 ("/*MH2*/", "case 'reanima':{", "case 'frugi':{xFicha('Comida',null,null,[],1);let nf=1;const exi=ks=>{for(const k of ks){const ix=e.cem.findIndex(z=>z.k===k);if(ix>=0)e.exi.push(e.cem.splice(ix,1)[0]);}};\n        if(XBOT){while(e.cem.length>=s.x&&nf<4){exi(e.cem.slice().sort((a,b)=>xMVc(a)-xMVc(b)).slice(0,s.x).map(c=>c.k));xFicha('Comida',null,null,[],1);nf++;}xLog(`${it.nm}: ${nf} Comida(s)`);feito.push(`criou ${nf} Comida(s)`);break;}\n        if(e.cem.length<s.x){feito.push('criou 1 Comida');break;}\n        {const res=st.slice(si+1);setTimeout(async()=>{while(e.cem.length>=s.x){const v=await xMarca(`${it.nm}: exilar ${s.x} cards do cemitério pra criar outra Comida? (marque ${s.x} ou nenhum pra parar)`,e.cem.map(c=>({k:c.k,c,rot:c.n,on:0})),0,s.x);if(!v||v.length<s.x)break;exi(v);xFicha('Comida',null,null,[],1);nf++;}xLog(`${it.nm}: ${nf} Comida(s)`);if(res.length)xFazDepois(res,it);else{xVarre();xSobe();xPintaEu();}},200);return rest;}}/*MH2*/\n      case 'reanima':{"),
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
