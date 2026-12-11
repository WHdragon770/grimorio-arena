# patch_x1_119: Role anexada à própria fonte (AttachedTo$ Self), +Other exclui a fonte, bot prefere criatura sem Role,
# Role nova numa criatura que já tem Role manda a antiga pro cemitério (Wicked: oponentes perdem 1).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("return [{op:'role',r:d.TokenScript.slice(5)}];",
    "return [{op:'role',r:d.TokenScript.slice(5),ot:/\\+Other/.test(d.ValidTgts)?1:0}];/*R119*/if(api==='Token'&&/^role_[a-z_]+$/.test(d.TokenScript||'')&&d.AttachedTo==='Self'&&!d.SubAbility&&!d.TokenAmount)return [{op:'role',r:d.TokenScript.slice(5),si:1}];"),
   ("case 'role':{const L=e.campo.filter(q=>xCri(q));if(!L.length){feito.push('nenhuma criatura sua pra receber a Role');break;}const pr=c=>{c.role=s.r;",
    "case 'role':{const L=s.si?e.campo.filter(q=>q.k===it.k&&xCri(q)):e.campo.filter(q=>xCri(q)&&!(s.ot&&q.k===it.k));if(!L.length){feito.push(s.si?'saiu do campo antes da Role':'nenhuma criatura sua pra receber a Role');break;}const pr=c=>{if(c.role)xRoleSai(c);c.role=s.r;"),
   ("if(XBOT||L.length===1){pr(L.slice().sort((a,b)=>(xPT(b).p+xPT(b).t)-(xPT(a).p+xPT(a).t))[0]);}",
    "if(XBOT||L.length===1){pr(L.slice().sort((a,b)=>(!a.role-!b.role)*-100+(xPT(b).p+xPT(b).t)-(xPT(a).p+xPT(a).t))[0]);}"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 119')
