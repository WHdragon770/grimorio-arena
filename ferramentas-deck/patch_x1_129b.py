# patch_x1_129: dois dados "X é um e Y é o outro" perguntam no diálogo do jogo (perg), sem confirm() nativo.
# A rolagem fica guardada no passo (XRD, WeakMap) pra re-execução do perg não rolar de novo; a linha "rolou" sai do feito antes da pergunta pra não repetir no log.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("R=Array.from({length:qd},()=>1+Math.floor(Math.random()*s.f)),K=",
    "R=(window.XRD=window.XRD||new WeakMap()).get(s)||Array.from({length:qd},()=>1+Math.floor(Math.random()*s.f)),K="),
   ("if(s.esc&&qd===2&&!XBOT&&K[0]!==K[1]&&!confirm(`${it.nm}: tirou ${K[0]} e ${K[1]}.\\n\\nOK = X é ${K[0]} e Y é ${K[1]} · Cancelar = X é ${K[1]} e Y é ${K[0]}`)){x0=K[1]+md0;y0=K[0];}",
    "if(s.esc&&qd===2&&!XBOT&&K[0]!==K[1]){/*R129*/XRD.set(s,R);const fz=feito.pop(),qr=perg(s,`${it.nm}: tirou ${K[0]} e ${K[1]}. Qual vale X?`,jS,{sim:`X é ${K[0]}, Y é ${K[1]}`,nao:`X é ${K[1]}, Y é ${K[0]}`,t:it.nm});if(qr===null)return rest;XRD.delete(s);feito.push(fz);if(!qr){x0=K[1]+md0;y0=K[0];}}"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 129')
