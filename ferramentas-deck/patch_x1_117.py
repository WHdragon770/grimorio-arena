# patch_x1_117: reports R0020-R0023.
# R0020 bot: magia "boa" sem alvo próprio não mira o oponente (Boar Umbra ia na criatura do jogador).
# R0021 descarte pago no "you may discard" (Cool but Rude) chama xDescartou (Ivora, Classe nível 2) + Library of Leng (xLeng) no descarte por efeito.
# R0022 Classe: texto por nível (xClTx), botão "Subir pra nível N" (xClasse), gatilho "When this Class becomes level N".
# R0023 ⏩ no Final do oponente para na minha Principal 1 (não pula meu turno); report mostra a masmorra.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[
 # R0020
 ("let c=l.filter(x=>mal?!meu(x):meu(x));if(!c.length)c=l;","let c=l.filter(x=>mal?!meu(x):meu(x));if(!c.length){if(!mal)return '';c=l;}"),
 # R0021 custo pago no efeito
 ("xLog(`${it.nm}: ${rot}: ${L.map(c=>c.n).join(', ')||'feito'}`);}else xLog(`${it.nm}: não pagou (${rot})`);",
  "if((K.t==='desc'||K.t==='descR')&&L.length){xDescartou(L.length);await xLeng(L);}xLog(`${it.nm}: ${rot}: ${L.map(c=>c.n).join(', ')||'feito'}`);}else xLog(`${it.nm}: não pagou (${rot})`);"),
 ("xDescartou(ks.length);xSobe();xTudo();return ks.length;}","xDescartou(ks.length);await xLeng(xDescarta.ult);xSobe();xTudo();return ks.length;}\n/*R0021 Library of Leng: descarte por efeito pode ir pro topo do grimório*/\nasync function xLeng(L){const e=X.eu;if(!e||!L||!L.length)return;const lg=e.campo.find(c=>/you may put it on top of your library instead of into your graveyard/i.test(xNormC(c)));if(!lg)return;\n  for(const c of L.slice()){const i=e.cem.indexOf(c);if(i<0||c.mdOf)continue;const q=`${lg.n}: pôr ${c.n} no topo do grimório em vez do cemitério?`;if(!(XBOT||(xDlgN()?confirm(q):await xDlgC(q))))continue;e.cem.splice(i,1);e.bib.unshift(c);xLog(`${lg.n}: ${c.n} foi pro topo do grimório em vez do cemitério`);}xPintaEu();}"),
 # R0022 Classe
 ("const xTxM=c=>{let t=String(xInfo(c).tx||'');",
  "/*R0022 Classe: só vale o texto até o nível atual (c.cl, padrão 1); as linhas '{custo}: Level N' saem do texto*/\nconst xClTx=(c,t)=>{t=String(t||'');if(!c||!/^(?:\\{[^}\\n]+\\})+: Level \\d+$/m.test(t)||!/\\bClass\\b/.test(xInfo(c).tipo||''))return t;const v=c.cl||1;let lv=1;return t.split('\\n').filter(l=>{const m=l.match(/^(?:\\{[^}]+\\})+: Level (\\d+)$/);if(m){lv=+m[1];return false;}return lv<=v;}).join('\\n');};\nfunction xClProx(c){if(!c||!/\\bClass\\b/.test(xInfo(c).tipo||''))return null;const v=c.cl||1;for(const m of String(xInfo(c).tx||'').matchAll(/^((?:\\{[^}]+\\})+): Level (\\d+)$/gm))if(+m[2]===v+1)return {n:v+1,cu:m[1]};return null;}\nasync function xClasse(c){const e=X.eu,er=xPode({inst:0});if(er)return xAv(er);const nx=xClProx(c);if(!nx)return;const pg=await xPagaCu(nx.cu,'subir a classe');if(!pg||!e.campo.includes(c))return;\n  c.cl=nx.n;xLog(`${c.n} subiu pro nível ${nx.n}`);const m=xNormC(c).match(new RegExp('^When this Class becomes level '+nx.n+', ([^\\\\n]+)$','im'));if(m)xGatTx(c,m[1],'classe');xSobe();xPintaEu();}\nconst xTxM=c=>{let t=xClTx(c,String(xInfo(c).tx||''));"),
 ("const hk=c.n+(c.face?'|v':'')","const hk=c.n+(c.cl>1?'|cl'+c.cl:'')+(c.face?'|v':'')"),
 ("for(const ln0 of xNorm(i.tx,c.n).split('\\n')){let ex=0;","for(const ln0 of xNorm(xClTx(c,i.tx),c.n).split('\\n')){let ex=0;"),
 ("(nível ${c.lv||0})`]);","(nível ${c.lv||0})`]);{const nx=xClProx(c);if(nx)o.push(['cls',`⬆ Subir pra nível ${nx.n} ${xSym(h(nx.cu))}`]);}"),
 ("if(op==='lvl')return xNivel(c);","if(op==='lvl')return xNivel(c);if(op==='cls')return xClasse(c);"),
 ("'orig','lv','kwL',","'orig','lv','cl','kwL',"),
 # R0023
 ("const f0=s.fase||0;return xAutoLiga(f0>=4?xProx(s.vez):s.vez,4,1);}","const f0=s.fase||0,u0=f0>=4?xProx(s.vez):s.vez;/*R0023 não pula o meu turno: para na minha Principal 1*/return xAutoLiga(u0,(u0===xUid()&&u0!==s.vez)?1:4,1);}"),
 ("if(!X.autoA){const v=s.vez;X.autoA={u:f>=4?xProx(v):v,f:4,","if(!X.autoA){const v=s.vez,u0=f>=4?xProx(v):v;X.autoA={u:u0,f:(u0===me&&u0!==v)?1:4,"),
 ("'  comando: '+ls(e.cmdz));","'  comando: '+ls(e.cmdz));if(e.dg||e.dgOk)L.push('  masmorra: '+(e.dg&&FGDG[e.dg.d]?`${FGDGPT[e.dg.d]||e.dg.d}, sala ${(FGDG[e.dg.d][e.dg.r]||[])[0]}`:'nenhuma em andamento')+(e.dgOk?` · completou ${e.dgOk}`:''));"),
 # R0020 teste: base.js troca o xEscolhe, o do bot fica em xEscolheBot
 ("  xEscolhe=async(tit,l)=>{if(!l.length)return '';","  xEscolhe=window.xEscolheBot=async(tit,l)=>{if(!l.length)return '';"),
 # R0022 gatilhos da Classe (K Class:N:custo:AddTrigger$ X) entram como parte T
 ("  for(const t of s.T||[]){const p=fgPP(t),ex=(s.sv||{})[p.d.Execute];if(!ex)continue;","  for(const t of [...(s.T||[]),...(s.K||[]).flatMap(k=>{const m=String(k).match(/^Class:\\d+:[^:]*:AddTrigger\\$ ?(.+)$/);return m?m[1].split(/[&,]/).map(x=>(s.sv||{})[x.trim()]).filter(Boolean):[];})]){const p=fgPP(t),ex=(s.sv||{})[p.d.Execute];if(!ex)continue;"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 117')
