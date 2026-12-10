// casos_r117.js: reports R0020 (bot pôs aura boa na criatura do jogador), R0021 (descarte do Cool but Rude sem gatilho da Ivora / sem Library of Leng),
// R0022 (Classe sem nível: subir de nível e texto do nível 2 valendo no 1), R0023 (⏩ pulava o turno inteiro do jogador; masmorra no report).
(async()=>{const {ok,LG}=T;
 await T.ini(['Boar Umbra','Grizzly Bears','Hill Giant','Ivora, Insatiable Heir','Cool but Rude','Library of Leng','Wastes','Mountain']);
 const caso=async(n,f)=>{T.reset();for(const k of 'WUBRGC')X.eu.pool[k]=0;try{await f();}catch(e){ok(n+' (erro)',false,e.message+' '+String(e.stack).split('\n')[1]);}T.fecha(n);};
 const atk=async()=>{xGatCampo(/^(?:Whenever you attack)(?: a player)?, ([^\n]+)$/im,'você atacou',null,null,{});await T.pilha(1500);};
 await caso('R0020 aura boa sem criatura própria',async()=>{T.op('Grizzly Bears');const r=await (window.xEscolheBot||xEscolhe)('Encantar o quê com Boar Umbra?',xAlvos('creature',''));
   ok('R0020: bot sem criatura não encanta a do oponente',r==='',String(r));
   const m=T.eu('Hill Giant');const r2=await (window.xEscolheBot||xEscolhe)('Encantar o quê com Boar Umbra?',xAlvos('creature',''));ok('R0020: com criatura própria encanta a dele',r2===m.k,String(r2));});
 await caso('R0021 Cool but Rude dispara Ivora',async()=>{const iv=T.eu('Ivora, Insatiable Heir');T.eu('Cool but Rude');T.eu('Wastes','mao');T.eu('Wastes','mao');const p0=xPT(iv).p;
   await atk();ok('R0021: descartar pelo Cool but Rude põe +1/+1 na Ivora',xPT(iv).p===p0+1,p0+'→'+xPT(iv).p+' '+LG.slice(-4).join(' / '));
   ok('R0022: nível 1 não tem o dano do nível 2',X.ops.a.vida===40,'op vida '+X.ops.a.vida);});
 await caso('R0021 Library of Leng no descarte',async()=>{T.eu('Library of Leng');const c=T.eu('Mountain','mao');T.eu('Wastes','mao');X.eu.bib.length=0;for(let i=0;i<5;i++)X.eu.bib.push(xCarta('Wastes'));
   xDescarta.ult=[];await xDescarta(1,'Teste');const d=(xDescarta.ult||[])[0];ok('R0021: Leng manda o descartado pro topo',!!d&&X.eu.bib[0]===d&&!X.eu.cem.includes(d),(d&&d.n)+' topo='+(X.eu.bib[0]||{}).n+' cem='+X.eu.cem.map(q=>q.n));});
 await caso('R0022 subir a Classe',async()=>{const cb=T.eu('Cool but Rude');ok('R0022: menu tem subir pro nível 2',xOpcoes('campo',cb).some(o=>o[0]==='cls'),xOpcoes('campo',cb).map(o=>o[0]).join(','));
   T.mana(1,'R');T.mana(1,'C');X.sala.fase=1;await xClasse(cb);ok('R0022: Cool but Rude no nível 2',cb.cl===2,'cl='+cb.cl+' '+LG.slice(-2).join(' / '));
   const l0=LG.length;T.eu('Wastes','mao');await xDescarta(1,'Teste');await T.pilha(1500);ok('R0022: nível 2 dá 2 de dano no descarte',LG.slice(l0).some(x=>/Cool but Rude resolveu: 2 de dano \(each opponent\)/.test(x)),LG.slice(l0).join(' / ').slice(0,300));});
 await caso('R0023 automático não pula meu turno',async()=>{X.sala.vez='a';X.sala.fase=4;X.auto=0;X.autoA=null;try{await xBotao('auto');}catch(e){}
   ok('R0023: ⏩ no Final do oponente para na minha Principal 1',!!X.autoA&&X.autoA.u===xUid()&&X.autoA.f===1,JSON.stringify(X.autoA));X.auto=0;X.autoA=null;
   X.eu.dg={d:Object.keys(FGDG)[0],r:0,p:[0]};ok('R0023: report mostra a masmorra',/masmorra/i.test(xRepEstado()),xRepEstado().split('\n').slice(1,3).join(' | '));X.eu.dg=null;});
 T.R.push('FIM');
})();
