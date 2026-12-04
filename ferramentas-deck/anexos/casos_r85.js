// casos_r85.js: R0010 (patch_x1_85). Replicating Ring (gatilho com texto entre aspas + Branch na hora + ficha que vira pra mana),
// Branch "marcador em si ≥ N" (Treasure Map, Ludevic's Test Subject) e R0011 (fim de partida trava a mesa).
(async()=>{const {ok,LG}=T;
 await T.ini(['Replicating Ring','Treasure Map',"Ludevic's Test Subject",'Grizzly Bears','Lightning Bolt','Wastes']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=0;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const upk=async()=>{xGatCampo(/^At the beginning of your upkeep, ([^\n]+)$/im,'manutenção');await T.pilha(800);};
 const aneis=()=>X.eu.campo.filter(q=>q.n==='Replicated Ring');
 await caso('Replicating Ring 7 manutenções',async()=>{const c=T.eu('Replicating Ring');for(let i=0;i<7;i++)await upk();
   ok('Ring: 7 marcadores noturnos, sem mana na reserva',(c.mk||{}).night===7&&!Object.values(X.eu.pool).some(v=>v>0),JSON.stringify(c.mk)+' '+JSON.stringify(X.eu.pool));ok('Ring: nenhum anel ainda',aneis().length===0,aneis().length);});
 await caso('Replicating Ring 8ª manutenção',async()=>{const c=T.eu('Replicating Ring');c.mk={night:7};await upk();
   ok('Ring: 8º marcador cria 8 anéis e zera',aneis().length===8&&!(c.mk||{}).night,aneis().length+' '+JSON.stringify(c.mk)+' '+LG.slice(-2));
   const r=aneis()[0];ok('Replicated Ring vira (não sacrifica)',r&&!xInfo(r).sacMana&&(xManaC(r)||[]).length===5,r&&JSON.stringify(xManaC(r)));
   if(r){await xAcao('campo',r.k,'mn:G');ok('Replicated Ring deu {G} e ficou no campo virado',X.eu.pool.G===1&&r.tap&&X.eu.campo.includes(r),JSON.stringify(X.eu.pool));}});
 await caso('Replicating Ring mana dele mesmo',async()=>{const c=T.eu('Replicating Ring');ok('Ring: habilidade de mana dele continua',(xManaC(c)||[]).length===5,JSON.stringify(xManaC(c)));});
 await caso('Treasure Map 3 ativações',async()=>{const c=T.eu('Treasure Map');for(let i=0;i<3;i++){c.tap=0;T.mana(1,'C');X.sala.pilha=[];await xAtiva(c.k,0);await T.pilha(900);}
   ok('Treasure Map: transforma e 3 Tesouros na 3ª',(c.face||0)===1&&X.eu.campo.filter(q=>/Tesouro/.test(q.n)).length===3,'face '+c.face+' '+JSON.stringify(c.mk));});
 await caso("Ludevic's 5 ativações",async()=>{const c=T.eu("Ludevic's Test Subject");for(let i=0;i<5;i++){T.mana(1,'C');T.mana(1,'U');X.sala.pilha=[];await xAtiva(c.k,0);await T.pilha(900);if(i===3)ok("Ludevic's: 4 marcadores, não transformou",(c.mk||{}).hatchling===4&&!c.face,JSON.stringify(c.mk));}
   ok("Ludevic's: transforma na 5ª",(c.face||0)===1,'face '+c.face+' '+JSON.stringify(c.mk));});
 await caso('Fim de partida trava a mesa',async()=>{const h0=location.hash,xp=window.xPub;X.cod='BOTTR';location.hash='#x1/BOTTR';X.sala.jog=['eu','a'];X.ops.a.ven=10;X.sala.pilha=[];window.xPub=u=>u==='a'?{ven:10,vida:20}:{vida:40};
   const b=T.eu('Grizzly Bears'),l=T.eu('Lightning Bolt','mao');T.mana(1,'R');xFimJogo(X.sala,'eu');
   ok('fim: painel com Ver a mesa / Jogar de novo / Sair',xAcabou()&&[...document.querySelectorAll('.x1-fim [data-f]')].map(q=>q.dataset.f).join()==='ver,novo,sair',[...document.querySelectorAll('.x1-fim [data-f]')].map(q=>q.dataset.f).join());
   LG.length=0;await xConjura('mao',l.k);ok('fim: não conjura',X.eu.mao.includes(l)&&/acabou/.test(LG.join()),LG.join('|'));
   LG.length=0;await xAtkOk([b]);ok('fim: não ataca',/acabou/.test(LG.join())&&!LG.some(t=>/atacou/.test(t)),LG.join('|'));
   LG.length=0;xBotao('passa');ok('fim: não passa turno',/acabou/.test(LG.join()),LG.join('|'));
   LG.length=0;xBotao('hist');ok('fim: histórico liberado',!LG.length,LG.join('|'));
   document.querySelector('.x1-fim [data-f=ver]').click();ok('fim: Ver a mesa mostra a barra',!document.querySelector('.x1-fim')&&!!document.querySelector('.x1-fimbar'),'');
   location.hash='#x1';ok('fim: fora da sala libera',!xAcabou(),'');document.querySelectorAll('.x1-fim,.x1-fimbar').forEach(q=>q.remove());X.fimF=0;document.body.classList.remove('x1-acabou');
   window.xPub=xp;location.hash=h0;LG.length=0;});
 const R=window.__R;R.push('FIM '+R.filter(x=>x.startsWith('OK')).length+' OK, '+R.filter(x=>x.startsWith('FALHA')).length+' FALHA');
})();
