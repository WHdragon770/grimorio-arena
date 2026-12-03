#!/usr/bin/env python3
"""Lote 6 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck. Condições de ativação.
T1: Activation$ Metalcraft/Hellbent/Delirium/Bargain na habilidade usa o fgCondX (antes: "condição ainda não lida").
T2: contas PlayerCountOpponents$HighestValid <spec> (maior nº entre os oponentes; YouCtrl = do próprio oponente)
    e PlayerCountOpponents$HighestCounters.Poison/RAD (Tectonic Edge, Weathered Wayfarer, The Seedcore).
T3: contas Count$PromisedGift.A.B (c.gift), Count$MostCardName <spec>, Count$Valid<Zona>,<Zona> <spec>,
    PlayerCountPlayers$Counters.ALL (veneno + rad + marcadores de jogador de todos).
T4: redução de custo com CheckSVar de vida ganha no turno (fgHora vgt), Condition$ (Delirium etc.),
    PlayerCountOpponents$HighestCardsInGraveyard/Hand (Mortality Spear, Into the Story, Drag to the Roots).
T5: redução com ValidTarget (Bitter Downfall, Savage Stomp): vale se existe alvo que cumpre; aí o 1º alvo
    fica restrito a ele (X.__rdVT), já que o custo é calculado antes do alvo.
Reaplicável. Uso: python3 -I patch_x1_45.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_44.py."""
import sys
P = [
 ("/*T1*/", "if(d.Activation&&d.Activation!=='Threshold'&&d.Activation!=='Blessing')return `condição ainda não lida: ${d.Activation}`;", "if(d.Activation&&d.Activation!=='Threshold'&&d.Activation!=='Blessing'){/*T1*/const r=fgCondX('Condition',d.Activation,ctx);if(r===null)return `condição ainda não lida: ${d.Activation}`;if(r===false)return `Precisa de ${d.Activation}.`;}", 'troca'),
 ("/*T2*/", "/*R2i*/", "/*T2*/if(m=b.match(/^PlayerCountOpponents\\$HighestValid (.+)$/)){const sp=m[1].replace(/[.+]YouCtrl\\b/g,'');let mx=0;for(const u of Object.keys(X.ops||{})){const o=X.ops[u]||{};if(xMorto&&xMorto(o))continue;const n=(o.campo||[]).filter(c=>{try{return fgValid(c,sp,Object.assign({},ctx,{eu:u}));}catch(er){return false;}}).length;if(n>mx)mx=n;}return mx;}if(m=b.match(/^PlayerCountOpponents\\$HighestCounters\\.(Poison|RAD)$/i)){const f=/poison/i.test(m[1])?'ven':'rad';return Math.max(0,...Object.values(X.ops||{}).map(o=>(o||{})[f]||0));}/*R2i*/", 'troca'),
 ("/*T3*/", "if(m=b.match(/^Count\\$Kicked\\.(\\d+)\\.(\\d+)$/))return sim(()=>{const c=src();return !!(c&&(c.kick||c.mkN));},m[1],m[2]);", "if(m=b.match(/^Count\\$Kicked\\.(\\d+)\\.(\\d+)$/))return sim(()=>{const c=src();return !!(c&&(c.kick||c.mkN));},m[1],m[2]);/*T3*/if(m=b.match(/^Count\\$PromisedGift\\.(\\d+)\\.(\\d+)$/))return sim(()=>{const c=src();return !!(c&&c.gift);},m[1],m[2]);if(m=b.match(/^Count\\$MostCardName (.+)$/)){const ct={};for(const c of e.campo||[]){try{if(fgValid(c,m[1],ctx))ct[c.n]=(ct[c.n]||0)+1;}catch(er){}}return Math.max(0,...Object.values(ct));}if(m=b.match(/^Count\\$Valid((?:Graveyard|Battlefield|Hand|Exile|Library)(?:,(?:Graveyard|Battlefield|Hand|Exile|Library))+) (.+)$/)){const Z={Graveyard:'cem',Battlefield:'campo',Hand:'mao',Exile:'exi',Library:'bib'};let n=0;for(const z of m[1].split(','))n+=(e[Z[z]]||[]).filter(c=>{try{return fgValid(c,m[2],ctx);}catch(er){return false;}}).length;return n;}if(b==='PlayerCountPlayers$Counters.ALL'){const t=p=>((p||{}).ven||0)+((p||{}).rad||0)+Object.values((p||{}).pc||{}).reduce((a,v)=>a+(+v||0),0);return t(X.eu)+Object.values(X.ops||{}).reduce((a,p)=>a+t(p),0);}", 'troca'),
 ("/*T4a*/", "if(n.q==='dscT')return xTT().dsc||0;", "if(n.q==='dscT')return xTT().dsc||0;/*T4a*/if(n.q==='vgt'){const e=fgEuP(ctx)||X.eu||{};const v=e.vgtT===(X.sala||{}).turno?(e.vgt||0):0;const r=fgMods(v,n.md||[]);return r==null?n:r;}", 'troca'),
 ("/*T4b*/", "const FGRED_OK=new Set(['Mode',", "const FGRED_OK=new Set([/*T4b*/'Condition','Mode',", 'troca'),
 ("/*T4c*/", "const cd=fgCond(d,ctx);if(cd===null){fgAv(`${q.n}: condição da redução ainda não lida`);continue;}if(!cd)continue;", "const cd=fgCond(d,ctx);if(cd===null){fgAv(`${q.n}: condição da redução ainda não lida`);continue;}if(!cd)continue;/*T4c*/if(d.Condition){const r=fgCondX('Condition',d.Condition,ctx);if(r===null){fgAv(`${q.n}: condição da redução ainda não lida`);continue;}if(!r)continue;}", 'troca'),
 ("/*T4d*/", "/*T2*/", "/*T2*//*T4d*/if(b==='PlayerCountOpponents$HighestCardsInGraveyard')return Math.max(0,...Object.values(X.ops||{}).map(o=>((o||{}).cem||[]).length));if(b==='PlayerCountOpponents$HighestCardsInHand')return Math.max(0,...Object.values(X.ops||{}).map(o=>((o||{}).mao||[]).length||(o||{}).nm||0));", 'troca'),
 ("/*T5a*/", "const FGRED_OK=new Set([/*T4b*/'Condition',", "const FGRED_OK=new Set([/*T4b*/'Condition',/*T5a*/'ValidTarget',", 'troca'),
 ("/*T5b*/", "function fgReduz(c){const me=xUid(),o={g:0,cor:[],tx:[]};", "function fgReduz(c){const me=xUid(),o={g:0,cor:[],tx:[]};/*T5b*/delete X.__rdVT;", 'troca'),
 ("/*T5c*/", "if(d.Condition){const r=fgCondX('Condition',d.Condition,ctx);", "/*T5c*/if(d.ValidTarget){if(!eu)continue;if(!fgTodos().some(t=>{try{return fgValid(t,d.ValidTarget,ctx);}catch(er){return false;}}))continue;X.__rdVT={k:c.k,v:d.ValidTarget};}if(d.Condition){const r=fgCondX('Condition',d.Condition,ctx);", 'troca'),
 ("/*T5d*/", "    if(!l.length){xAv(`${nome}: sem alvo válido (${s.op==='anula'?'nenhuma mágica na pilha':s.al}).`);return null;}", "    /*T5d*/if(X.__rdVT&&X.__rdVT.k===k&&!al.length){const vt=X.__rdVT.v;delete X.__rdVT;l=l.filter(a=>{try{return a.c&&fgValid(a.c,vt,{eu:xUid(),src:k||'',sv:{}});}catch(er){return false;}});}\n    if(!l.length){xAv(`${nome}: sem alvo válido (${s.op==='anula'?'nenhuma mágica na pilha':s.al}).`);return null;}", 'troca'),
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
