# patch_x1_132: exilar mágicas da pilha (exiSV) escolhe num xMarca só (diálogo do jogo), sem um confirm() nativo por mágica.
# Re-executa o passo com a resposta (xRsp); como o rest vem vazio na re-execução, tira as exiladas da pilha da sala com xSala.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
a="case 'exiSV':{const P0=rest.length?rest:((X.sala||{}).pilha||[]);const L=s.op==='exiS'?P0.filter(p=>'S:'+p.id===t):P0.filter(p=>p.id!==it.id&&p.tipo==='mag'&&p.c&&(XBOT?p.de!==me:confirm(`${it.nm}: exilar ${p.nm} (de ${p.de===me?'você':xNomeU(p.de)})?`)));"
b=("case 'exiSV':{const P0=rest.length?rest:((X.sala||{}).pilha||[]);let L;if(s.op==='exiS')L=P0.filter(p=>'S:'+p.id===t);else{const C=P0.filter(p=>p.id!==it.id&&p.tipo==='mag'&&p.c);"
   "if(XBOT||!C.length)L=C.filter(p=>p.de!==me);else{/*R132*/const r=xRsp(s,it.id||it.k);"
   "if(r==null){const res=st.slice(st.indexOf(s)),it2=Object.assign({},it,{al:(it.al||[]).slice(jS),ult0:ult});setTimeout(async()=>{const q=await xMarca(`${it.nm}: quais mágicas exilar da pilha?`,C.map(p=>({k:p.id,rot:`${p.nm} (de ${p.de===me?'você':xNomeU(p.de)})`,on:p.de!==me?1:0})),0,C.length);xRsp(s,it.id||it.k,q||[]);xFazDepois(res,it2);},150);if(feito.length)xLog(`${it.nm} resolveu: ${feito.join(' · ')}`);return rest;}"
   "L=C.filter(p=>r.includes(p.id));if(!rest.length&&L.length&&X.sala){const PL=(X.sala.pilha||[]).filter(p=>!L.some(q=>q.id===p.id));X.sala.pilha=PL;xSala({pilha:PL});}}}")
assert s.count(a)==1,s.count(a);s=s.replace(a,b)
open(p,'w').write(s);print('ok 132')
