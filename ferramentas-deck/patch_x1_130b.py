# patch_x1_130: "causar dano de combate como se não tivesse sido bloqueada" pergunta no diálogo do jogo antes do xDano (xBotao é async), sem confirm() nativo.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("c.__acu={t:tn,v:XBOT?1:(confirm(`${c.n} foi bloqueada. Causar o dano de combate como se não tivesse sido bloqueada (no jogador)?`)?1:0)};",
    "c.__acu={t:tn,v:1};"),
   ("function fgEstSemB(a){",
    "/*R130*/async function xSemBPerg(){if(XBOT||X.__acuQ)return;const tn=(X.sala||{}).turno||0,Bs=xOpCampos().flatMap(([cp])=>cp.filter(c=>c.bl));"
    "const P=X.eu.campo.filter(c=>c.atk&&Bs.some(b=>b.bl===c.k)&&!(c.__acu&&c.__acu.t===tn)&&fgEst('AssignCombatDamageAsUnblocked',['ValidCard','Optional']).some(z=>fgEV(c,z.d.ValidCard,z.ctx)));"
    "if(!P.length)return;X.__acuQ=1;try{for(const c of P)c.__acu={t:tn,v:await xDlgC(`${c.n} foi bloqueada. Causar o dano de combate como se não tivesse sido bloqueada (no jogador)?`,{sim:'Dano no jogador',nao:'Dano nos bloqueadores',t:'Combate'})?1:0};}finally{X.__acuQ=0;}}\n"
    "function fgEstSemB(a){"),
   ("if(a==='dano'){if(!xVez()||s.cb!=='dano')return;return xDano();}",
    "if(a==='dano'){if(!xVez()||s.cb!=='dano'||X.__acuQ)return;await xSemBPerg();if(!xVez()||(X.sala||{}).cb!=='dano')return;return xDano();}"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 130')
