# patch_x1_131: Delina (d20 com repetição): 1ª rolagem na hora; se der 15+, as repetições perguntam no diálogo do jogo (laço async, acha a carta de novo no X.eu atual), sem confirm() nativo. Bot segue repetindo sempre.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
a="""for(let g=0;g<30;g++){const r=1+Math.floor(Math.random()*20);const q=xCopiaF(c0,{tap:1,atk:1,sk:0,alv});q.exCb=1;q.nLeg=1;R.push(r);if(r<15)break;if(!XBOT&&!confirm(`${it.nm}: tirou ${r} no d20 — repetir (outra cópia atacando)?`))break;}
        feito.push(`d20: ${R.join(', ')} → ${R.length} cópia(s) de ${c0.n} virada(s) e atacando (exiladas no fim do combate)`);break;}"""
b="""/*R131*/const rola=c=>{const r=1+Math.floor(Math.random()*20);const q=xCopiaF(c,{tap:1,atk:1,sk:0,alv});q.exCb=1;q.nLeg=1;R.push(r);return r;};
        if(XBOT){for(let g=0;g<30;g++)if(rola(c0)<15)break;}else if(rola(c0)>=15){const k0=c0.k,nm=it.nm;setTimeout(async()=>{for(let g=1;g<30;g++){if(!await xDlgC(`${nm}: tirou ${R[R.length-1]} no d20. Repetir (outra cópia atacando)?`,{sim:'Repetir',nao:'Parar',t:nm}))break;const c1=X.eu.campo.find(q=>q.k===k0);if(!c1)break;if(rola(c1)<15)break;}xLog(`${nm}: d20 ${R.join(', ')} → ${R.length} cópia(s) atacando (exiladas no fim do combate)`);xSobe();xPintaEu();},300);}
        feito.push(`d20: ${R.join(', ')} → ${R.length} cópia(s) de ${c0.n} virada(s) e atacando (exiladas no fim do combate)`);break;}"""
assert s.count(a)==1,s.count(a);s=s.replace(a,b)
open(p,'w').write(s);print('ok 131')
