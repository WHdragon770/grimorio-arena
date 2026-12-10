# patch_x1_116: gatilho "your upkeep" / "your end step" leva o jogador do gatilho (tp = eu).
# Forge usa Defined$ TriggeredPlayer / TokenOwner$ TriggeredPlayer; sem tp o motor dizia "sem o jogador" (Deadpool, Sandwurm Convergence).
# O disparo virou xGatManut() / xGatFimT(), usados pelo jogo E pelos testes (oráculo O116, casos_r116.js).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("setTimeout(()=>xGatCampo(/^At the beginning of your upkeep, ([^\\n]+)$/im,'manutenção'),700)","setTimeout(()=>xGatManut(),700)"),
   ("if(xGatCampo(/^At the beginning of (?:your|each) end step, ([^\\n]+)$/im,'fim do turno')){","if(xGatFimT()){"),
   ("function xGatCampo(re,rot,f,menos,tc){","function xGatManut(){return xGatCampo(/^At the beginning of your upkeep, ([^\\n]+)$/im,'manutenção',null,null,{tp:xUid()});}\nfunction xGatFimT(){return xGatCampo(/^At the beginning of (?:your|each) end step, ([^\\n]+)$/im,'fim do turno',null,null,{tp:xUid()});}\nfunction xGatCampo(re,rot,f,menos,tc){")]
for a,b in R:
  assert s.count(a)==1,a;s=s.replace(a,b)
open(p,'w').write(s);print('ok 116')
