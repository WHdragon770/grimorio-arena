# patch_x1_122: mais perguntas da resolução saem do confirm() nativo (perg do lote 121): topo revelar e pôr na mão, revelar e exilar por valor,
# peek opcional, virar/desvirar (botões Virar/Desvirar). xDlgC aceita rótulos {sim,nao,t}.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("function xDlgC(msg){const mu=/^Mulligan: /.test(String(msg));return xDlgAbre(msg,mu?",
    "function xDlgC(msg,o){const mu=/^Mulligan: /.test(String(msg));/*R122*/if(o)return xDlgAbre(msg,Object.assign({c:1},o));return xDlgAbre(msg,mu?"),
   ("const perg=(s,msg,j0)=>{","const perg=(s,msg,j0,o)=>{"),
   ("xRsp(s,it.id||it.k,!!await xDlgC(msg));","xRsp(s,it.id||it.k,!!await xDlgC(msg,o));"),
   ("if(ok&&(XBOT||confirm(`${it.nm}: o topo é ${c.n}. Revelar e pôr na mão?`))){",
    "const qr=ok?(XBOT?true:perg(s,`${it.nm}: o topo é ${c.n}. Revelar e pôr na mão?`,jS)):false;if(qr===null)return rest;if(qr){"),
   ("if(mv<x&&(XBOT||confirm(`${it.nm}: revelou ${c.n} (valor ${mv}, menor que ${x}). Exilar e poder jogar neste turno?`))){",
    "const qr=mv<x?(XBOT?true:perg(s,`${it.nm}: revelou ${c.n} (valor ${mv}, menor que ${x}). Exilar e poder jogar neste turno?`,jS)):false;if(qr===null)return rest;if(qr){"),
   ("if(L.length&&s.opc&&!XBOT&&!confirm(`${it.nm}: revelar ${L.map(c=>c.n).join(', ')} do topo?`))L=[];}",
    "if(L.length&&s.opc&&!XBOT){const qr=perg(s,`${it.nm}: revelar ${L.map(c=>c.n).join(', ')} do topo?`,jS);if(qr===null)return rest;if(!qr)L=[];}}"),
   ("const vr=XBOT?(meu?!!0:!c.tap):confirm(`${it.nm}: OK = virar ${c.n}, Cancelar = desvirar`);",
    "const vr=XBOT?(meu?!!0:!c.tap):perg(s,`${it.nm}: virar ou desvirar ${c.n}?`,jS,{sim:'Virar',nao:'Desvirar'});if(vr===null)return rest;"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 122')
