# patch_x1_123: Dredge pergunta no diálogo do jogo (botões Dragar / Não dragar) em vez do confirm() nativo.
# A compra do turno virou xCompraDe(e,s): com carta de Dredge no cemitério a compra espera a resposta (async) e depois draga ou compra.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
OLD_DR=s[s.find("function xDraga(){"):s.find("\nfunction xMilagre(d)")]
R=[("if(cp){if(xDraga())t=' e dragou no lugar da compra';else if(xNaoCompra())t=` e não pôde comprar (${xNaoCompra()})`;else if(e.bib.length){const d=e.bib.shift();d.cT=s.turno;e.mao.push(d);xAvCmp(e,1);xTT().cmpD=1;t=' e comprou 1';xMilagre(d);}else{xBibV(e);t=e.bibV?' e não tinha carta pra comprar: perdeu o jogo (grimório vazio)':' e não tinha carta pra comprar';}}",
    "if(cp)t=xCompraDe(e,s);"),
   (OLD_DR,
    "/*R123 Dredge*/function xDragaN(d){const m=String(xInfo(d).tx).match(/^Dredge (\\d+)/m);return m?+m[1]:0;}\n"
    "function xDragaL(e){return e.cem.filter(d=>{const n=xDragaN(d);return n&&e.bib.length>=n;});}\n"
    "function xDraga1(e,d){const n=xDragaN(d);e.cem.splice(e.cem.indexOf(d),1);e.mao.push(d);for(let j=0;j<n;j++)e.cem.push(xReset(e.bib.shift()));xLog(`dragou ${d.n}: moeu ${n} (no lugar da compra)`);}\n"
    "function xCompraT(e,s){if(xNaoCompra())return ` e não pôde comprar (${xNaoCompra()})`;if(e.bib.length){const d=e.bib.shift();d.cT=s.turno;e.mao.push(d);xAvCmp(e,1);xTT().cmpD=1;xMilagre(d);return ' e comprou 1';}xBibV(e);return e.bibV?' e não tinha carta pra comprar: perdeu o jogo (grimório vazio)':' e não tinha carta pra comprar';}\n"
    "function xCompraDe(e,s){const dg=XBOT||xNaoCompra()?[]:xDragaL(e);if(!dg.length)return xCompraT(e,s);\n"
    "  setTimeout(async()=>{for(const d of dg){if(!e.cem.includes(d)||e.bib.length<xDragaN(d))continue;if(await xDlgC(`Dragar ${d.n}? (mói ${xDragaN(d)} e volta ela pra mão no lugar da compra)`,{sim:'Dragar',nao:'Não dragar',t:'Dredge'})){xDraga1(e,d);xSobe();xPintaEu();return;}}xLog('etapa de compra:'+xCompraT(e,s).replace(/^ e/,''));xSobe();xPintaEu();},350);\n"
    "  return ' (compra: escolhendo se draga)';}"),
]
assert OLD_DR.startswith("function xDraga(){") and 'confirm(`Dragar' in OLD_DR
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
assert 'xDraga()' not in s
open(p,'w').write(s);print('ok 123')
