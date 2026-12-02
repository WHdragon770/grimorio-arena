// espelho.js: toda permanente do Forge, do meu lado vs do lado do oponente (mesa espelhada). Diferença = cálculo que depende de quem olha.
(async()=>{
 const t0=Date.now();
 if(!window.__FGALL){for(let i=0;i<64;i++){const j=await fetch('fg/'+i+'.json').then(r=>r.json());for(const k in j)FG.set(k,j[k]);FGOK.add(i);}window.__FGALL=1;}
 for(const f of ['xPintaEu','xPintaOp','xPinta','xTudo','xPintaFase'])window[f]=()=>0;window.xEvia=()=>0;
 CT.u={uid:'eu',displayName:'T'};X.cod='BOTES';
 const K=n=>{try{return xCarta(n);}catch(e){return null;}};const L=a=>a.map(K).filter(Boolean);
 const pl=(o)=>Object.assign({nome:'T',deck:'d',vida:20,ven:0,ven2:0,dc:0,imp:0,mull:0,bib:[],mao:[],campo:[],cem:[],exi:[],cmdz:[],pool:xPool0(),ter:0,tv:0,tl:3,gv:'',fv:'',evs:[],atr:[],emb:[]},o);
 const O=pl({vida:37,bib:L(Array(25).fill('Forest')),mao:L(['Lightning Bolt','Forest','Grizzly Bears','Divination','Sol Ring','Pacifism']),
   cem:L(['Grizzly Bears','Lightning Bolt','Divination','Forest','Sol Ring','Pacifism','Chandra, Torch of Defiance','Serra Angel','Island','Llanowar Elves','Wall of Stone']),
   exi:L(['Mulldrifter','Fog']),campo:L(['Plains','Island','Swamp','Mountain','Forest','Sol Ring','Spellbook','Grizzly Bears','Llanowar Elves'])});
 const V=pl({vida:4,bib:L(['Island','Island']),campo:L(['Grizzly Bears'])});
 const B=pl({vida:15,campo:L(['Forest'])}),C=pl({vida:15,campo:L(['Island'])});
 const bearO=O.campo.find(c=>c.n==='Grizzly Bears'),bearV=V.campo[0];
 const lado=(dono,vez)=>{X.__fct=null;if(dono==='eu'){X.eu=O;X.ops={a:V,b:B,c:C};}else{X.eu=V;X.ops={a:O,b:B,c:C};}X.op=X.ops.a;
   const vz=vez==='dono'?dono:(dono==='eu'?'a':'eu');X.sala={turno:6,fase:1,vez:vz,jog:['eu','a','b','c'],max:4,pilha:[],pri:vz,nomes:{a:'A',b:'B',c:'C'}};X.fim=0;};
 const sg=c=>{try{const v=xPT(c);return v.p+'/'+v.t+' '+[...v.kw].sort().join(',')+(v.pz?' pz'+v.pz:'');}catch(e){return 'ERRO '+e.message;}};
 const bl=(a,b)=>{try{const r=xBlqErr(a,b)||'';return /travessia/.test(r)?'':r;}catch(e){return 'ERRO '+e.message;}};
 const dif=[],errs=[];let n=0;
 for(const [nm,s] of FG){const ty=String(s.ty||'');if(!/\b(Creature|Artifact|Enchantment|Planeswalker|Land|Battle)\b/.test(ty))continue;
   const c=K(nm);if(!c)continue;n++;const cri=/Creature/.test(ty);
   const anx=/\b(Aura|Equipment)\b/.test(ty)&&!/Creature/.test(ty);
   for(const vez of (anx?['dono','outro','an_meu','an_dele']:['dono','outro'])){
     delete c.an;if(vez==='an_meu')c.an=bearO.k;if(vez==='an_dele')c.an=bearV.k;
     lado('eu',vez.startsWith('an')?'dono':vez);O.campo.push(c);const a=[cri?sg(c):'',sg(bearO),sg(bearV),bl(bearO,bearV),cri?bl(c,bearV):'',cri?String(xProtDe(c,bearV)):''];O.campo.pop();
     lado('a',vez.startsWith('an')?'dono':vez);O.campo.push(c);const b=[cri?sg(c):'',sg(bearO),sg(bearV),bl(bearO,bearV),cri?bl(c,bearV):'',cri?String(xProtDe(c,bearV)):''];O.campo.pop();
     if(a.join('|')!==b.join('|')){dif.push({nm,vez,meu:a,dele:b,tx:String(xInfo(c).tx||'').slice(0,160)});break;}}delete c.an;
   if(n%2000===0)console.log('esp',n);}
 window.__ESP={n,dif,ms:Date.now()-t0};return 'n '+n+' dif '+dif.length+' ms '+(Date.now()-t0);
})()
