# patch_x1_125: explorar (701.44) pergunta no diálogo do jogo (Cemitério / Deixar no topo), sem confirm() nativo.
# Cada passo resolve 1 exploração; n>1 vira passo extra logo depois (n-1), assim o perg() re-roda só a exploração da vez.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
A="""      case 'explora':{const q=Math.max(0,+n||0),c=e.campo.find(z=>z.k===t),fx=[];for(let r=0;r<q;r++){const top=e.bib[0];if(!top){fx.push('grimório vazio');break;}
          if(xInfo(top).land){e.bib.shift();e.mao.push(top);fx.push(`revelou ${top.n} (terreno, foi pra mão)`);continue;}
          if(c)xEfCarta(c,'cnt',1);const cem=XBOT?true:confirm(`${it.nm}: explorou e revelou ${top.n}. Mandar pro cemitério? (Cancelar = fica no topo)`);if(cem){e.bib.shift();e.cem.push(top);}fx.push(`revelou ${top.n}${c?', +1/+1 em '+c.n:''}, ${cem?'foi pro cemitério':'ficou no topo'}`);}
        feito.push('explorou: '+fx.join(' · '));break;}"""
B="""      case 'explora':{/*R125*/const q=Math.max(0,+n||0),c=e.campo.find(z=>z.k===t);if(!q)break;const top=e.bib[0];if(!top){feito.push('explorou: grimório vazio');break;}let fx;
          if(xInfo(top).land){e.bib.shift();e.mao.push(top);fx=`revelou ${top.n} (terreno, foi pra mão)`;}
          else{const cem=XBOT?true:perg(s,`${it.nm}: explorou e revelou ${top.n}. Mandar pro cemitério?`,jS,{sim:'Cemitério',nao:'Deixar no topo',t:'Explorar'});if(cem===null)return rest;if(c)xEfCarta(c,'cnt',1);if(cem){e.bib.shift();e.cem.push(top);}fx=`revelou ${top.n}${c?', +1/+1 em '+c.n:''}, ${cem?'foi pro cemitério':'ficou no topo'}`;}
        if(q>1)st.splice(si+1,0,Object.assign({},s,{n:q-1,al:'',fixT:t||s.fixT}));feito.push('explorou: '+fx);break;}"""
assert s.count(A)==1,s.count(A);s=s.replace(A,B)
open(p,'w').write(s);print('ok 125')
