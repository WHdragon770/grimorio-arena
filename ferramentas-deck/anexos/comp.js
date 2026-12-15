// comp.js: compila TODAS as partes do script (mágica, habilidades, gatilhos, capítulos) e lista os passos 'nao' (o motor avisaria "ainda não faz")
window.__C={};window.__Cfim=0;(async()=>{const NS=window.__NS;for(let i=0;i<NS.length;i+=200){await fgCarrega(NS.slice(i,i+200));}await new Promise(r=>setTimeout(r,1500));
 const nao=(st,o)=>{for(const x of st||[]){if(!x||typeof x!=='object')continue;if(x.op==='nao')o.push(String(x.d||''));if(Array.isArray(x.st))nao(x.st,o);if(Array.isArray(x.ops))for(const y of x.ops)nao(y&&y.st,o);if(Array.isArray(x.ch))for(const y of x.ch)if(y&&(y.lado==='eu'||y.lado==='ele')){try{nao(xVilSt(x.fn||window.__cn,y.k,y.lado==='ele'?1:0),o);}catch(e){}}}return o;};
 X.__mudo=1;for(const n of NS){window.__cn=n;const s0=FG.get(fgN(n));if(!s0){continue;}const L=[];for(const s of [s0,s0.alt].filter(Boolean)){let P=[];try{P=fgPartes(s);}catch(e){L.push(['erro','partes: '+e.message]);continue;}
  for(const p of P){if(p.api==='Mana'||p.api==='ManaReflected')continue;let st=[];try{st=fgCadeia(p.d,p.api,{eu:xUid(),src:'',sv:s.sv||{}});}catch(e){continue;}
   for(const t of nao(st,[]))L.push([p.tipo==='T'?'gatilho':p.tipo==='AB'?'habilidade':'efeito',t]);}}
  if(L.length)window.__C[n]=L.slice(0,6);}X.__mudo=0;window.__Cfim=1;})();'ok'
