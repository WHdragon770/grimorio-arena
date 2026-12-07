// casos_oraculo.js: lê o TEXTO de cada carta (window.__NS), calcula o número que TEM que acontecer e confere na mesa.
// Não basta "mudou alguma coisa": Lightning Bolt tem que tirar exatamente 3, Divination comprar exatamente 2.
// Rodar: node roda.mjs URL casos_oraculo.js --ns lista.txt [--lote 120]
// Resultado por carta:
//   OK     todas as frases do texto foram entendidas e bateram com a mesa
//   FALHA  esperado x visto não bate, ou o motor avisou (⚠/ERRO/ainda não) -> BUG, corrigir antes de publicar
//   PARCIAL o que foi entendido bateu, mas tem frase que o oráculo não sabe conferir -> precisa de caso escrito à mão
//   MANUAL  carta com X, escolha, condição ou modo: o oráculo não arrisca -> precisa de caso escrito à mão
// Só PARCIAL/MANUAL não reprovam; a lista deles é o que falta cobrir com casos_rNN.js.
window.__ORA={};(async()=>{const {ok,LG,EV}=T;const NS=window.__NS||[];
 const AUX=['Hill Giant','Grizzly Bears','Wastes','Forest','Sol Ring','Glorious Anthem'];await T.ini([...new Set([...NS,...AUX])]);
 const NUM={a:1,an:1,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10};
 const nm=s=>s==null?null:/^\d+$/.test(s)?+s:NUM[s.toLowerCase()]??null;
 const W='(a|an|one|two|three|four|five|six|seven|eight|nine|ten|\\d+)';
 // frase -> {tipo, n, alvo} ; null = não sei conferir
 const REG=[
  [new RegExp(`^(?:you )?draws? ${W} cards?$`,'i'),m=>({t:'compra',n:nm(m[1])})],
  [new RegExp(`^(?:you )?gain ${W} life$`,'i'),m=>({t:'vida',n:nm(m[1])})],
  [new RegExp(`^ELA deals ${W} damage to (any target|target player or planeswalker|target opponent|target player|each opponent)$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],
  [new RegExp(`^ELA deals ${W} damage to target creature(?: or planeswalker)?$`,'i'),m=>({t:'danoC',n:nm(m[1]),hostil:1})],
  [new RegExp(`^each opponent loses ${W} life$`,'i'),m=>({t:'danoJ',n:nm(m[1]),hostil:1})],
  [new RegExp(`^target (?:player|opponent) discards ${W} cards?$`,'i'),m=>({t:'desc',n:nm(m[1]),hostil:1})],
  [/^destroy target (?:(?:nonland |nonblack |nonartifact |artifact |noncreature )?(?:creature|permanent|artifact|enchantment|land|planeswalker)(?:,? (?:or|and\/or) |, )?)+(?: an opponent controls)?$/i,()=>({t:'destroi',hostil:1})],
  [new RegExp(`^you lose ${W} life$`,'i'),m=>({t:'perde',n:nm(m[1])})],
  [/^exile target (?:nonland permanent|permanent|creature|artifact|enchantment|creature an opponent controls)$/i,()=>({t:'exila',hostil:1})],
  [/^return target (?:creature|nonland permanent|creature an opponent controls) to its owner'?s hand$/i,()=>({t:'volta',hostil:1})],
  [new RegExp(`^target creature gets \\+${W}\\/\\+${W} until end of turn$`,'i'),m=>({t:'pump',n:nm(m[1]),n2:nm(m[2])})],
  [new RegExp(`^put ${W} \\+1\\/\\+1 counters? on target creature(?: you control)?$`,'i'),m=>({t:'mk',n:nm(m[1])})],
  [new RegExp(`^create ${W} (?:tapped )?(?:\\d+\\/\\d+ )?[\\w ,'-]*?(?:creature )?tokens?(?: with [\\w ,'-]+)?$`,'i'),m=>({t:'ficha',n:nm(m[1])})],
 ];
 const VAGO=/target (?:\w+ )*spell|\bX\b|for each|instead|\bif\b|unless|choose|\bmay\b|kicker|buyback|entwine|overload|rather than|spree|•|then|where|equal to|until your next|copy|cast|search|scry|surveil|look at|reveal|this way/i;
 const frases=(c)=>{const i=xInfo(c);const nome=c.n.split(',')[0];
  const L=String(i.tx||'').replace(/\([^)]*\)/g,'').split(/\n+/).map(x=>x.replace(/\s+/g,' ').trim()).filter(Boolean).filter(x=>!/^(?:Devoid|Convoke|Delve|Flash|Split second|Storm|Rebound|Improvise|Affinity for \w+|(?:\w+)?cycling(?: \{[^}]+\})+|Flashback(?: \{[^}]+\})+)$/i.test(x)).map(x=>x.split(nome).join('this card'));
  const inst=/Instant|Sorcery/.test(i.tipo||'');let corpo=null;
  if(inst)corpo=L.join(' ');else{const m=L.map(x=>x.match(/^When (?:this [a-z]+|this card) enters(?: the battlefield)?, (.+)$/i)).find(Boolean);corpo=m?m[1]:null;}
  if(!corpo)return {inst,fr:null};
  return {inst,fr:corpo.split(/\.\s+|\.$/).map(s=>s.trim().replace(/\.$/,'').replace(/^(?:this [a-z]+|this card|it) (deals)/i,'ELA $1')).filter(Boolean)};};
 const linha=(n,st,det)=>{T.R.push((st==='FALHA'?'FALHA ':st==='OK'?'OK    ':st.padEnd(6)+' ')+n+(det?' | '+det:''));window.__ORA[n]=st;};
 for(const n of NS){T.reset();try{
  const c0=xCarta(n);const {inst,fr}=frases(c0);
  if(!fr){linha(n,'MANUAL','sem efeito de mágica nem "When ... enters" pra conferir');continue;}
  const ex=[];let vago=false,nsabe=[];
  for(const f of fr){if(/^(this spell can't be countered|it can't be regenerated)$/i.test(f))continue;if(VAGO.test(f)){vago=true;break;}const r=REG.find(([re])=>re.test(f));if(r)ex.push(r[1](f.match(r[0])));else nsabe.push(f);}
  if(vago){linha(n,'MANUAL','texto com X/escolha/condição: '+fr.join('. ').slice(0,120));continue;}
  if(!ex.length){linha(n,'MANUAL','não sei conferir: '+nsabe.join('. ').slice(0,120));continue;}
  const h=T.op('Hill Giant'),g=T.eu('Grizzly Bears');const opA=T.op('Sol Ring'),opE=T.op('Glorious Anthem'),opL=T.op('Forest');T.eu('Forest');const opKs=[h,opA,opE,opL].map(c=>c.k);for(let i=0;i<3;i++)T.op('Wastes','mao');
  const q=T.eu(n,'mao');for(const k of 'WUBRGC')T.mana(8,k);const hostil=ex.some(e=>e.hostil);
  const m0=X.eu.mao.length,v0=X.eu.vida,cp0=X.eu.campo.length,gp0=xPT(g).p,gt0=xPT(g).t,mk0=((g.mk||{}).P1P1||0);
  await T.conj(q,(t,l)=>hostil?(l.find(x=>x.jog==='a')||l.find(x=>x.c===h)||l.find(x=>x.c&&opKs.includes(x.c.k))||l[0]):(l.find(x=>x.c===g)||l[0]));
  if(!inst)await T.pilha(1200);
  const ruins=T.ruins(),err=[];const evs=EV.filter(e=>e&&e.para==='a');
  const somaVida=evs.filter(e=>e.op==='vida').reduce((s,e)=>s+(+e.d||0),0);
  const fichasN=X.eu.campo.filter(c=>c!==g&&c!==q&&c.tok).length;
  for(const e of ex){switch(e.t){
   case 'compra':{const d=X.eu.mao.length-(m0-1);if(d!==e.n)err.push(`comprar ${e.n}: comprou ${d}`);break;}
   case 'vida':{const d=X.eu.vida-v0;if(d<e.n)err.push(`ganhar ${e.n} de vida: ganhou ${d}`);break;}
   case 'danoJ':{if(somaVida!==-e.n)err.push(`${e.n} no oponente: evento de vida ${somaVida}`);break;}
   case 'danoC':{const ev=evs.find(v=>v.k===h.k);const dn=ev&&(ev.n||ev.d||(ev.x&&ev.x.n));if(!ev)err.push(`${e.n} de dano no Hill Giant: nenhum evento na criatura`);else if(dn!=null&&Math.abs(dn)!==e.n)err.push(`${e.n} de dano: evento com ${dn}`);break;}
   case 'desc':{const ev=evs.find(v=>v.op==='descOp');if(!ev||ev.n!==e.n)err.push(`descartar ${e.n}: ${ev?ev.n:'nenhum evento'}`);break;}
   case 'destroi':case 'exila':case 'volta':{const re={destroi:/destr/,exila:/exil/,volta:/volta|mao|mão/}[e.t];const ev=evs.find(v=>opKs.includes(v.k)&&re.test(String(v.o||v.op)));if(!ev)err.push(`${e.t} permanente do oponente: eventos ${JSON.stringify(evs.map(v=>v.o||v.op))}`);break;}
   case 'perde':{const d=v0-X.eu.vida;if(d!==e.n)err.push(`perder ${e.n} de vida: perdeu ${d}`);break;}
   case 'pump':{const p=xPT(g);if(p.p-gp0!==e.n||p.t-gt0!==e.n2)err.push(`+${e.n}/+${e.n2}: ficou ${p.p}/${p.t} (era ${gp0}/${gt0})`);break;}
   case 'mk':{const d=((g.mk||{}).P1P1||(g.mk||{})['+1/+1']||0)-mk0;if(d!==e.n)err.push(`${e.n} marcador(es) +1/+1: pôs ${d}`);break;}
   case 'ficha':{if(fichasN!==e.n)err.push(`criar ${e.n} ficha(s): criou ${fichasN}`);break;}}}
  if(inst&&X.eu.mao.includes(q))err.push('mágica ficou na mão (não conjurou)');
  if(!inst&&!X.eu.campo.some(c=>c.k===q.k))err.push('permanente não entrou no campo (campo: '+X.eu.campo.map(c=>c.n).join(',')+' | mão: '+X.eu.mao.map(c=>c.n).join(',')+' | pilha '+(X.sala.pilha||[]).length+' | log: '+LG.slice(-2).join(' / ')+')');
  if(ruins.length)err.push('motor avisou: '+ruins.join(' / ').slice(0,160));
  if(err.length)linha(n,'FALHA',err.join(' ; ')+' || texto: '+fr.join('. ').slice(0,140));
  else linha(n,nsabe.length?'PARCIAL':'OK',nsabe.length?'não conferido: '+nsabe.join('. ').slice(0,120):ex.map(e=>e.t+(e.n!=null?' '+e.n:'')).join(', '));
 }catch(e){linha(n,'FALHA','erro no teste: '+e.message+' '+String(e.stack).split('\n')[1]);}}
 const cnt=s=>Object.values(window.__ORA).filter(v=>v===s).length;
 T.R.push(`FIM oraculo OK=${cnt('OK')} FALHA=${cnt('FALHA')} PARCIAL=${cnt('PARCIAL')} MANUAL=${cnt('MANUAL')}`);})();'ok'
