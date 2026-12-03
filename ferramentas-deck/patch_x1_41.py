#!/usr/bin/env python3
"""Lote 2 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
O1: SacrificeAll sem dono (All Is Dust: "cada jogador sacrifica os permanentes coloridos") dava "ainda não faz".
    Op novo sacT: eu sacrifico os que passam no filtro e mando ev sacT pros oponentes fazerem o mesmo.
O2: Play do cemitério com ValidTgts Instant.YouCtrl (Torrential Gearhulk) não casava com o cemJoga; agora casa (tira o .YouCtrl).
Reaplicável. Uso: python3 -I patch_x1_41.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_40.py."""
import sys
P = [
 ("/*O1a*/", "return nao('ação SacrificeAll');}", "/*O1a*/{const v=String(d.ValidCards||'');if(v&&!d.Defined&&!/YouCtrl|OppCtrl|Remembered|Chosen|Targeted|Triggered|Player|Opponent/.test(v)&&fgSpecOk(v,ctx))return [{op:'sacT',v}];}return nao('ação SacrificeAll');}", 'troca'),
 ("/*O1b*/", "case 'mataV':{let mm=0;", "/*O1b*/case 'sacT':{const L=[];xFilV(s.v,me,c=>{if(!xNaoSac(c,'ef'))L.push(c);});L.forEach(c=>xMorre(c));ev({op:'sacT',v:s.v,de:me,nm:it.nm});feito.push(L.length?'cada jogador sacrifica; você sacrificou '+L.map(c=>c.n).join(', '):'cada jogador sacrifica; você não tinha nenhum');break;}\n      case 'mataV':{let mm=0;", 'troca'),
 ("/*O1c*/", "else if(v.op==='mataV'){", "/*O1c*/else if(v.op==='sacT'){const L=[];xFilV(v.v,v.de,c=>{if(!xNaoSac(c,'ef'))L.push(c);});L.forEach(c=>xMorre(c));if(L.length)xLog(`${v.nm||'Efeito'} de ${xNomeU(v.de)}: sacrificou ${L.map(c=>c.n).join(', ')}`);xSobe();xPintaEu();}else if(v.op==='mataV'){", 'troca'),
 ("/*O2*/", "/^(Instant,Sorcery|Instant|Sorcery)$/.test(d.ValidTgts||'')&&d.ReplaceGraveyard==='Exile'&&!d.SubAbility)return [{op:'cemJoga',v:d.ValidTgts}];", "/*O2*//^(Instant,Sorcery|Instant|Sorcery)(\\.YouCtrl|\\.YouOwn)?$/.test(d.ValidTgts||'')&&d.ReplaceGraveyard==='Exile'&&!d.SubAbility)return [{op:'cemJoga',v:d.ValidTgts.replace(/\\.You(Ctrl|Own)$/,''),opc:d.Optional==='True'?1:0}];", 'troca'),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append((marca, s.count(anc))); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read(); s, a, p, x = aplica(s)
    if x:
        for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m)
        sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam 0')
