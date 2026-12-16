import pathlib,sys
p=pathlib.Path(__file__).resolve().parent.parent/'index.html';s=p.read_text()
def r(a,b,n=1):
  global s
  c=s.count(a)
  if c!=n:sys.exit(f'contagem {c}!={n}: {a[:80]}')
  s=s.replace(a,b)
# X150a: estática do cemitério "As long as this card is in your graveyard (and you control a X), creatures you control have K" (Anger)
r("  /* E20 da própria carta */if(se){","  /*X150a*/if(xInfo(c).cri||c.tok||xCri(c)){const pl=X.eu&&X.eu.campo.includes(c)?X.eu:Object.values(X.ops||{}).find(o=>(o.campo||[]).includes(c));if(pl&&(pl.cem||[]).length)for(const g of pl.cem){const m=String(xInfo(g).tx||'').match(/As long as this card is in your graveyard(?: and you control an? (\\w+))?, creatures you control have ([a-z ]+)\\./i);if(!m)continue;if(m[1]&&!pl.campo.some(l=>new RegExp('\\\\b'+m[1]+'\\\\b').test(String(xInfo(l).tipo||''))))continue;const k=m[2].toLowerCase().trim();if(KWS.includes(k))kw.add(k);}}\n  /* E20 da própria carta */if(se){")
# X150b: manutenção devolve carta do cemitério pra mão (Squee)
r("function xGatManut(){return xGatCampo(","function xGatManut(){xManutCem();return xGatCampo(")
r("function xMorre(c){","function xManutCem(){const e=X.eu;for(const c of e.cem.slice()){const tx=String(xInfo(c).tx||'');if(!/^At the beginning of your upkeep, (?:you may )?return this card from your graveyard to your hand\\.?$/im.test(tx))continue;setTimeout(async()=>{if(!e.cem.includes(c))return;if(!XBOT&&/you may return this card/i.test(tx)&&!await xDlgC(`${c.n}: voltar do cemitério pra mão?`))return;const ix=e.cem.indexOf(c);if(ix<0)return;e.cem.splice(ix,1);e.mao.push(c);xLog(`${c.n}: voltou do cemitério pra mão (manutenção)`);xSobe();xPintaEu();},150);}}\nfunction xMorre(c){")
# X150c: cópia Forge com NonLegendary (Irenicus's Vile Duplication)
r("return put({op:'copiaP',al:al||'',n,kws,eot,","return put({op:'copiaP',al:al||'',n,kws,nleg:d.NonLegendary?1:0,eot,")
r("if(s.kws.length)q.kt=[...s.kws];","if(s.kws.length)q.kt=[...s.kws];if(s.nleg)q.nLeg=1;")
# X150d: regra da lendária ignora cópia marcada não lendária (nLeg)
r("for(const c of e.campo){if(c.fd)continue;const i=xInfo(c);if(!/\\bLegendary\\b/","for(const c of e.campo){if(c.fd||c.nLeg)continue;const i=xInfo(c);if(!/\\bLegendary\\b/")
p.write_text(s)
