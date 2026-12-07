// base.js: mesa de teste "efeito por carta" (página ?bot=1). Define window.T com helpers; os casos ficam em casos_*.js.
window.__R=[];window.T=(()=>{
 const R=window.__R,ST=window.setTimeout.bind(window);
 const ok=(n,c,i)=>R.push((c?'OK    ':'FALHA ')+n+(c?'':(i!=null?' | '+String(i).slice(0,320):'')));
 for(const f of ['xPintaEu','xPintaOp','xPinta','xTudo','xPintaFase','xVelUp'])window[f]=()=>0;
 const EV=[];window.xEvia=v=>EV.push(v);window.confirm=()=>true;window.prompt=(t,d)=>d==null?'1':String(d);window.xDlgC=async()=>true;window.xDlgP=async(t,d)=>d==null?'1':String(d);
 window.__pick=null;window.xEscolhe=async(t,l)=>{if(!l.length){LG.push('AVISO escolha vazia: '+t);return '';}const p=window.__pick?window.__pick(t,l):l[0];if(!p)return '';return p.jog!=null?'P:'+p.jog:p.st?'S:'+p.st.id:p.c.k;};
 window.setTimeout=(f,ms)=>{if(typeof f==='function'&&(ms||0)<=2600){try{const q=f();if(q&&q.catch)q.catch(e=>LG.push('ERRO async '+e.message));}catch(e){LG.push('ERRO timer '+e.message+' '+String(e.stack).split('\n')[1]);}}return 0;};
 const LG=[];const xl0=window.xLog;window.xLog=t=>{LG.push(String(t));};window.xAv=t=>{LG.push('AVISO '+t);};window.bToast=t=>{LG.push('AVISO '+t);};
 CT.u={uid:'eu',displayName:'T'};X.cod='BOTTR';
 const mk=v=>({nome:'T',deck:'d',vida:v,ven:0,dc:0,imp:0,mull:0,bib:[],mao:[],campo:[],cem:[],exi:[],cmdz:[],pool:xPool0(),ter:0,tv:0,tl:3,gv:'',fv:'',evs:[],atr:[]});
 const T={R,EV,LG,ok,ST,
  async ini(nomes){window.__xmk=xMock();await __xmk.collection('x1').doc('BOTTR').set({});await fgCarrega(nomes);await new Promise(r=>ST(r,2500));},
  reset(){X.eu=mk(40);X.ops={a:mk(40)};X.op=X.ops.a;X.sala={turno:5,fase:1,vez:'eu',jog:['eu','a'],max:2,pilha:[],pri:'eu',nomes:{a:'A'}};X.fim=0;EV.length=0;LG.length=0;X.tt=null;X.__lendP={};window.__pick=null;
   for(let i=0;i<10;i++)X.eu.bib.push(xCarta('Wastes'));for(let i=0;i<5;i++)X.ops.a.bib.push(xCarta('Wastes'));},
  eu(n,z){const c=xCarta(n);c.sk=0;(z?X.eu[z]:X.eu.campo).push(c);return c;},
  op(n,z){const c=xCarta(n);c.sk=0;(z?X.ops.a[z]:X.ops.a.campo).push(c);return c;},
  mana(n,cor){X.eu.pool[cor||'C']+=n;},
  // resolve a pilha (gatilhos/mágicas) como se todos passassem
  async pilha(ms){await new Promise(q=>ST(q,ms||400));for(let i=0;i<12&&(X.sala.pilha||[]).length;i++){const P=X.sala.pilha,top=P[P.length-1];const nv=[];let rest;try{rest=xResolve(top,P.slice(0,-1),nv);if(rest&&rest.then)rest=await rest;}catch(e){LG.push('ERRO resolve '+e.message+' '+String(e.stack).split('\n')[1]);rest=P.slice(0,-1);}X.sala.pilha=rest||[];EV.push(...nv);await new Promise(q=>ST(q,500));}try{xVarre();}catch(e){LG.push('ERRO xVarre '+e.message);}},
  async equipa(q,alvo,cu){window.__pick=(t,l)=>l.find(x=>x.c===alvo)||l[0];X.sala.fase=1;X.sala.pilha=[];try{await xEquipa(q.k,cu);}catch(e){LG.push('ERRO xEquipa '+e.message);}window.__pick=null;await T.pilha();},
  async ataca(cs,alvo){X.sala.fase=2;for(const c of cs){c.atk=1;c.alv=alvo||'P:a';if(!xPT(c).kw.has('vigilance'))c.tap=1;}try{await xAtkOk(cs);}catch(e){LG.push('ERRO xAtkOk '+e.message);}await T.pilha();},
  async dano(){try{xDano();}catch(e){LG.push('ERRO xDano '+e.message+' '+String(e.stack).split('\n')[1]);}await T.pilha(1200);},
  async conj(c,pick){window.__pick=pick||null;const z=X.eu.mao.includes(c)?'mao':X.eu.cem.includes(c)?'cem':'mao';X.sala.fase=1;try{await xConjura(z,c.k);}catch(e){LG.push('ERRO xConjura '+e.message+' '+String(e.stack).split('\n')[1]);}await T.pilha(800);window.__pick=null;},
  kw(c){return [...xPT(c).kw];},
  ruins(){return LG.filter(t=>/ainda não|⚠|sem script|\bERRO\b|não sabe|sem a carta|não está anexada/i.test(t));},
  // fim do caso: avisos do motor contam como falha
  fecha(n){const r=T.ruins();ok(n+': sem aviso do motor',!r.length,r.join(' / '));},
 };return T;})();'base ok'
