# patch_x1_126: "anule a menos que pague/descarte" (pz) pergunta no diálogo do jogo, sem confirm() nativo.
# xResolve é síncrono: o xTurno só resolve o topo quando xPzPronto(top) diz que a resposta já existe; senão abre o diálogo e chama o xTurno de novo.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("if(!XBOT&&confirm(`${z.nm}: descartar a mão inteira pra ${it.nm} não ser anulada?`)){",
    "if(!XBOT&&xPzR(it)){"),
   ("if(XBOT||confirm(`${z.nm}: pagar {${g}} pra ${it.nm} não ser anulada?`)){",
    "if(XBOT||xPzR(it)){"),
   ("function xPagaOu(it){",
    "/*R126*/function xPzR(it){const A=X.__pzA;return !!(A&&A.id===it.id&&A.v);}\n"
    "function xPzPronto(it){if(!it||!it.pz||XBOT)return true;const A=X.__pzA;if(A&&A.id===it.id)return true;const e=X.eu,z=it.pz;let m;"
    "if(z.mao){if(!e.mao.length)return true;m=[`${z.nm}: descartar a mão inteira pra ${it.nm} não ser anulada?`,{sim:'Descartar a mão',nao:'Deixar anular',t:'Anular'}];}"
    "else{const g=Math.max(0,+z.g||0);if(!g||!xPaga(e,xCusto('{'+g+'}')).ok)return true;m=[`${z.nm}: pagar {${g}} pra ${it.nm} não ser anulada?`,{sim:`Pagar {${g}}`,nao:'Deixar anular',t:'Anular'}];}"
    "if(X.__pzQ!==it.id){X.__pzQ=it.id;setTimeout(async()=>{X.__pzA={id:it.id,v:!!await xDlgC(m[0],m[1])};try{xTurno();}catch(er){}},150);}return false;}\n"
    "function xPagaOu(it){"),
   ("if(top&&s.rz===top.id&&top.de===me&&X.rzF!==top.id){",
    "if(top&&s.rz===top.id&&top.de===me&&X.rzF!==top.id&&xPzPronto(top)){"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 126')
