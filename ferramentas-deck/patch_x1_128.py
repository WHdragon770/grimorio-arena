# patch_x1_128: exiJogaJa (exila do topo e pode conjurar) e lembZ opcional (pôr carta do grimório em zona) perguntam no diálogo do jogo (perg), sem confirm() nativo.
# A pergunta vem antes de mexer no grimório (perg re-roda o passo). Com várias cartas é uma pergunta só pro grupo.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("""      case 'exiJogaJa':{const L=e.bib.splice(0,n),tn=(X.sala||{}).turno||0;e.exi.push(...L);let joga=0;for(const c of L){const ok=!(s.sp&&xInfo(c).land&&!xInfo(c).cri);
          if(ok&&(XBOT||confirm(`${it.nm}: exilou ${c.n}. Conjurar agora${s.gr?' sem pagar o custo':''}? (toque nela no exílio)${s.st.length?'\\nSe não conjurar, o resto do efeito acontece.':''}`))){c.jogaAte=tn;if(s.gr)c.gratisAte=tn;joga++;}}""",
"""      case 'exiJogaJa':{/*R128*/const tn=(X.sala||{}).turno||0,okc=c=>!(s.sp&&xInfo(c).land&&!xInfo(c).cri),P=e.bib.slice(0,n),Q=P.filter(okc);let qr=true;
          if(Q.length&&!XBOT){qr=perg(s,`${it.nm}: exila ${P.map(c=>c.n).join(', ')}. Conjurar ${Q.length>1?'alguma ':''}agora${s.gr?' sem pagar o custo':''}? (toque nela no exílio)${s.st.length?'\\nSe não conjurar, o resto do efeito acontece.':''}`,jS,{sim:'Conjurar',nao:'Não conjurar',t:it.nm});if(qr===null)return rest;}
          const L=e.bib.splice(0,n);e.exi.push(...L);let joga=0;for(const c of L){if(okc(c)&&qr){c.jogaAte=tn;if(s.gr)c.gratisAte=tn;joga++;}}"""),
   ("case 'lembZ':{const L=s.topo?e.bib.slice(0,1):(it.lemb||[]).filter(c=>e.bib.includes(c)),M=[];for(const c of L){if(s.opc&&!XBOT&&!confirm(`${it.nm}: pôr ${c.n} ${{mao:'na mão',campo:'no campo',cem:'no cemitério',exi:'no exílio'}[s.z]}?`))continue;",
    "case 'lembZ':{const L=s.topo?e.bib.slice(0,1):(it.lemb||[]).filter(c=>e.bib.includes(c)),M=[];/*R128*/if(s.opc&&!XBOT&&L.length){const zn={mao:'na mão',campo:'no campo',cem:'no cemitério',exi:'no exílio'}[s.z],qr=perg(s,`${it.nm}: pôr ${L.map(c=>c.n).join(', ')} ${zn}?`,jS,{sim:'Pôr '+zn,nao:'Deixar no grimório',t:it.nm});if(qr===null)return rest;if(!qr)L.length=0;}for(const c of L){"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 128')
