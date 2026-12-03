#!/usr/bin/env python3
"""Lote 17 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
L1: Count$Bargained.A.B (Farsight Ritual: olha 8 se barganhou, senão 4).
L2/L3: Discard Defined Player.Opponent/Opponent sem alvo = cada oponente descarta N (ao acaso se Mode Random) (Skull Rend).
L4: ficha nomeada Kobolds of Kher Keep 0/1 vermelha (Kher Keep).
Reaplicável. Uso: python3 -I patch_x1_56.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_55.py."""
import sys
P = [
 ("/*L1*/", r"  if(m=b.match(/^Count\$(Delirium|Threshold|Hellbent|Metalcraft)", r"  if(m=b.match(/^Count\$Bargained\.(\d+)\.(\d+)$/))return sim(()=>fgCondX('Condition','Bargain',ctx),m[1],m[2]);/*L1*/" + "\n" + r"  if(m=b.match(/^Count\$(Delirium|Threshold|Hellbent|Metalcraft)"),
 ("/*L2*/", "if(df!=='You'&&!/^You$/.test(d.Defined||''))return nao('descarte de outro jogador');", "if(!al&&/^(Player\\.Opponent|Opponent)$/.test(d.Defined||'')&&(!d.Mode||d.Mode==='Random')&&Object.keys(d).every(k=>/^(SP|DB|AB|Cost|Defined|NumCards|Mode|SubAbility|SpellDescription|StackDescription)$/.test(k))/*L2*/){const n=d.NumCards==null?1:N('NumCards');if(typeof n==='number'&&n>0)return [{op:'descOps',n,rnd:d.Mode==='Random'?1:0}];}if(df!=='You'&&!/^You$/.test(d.Defined||''))return nao('descarte de outro jogador');"),
 ("/*L3*/", "case 'descQ':{", "case 'descOps':{/*L3*/ev({op:'descOp',n:+n||1,nm:it.nm,rnd:s.rnd},'*');feito.push(`cada oponente descarta ${n}${s.rnd?' ao acaso':''}`);break;}\n      case 'descQ':{"),
 ("/*KK4*/", "storm_crow:['Storm Crow',1,2,'U',['flying']]};", "storm_crow:['Storm Crow',1,2,'U',['flying']],kobolds_of_kher_keep:['Kobolds of Kher Keep',0,1,'R',[]]/*KK4*/};"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
