# patch_x1_127: pagaOu desc1, pagaK e trocaMao perguntam no diálogo do jogo (perg do lote 121 / xDlgC), sem confirm() nativo.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("pode=!!(e.mao.length>0&&(XBOT||confirm(`${it.nm}: descartar uma carta? (se não, ${s.sw?'o efeito não acontece':'acontece o efeito'})`)));",
    "pq=e.mao.length>0?(XBOT?true:perg(s,`${it.nm}: descartar uma carta? (se não, ${s.sw?'o efeito não acontece':'acontece o efeito'})`,jS,{sim:'Descartar',nao:'Não descartar',t:it.nm})):false;/*R127*/if(pq===null)return rest;const pode=!!pq;"),
   ("const quer=!!(pode&&(XBOT||confirm(`${it.nm}: ${rot}? (se não, ${s.sw?'o efeito não acontece':'acontece o efeito'})`)));",
    "const qq=pode?(XBOT?true:perg(s,`${it.nm}: ${rot}? (se não, ${s.sw?'o efeito não acontece':'acontece o efeito'})`,jS,{sim:rot.charAt(0).toUpperCase()+rot.slice(1),nao:'Não',t:it.nm})):false;/*R127*/if(qq===null)return rest;const quer=!!qq;"),
   ("const ok=XBOT?e.mao.length<=3:confirm(`${it.nm}: descartar a mão e comprar ${q}?`);",
    "const ok=XBOT?e.mao.length<=3:!!await xDlgC(`${it.nm}: descartar a mão e comprar ${q}?`,{sim:'Descartar e comprar',nao:'Manter a mão',t:it.nm});/*R127*/"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 127')
