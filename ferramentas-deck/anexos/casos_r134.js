(async()=>{const {ok,LG,EV}=T;const R=window.__R;await T.ini(['Magda, Brazen Outlaw','Dwarven Mauler','Clock of Omens','Reckoner Bankbuster','Smuggler\'s Copter','Sol Ring','Shivan Dragon','Grizzly Bears','Treasure','Mountain','Wastes']);
const TZ=async()=>{const a=X.eu.campo.slice();await xFicha('Tesouro',null,null,[],1,1,1,true);return X.eu.campo.find(c=>!a.includes(c));};const tes=()=>X.eu.campo.filter(c=>/Treasure|Tesouro/i.test(c.n)).length;const mk0=window.xMarca;
// Magda: sacrificar 5 Tesouros busca artefato/Dragão
T.reset();X.sala.fase=1;X.sala.vez=xUid();const mg=T.eu('Magda, Brazen Outlaw');for(let i=0;i<5;i++)await TZ();X.eu.bib.push(xCarta('Sol Ring'),xCarta('Grizzly Bears'),xCarta('Shivan Dragon'));xSobe();
let hs=xHabs(mg);LG.push('HABS '+JSON.stringify(hs.map(h=>h.tx||h.d||'')).slice(0,300));const hi=hs.findIndex(h=>/Treasure/i.test(JSON.stringify(h)));ok('Magda: habilidade sacrificar 5 Tesouros aparece',hi>=0,LG.slice(-1)[0]);
if(hi>=0){window.__pick=(t,l)=>l.find(x=>(x.c||{}).n==='Shivan Dragon')||l[0];window.xMarca=async(t,it,mn,mx)=>it.slice(0,Math.max(mn,1)).map(o=>o.k);X.sala.pilha=[];await xAtiva(mg.k,hi);await T.pilha(1000);window.xMarca=mk0;
 ok('Magda: sacrificou 5 Tesouros',tes()===0,tes()+' '+LG.slice(-4).join(' / '));ok('Magda: Dragão/artefato entrou no campo',X.eu.campo.some(c=>/Shivan Dragon|Sol Ring/.test(c.n)),X.eu.campo.map(c=>c.n).join(',')+' | '+LG.slice(-4).join(' / '));}
// Magda sem 5 Tesouros não ativa
T.reset();const mg2=T.eu('Magda, Brazen Outlaw');for(let i=0;i<4;i++)await TZ();hs=xHabs(mg2);const h2=hs.findIndex(h=>/Treasure/i.test(JSON.stringify(h)));ok('Magda: com 4 Tesouros não pode',h2<0||!!fgPodeHab(mg2,hs[h2]),h2>=0?fgPodeHab(mg2,hs[h2]):'sem hab');
// Clock of Omens: vira 2 artefatos (Tesouros) e desvira artefato
T.reset();X.sala.fase=1;X.sala.vez=xUid();const ck=T.eu('Clock of Omens');const t1=await TZ(),t2=await TZ();const sr=T.eu('Sol Ring');sr.tap=1;xSobe();hs=xHabs(ck);LG.push('CLOCK '+JSON.stringify(hs.map(h=>h.tx||'')).slice(0,200));
window.__pick=(t,l)=>l.find(x=>x.c===sr)||l[0];window.xMarca=async(t,it,mn,mx)=>it.filter(o=>o.c===t1||o.c===t2||o.k===t1.k||o.k===t2.k).map(o=>o.k).concat(it.map(o=>o.k)).slice(0,Math.max(mn,2));X.sala.pilha=[];try{await xAtiva(ck.k,0);}catch(e){LG.push('ERRO '+e.message);}await T.pilha(1000);window.xMarca=mk0;
ok('Clock of Omens: virou 2 artefatos (ele fica desvirado), desvirou o Sol Ring',!ck.tap&&t1.tap&&t2.tap&&!sr.tap,'ck '+ck.tap+' t '+t1.tap+t2.tap+' sr '+sr.tap+' | '+LG.slice(-4).join(' / '));
// Reckoner Bankbuster: tira carga, compra; sem carga cria Tesouro + Piloto
T.reset();X.sala.fase=1;X.sala.vez=xUid();for(let i=0;i<3;i++)T.eu('Wastes');const rb=T.eu('Reckoner Bankbuster');rb.mk={charge:1};xSobe();hs=xHabs(rb);LG.push('RB '+JSON.stringify(hs.map(h=>h.tx||'')).slice(0,200));const m0=X.eu.mao.length;X.sala.pilha=[];try{await xAtiva(rb.k,0);}catch(e){LG.push('ERRO '+e.message);}await T.pilha(1000);
ok('Bankbuster: comprou 1 e tirou a carga',X.eu.mao.length===m0+1&&!((rb.mk||{}).charge),m0+'->'+X.eu.mao.length+' '+JSON.stringify(rb.mk)+' | '+LG.slice(-4).join(' / '));
ok('Bankbuster: última carga -> Tesouro + Piloto',tes()===1&&X.eu.campo.some(c=>c.tok&&/Pilot/i.test(c.n)),X.eu.campo.map(c=>c.n).join(',')+' | '+LG.slice(-3).join(' / '));
// tripular com anão no modo humano
T.reset();X.sala.fase=1;X.sala.vez=xUid();T.eu('Magda, Brazen Outlaw');const d2=T.eu('Dwarven Mauler'),cp=T.eu("Smuggler's Copter");xSobe();window.xMarca=async(t,it)=>[d2.k];try{await xTripula(cp);}catch(e){LG.push('ERRO '+e.message);}window.xMarca=mk0;xSobe();await T.pilha(800);ok('tripular escolhendo o anão -> Tesouro',d2.tap&&tes()===1,'tap='+d2.tap+' tes='+tes()+' '+LG.slice(-3).join(' / '));
R.push('FIM');})();'ok'
