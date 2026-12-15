#!/usr/bin/env python3
"""Lote 130 (15/12/2026, áudio do Edigar sobre o deck "Como treinar o seu anão" da Magda, Brazen Outlaw).
- V130a: xFiltro entende plural irregular do tipo: Dwarves→Dwarf, Elves→Elf, Wolves→Wolf, Allies→Ally
  ("Other Dwarves you control get +1/+0" da Magda não dava nada; mesmo erro em qualquer "Other Elves/Wolves...").
- V130b: gatilho "Whenever ... becomes tapped" (Forge Mode$ Taps) não existia no motor. Agora xTapsVe (chamado no
  xSobe) compara quem estava desvirado e ficou virado (ataque, tripular, custo {T}, efeito) e dispara o gatilho das
  cartas do campo (Magda: anão virado = Tesouro; Hangar Scrounger: Card.Self). Carta que entra virada não dispara.
Reaplicável (marca V130a/V130b)."""
import sys

TAPS = r"""/*V130b gatilho "becomes tapped" (Mode$ Taps)*/
function xTapsVe(){const e=X.eu;if(!e||!Array.isArray(e.campo))return;if(X.__tapE!==e){X.__tapE=e;X.__tapM=new Map();}const M=X.__tapM,vivos=new Set(),novos=[];
  for(const c of e.campo){vivos.add(c.k);const a=M.get(c.k);M.set(c.k,c.tap?1:0);if(a===0&&c.tap)novos.push(c);}
  for(const k of [...M.keys()])if(!vivos.has(k))M.delete(k);if(!novos.length)return;const me=xUid();
  for(const src of e.campo){const sc=fgDe(src);if(!sc||!sc.T)continue;for(const l of sc.T){const p=fgPP(l).d;if(p.Mode!=='Taps')continue;const v=p.ValidCard||'Card';
    const m=String(p.TriggerDescription||'').replace(/CARDNAME|NICKNAME/g,src.n).match(/becomes tapped, ([\s\S]+)$/i);if(!m)continue;
    for(const c of novos){let ok=false;try{ok=/^Card\.Self$/.test(v)?c.k===src.k:fgValid(c,v,{eu:me,src:src.k,sv:sc.sv||{}});}catch(er){}if(!ok)continue;
      setTimeout(()=>{try{xGatTx(src,m[1],'virou',{tk:c.k});}catch(er){}},250);}}}}
"""

R = [
 ("return new RegExp('\\\\b'+x.replace(/s$/,'').replace(/[^a-z-]/g,''),'i').test(i.tipo+(c.tok?' '+c.n:''));}));}",
  "/*V130a*/const ty=i.tipo+(c.tok?' '+c.n:'');return [x.replace(/s$/,''),x.replace(/ves$/,'f'),x.replace(/ies$/,'y')].some(y=>new RegExp('\\\\b'+y.replace(/[^a-z-]/g,''),'i').test(ty));}));}"),
 ("function xSobe(){clearTimeout(X.tm);", TAPS + "function xSobe(){/*V130b*/try{xTapsVe();}catch(er){}clearTimeout(X.tm);"),
]

def aplica(s):
    if '/*V130a*/' in s: return s, 'já estava'
    for a, b in R:
        assert s.count(a) == 1, (s.count(a), a[:90])
        s = s.replace(a, b)
    return s, 'ok'

if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    s = open(p, encoding='utf-8').read(); s, r = aplica(s)
    open(p, 'w', encoding='utf-8').write(s); print('130', r)
