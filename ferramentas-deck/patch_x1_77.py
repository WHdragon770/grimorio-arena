#!/usr/bin/env python3
"""Lote 77 de 03/12/2026 do Claude do PC (Edigar) no X1.
MT1: report deixa de salvar no PC da pessoa. Manda pro receptor central (Apps Script -> planilha + pasta no Drive) via GA_REP_URL.
     Se falhar ou ainda não tiver URL, fica numa fila no localStorage (ga_rep_fila) e reenviado ao abrir o site / no próximo report.
MT2: GA_REP_URL (trocar a URL: python3 -I patch_x1_77.py index.html URL). Reaplicável, depois do patch_x1_76.py."""
import sys, re
URL = sys.argv[2] if len(sys.argv) > 2 else 'https://script.google.com/macros/s/AKfycbw_0yFaDJW8qnNe0n9BYtr5O1o-p4FALTpBulQM0OOjohSDVtXDeiqbcm3Arw49nS0j/exec'
NOVO = r"""let onde='';/*MT1*/const env=await xRepEnvia({nome,nota,cod:X.cod||'',txt,ua:navigator.userAgent});onde=env?'servidor':'fila (manda quando der)';"""
FUN = r"""/*MT2*/const GA_REP_URL='__URL__';
function xRepFila(){try{return JSON.parse(localStorage.getItem('ga_rep_fila')||'[]');}catch(er){return [];}}
async function xRepPost(r){if(!GA_REP_URL)return false;try{await fetch(GA_REP_URL,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(r)});return true;}catch(er){return false;}}
async function xRepEnvia(r){const F=xRepFila();if(r)F.push(r);const resto=[];let ok=!!r;for(const q of F){if(await xRepPost(q))continue;resto.push(q);if(q===r)ok=false;}try{localStorage.setItem('ga_rep_fila',JSON.stringify(resto.slice(-20)));}catch(er){}return ok;}
setTimeout(()=>{if(xRepFila().length)xRepEnvia(null);},8000);
async function xReport(){"""
def aplica(s, url):
    feitos = []
    if '/*MT1*/' not in s:
        m = re.search(r"let onde='';try\{const h=await xRepPasta\(1\);.*?onde='downloads';\}catch\(er\)\{\}\}", s, re.S)
        if not m: return None, 'MT1 âncora'
        s = s[:m.start()] + NOVO + s[m.end():]; feitos.append('MT1')
    if '/*MT2*/' not in s:
        if s.count('async function xReport(){') != 1: return None, 'MT2 âncora'
        s = s.replace('async function xReport(){', FUN.replace('__URL__', url)); feitos.append('MT2')
    elif url:
        s = re.sub(r"const GA_REP_URL='[^']*';", "const GA_REP_URL='%s';" % url, s); feitos.append('URL')
    s = s.replace('🐞 Report salvo (${nome}) em ${onde', '🐞 Report enviado (${nome}): ${onde')
    return s, feitos
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    r, info = aplica(s, URL)
    if r is None: print('FALHOU', info); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(r); print('aplicados', info)
