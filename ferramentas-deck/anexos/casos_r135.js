// casos_r135.js: lista "Meus decks" usa a identidade do comandante + antecedente/parceiro (Safana B + Dungeon Delver U = UB).
(async()=>{const {ok}=T;
 await T.ini(['Safana, Calimport Cutthroat','Dungeon Delver','Grizzly Bears']);
 const ci=bCI({cmd:'Safana, Calimport Cutthroat',cmd2:'Dungeon Delver'});
 ok('Safana + Dungeon Delver = UB',ci==='UB',ci);
 ok('só Safana = B',bCI({cmd:'Safana, Calimport Cutthroat'})==='B',bCI({cmd:'Safana, Calimport Cutthroat'}));
 ok('deck sem comandante = vazio',bCI({})==='','"'+bCI({})+'"');
 const src=document.documentElement.innerHTML;
 ok('tile usa bCI (R135a)',/const tile=\(d,pub\)=>\{const ci=\/\*R135a\*\/bCI\(d\)/.test(src),'');
 ok('bBusca carrega cmd2 (R135b)',/flatMap\(d=>\[d\.cmd,d\.cmd2\]/.test(src),'');
 T.R.push('FIM');
})();
