// gen.js: teste genérico "efeito por carta" para qualquer lista (window.__NS). Resultado em window.__G[nome] = {st, f:[falhas], i:[info]}.
// Precisa do base.js antes. Não confia em "não deu erro": confere que o estado da mesa mudou.
window.__G=window.__G||{};(async()=>{const {LG,EV}=T;const ST=T.ST;
 const NS=window.__NS,AUX=['Grizzly Bears','Hill Giant','Craw Wurm','Ornithopter','Glorious Anthem','Sol Ring','Forest','Plains','Island','Swamp','Mountain','Wastes','Lightning Bolt','Divination','Llanowar Elves'];
 await T.ini([...new Set([...NS,...AUX])]);
 const vel=async ms=>{let q0=0;for(let i=0;i<160;i++){await new Promise(q=>ST(q,50));const P=X.sala.pilha||[];if(P.length){q0=0;const top=P[P.length-1];const nv=[];let rest;try{rest=xResolve(top,P.slice(0,-1),nv);if(rest&&rest.then)rest=await rest;}catch(e){LG.push('ERRO resolve '+e.message+' '+String(e.stack).split('\n')[1]);rest=P.slice(0,-1);}X.sala.pilha=rest||[];EV.push(...nv);}else{q0+=50;if(q0>=Math.max(ms||0,450))break;}}try{xVarre();}catch(e){LG.push('ERRO xVarre '+e.message);}};
 const cheio=()=>{for(const k of 'WUBRGC')X.eu.pool[k]=12;};
 const mesa=()=>{T.reset();const e=X.eu,o=X.ops.a;e.bib=[];for(const n of ['Forest','Grizzly Bears','Sol Ring','Lightning Bolt','Plains','Hill Giant','Island','Divination','Swamp','Llanowar Elves','Mountain','Ornithopter','Forest','Craw Wurm','Wastes'])e.bib.push(xCarta(n));
  for(const n of ['Grizzly Bears','Hill Giant','Forest','Forest'])T.eu(n);for(const n of ['Craw Wurm','Ornithopter','Glorious Anthem','Sol Ring','Forest'])T.op(n);
  for(const n of ['Lightning Bolt','Grizzly Bears'])T.eu(n,'cem');for(const n of ['Divination','Hill Giant'])T.op(n,'cem');for(const n of ['Wastes','Wastes','Wastes'])T.eu(n,'mao');for(let i=0;i<5;i++)o.mao.push(xCarta('Wastes'));X.eu.vida=X.ops.a.vida=30;cheio();};
 const foto=()=>{const z=p=>[p.vida,p.ven||0,p.mao.length,p.bib.length,p.cem.length,p.exi.length,p.campo.map(c=>c.n+':'+(c.cnt||0)+':'+(c.tap?1:0)+':'+(c.an?1:0)+':'+(c.dn||0)+':'+(c.tp||0)+(c.tt||0)+':'+JSON.stringify(c.mk||{})+':'+[...xPT(c).kw].length).sort().join('|'),JSON.stringify(p.emb||[]).length,(p.cmdz||[]).length];return JSON.stringify([z(X.eu),z(X.ops.a),EV.length,(X.sala.pilha||[]).length,X.eu.ven||0,X.eu.mm||0,X.eu.dbl||0,X.eu.ter||0,Object.keys(X.eu).length]);};
 const ruim=()=>LG.filter(t=>/ainda não|⚠|sem script|ERRO|não sabe|sem a carta|não está anexada/i.test(t));
 const pausa=(p,ms)=>Promise.race([p,new Promise(q=>ST(()=>q('TRAVOU'),ms))]);
 for(const n of NS){if(window.__G[n])continue;const r={st:'ok',f:[],i:[]};window.__G[n]=r;const F=(k,d)=>{r.f.push(k+(d?': '+String(d).slice(0,220):''));r.st='falha';};
  try{mesa();const c=xCarta(n);const i=xInfo(c);if(!i||(!i.tipo&&!i.tx&&!i.custo)){r.i.push('carta sem dados no banco');}
   const tipo=i.tipo||'',tx=xNorm(i.tx||'',n);
   // 1) conjurar / jogar
   X.eu.mao.push(c);LG.length=0;EV.length=0;const f0=foto();window.__pick=null;
   const q=await pausa((async()=>{try{await xConjura('mao',c.k);}catch(e){LG.push('ERRO xConjura '+e.message+' '+String(e.stack).split('\n')[1]);}await vel(60);})(),9000);
   if(q==='TRAVOU')F('TRAVOU ao conjurar');
   const noCampo=X.eu.campo.find(z=>z.n===c.n||z.k===c.k);
   if(/Instant|Sorcery/.test(tipo)){if(foto()===f0)F('VAZIO: a mágica resolveu e nada mudou na mesa',LG.slice(-3).join(' / '));}
   else if(i.perm&&!i.land&&!noCampo&&!LG.some(t=>/saiu do campo|foi pro cemitério|morreu|sacrific|exilad/i.test(t))&&!X.eu.cem.some(z=>z.k===c.k&&/Aura/.test(tipo)))F('NÃO ENTROU no campo',LG.slice(-3).join(' / '));
   if(noCampo&&/(?:^|\n)When (?:this|[^\n]{0,40}?) enters(?: the battlefield)?[ ,]/i.test(tx)&&!/\bif\b[^\n]{0,30}\bcast\b/i.test(tx)&&!LG.some(t=>/gatilho|resolveu|entrou:/i.test(t)&&t.includes(n.split(' // ')[0].split(',')[0])))F('ETB não disparou',LG.slice(-3).join(' / '));
   for(const b of ruim())F('MOTOR',b);
   // 2) habilidades ativadas
   if(noCampo){let hs=[];try{hs=xHabs(noCampo)||[];}catch(e){F('ERRO xHabs',e.message);}
    for(let j=0;j<Math.min(hs.length,4);j++){const h=hs[j];if(h.mana&&!h.tx)continue;LG.length=0;EV.length=0;noCampo.tap=0;noCampo.sk=0;noCampo.lt=-1;cheio();X.sala.pilha=[];X.sala.fase=1;const f1=foto();
     const q2=await pausa((async()=>{try{await xAtiva(noCampo.k,j);}catch(e){LG.push('ERRO xAtiva '+e.message);}await vel(60);})(),9000);if(q2==='TRAVOU'){F('TRAVOU na habilidade '+(j+1),h.tx);continue;}
     const av=LG.filter(t=>/^AVISO /.test(t));const rb=ruim();for(const b of rb)F('MOTOR hab '+(j+1),b);
     if(!rb.length&&foto()===f1&&!av.length)F('VAZIO hab '+(j+1)+': ativou e nada mudou',(h.rot||h.cu||'')+' '+String(h.tx||'').slice(0,90)+' | '+LG.slice(-2).join(' / '));}}
   // 3) anexo: aura/equipamento em criatura + combate
   if(noCampo&&(i.equip||i.aura)&&/creature/i.test(tx)){mesa();const b=T.eu('Grizzly Bears');const q=T.eu(n);q.an=b.k;try{xVarre();}catch(e){F('ERRO anexar',e.message);}const pt=xPT(b),kw=[...pt.kw];
    const m=tx.match(/(?:Equipped|Enchanted) creature gets ([+-]\d+)\/([+-]\d+)(?![^\n.]*(?:for each|as long as|where X))/);if(m&&!/as long as|for each|where X|instead/i.test(tx.split('\n').find(l=>l.includes(m[0]))||'')){if(pt.p!==2+(+m[1])||pt.t!==2+(+m[2]))F('ANEXO P/R errado',`esperado ${2+(+m[1])}/${2+(+m[2])}, deu ${pt.p}/${pt.t}`);}
    const km=tx.match(/(?:Equipped|Enchanted) creature (?:gets [+-]\d+\/[+-]\d+,? and )?(?:has|gains) ([a-z ,]+?)(?:\.|\n|$| and "| as long| and (?:is|can))/);
    if(km)for(const w of km[1].split(/,\s*|\s+and\s+/).map(x=>x.trim()).filter(x=>KWS.includes(x)))if(!kw.includes(w))F('ANEXO sem palavra-chave',w);
    const qa=tx.match(/(?:Equipped|Enchanted) creature [^\n]*?has "(\{[^"]*?\}[^"]*?): ([^"]+)"/);if(qa){let hs=[];try{hs=xHabs(b);}catch(e){}{const nz=y=>String(y).toLowerCase().replace(/this creature|grizzly bears/g,'').replace(/[^a-z]/g,'');if(!hs.some(h=>nz(h.tx).includes(nz(qa[2]).slice(0,18))))F('ANEXO não deu a habilidade',qa[0].slice(0,90));}}
    const qt=tx.match(/(?:Equipped|Enchanted) creature [^\n]*?"((?:Whenever|At the beginning|When)[^"]+)"/);if(qt&&!String(xInfo(b).tx||'').toLowerCase().includes(qt[1].slice(0,25).toLowerCase())&&!/deals combat damage/.test(qt[1]))F('ANEXO não deu o gatilho',qt[1].slice(0,90));
    LG.length=0;const q3=await pausa((async()=>{try{await T.ataca([b]);await T.dano();await vel(60);}catch(e){LG.push('ERRO combate '+e.message);}})(),9000);if(q3==='TRAVOU')F('TRAVOU no combate');for(const x of ruim())F('MOTOR combate',x);
    if(i.equip&&i.eq&&!(i.eqV||[]).length&&/^\{\d+\}$/.test(i.eq)){mesa();const b2=T.eu('Hill Giant'),q4=T.eu(n);for(const k of 'WUBRGC')X.eu.pool[k]=0;const N=+i.eq.slice(1,-1);X.eu.pool.C=N;await pausa(T.equipa(q4,b2),6000);if(q4.an!==b2.k||X.eu.pool.C!==0)F('EQUIPAR custo/anexo errado',`custo ${i.eq}, an=${q4.an===b2.k}, sobrou ${X.eu.pool.C}`);}}
   // 4) saga: todos os capítulos
   if(noCampo&&i.saga){const mx=i.sagaMax||3;for(let L=(noCampo.lore||0)+1;L<=mx&&X.eu.campo.includes(noCampo);L++){LG.length=0;const q5=await pausa((async()=>{try{await xLore(noCampo);}catch(e){LG.push('ERRO xLore '+e.message);}await vel(100);})(),9000);if(q5==='TRAVOU'){F('TRAVOU no capítulo '+L);break;}for(const x of ruim())F('MOTOR cap '+L,x);if(!LG.some(t=>/resolveu/.test(t)))F('SAGA cap '+L+' não resolveu nada',LG.slice(-2).join(' / '));}}
  }catch(e){F('ERRO geral',e.message+' '+String(e.stack).split('\n')[1]);}
  r.f=[...new Set(r.f)];}
 window.__G.__fim=(window.__G.__fim||0)+1;})();'rodando'
