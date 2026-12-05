// casos_r95.js: brilho azul nas cartas da mão que dá pra jogar agora (lote 95). Roda na partida real contra o bot
// (página sem ?bot=1, já no meu turno). Uso: brave-cdp eval TAB "$(cat casos_r95.js)"
(async()=>{const R=[];const ok=(n,c,i)=>R.push((c?'OK    ':'FALHA ')+n+(c?'':' | '+(i||'')));
 const N=['Forest','Mountain','Island','Grizzly Bears','Goblin Warchief','Goblin Piker','Frogmite','Ornithopter','Treasure Cruise','Stoke the Flames',
   'Tolarian Terror','Lightning Bolt','Opt','Force of Will','Fireblast','Ponder','Delver of Secrets','Hill Giant','Ghalta, Primal Hunger','Craw Wurm','Dismember'];
 await fgCarrega(N);await new Promise(r=>setTimeout(r,2500));
 const e=X.eu,s=X.sala,sv={vez:s.vez,fase:s.fase,pilha:s.pilha,pri:s.pri,cb:s.cb};
 const brilha=c=>{xPintaEu();xCbUI();const el=document.querySelector(`#x1 [data-xc="mao"][data-k="${CSS.escape(c.k)}"]`);return el?el.classList.contains('x1-podeJ'):'sem elemento';};
 const caso=(nome,mao,campo,cem,f)=>{const m0=e.mao,c0=e.campo,g0=e.cem,t0=e.ter,p0=e.pool;
   try{e.mao=mao.map(n=>xCarta(n));e.campo=campo.map(n=>Object.assign(xCarta(n),{sk:0}));e.cem=(cem||[]).map(n=>xCarta(n));e.ter=0;e.pool=xPool0();
     Object.assign(s,{vez:xUid(),fase:1,pilha:[],pri:xUid(),cb:''});f(e.mao);}catch(er){ok(nome+' (erro)',false,er.message+' '+String(er.stack).split('\n')[1]);}
   finally{e.mao=m0;e.campo=c0;e.cem=g0;e.ter=t0;e.pool=p0;Object.assign(s,sv);xPintaEu();}};
 caso('terreno',['Forest'],[],[],([f])=>{ok('terreno brilha antes de jogar terreno',brilha(f)===true,brilha(f));e.ter=1;ok('terreno apaga depois do terreno do turno',brilha(f)===false,brilha(f));});
 caso('custo normal',['Grizzly Bears','Hill Giant'],['Forest','Forest'],[],([b,h])=>{ok('Grizzly Bears com 2 Forest brilha',brilha(b)===true,brilha(b));ok('Hill Giant {3}{R} com 2 Forest apaga',brilha(h)===false,brilha(h));
   e.campo[0].tap=1;ok('Grizzly Bears com 1 Forest desvirada apaga',brilha(b)===false,brilha(b));e.pool.G=1;ok('... mais 1 G na pool brilha',brilha(b)===true,brilha(b));});
 caso('redutor no campo',['Goblin Piker'],['Mountain'],[],([g])=>{ok('Goblin Piker {1}{R} com 1 Mountain apaga sem redutor',brilha(g)===false,brilha(g));
   e.campo.push(Object.assign(xCarta('Goblin Warchief'),{sk:0,tap:1}));ok('Goblin Warchief virado no campo: Piker custa {R} e brilha',brilha(g)===true,brilha(g));});
 caso('afinidade',['Frogmite'],['Ornithopter','Ornithopter','Ornithopter','Ornithopter'],[],([f])=>{ok('Frogmite com 4 artefatos brilha sem terreno',brilha(f)===true,brilha(f));e.campo.pop();ok('Frogmite com 3 artefatos apaga',brilha(f)===false,brilha(f));});
 caso('delve',['Treasure Cruise'],['Island'],['Forest','Forest','Forest','Forest','Forest','Forest','Forest'],([t])=>{ok('Treasure Cruise: 1 Island + 7 no cemitério brilha',brilha(t)===true,brilha(t));e.cem.pop();ok('... com 6 no cemitério apaga',brilha(t)===false,brilha(t));});
 caso('convocar',['Stoke the Flames'],['Goblin Piker','Goblin Piker','Goblin Piker','Goblin Piker'],[],([t])=>{ok('Stoke the Flames: 4 criaturas vermelhas desviradas brilha',brilha(t)===true,brilha(t));e.campo[0].tap=1;ok('... com 3 desviradas apaga',brilha(t)===false,brilha(t));});
 caso('redutor da própria carta',['Tolarian Terror'],['Island'],['Lightning Bolt','Lightning Bolt','Lightning Bolt','Opt','Opt','Ponder'],([t])=>{ok('Tolarian Terror: 1 Island + 6 instant/sorcery no cemitério brilha',brilha(t)===true,brilha(t));e.cem.pop();ok('... com 5 apaga',brilha(t)===false,brilha(t));});
 caso('custo alternativo',['Fireblast'],['Mountain','Mountain'],[],([f])=>{ok('Fireblast com 2 Mountain apaga (motor ainda não conjura pelo custo de sacrificar: brilho igual ao que o motor deixa)',brilha(f)===false,brilha(f));});
 caso('Force of Will',['Force of Will','Lightning Bolt'],[],[],([f])=>{ok('Force of Will sem mana apaga (motor ainda não tem o custo de exilar carta azul)',brilha(f)===false,brilha(f));});
 caso('velocidade',['Lightning Bolt','Grizzly Bears'],['Mountain','Forest','Forest'],[],([b,g])=>{s.vez='outro';ok('turno do oponente: Lightning Bolt brilha',brilha(b)===true,brilha(b));ok('turno do oponente: Grizzly Bears apaga',brilha(g)===false,brilha(g));
   s.vez=xUid();s.fase=2;ok('combate: Bolt brilha',brilha(b)===true,brilha(b));ok('combate: Bears apaga',brilha(g)===false,brilha(g));
   s.fase=1;s.pilha=[{id:'z',nm:'x',u:'outro'}];s.pri='outro';ok('pilha com prioridade do oponente: Bolt apaga',brilha(b)===false,brilha(b));s.pri=xUid();ok('pilha com minha prioridade: Bolt brilha',brilha(b)===true,brilha(b));ok('pilha: Bears apaga',brilha(g)===false,brilha(g));});
 caso('phyrexiano/vida',['Dismember'],['Mountain'],[],([d])=>{const v=e.vida;try{e.vida=20;ok('Dismember: 1 Mountain + 4 de vida brilha',brilha(d)===true,brilha(d));e.vida=3;ok('Dismember com 3 de vida apaga',brilha(d)===false,brilha(d));}finally{e.vida=v;}});
 const av=(X.log||[]).filter(t=>/⚠/.test(String(t.t||t))).length;
 R.push('FIM ok='+R.filter(t=>/^OK/.test(t)).length+' falha='+R.filter(t=>/^FALHA/.test(t)).length);window.__R95=R;return R.join('\n');})()
