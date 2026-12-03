#!/usr/bin/env python3
"""Lote 8 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
V1: Tiered (Fire Magic, Cloud's Limit Break): vira "Choose one —" com o custo extra de cada nível somado no modo
    escolhido (mesmo caminho do Spree, xt.spree).
V2: filtros powerOdd/Even, cmcOdd/Even, sharesNameWith Remembered. V3: contas PlayerCountPlayers$AttackersDeclared e Count$DifferentCounterKinds_Card.Self.
Reaplicável. Uso: python3 -I patch_x1_47.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_46.py."""
import sys
P = [
 ("/*V1*/", "if(mod==='overload')tk=tk.replace(", "/*V1*/if(/^Tiered\\b/m.test(tk)){const ps=[...tk.matchAll(/^• ([^—\\n]+?) — ((?:\\{[^}]+\\})+) — ([^\\n]+)$/gm)];if(ps.length){xt.spree=ps.map(p=>p[2]);tk=tk.replace(/^Tiered[^\\n]*\\n?/m,'').replace(/^• [^—\\n]+? — (?:\\{[^}]+\\})+ — [^\\n]+\\n?/gm,'').trim()+'\\nChoose one —\\n'+ps.map(p=>'• '+p[3]).join('\\n');}}if(mod==='overload')tk=tk.replace(", 'troca'),
 ("/*V2*/", "  if(p==='greatestCMC')return", "/*V2*/  if(m=p.match(/^(power|toughness|cmc)(Odd|Even)$/)){const v=m[1]==='cmc'?xMVc(c):(xCri(c)?+xPT(c)[m[1]==='power'?'p':'t']||0:0);return (Math.abs(v)%2===1)===(m[2]==='Odd');}if(p==='sharesNameWith Remembered'&&X.__itA){const L=X.__itA.lemb||[];return L.some(q=>{const h=q&&typeof q==='object'?q:xAchaK(q);return !!h&&h.n===c.n&&h.k!==c.k;});}\n  if(p==='greatestCMC')return", 'troca'),
 ("/*V3*/", "  if(b==='Count$AttackersDeclared'||", "/*V3*/  if(b==='PlayerCountPlayers$AttackersDeclared')return [e,...Object.values(X.ops||{})].reduce((a,p)=>a+((p||{}).campo||[]).filter(c=>c.atk).length,0);if(m=b.match(/^Count\\$DifferentCounterKinds_(.+)$/)){const c=/^Card\\.Self$/.test(m[1])?xAchaK(ctx.src):null;if(!c)return 0;return (c.cnt?1:0)+Object.values(c.mk||{}).filter(v=>+v>0).length;}\n  if(b==='Count$AttackersDeclared'||", 'troca'),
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
