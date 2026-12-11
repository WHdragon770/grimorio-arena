# patch_x1_121: perguntas de sim/não da resolução (xFaz0) saem do confirm() do navegador pro diálogo do jogo (xDlgC).
# Como a resolução é síncrona: perg() pausa, pergunta, guarda a resposta (xRsp, por passo) e retoma do mesmo passo com xFazDepois.
# "Pagar X?" opcional também conta Tesouro (xPagaT/xSacT, R0025).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("/*R120a pagamento opcional",
    "/*R121 resposta guardada por passo pra retomar a resolução depois do diálogo*/const XRSP=new WeakMap();function xRsp(s,id,v){if(v===undefined){const m=XRSP.get(s);if(!m||m.id!==id)return null;XRSP.delete(s);return m.v;}XRSP.set(s,{id,v});}\n/*R120a pagamento opcional"),
   ("let ult=it.ult0||'';for(let s of st){const si=st.indexOf(s);",
    "let ult=it.ult0||'';/*R121*/const perg=(s,msg,j0)=>{const r=xRsp(s,it.id||it.k);if(r!=null)return r;const res=st.slice(st.indexOf(s)),it2=Object.assign({},it,{al:(it.al||[]).slice(j0),ult0:ult});setTimeout(async()=>{xRsp(s,it.id||it.k,!!await xDlgC(msg));xFazDepois(res,it2);},150);if(feito.length)xLog(`${it.nm} resolveu: ${feito.join(' · ')}`);return null;};for(let s of st){const si=st.indexOf(s),jS=j;"),
   ("if(!confirm(`${it.nm}: você quer ${tx}${nn!=null&&s.op!=='sacrEsta'?' ('+nn+')':''}?`)){",
    "const qr=perg(s,`${it.nm}: você quer ${tx}${nn!=null&&s.op!=='sacrEsta'?' ('+nn+')':''}?`,jS);if(qr===null)return rest;if(!qr){"),
   ("const cs=xCusto(s.c||'{0}'),r=xPaga(e,cs),ct=(s.c||'')+(s.vida?(s.c?' e ':'')+s.vida+' de vida':'');let pagou=false;if(r.ok&&(!s.vida||e.vida>=s.vida)&&(XBOT||confirm(`${it.nm}: pagar ${ct}?`))){xAplica(e,r);if(s.vida)e.vida-=s.vida;pagou=true;}feito.push(pagou?'pagou '+ct:'não pagou '+ct);",
    "const cs=xCusto(s.c||'{0}'),r=xPagaT(e,cs),ct=(s.c||'')+(s.vida?(s.c?' e ':'')+s.vida+' de vida':'');let pagou=false,sx='';if(r.ok&&(!s.vida||e.vida>=s.vida)){const nt=(r.sacT||[]).length,qr=XBOT?true:perg(s,`${it.nm}: pagar ${ct}?${nt?` (sacrifica ${nt} Tesouro)`:''}`,jS);if(qr===null)return rest;if(qr){sx=xSacT(e,r);xAplica(e,r);if(s.vida)e.vida-=s.vida;pagou=true;}}feito.push((pagou?'pagou '+ct:'não pagou '+ct)+sx);"),
   ("if(s.opc&&sc&&c0&&!XBOT&&!confirm(`${it.nm}: virar uma cópia de ${c0.n} até o fim do turno?`)){",
    "if(s.opc&&sc&&c0&&!XBOT){const qr=perg(s,`${it.nm}: virar uma cópia de ${c0.n} até o fim do turno?`,jS);if(qr===null)return rest;if(!qr){feito.push('não copiou');break;}}if(0){"),
   ("if(s.opc&&!XBOT&&!confirm(`${it.nm}: anexar ${a.n} à ficha ${tk.n}?`)){",
    "if(s.opc&&!XBOT){const qr=perg(s,`${it.nm}: anexar ${a.n} à ficha ${tk.n}?`,jS);if(qr===null)return rest;if(!qr){feito.push(`${a.n} ficou onde estava`);break;}}if(0){"),
   ("if(s.opc&&!XBOT&&!confirm(`${it.nm}: copiar ${p.nm}?`)){",
    "if(s.opc&&!XBOT){const qr=perg(s,`${it.nm}: copiar ${p.nm}?`,jS);if(qr===null)return rest;if(!qr){feito.push('não copiou');break;}}if(0){"),
   ("if(s.opc&&!XBOT&&!confirm(`${it.nm}: jogar ${q.n} de graça?`)){",
    "if(s.opc&&!XBOT){const qr=perg(s,`${it.nm}: jogar ${q.n} de graça?`,jS);if(qr===null)return rest;if(!qr){feito.push('não jogou a carta escondida');break;}}if(0){"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 121')
