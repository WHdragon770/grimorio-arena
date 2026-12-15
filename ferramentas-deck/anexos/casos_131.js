(async()=>{const {ok,LG,EV}=T;const R=window.__R;await T.ini(['Magda, Brazen Outlaw','Dwarven Mauler','Springleaf Drum','Kavaron, Memorial World','Idol of Oblivion','Grizzly Bears','Wastes','Mountain','Forest']);
const tes=()=>X.eu.campo.filter(c=>/Treasure|Tesouro/i.test(c.n)).length;const esp=ms=>new Promise(q=>T.ST(q,ms||600));
// Drum
T.reset();T.eu('Magda, Brazen Outlaw');const dw=T.eu('Dwarven Mauler');const dr=T.eu('Springleaf Drum');for(const k of 'WUBRGC')X.eu.pool[k]=0;
ok('Drum não é mais mana grátis (sem virar criatura)',!xManaC(dr),JSON.stringify(xManaC(dr)));xSobe();
await xAcao('campo',dr.k,'drum:R');xSobe();await T.pilha(800);ok('Drum: virou o Drum e um anão (Magda ou Mauler), +{R}',dr.tap&&(dw.tap||X.eu.campo.find(c=>c.n==='Magda, Brazen Outlaw').tap)&&X.eu.pool.R===1,'drum '+dr.tap+' anão '+dw.tap+' R '+X.eu.pool.R+' '+LG.slice(-3).join(' / '));
ok('Drum virando anão -> Magda cria Tesouro',tes()===1,tes()+' '+LG.slice(-3).join(' / '));
T.reset();const d2=T.eu('Springleaf Drum');const g0=X.eu.pool.G||0;await xAcao('campo',d2.k,'drum:G');ok('Drum sem criatura não dá mana',!d2.tap&&(X.eu.pool.G||0)===g0,(X.eu.pool.G||0)+' '+d2.tap);
// Idol
T.reset();const id=T.eu('Idol of Oblivion');let hs=xHabs(id);ok('Idol: sem ficha no turno, não pode comprar',!!fgPodeHab(id,hs[0]),fgPodeHab(id,hs[0]));
T.reset();T.eu('Magda, Brazen Outlaw');const d3=T.eu('Dwarven Mauler');const id2=T.eu('Idol of Oblivion');xSobe();await T.ataca([d3]);xSobe();await T.pilha(800);hs=xHabs(id2);ok('Idol: depois do Tesouro da Magda pode comprar',tes()===1&&!fgPodeHab(id2,hs[0]),tes()+' '+fgPodeHab(id2,hs[0]));
const m0=X.eu.mao.length;X.sala.pilha=[];await xAtiva(id2.k,0);await T.pilha(800);ok('Idol: comprou 1',X.eu.mao.length===m0+1,m0+'->'+X.eu.mao.length+' '+LG.slice(-2).join(' / '));
// Station
T.reset();X.sala.fase=1;X.sala.vez=xUid();T.eu('Magda, Brazen Outlaw');const d4=T.eu('Dwarven Mauler');const kv=T.eu('Kavaron, Memorial World');xSobe();
window.__pick=(t,l)=>l.find(x=>x.c===d4)||l[0];await xAcao('campo',kv.k,'stn');window.__pick=null;xSobe();await T.pilha(800);ok('Station: virou o anão e pôs carga = poder (3)',d4.tap&&(kv.mk||{}).charge===3,'tap '+d4.tap+' carga '+JSON.stringify(kv.mk)+' '+LG.slice(-3).join(' / '));
ok('Station virando anão -> Magda cria Tesouro',tes()===1,tes());
hs=xHabs(kv);const h12=hs.findIndex(h=>h.stn===12);ok('Kavaron: habilidade 12+ aparece',h12>=0,JSON.stringify(hs.map(h=>h.tx)));
if(h12>=0){ok('12+ bloqueada com 3 de carga',!!fgPodeHab(kv,hs[h12]),fgPodeHab(kv,hs[h12]));kv.mk.charge=12;kv.tap=0;for(let i=0;i<2;i++)T.eu('Mountain');X.sala.pilha=[];const n0=X.eu.campo.length;await xAtiva(kv.k,h12);await T.pilha(1000);
 ok('12+ com 12 de carga: cria Robô 2/2',X.eu.campo.some(c=>c.tok&&/Robot|Robô/i.test(c.n)),X.eu.campo.map(c=>c.n).join(',')+' | '+LG.slice(-4).join(' / '));}
// tema Combo
ok('tema Combo existe e é lido da ideia',CONC.some(c=>c[0]==='Combo')&&lerConceito('deck combo de tesouros').includes('Combo'),JSON.stringify(lerConceito('deck combo de tesouros')));
{const D=montaTxt('1 Magda, Brazen Outlaw\n1 Clock of Omens\n1 Grizzly Bears\n1 Mountain','Magda, Brazen Outlaw');const f=CONC.find(c=>c[0]==='Combo')[3];const L=D.M.filter(m=>['Clock of Omens','Grizzly Bears'].includes(m.nome));ok('Combo: Clock of Omens encaixa, Grizzly Bears não',L.length===2&&f(L.find(m=>m.nome==='Clock of Omens'))&&!f(L.find(m=>m.nome==='Grizzly Bears')),L.map(m=>m.nome+':'+f(m)).join(' '));}
R.push('FIM');})();'ok'
