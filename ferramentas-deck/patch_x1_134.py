# patch_x1_134: deck da Magda (combo de Tesouro).
# R134a ficha com nome em português (Tesouro, Pista, Comida...) não tinha o tipo em inglês: "Sac<5/Treasure>" (Magda), "Treasure.YouCtrl" etc. nunca achavam o Tesouro que o próprio jogo cria.
# R134b condição "ConditionDefined$ Self | ConditionPresent$ Card.<prop>" (Reckoner Bankbuster "se não tem carga") avalia a própria carta em vez de virar "ainda não faz".
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("return new RegExp('\\\\b'+w+'\\\\b').test((i.tipo||'')+(c.tok?' '+c.n:'')+xTipoA(c)/*L13*/);}",
    "return new RegExp('\\\\b'+w+'\\\\b').test((i.tipo||'')+(c.tok?' '+c.n+/*R134a*/({'Tesouro':' Treasure','Pista':' Clue','Comida':' Food','Sangue':' Blood','Pedra de Força':' Powerstone','Ouro':' Gold','Mapa':' Map','Mutagênico':' Mutagen'}[c.n]||''):'')+xTipoA(c)/*L13*/);}"),
   ("else if(p==='Card.wasCastFromExile')ok=c.orig==='exi';else return null;",
    "else if(p==='Card.wasCastFromExile')ok=c.orig==='exi';else if(/*R134b*//^Card\\.[A-Za-z]/.test(p)&&c.k){ok=fgCmp(fgValid(c,p,ctx)?1:0,d.ConditionCompare||'GE1');}else return null;"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 134')
