# patch_x1_135: lista "Meus decks" mostrava só a cor do 1º comandante (Safana preta + antecedente azul Dungeon Delver = mono preto).
# R135a tile usa bCI(d) (junta cmd + cmd2); R135b bBusca também carrega o cmd2, pra ter a identidade dele.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("const tile=(d,pub)=>{const ci=d.cmd?bInfo(d.cmd).ci:'',",
    "const tile=(d,pub)=>{const ci=/*R135a*/bCI(d),"),
   ("bBusca(BK.lst.map(d=>d.cmd).concat(",
    "bBusca(BK.lst.flatMap(d=>[d.cmd,d.cmd2]/*R135b*/).concat("),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 135')
