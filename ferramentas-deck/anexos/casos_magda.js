(async()=>{const {ok,LG,EV}=T;const R=window.__R;await T.ini(['Magda, Brazen Outlaw','Dwarven Mauler','Smuggler\'s Copter','Hangar Scrounger','Grizzly Bears','Wastes','Llanowar Elves','Elvish Archdruid','Treasure']);
const tes=()=>X.eu.campo.filter(c=>/Treasure|Tesouro/i.test(c.n)).length;
T.reset();const mg=T.eu('Magda, Brazen Outlaw'),dw=T.eu('Dwarven Mauler'),gb=T.eu('Grizzly Bears');ok('Magda: outro anão +1/+0',xPT(dw).p===3,xPT(dw).p);ok('Magda: ela mesma não ganha',xPT(mg).p===2,xPT(mg).p);ok('Magda: urso não ganha',xPT(gb).p===2,xPT(gb).p);
xSobe();await T.ataca([dw]);xSobe();await T.pilha(800);ok('anão atacou (virou) -> 1 Tesouro',tes()===1,tes()+' '+LG.slice(-4).join(' / '));
T.reset();T.eu('Magda, Brazen Outlaw');const d2=T.eu('Dwarven Mauler'),cp=T.eu("Smuggler's Copter");xSobe();window.__pick=(t,l)=>l.find(x=>x.c===d2)||l[0];const mk0=window.xMarca;window.xMarca=async()=>[d2.k];try{await xTripula(cp);}catch(e){LG.push('ERRO '+e.message);}window.xMarca=mk0;xSobe();await T.pilha(800);ok('tripular com anão -> Tesouro',tes()>=1,'tap='+d2.tap+' tes='+tes()+' '+LG.slice(-4).join(' / '));
T.reset();T.eu('Magda, Brazen Outlaw');const g3=T.eu('Grizzly Bears');xSobe();await T.ataca([g3]);xSobe();await T.pilha(800);ok('urso (não anão) virou -> sem Tesouro',tes()===0,tes());
T.reset();const d4=T.eu('Dwarven Mauler');d4.tap=1;T.eu('Magda, Brazen Outlaw');xSobe();await T.pilha(600);ok('entrou virado não dispara',tes()===0,tes());
T.reset();const hs=T.eu('Hangar Scrounger');for(let i=0;i<2;i++)X.eu.mao.push(xCarta('Wastes'));xSobe();await T.ataca([hs]);xSobe();await T.pilha(800);ok('Hangar Scrounger: virou -> descarta e compra',LG.some(t=>/Hangar Scrounger/.test(t)&&/(descart|compr)/i.test(t)),LG.slice(-4).join(' / '));
T.reset();const el=T.eu('Llanowar Elves');const ad=T.eu('Elvish Archdruid');ok('Archdruid continua +1/+1 em elfo',xPT(el).p===2,xPT(el).p);
R.push('FIM');})();'ok'
