(async()=>{const {ok,LG,EV}=T;const R=window.__R;
await T.ini(["Great Intelligence's Plan","Sycorax Commander","The Dalek Emperor","This Is How It Ends","Ensnared by the Mara","Davros, Dalek Creator","Missy","Genesis of the Daleks","The Master, Gallifrey's End","Midnight Crusader Shuttle","The Valeyard","Grizzly Bears","Hill Giant","Wastes","Island","Swamp","Lightning Bolt","Ornithopter","Craw Wurm","Hunted by The Family","Dalek Drone"]);
const cheio=()=>{for(const k of 'WUBRGC')X.eu.pool[k]=12;};
const vil=()=>EV.filter(v=>v.op==='vilao');
const comoOp=async(v,i)=>{// eu viro o oponente que escolhe a opção i
  const r0=Math.random;Math.random=()=>i/2+.01;const xb=window.XBOT;try{await xVilRecebe(Object.assign({},v,{de:'a'}));}finally{Math.random=r0;}await new Promise(q=>T.ST(q,600));};
// 1 Great Intelligence's Plan: alvo oponente
T.reset();cheio();for(let i=0;i<5;i++)X.eu.mao.push(xCarta('Wastes'));let c=T.eu("Great Intelligence's Plan",'mao');await T.conj(c,(t,l)=>l.find(x=>x.jog==='a')||l[0]);
let V=vil();ok('GIP: manda escolha pro oponente',V.length===1&&V[0].para==='a',JSON.stringify(EV).slice(0,300)+' | '+LG.slice(-3).join(' / '));
if(V[0]){ok('GIP: lados',V[0].ch.map(c=>c.lado).join(',')==='ele,eu',JSON.stringify(V[0].ch));
 const m0=X.eu.mao.length;await comoOp(V[0],0);ok('GIP opção 1: quem escolheu descarta 3',X.eu.mao.length===m0-3,m0+' -> '+X.eu.mao.length+' '+LG.slice(-3).join(' / '));
 EV.length=0;await comoOp(V[0],1);const r=EV.find(v=>v.op==='vilaoR');ok('GIP opção 2: volta pro conjurador',!!r,JSON.stringify(EV).slice(0,200));}
// 2 Sycorax: ETB cada oponente
T.reset();cheio();EV.length=0;c=T.eu('Sycorax Commander','mao');await T.conj(c);await T.pilha();V=vil();ok('Sycorax: ETB manda escolha',V.length===1,LG.slice(-4).join(' / '));
if(V[0]){X.eu.mao=[];for(let i=0;i<4;i++)X.eu.mao.push(xCarta('Wastes'));await comoOp(V[0],0);ok('Sycorax opção 1: descarta 4, compra 3',X.eu.mao.length===3&&X.eu.cem.filter(q=>q.n==='Wastes').length>=4,X.eu.mao.length+' '+LG.slice(-3).join(' / '));
 X.eu.mao=[];for(let i=0;i<4;i++)X.eu.mao.push(xCarta('Wastes'));const v0=X.eu.vida;await comoOp(V[0],1);ok('Sycorax opção 2: dano = cartas na mão',X.eu.vida===v0-4,v0+' -> '+X.eu.vida+' '+LG.slice(-3).join(' / '));}
// 3 Dalek Emperor: sacrifica ou ficha
T.reset();cheio();EV.length=0;const de=T.eu('The Dalek Emperor');T.eu('Grizzly Bears');
X.sala.fase=2;try{await xGatilhoFase&&0;}catch(e){}
const st=xEfeitos(xInfo(de).tx.split('\n').find(l=>/villainous/.test(l))||'', de.n, 0, de.k);ok('Emperor: compila vilao',(st||[]).some(o=>o.op==='vilao'),JSON.stringify(st).slice(0,300));
const ve={op:'vilao',id:'x',nm:de.n,fn:de.n,ch:(st.find(o=>o.op==='vilao')||{}).ch||[],dn:{}};
await comoOp(ve,0);ok('Emperor opção 1: sacrifica criatura',!X.eu.campo.some(q=>q.n==='Grizzly Bears'),X.eu.campo.map(q=>q.n)+' '+LG.slice(-3).join(' / '));
EV.length=0;XVIL.set('x',{nm:de.n,k:de.k,al:[],tc:{},sc:{}});await comoOp(ve,1);const r2=EV.find(v=>v.op==='vilaoR');if(r2){const n0=X.eu.campo.length;xVilVolta(Object.assign({},r2,{u:'a'}));await new Promise(q=>T.ST(q,600));ok('Emperor opção 2: conjurador cria Dalek',X.eu.campo.some(q=>/Dalek/.test(q.n)&&q.tok),X.eu.campo.map(q=>q.n).join(','));}else ok('Emperor opção 2 volta',0,JSON.stringify(EV));
// 4 This Is How It Ends
T.reset();cheio();EV.length=0;const alv=T.op('Hill Giant');c=T.eu('This Is How It Ends','mao');await T.conj(c,(t,l)=>l.find(x=>x.c===alv)||l[0]);V=vil();ok('TIHIE: escolha vai pro dono do alvo',V.length===1&&V[0].para==='a',JSON.stringify(EV).slice(0,300)+' '+LG.slice(-3).join(' / '));
if(V[0]){const v0=X.eu.vida;await comoOp(V[0],0);ok('TIHIE opção 1: perde 5',X.eu.vida===v0-5,LG.slice(-2).join(' / '));}
// 5 Ensnared
T.reset();cheio();EV.length=0;c=T.eu('Ensnared by the Mara','mao');await T.conj(c);V=vil();ok('Ensnared: manda escolha',V.length===1,LG.slice(-3).join(' / '));if(V[0])R.push('INFO Ensnared lados '+V[0].ch.map(c=>c.lado));
if(V[0]){X.eu.bib=['Lightning Bolt','Island','Hill Giant','Swamp','Wastes'].map(n=>xCarta(n));const v0=X.eu.vida;await comoOp(V[0],1);ok('Ensnared opção 2: exila 4 e toma dano = MV',X.eu.exi.length===4&&X.eu.vida===v0-(1+0+4+0),X.eu.exi.length+' vida '+v0+'->'+X.eu.vida+' '+LG.slice(-3).join(' / '));}
// 6 Valeyard
T.reset();cheio();EV.length=0;T.eu('The Valeyard');c=T.eu("Great Intelligence's Plan",'mao');await T.conj(c,(t,l)=>l.find(x=>x.jog==='a')||l[0]);ok('Valeyard: 2 escolhas',vil().length===2,vil().length);
// 7 Davros fim do turno: oponente perdeu 3
T.reset();cheio();EV.length=0;const dv=T.eu('Davros, Dalek Creator');X.ops.a.vpT=X.sala.turno;X.ops.a.vpN=3;
const tx=xInfo(dv).tx.split('\n').find(l=>/end step/.test(l));const st2=xEfeitos(tx,dv.n,0,dv.k);R.push('INFO Davros st '+JSON.stringify(st2).slice(0,400));

// 8 Ensnared opção 1: exila até não-terreno e vai pro conjurador
T.reset();cheio();EV.length=0;c=T.eu('Ensnared by the Mara','mao');await T.conj(c);V=vil();if(V[0]){X.eu.bib=['Island','Swamp','Hill Giant','Wastes'].map(n=>xCarta(n));EV.length=0;await comoOp(V[0],0);const tv=EV.find(v=>v.op==='topoVem');ok('Ensnared opção 1: exila 2 terrenos + Hill Giant vai pro conjurador',X.eu.exi.length===2&&tv&&tv.cs[0].n==='Hill Giant',JSON.stringify(EV).slice(0,200)+' '+LG.slice(-2).join(' / '));}
// 9 Missy: dano = artefatos criatura
T.reset();cheio();EV.length=0;const ms=T.eu('Missy');T.eu('Ornithopter');T.eu('Ornithopter');const txm=xInfo(ms).tx.split('\n').find(l=>/villainous/.test(l));const stm=xEfeitos(txm,ms.n,0,ms.k);const ix=X.sala.pilha;X.sala.pilha=[];
xFazDepois(stm,{nm:ms.n,k:ms.k,al:[],tc:{},sc:{}});await new Promise(q=>T.ST(q,500));V=vil();ok('Missy: manda escolha',V.length===1,JSON.stringify(stm).slice(0,200)+LG.slice(-2).join(' / '));
if(V[0]){const v0=X.eu.vida;await comoOp(V[0],0);ok('Missy opção 1: toma 2 (2 artefatos criatura)',X.eu.vida===v0-2,v0+'->'+X.eu.vida);}
// 10 Hunted by The Family: 2 alvos -> 2 escolhas; opção 1 vira 1/1 Human
T.reset();cheio();EV.length=0;const h1=T.op('Craw Wurm'),h2=T.op('Hill Giant');c=T.eu('Hunted by The Family','mao');let nq=0;await T.conj(c,(t,l)=>{const r=[h1,h2][nq++];return l.find(x=>x.c===r)||null;});V=vil();ok('Hunted: escolha por criatura',V.length>=1,V.length+' '+LG.slice(-3).join(' / '));
if(V[0]){EV.length=0;await comoOp(V[0],1);const r=EV.find(v=>v.op==='vilaoR');if(r){EV.length=0;xVilVolta(Object.assign({},r,{u:'a'}));await new Promise(q=>T.ST(q,600));ok('Hunted opção 2: crio cópia',X.eu.campo.some(q=>q.tok&&/Craw Wurm|Hill Giant/.test(q.n)),X.eu.campo.map(q=>q.n)+' '+LG.slice(-2).join(' / '));
  EV.length=0;await comoOp(V[0],0);const r1=EV.find(v=>v.op==='vilaoR');xVilVolta(Object.assign({},r1,{u:'a'}));await new Promise(q=>T.ST(q,600));ok('Hunted opção 1: a criatura dele vira 1/1 (evento)',EV.length>0&&!LG.slice(-3).some(t=>/⚠/.test(t)),JSON.stringify(EV).slice(0,250)+' '+LG.slice(-2).join(' / '));}}
// 11 Genesis cap 4 opção 1: perde = poder dos Daleks
T.reset();cheio();EV.length=0;T.eu('Dalek Drone');T.eu('Dalek Drone');XVIL.set('g',{nm:'Genesis of the Daleks',k:'',al:[],tc:{},sc:{}});xVilVolta({id:'g',fn:'Genesis of the Daleks',k:'DBDestroyDalek',nm:'Genesis of the Daleks',u:'a'});await new Promise(q=>T.ST(q,600));
const pv=EV.find(v=>v.op==='vida');ok('Genesis opção 1: Daleks morrem e oponente perde o poder deles',!X.eu.campo.some(q=>/Dalek/.test(q.n))&&pv&&pv.d<0,JSON.stringify(EV).slice(0,200)+' '+LG.slice(-2).join(' / '));

for(const l of LG.filter(t=>/⚠|ainda não/.test(t)))R.push('AVISO '+l);
R.push('FIM');})();'ok'
