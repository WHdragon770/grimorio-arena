// casos_r136.js: "When CARDNAME dies, return it to its owner's hand at the beginning of the next end step" (L136: DelayTriggerRememberedLKI vira carta do gatilho, fase End).
(async()=>{const {ok,LG}=T;
 await T.ini(['The Locust God','The Scorpion God','Grizzly Bears']);
 for(const n of ['The Locust God','The Scorpion God']){T.reset();
   const g=T.eu(n);xSobe();xMorre(g);xSobe();await T.pilha(900);
   const atr=(X.eu.atr||[]).map(a=>a.ph+':'+a.st.map(o=>o.op).join('+'));
   ok(n+': guardou efeito pro fim do turno',atr.length===1&&/^End/.test(atr[0]),JSON.stringify(atr)+' | '+LG.slice(-3).join(' / '));
   ok(n+': está no cemitério',X.eu.cem.some(c=>c.n===n),X.eu.cem.map(c=>c.n).join());
   xAtrasado('End');xSobe();await T.pilha(900);
   ok(n+': voltou pra mão no fim do turno',X.eu.mao.some(c=>c.n===n)&&!X.eu.cem.some(c=>c.n===n),'mão='+X.eu.mao.map(c=>c.n).join()+' cemi='+X.eu.cem.map(c=>c.n).join()+' | '+LG.slice(-3).join(' / '));}
 T.R.push('FIM');
})().catch(e=>{T.R.push('FALHA exceção: '+e.message);T.R.push('FIM');});
