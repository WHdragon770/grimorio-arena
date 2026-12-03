#!/usr/bin/env python3
"""Lote 4 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
R1: Discard Defined$ Player.Other (= oponentes) + RememberDiscarded (Syphon Mind): descOp com rm:1, espera os descartes
    e o resto (Draw X = Remembered$Amount) conta as cartas descartadas.
R2: marcadores de radiação (Fallout): op rad (eu/alvo/ops/todos), e.rad salvo no pub e no painel (ao lado do veneno);
    conta PlayerCount(Players|Opponents|PropertyYou)$Counters.RAD; xRadFase no começo da 1ª fase principal: moe N, cada não-terreno = -1 vida e -1 marcador.
Reaplicável. Uso: python3 -I patch_x1_43.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_42.py."""
import sys
P = [
 ("/*R1*/", "const df=d.Defined||'You';if(/^(Opponent|Player\\.Opponent|Player|TriggeredTarget)$/.test(df)&&!d.RememberDiscarded&&", "const df=(d.Defined==='Player.Other'?'Opponent':d.Defined)||'You';/*R1*/if(/^(Opponent|Player\\.Opponent)$/.test(df)&&d.RememberDiscarded&&!d.DiscardValid&&(!d.Mode||d.Mode==='TgtChoose')&&d.SubAbility){const n=N('NumCards')??1;if(typeof n==='number')return [{op:'descOp',n,quem:'ops',rm:1}];}if(/^(Opponent|Player\\.Opponent|Player|TriggeredTarget)$/.test(df)&&!d.RememberDiscarded&&", 'troca'),
 ("/*R2a*/", "case 'Poison':{", "/*R2a*/case 'Radiation':{const n=N('Num');if(n==null)return nao('número');const df=d.Defined||'';if(df==='Player')return [{op:'rad',n,quem:'todos'}];if(df==='You'||(!df&&!al))return [{op:'rad',n,quem:'eu'}];if(/Opponent/.test(df))return [{op:'rad',n,quem:'ops'}];if(al)return [{op:'rad',n,quem:'alvo'}];return nao('rad de outro jogador');}case 'Poison':{", 'troca'),
 ("/*R2b*/", "case 'veneno':{", "/*R2b*/case 'rad':{const os=Object.keys(X.ops||{}).filter(u=>!xMorto(X.ops[u])),ta=(it.al||[]).map(String).find(a=>a.startsWith('P:')),q=s.quem==='alvo'?(ta?[ta.slice(2)]:[X.op&&os.includes(xOutro())?xOutro():os[0]]).filter(u=>u&&u!==me):s.quem==='eu'?[]:os;const euT=s.quem==='eu'||s.quem==='todos'||(s.quem==='alvo'&&ta==='P:'+me);if(euT)e.rad=(e.rad||0)+n;for(const u of q)ev({op:'rad',n},u);feito.push(`${s.quem==='todos'?'cada jogador':euT&&!q.length?'você':q.length>1?'cada oponente':xNomeU(q[0])} ganhou ${n} marcador${n>1?'es':''} de radiação`);break;}case 'veneno':{", 'troca'),
 ("/*R2c*/", "else if(v.op==='ven')e.ven=(e.ven||0)+v.n;", "else if(v.op==='ven')e.ven=(e.ven||0)+v.n;/*R2c*/else if(v.op==='rad')e.rad=(e.rad||0)+v.n;", 'troca'),
 ("/*R2d*/", "vida:e.vida,ven:e.ven,", "vida:e.vida,ven:e.ven,/*R2d*/rad:e.rad||0,", 'troca'),
 ("/*R2e*/", "vida:a.vida,ven:a.ven||0,", "vida:a.vida,ven:a.ven||0,/*R2e*/rad:a.rad||0,", 'troca'),
 ("/*R2f*/", "${x('ven','veneno','vn')}", "${x('ven','veneno','vn')}${/*R2f*/x('rad','radiação','vn')}", 'troca'),
 ("/*R2g*/", "setTimeout(()=>xGatCampo(/^(At the beginning of your (?:first|precombat) main phase", "/*R2g*/setTimeout(()=>xRadFase(),1450);setTimeout(()=>xGatCampo(/^(At the beginning of your (?:first|precombat) main phase", 'troca'),
 ("/*R2h*/", "function xDescartou(q){", "/*R2h radiação: no começo da 1ª fase principal moe N; cada não-terreno moído = perde 1 de vida e tira 1 marcador */function xRadFase(){const e=X.eu;if(!e||!(e.rad>0))return;const n=e.rad,ml=[];for(let q=0;q<n&&e.bib.length;q++){const c=e.bib.shift();e.cem.push(c);ml.push(c);}const nt=ml.filter(c=>!/Land/.test(xInfo(c).tipo||'')).length;e.vida-=nt;e.rad=Math.max(0,n-nt);xLog(`radiação (${n}): moeu ${ml.map(c=>c.n).join(', ')||'nada'}; ${nt} não-terreno = perdeu ${nt} de vida, ficou com ${e.rad} marcador${e.rad===1?'':'es'}`);xVarre();xSobe();xPintaEu();}function xDescartou(q){", 'troca'),
 ("/*R2i*/", "if(b==='PlayerCountPlayers$Amount')return Math.max(2,((X.sala||{}).jog||[]).length);", "if(b==='PlayerCountPlayers$Amount')return Math.max(2,((X.sala||{}).jog||[]).length);/*R2i*/if(m=b.match(/^PlayerCount(Players|Opponents|PropertyYou)\\$Counters\\.RAD$/i)){const o=Object.values(X.ops||{}).reduce((t,p)=>t+((p||{}).rad||0),0),eu=(X.eu||{}).rad||0;return m[1]==='Players'?o+eu:m[1]==='Opponents'?o:eu;}", 'troca'),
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
