#!/usr/bin/env python3
"""Lote 84 de 03/12/2026 (R0008, deck Jonas Indiano do Edigar):
N1: gatilho com "if you have the initiative / you're the monarch / you've completed a dungeon," só dispara se for verdade
    (Safana e Imoen faziam Tesouro/compravam sem a iniciativa).
N2: "Room abilities of dungeons you own trigger an additional time" (Hama Pashar) e Dungeon Delver (antecedente: comandante
    criatura sua no campo ganha isso): cada fonte faz a sala da masmorra/Cidade Subterrânea disparar mais uma vez.
Reaplicável, depois do patch_x1_83.py."""
import sys
N1 = r"""/*R84a*/{const iv=String(m).match(/^if (you have the initiative|you're the monarch|you are the monarch|you've completed a dungeon|you have completed a dungeon), /i);if(iv&&X.eu){const s=X.sala||{},me=xUid(),k=iv[1].toLowerCase(),ini=/initiative/.test(k),mon=/monarch/.test(k);const ok=ini?!!(s.ini&&s.ini.u===me):mon?!!(s.mon&&s.mon.u===me):(X.eu.dgOk||0)>0;if(!ok){xLog(`${c.n}: ${ini?'você não tem a iniciativa':mon?'você não é o monarca':'você ainda não completou uma masmorra'}, não disparou`);return;}}}"""
N2F = r"""/*R84b*//* quantas vezes a sala dispara: Hama Pashar (+1 cada) e antecedente Dungeon Delver (+1 por comandante criatura sua no campo) */
function xSalaVezes(){const e=X.eu,me=xUid(),src=[];let n=1,dv=0;if(!e)return {n,src};for(const q of e.campo){const t=xInfo(q).tx||'';
  if(/Commander creatures you own have "Room abilities of dungeons you own trigger an additional time/i.test(t))dv++;else if(/Room abilities of dungeons you own trigger an additional time/i.test(t)){n++;src.push(q.n);}}
  if(dv)for(const q of e.campo)if(q.cmd&&xCri(q)&&(!q.dono0||q.dono0===me)){n+=dv;src.push(q.n+' (Dungeon Delver)');}return {n,src};}
"""
OLD2 = """  if(sala==='Throne of the Dead Three'){await xTrono();xSobe();xTudo();return;}
  if(sala==="Mad Wizard's Lair"){await xLair();xSobe();xTudo();return;}
  xGatTx({n:sala,k:'',img:''},tx,'sala da masmorra');xSobe();xTudo();}"""
NEW2 = """  /*R84c*/const vz=xSalaVezes();if(vz.n>1)xLog(`${sala}: a habilidade da sala dispara ${vz.n} vezes (${vz.src.join(', ')})`);
  if(sala==='Throne of the Dead Three'){for(let q=0;q<vz.n;q++)await xTrono();xSobe();xTudo();return;}
  if(sala==="Mad Wizard's Lair"){for(let q=0;q<vz.n;q++)await xLair();xSobe();xTudo();return;}
  for(let q=0;q<vz.n;q++)await xGatTx({n:sala,k:'',img:''},tx,q?'sala da masmorra, de novo':'sala da masmorra');xSobe();xTudo();}"""
P = [
 ("/*R84a*/", "async function xGatTx(c,m,rot,tc){", "async function xGatTx(c,m,rot,tc){" + N1),
 ("/*R84b*/", "async function xVenture(nm,und){", N2F + "async function xVenture(nm,und){"),
 ("/*R84c*/", OLD2, NEW2),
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
