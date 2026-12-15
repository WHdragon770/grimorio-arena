# patch_x1_133: os 5 prompt() nativos que sobraram perguntam no diálogo do jogo: comprar até N (local e do oponente), Hailfire, dividir dano entre alvos e escolher habilidade (ktEsc).
# No resolvedor entra pergN (igual ao perg, mas guarda o texto digitado; cancelar = valor padrão). Nos eventos do oponente o ramo vira async e usa xDlgP.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("const perg=(s,msg,j0,o)=>{",
    "/*R133*/const pergN=(s,msg,j0,def,o)=>{const r=xRsp(s,it.id||it.k);if(r!=null)return r;const res=st.slice(st.indexOf(s)),it2=Object.assign({},it,{al:(it.al||[]).slice(j0),ult0:ult});setTimeout(async()=>{const v=await xDlgAbre(msg,Object.assign({p:1,def,t:it.nm},o||{}));xRsp(s,it.id||it.k,v==null?String(def):String(v));xFazDepois(res,it2);},150);if(feito.length)xLog(`${it.nm} resolveu: ${feito.join(' · ')}`);return null;};const perg=(s,msg,j0,o)=>{"),
   ("else if(v.op==='compraAte'){let q=v.n;if(v.ate&&!XBOT){const r=parseInt(prompt(`${v.nm} de ${xNomeU(v.de)}: comprar quantas (0 a ${v.n})?`,String(v.n)),10);q=isNaN(r)?v.n:Math.max(0,Math.min(v.n,r));}for(let z=0;z<q&&e.bib.length;z++)xCmp1(e);xLog(`${v.nm}: você comprou ${q}`);xSobe();xPintaEu();}",
    "else if(v.op==='compraAte')(async()=>{let q=v.n;if(v.ate&&!XBOT){const r=parseInt(await xDlgAbre(`${v.nm} de ${xNomeU(v.de)}: comprar quantas (0 a ${v.n})?`,{p:1,def:String(v.n),t:v.nm,sim:'Comprar'}),10);q=isNaN(r)?v.n:Math.max(0,Math.min(v.n,r));}for(let z=0;z<q&&e.bib.length;z++)xCmp1(e);xLog(`${v.nm}: você comprou ${q}`);xSobe();xPintaEu();})();"),
   ("else if(v.op==='hailfire'){const n=v.n||0;let vida=0;if(!XBOT&&n){const r=parseInt(prompt(",
    "else if(v.op==='hailfire')(async()=>{const n=v.n||0;let vida=0;if(!XBOT&&n){const r=parseInt(await xDlgP("),
   ("xLog(`${v.nm} de ${xNomeU(v.de)}: ${feito.join(', ')||'nada'}`);xVarre();xSobe();xPintaEu();}",
    "xLog(`${v.nm} de ${xNomeU(v.de)}: ${feito.join(', ')||'nada'}`);xVarre();xSobe();xPintaEu();})();"),
   ("else{const r=prompt(`${it.nm}: quanto dos ${it.dvR} de dano vai em ${xAlvoNome(t0)}? (sobra pelo menos 1 pra cada um dos outros ${nx} alvo(s))`,String(Math.max(1,it.dvR-nx)));q=",
    "else{const r=pergN(s,`${it.nm}: quanto dos ${it.dvR} de dano vai em ${xAlvoNome(t0)}? (sobra pelo menos 1 pra cada um dos outros ${nx} alvo(s))`,jS,String(Math.max(1,it.dvR-nx)),{sim:'Causar'});if(r===null)return rest;q="),
   ("if(!XBOT&&s.ks.length>1){const r=prompt(`${it.nm}: qual habilidade? ${s.ks.map((x,i)=>(i+1)+' = '+(KPT[x]||x)).join(', ')}`,'1');",
    "if(!XBOT&&s.ks.length>1){const r=pergN(s,`${it.nm}: qual habilidade? ${s.ks.map((x,i)=>(i+1)+' = '+(KPT[x]||x)).join(', ')}`,jS,'1',{sim:'Escolher'});if(r===null)return rest;"),
   ("if(s.ate&&!XBOT){const r=parseInt(prompt(`${it.nm}: comprar quantas (0 a ${n})?`,String(n)),10);",
    "if(s.ate&&!XBOT){const r0=pergN(s,`${it.nm}: comprar quantas (0 a ${n})?`,jS,String(n),{sim:'Comprar'});if(r0===null)return rest;const r=parseInt(r0,10);"),
   ("const rest=st.slice(si+1).filter(o=>o.op==='danoDiv').length,t0=(it.al||[])[j],nx=(it.al||[]).slice(j+1,j+1+rest)",
    "const rdv=st.slice(si+1).filter(o=>o.op==='danoDiv').length,t0=(it.al||[])[j],nx=(it.al||[]).slice(j+1,j+1+rdv)"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 133')
