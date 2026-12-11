# patch_x1_124: comandante indo pra mão/grimório (903.9b) pergunta no diálogo do jogo, sem confirm() nativo.
# xSai é síncrono e tem muitos chamadores: a carta vai pra zona pedida e logo depois o diálogo oferece mandar pra zona de comando (mesmo efeito da regra).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("if(c.cmd&&(z==='bib'||z==='mao')&&(XBOT?z==='bib':confirm(`${c.n} (comandante) iria pra ${z==='mao'?'mão':'o grimório'}. Mandar pra zona de comando?`))){",
    "/*R124*/if(c.cmd&&(z==='bib'||z==='mao')&&!XBOT&&!c.tok&&!c.dono0){const z0=z;const k0=c.k,ach=()=>{const e=X.eu;return e&&e[z0].find(q=>q===c||(k0!=null&&q.k===k0));};setTimeout(async()=>{let q0=null;for(let i=0;i<15&&!(q0=ach());i++)await new Promise(r=>setTimeout(r,200));if(!q0)return;const nz=z0==='mao'?'mão':'grimório';if(!await xDlgC(`${c.n} (comandante) foi ${nz==='mão'?'pra mão':'pro grimório'}. Mandar pra zona de comando?`,{sim:'Zona de comando',nao:'Deixar n'+(nz==='mão'?'a mão':'o grimório'),t:'Comandante'}))return;const e0=X.eu,q1=ach();if(!q1)return;e0[z0].splice(e0[z0].indexOf(q1),1);e0.cmdz.push(q1);xLog(`${c.n} (comandante) foi pra zona de comando em vez de ${nz}`);xSobe();xPintaEu();},300);}\n"
    "  if(c.cmd&&(z==='bib'||z==='mao')&&XBOT&&z==='bib'){"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 124')
