#!/usr/bin/env python3
"""Lote 129 (15/12/2026, pedido do Edigar: "veja meus novos decks e faça eles funcionarem").
Decks novos: alek (Davros, Dalek Creator), bipolar (Ramos, Dragon Engine), elfo doido (Dwynen, Gilt-Leaf Daen).
- V129a: escolha vilanesca (VillainousChoice, 12 cartas do deck alek). O oponente escolhe numa janela do jogo
  (bot escolhe sozinho). Cada opção roda do lado certo: se o efeito é no oponente ("ele descarta", "ele sacrifica",
  "perde vida") roda no cliente dele com o script reescrito do ponto de vista dele; se é seu ("você compra", "cria
  Dalek", "conjura de graça") volta pra você (vilaoR). The Valeyard: o oponente encara 2 vezes.
  Quem encara: cada oponente / oponente alvo / dono do alvo / jogador defensor / oponente com mais vida /
  oponentes que perderam 3+ de vida no turno (vpN = vida perdida no turno, sincronizada).
Reaplicável (confere marca)."""
import sys

AJ = r"""/*V129a escolha vilanesca*/
const XVIL=new Map();
function fgVilRw(sv){const o={};for(const k in sv||{})o[k]=String(sv[k]).replace(/Defined\$ (?:Player\.IsRemembered|Remembered|RememberedPlayer|Targeted|TargetedOwner|TargetedPlayer|ParentTarget)(?=\s|$)/g,'Defined$ You').replace(/Card\.OwnedBy Player\.IsRemembered/g,'Card.YouOwn').replace(/Card\.RememberedPlayerCtrl/g,'Card.YouCtrl').replace(/DefinedPlayer\$ Remembered\b/g,'DefinedPlayer$ You').replace(/Chooser\$ Remembered\b/g,'Chooser$ You');return o;}
function xVilSt(fn,k,rw){const s=FG.get(fgN(fn))||{},sv=rw?fgVilRw(s.sv):(s.sv||{}),q=fgPP(sv[k]||'');if(!q.api)return [{op:'nao',d:k}];return fgCadeia(q.d,q.api,{eu:xUid(),src:'',sv});}
function xVilLado(sv,k){const tem=st=>(st||[]).some(o=>o.op==='nao');const q=fgPP((sv||{})[k]||''),cx=s=>({eu:xUid(),src:'',sv:s});let a=[],b=[];const m0=X.__mudo;X.__mudo=1;
  try{try{a=fgCadeia(q.d,q.api,cx(sv));}catch(er){a=[{op:'nao'}];}try{const rw=fgVilRw(sv),q2=fgPP(rw[k]||'');b=fgCadeia(q2.d,q2.api,cx(rw));}catch(er){b=[{op:'nao'}];}}finally{X.__mudo=m0;}
  if(q.api==='DealDamage'&&/^Valid /.test(q.d.DamageSource||'')&&/Remembered/.test(q.d.Defined||''))return 'cada';
  if(q.api==='DigUntil'&&/nonLand/.test(q.d.Valid||'')&&/Remembered/.test(q.d.Defined||'')&&fgPP((sv||{})[q.d.SubAbility]||'').api==='Play')return 'topo';
  const cad=(S0)=>{let o='',kk=k,z=0;while(kk&&S0[kk]&&z++<10){o+=S0[kk]+'\n';kk=fgPP(S0[kk]).d.SubAbility;}return o;},mud=cad(sv)!==cad(fgVilRw(sv));
  return mud&&!tem(b)?'ele':'eu';}
async function xVilEsc(v){const r=v.ch.map(c=>String(c.rot||c.k));if(XBOT){const L=v.ch.map((c,i)=>i);return L[Math.floor(Math.random()*L.length)];}
  const s=await xDlgC(`${v.nm} (${xNomeU(v.de)}): escolha vilanesca. Você escolhe uma:\n\n1) ${r[0]}\n\n2) ${r[1]}`,{c:1,sim:'1) '+r[0].slice(0,60)+(r[0].length>60?'…':''),nao:'2) '+r[1].slice(0,60)+(r[1].length>60?'…':''),t:'Escolha vilanesca'});return s?0:1;}
"""

R = [
 # compila
 ("case 'GenericChoice':{",
  "case 'VillainousChoice':{/*V129a*/const sv=ctx.sv||{},ch=String(d.Choices||'').split(',').map(x=>x.trim()).filter(Boolean);if(ch.length!==2||ch.some(x=>!sv[x]))return nao('ação VillainousChoice');"
  "const df=d.Defined||'';let q='',n=0;if(d.ValidTgts==='Opponent'||al==='target opponent')q='alvo';else if(df==='Opponent'||(!df&&!d.ValidTgts))q='todos';else{const m=df.match(/^Opponent\\.LostLifeThisTurn GE(\\d+)$/);if(m){q='pv';n=+m[1];}else if(/^(TargetedOwner|TargetedController|ParentTargetedController)$/.test(df))q='dono';else if(df==='TriggeredDefendingPlayer')q='def';else if(df==='ChosenPlayer')q='maisVida';}"
  "if(!q)return nao('quem encara a escolha');const fn=ctx.__fn||'';const o={op:'vilao',q,n,fn,ch:ch.map(k=>{const p=fgPP(sv[k]);return {k,rot:String(p.d.SpellDescription||p.d.StackDescription||k).replace(/CARDNAME|NICKNAME/g,'esta carta'),lado:xVilLado(sv,k),dsv:p.api==='DealDamage'?String(p.d.DamageSource||'').replace(/^Valid /,''):''};})};"
  "return q==='alvo'&&al?put(Object.assign(o,{al}),[]):[o];}\n    case 'GenericChoice':{"),
 ("case 'GainLife':", "case 'ChaosEnsues':/*V129f sem planos: nada acontece*/return [];\n    case 'GainLife':"),
 ("case 'RepeatEach':{", "case 'RepeatEach':{/*V129g Hunted by The Family*/if(d.DefinedCards==='Targeted'&&fgPP((ctx.sv||{})[d.RepeatSubAbility]||'').api==='VillainousChoice'&&fgPP((ctx.sv||{})[d.RepeatSubAbility]||'').d.Defined==='RememberedController'){const vc=fgPP((ctx.sv||{})[d.RepeatSubAbility]).d,sv=ctx.sv||{},ch=String(vc.Choices||'').split(',').map(x=>x.trim());return [{op:'vilao',q:'ctrlAlvos',n:0,fn:'',ch:ch.map(k=>{const p=fgPP(sv[k]||'');return {k,rot:String(p.d.SpellDescription||k).replace(/CARDNAME|NICKNAME/g,'esta carta'),lado:'eu',dsv:''};})}];}"),
 # The Master, Mesmerist: "Goad it" depois do Pump com alvo
 ("case 'Goad':{/*Y1a*/if(al)return put({op:'goad',al},[]);", "case 'Goad':{/*Y1a*/if(al)return put({op:'goad',al},[]);/*V129h*/if(/^(Targeted|ParentTarget)$/.test(d.Defined||'')||(d.__m&&!d.Defined))return [{op:'goad',ta:1}];"),
 ("case 'goad':xNoAlvo(t||it.k,'goad',0,ev,{u:xUid(),tn:(X.sala||{}).turno});feito.push(`${xAlvoNome(t||it.k)} foi provocada`);break;",
  "case 'goad':{/*V129h*/const t2=s.ta?(t||ultA||(it.al||[]).find(a=>a&&!/^[PSM][:#]/.test(String(a)))||''):t;if(s.ta&&!t2){feito.push('sem alvo pra provocar');break;}xNoAlvo(t2||it.k,'goad',0,ev,{u:xUid(),tn:(X.sala||{}).turno});feito.push(`${xAlvoNome(t2||it.k)} foi provocada`);break;}"),
 # Crime // Punishment: criatura ou encantamento do cemitério do oponente
 ("if(og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&/^Creature\\.Opp(Own|Ctrl)$/.test(d.ValidTgts||'')",
  "/*V129i*/if(og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&/^(?:(?:Creature|Enchantment|Artifact)\\.Opp(?:Own|Ctrl),)+(?:Creature|Enchantment|Artifact)\\.Opp(?:Own|Ctrl)$/.test(d.ValidTgts||'')&&!d.Defined&&(!d.TargetMax||d.TargetMax==='1'))return [{op:'roubaCem',n:1,opc:d.TargetMin==='0'?1:0,lemb:d.RememberChanged?1:0,tp:String(d.ValidTgts).split(',').map(x=>x.split('.')[0])}];\n      if(og==='Graveyard'&&ds==='Battlefield'&&d.GainControl==='True'&&/^Creature\\.Opp(Own|Ctrl)$/.test(d.ValidTgts||'')"),
 ("case 'roubaCem':{const L=[];for(const [u,o] of Object.entries(X.ops||{}))for(const c of (o.cem||[]))if(xInfo(c).cri)",
  "case 'roubaCem':{const L=[];for(const [u,o] of Object.entries(X.ops||{}))for(const c of (o.cem||[]))if(s.tp?/*V129i*/s.tp.some(y=>new RegExp('\\\\b'+y+'\\\\b').test(xInfo(c).tipo||'')):xInfo(c).cri)"),
 # The Master, Gallifrey's End: escolhe o oponente com mais vida (vilao q maisVida faz isso)
 ("case 'ChoosePlayer':if(d.Random==='True'&&",
  "case 'ChoosePlayer':/*V129b*/if(/^Player\\.Opponent\\+lifeEQX$/.test(d.Choices||'')&&String((ctx.sv||{}).X||'').trim()==='Count$OppGreatestLifeTotal'&&fgPP((ctx.sv||{})[d.SubAbility]||'').api==='VillainousChoice')return [];if(d.Random==='True'&&"),
 # executa no conjurador: manda pra quem encara
 ("case 'gearhulk':{",
  "case 'vilao':{/*V129a*/const us=xOpsL().filter(u=>!xMorto(X.ops[u]));let L=[];const tn=(X.sala||{}).turno||0;"
  "if(s.q==='todos')L=us;else if(s.q==='pv')L=us.filter(u=>((X.ops[u]||{}).vpT===tn)&&(((X.ops[u]||{}).vpN||0)>=s.n));"
  "else if(s.q==='alvo'){const ta=[String(t||''),...(it.al||[]).map(String)].find(a=>a.startsWith('P:')&&us.includes(a.slice(2)));const u=ta?ta.slice(2):XBOT?us.slice().sort((a,b)=>((X.ops[a]||{}).vida||0)-((X.ops[b]||{}).vida||0))[0]:(us.includes(xOutro())?xOutro():us[0]);L=u?[u]:[];}"
  "else if(s.q==='dono'){const a0=(it.al||[]).map(String).find(a=>a&&!a.startsWith('P:')&&!a.startsWith('M#'))||'';let u=xDonoK(a0)||(it.__dono||'');if(!u&&a0&&e.bib.some(c=>c.k===a0))u=me;if(!u)u=xOutro();L=u&&u!==me?[u]:[];if(u===me)feito.push('o alvo era seu: você mesmo encara a escolha');if(u===me)L=[me];}"
  "else if(s.q==='def'){const td=String((it.tc||{}).td||'');let u=td.startsWith('P:')?td.slice(2):'';if(!u){const a=xAchaK(it.k);if(a&&a.atk)u=xDefDe(a);}L=u?[u]:[];}"
  "else if(s.q==='ctrlAlvos'){const ks=(it.al||[]).map(String).filter(a=>a&&!/^[PSM]/.test(a.slice(0,2))&&xAchaK(a));let q0=0;for(const k0 of ks){const u=xDonoK(k0);if(!u)continue;const id=xId();XVIL.set(id,{nm:it.nm,k:it.k,al:[k0],tc:it.tc||{},sc:it.sc||{},lemb:[xAchaK(k0)]});const v={op:'vilao',id,nm:it.nm+' ('+(xAchaK(k0)||{}).n+')',fn:s.fn||it.nm,ch:s.ch,dn:{},de:me};if(u===me)setTimeout(()=>xVilRecebe(v),300);else ev(v,u);q0++;}feito.push(q0?`${q0} escolha(s) vilanesca(s), uma por criatura alvo`:'sem criatura alvo');break;}"
  "else if(s.q==='maisVida'){const mx=Math.max(...us.map(u=>X.ops[u].vida||0));L=us.filter(u=>(X.ops[u].vida||0)===mx).slice(0,1);}"
  "const vz=1+e.campo.filter(c=>c.n==='The Valeyard').length;const id=xId();XVIL.set(id,{nm:it.nm,k:it.k,al:it.al||[],tc:it.tc||{},sc:it.sc||{},lemb:it.lemb||null});"
  "const dn={};for(const c of s.ch)if(c.lado==='cada'&&c.dsv)dn[c.k]=e.campo.filter(q=>{try{return fgValid(q,c.dsv,{eu:me,src:it.k||'',sv:{}});}catch(er){return false;}}).length;"
  "for(const u of L)for(let z=0;z<vz;z++){const v={op:'vilao',id,nm:it.nm,fn:s.fn||it.nm,ch:s.ch,dn,de:me};if(u===me)setTimeout(()=>xVilRecebe(v),300);else ev(v,u);}"
  "feito.push(L.length?`${L.map(xNomeU).join(', ')} encara${vz>1?' 2 vezes':''} uma escolha vilanesca`:'nenhum oponente encara a escolha');break;}\n      case 'gearhulk':{"),
 # recebe
 ("  else if(v.op==='fazPra'){",
  "  else if(v.op==='vilao'){setTimeout(()=>xVilRecebe(v),300);}\n  else if(v.op==='vilaoR'){xVilVolta(v);}\n  else if(v.op==='fazPra'){"),
 ("function xFazDepois(",
  AJ + "async function xVilRecebe(v){try{await fgCarrega([v.fn]);const i=await xVilEsc(v),c=v.ch[i]||v.ch[0];xLog(`${v.nm} (${xNomeU(v.de)}): escolha vilanesca, você escolheu: ${c.rot}`);"
  "if(c.lado==='ele'){xFazDepois(xVilSt(v.fn,c.k,1),{nm:v.nm,k:'',al:[],tc:{},sc:{}});}"
  "else if(c.lado==='topo'){const e=X.eu,ex=[],vai=[];while(e.bib.length){const q=e.bib.shift();if(xInfo(q).land&&!xInfo(q).cri)ex.push(q);else{vai.push(q);break;}}e.exi.push(...ex);xLog(`${v.nm} (${xNomeU(v.de)}): exilou ${[...ex,...vai].map(q=>q.n).join(', ')||'nada'} do topo do seu grimório`);if(vai.length){if(v.de===xUid())e.exi.push(...vai);else xEvia({op:'topoVem',cs:JSON.parse(JSON.stringify(vai)),nm:v.nm,para:v.de});}xSobe();xPintaEu();}"
  "else if(c.lado==='cada'){const n=(v.dn||{})[c.k]||0;X.eu.vida-=n;xLog(`${v.nm}: tomou ${n} de dano`);xSobe();xPintaEu();}"
  "else if(v.de===xUid())xVilVolta(Object.assign({},v,{k:c.k,u:xUid()}));else xEvia({op:'vilaoR',id:v.id,fn:v.fn,k:c.k,rot:c.rot,nm:v.nm,u:xUid(),para:v.de});}catch(er){xLog('⚠ escolha vilanesca: '+er.message);}}\n"
  "function xVilVolta(v){const it=XVIL.get(v.id)||{nm:v.nm,k:'',al:[],tc:{},sc:{}};xLog(`${v.nm}: ${xNomeU(v.u)} escolheu: ${v.rot||v.k}`);let st=xVilSt(v.fn,v.k,0);"
  "/*V129e Genesis: perde = poder dos que vão morrer*/if(st[0]&&st[0].op==='mataV'&&st[1]&&st[1].op==='perde'&&!st[1].n){const me=xUid();let n=0;for(const c of X.eu.campo){let ok=false;try{ok=fgValid(c,st[0].v,{eu:me,src:'',sv:{}});}catch(er){}if(ok&&!xPT(c).kw.has('indestructible'))n+=Math.max(0,xPT(c).p||0);}st=[st[0],Object.assign({},st[1],{n})];}"
  "xFazDepois(st,Object.assign({},it,{al:['P:'+v.u]}));}\n"
  "function xFazDepois("),
 # vida perdida no turno (quantidade)
 ("if(e.__vv!=null&&e.vida<e.__vv)e.vpT=(X.sala||{}).turno||0;",
  "if(e.__vv!=null&&e.vida<e.__vv){/*V129c*/const tn=(X.sala||{}).turno||0;if(e.vpT!==tn)e.vpN=0;e.vpN=(e.vpN||0)+(e.__vv-e.vida);e.vpT=tn;}"),
 ("vpT:e.vpT||0,", "vpT:e.vpT||0,vpN:e.vpN||0,"),
 # Davros: "se um oponente perdeu 3 ou mais de vida neste turno"
 ("function fgConta2(b,ctx){let m;",
  "function fgConta2(b,ctx){let m;/*V129d*/if(b==='PlayerCountRegisteredOpponents$HighestLifeLostThisTurn'||b==='PlayerCountOpponents$HighestLifeLostThisTurn'){const tn=(X.sala||{}).turno||0;return Math.max(0,...Object.values(X.ops||{}).map(o=>o&&o.vpT===tn?(o.vpN||0):0));}"),
]

# ---------- V129u: carta que o jogo ainda não faz 100% = borda vermelha + textinho de onde ----------
NFJS = r"""/*V129u cartas que o jogo ainda não faz 100%: naofaz.json (teste carta a carta) + o que o motor avisar na partida (ga_nf)*/
const XNF={s:{},rt:{}};
try{XNF.rt=JSON.parse(localStorage.getItem('ga_nf')||'{}')||{};}catch(er){XNF.rt={};}
fetch('naofaz.json?v=129').then(r=>r.ok?r.json():{}).then(j=>{XNF.s=j||{};xNFRepinta();}).catch(()=>{});
function xNF(n){if(!n)return null;const k=String(n),a=XNF.s[k]||XNF.s[k.split(' // ')[0]],b=XNF.rt[k];if(!a&&!b)return null;const L=[],vis=new Set();for(const x of [...(a||[]),...(b||[])]){const q=x[0]+'|'+x[1];if(!vis.has(q)){vis.add(q);L.push(x);}}return L.length?L:null;}
const xNFCurto=o=>String(o).replace(/^habilidade /,'hab. ').replace(/^capítulo /,'cap. ').replace(/^ao conjurar\/entrar$/,'entrar').replace(/^custo da habilidade$/,'custo').replace(/^em combate$/,'combate').replace(/^anexado.*$/,'anexo').replace(/^condição$/,'cond.');
function xNFTag(n){const L=xNF(n);if(!L)return '';return `<i class="x1-nft" title="${h('Ainda não funciona 100%:\n'+L.map(x=>'• '+x[0]+': '+x[1]).join('\n'))}">⚠ ${h(xNFCurto(L[0][0]))}${L.length>1?' +'+(L.length-1):''}</i>`;}
function xNFBox(L){return L&&L.length?`<div class="x1-nfz"><b>⚠ Ainda não funciona 100%</b><ul>${L.map(x=>`<li><b>${h(x[0])}</b>: ${h(x[1])}</li>`).join('')}</ul></div>`:'';}
function xNFRepinta(){clearTimeout(xNFRepinta.t);xNFRepinta.t=setTimeout(()=>{try{if(typeof X!=='undefined'&&X.eu&&document.getElementById('x1-eu')){xPintaEu();xPintaOp();}}catch(er){}try{const d=typeof bDeck==='function'&&bDeck();if(d&&document.getElementById('b-cartas')&&typeof pintaEditor==='function')pintaEditor();}catch(er){}},500);}
function xNFMarca(n,onde,tx){if(!n||typeof acharDB!=='function'||!acharDB(n))return;tx=String(tx||'').replace(/\s+/g,' ').trim().slice(0,160);const L=XNF.rt[n]||(XNF.rt[n]=[]);if(L.some(x=>x[0]===onde&&x[1]===tx)||L.length>=4)return;L.push([onde,tx]);
  const ks=Object.keys(XNF.rt);if(ks.length>500)delete XNF.rt[ks[0]];try{localStorage.setItem('ga_nf',JSON.stringify(XNF.rt));}catch(er){}xNFRepinta();}
/* lê os avisos do motor (xLog/xAv): "X resolveu (⚠ o jogo ainda não faz: ...)", "gatilho de X: ... (o jogo ainda não faz esse gatilho)", "⚠ conta do Forge ainda não lida" (carta = a que está resolvendo) */
function xNFLog(t){t=String(t||'');if(!/ainda não (faz|lid|sabe|copia|paga|troca|tem)|sem script/i.test(t))return;let m,n='',onde='efeito',tx='';
  if(m=t.match(/^gatilho de (.+?): ([\s\S]+?) \(o jogo ainda não faz esse gatilho\)$/)){n=m[1];onde='gatilho';tx=m[2];}
  else if(m=t.match(/^⚠ (.+?) \(([^)]*)\): ([\s\S]+?) \(o jogo ainda não faz esse gatilho\)$/)){n=m[1];onde='gatilho';tx=m[3];}
  else if(m=t.match(/^(?:AVISO )?⚠ (.+?): o jogo ainda não faz esse efeito: ([\s\S]+)$/)){n=m[1];tx=m[2];}
  else if(m=t.match(/^(.+?) resolveu[: ][\s\S]*?⚠ o jogo ainda não faz: ([^·)]+)/)){n=m[1];tx=m[2];}
  else if(m=t.match(/^(?:AVISO )?(.+?): (custo|condição(?: de ativação)?) ainda não lid[oa][^:]*: ([\s\S]+)$/)){n=m[1];onde=m[2]==='custo'?'custo da habilidade':'condição';tx=m[3];}
  else if(m=t.match(/^⚠ (.+?): trecho sem script, lido pelo texto: ([\s\S]+)$/)){n=m[1];tx=m[2];}
  else{n=X.__nfCtx||'';tx=t.replace(/^⚠\s*/,'');}
  if(n)xNFMarca(n.replace(/ \(.*$/,''),onde,tx);}
"""
NFCSS = r"""/*V129u*/.x1-c.x1-nf{outline:2px solid #e5383b;outline-offset:-2px;box-shadow:0 0 8px rgb(229 56 59/.75)}
.x1-nft{position:absolute;left:2px;right:2px;top:46%;background:rgb(160 16 22/.92);color:#fff;font:700 8.5px/1.2 system-ui,sans-serif;font-style:normal;letter-spacing:-.2px;padding:1px 2px;border-radius:3px;text-align:left;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;z-index:3;pointer-events:auto}
.x1-nfz{background:rgb(120 10 16/.94);border:1px solid #ff6b6b;color:#fff;border-radius:8px;padding:8px 10px;margin:0 0 8px;font-size:13px;line-height:1.35;text-align:left}
.x1-nfz b{color:#ffd0d0}.x1-nfz ul{margin:4px 0 0 16px;padding:0}.x1-nfz li{margin:2px 0}
.b-linha.b-nf{box-shadow:inset 3px 0 0 #e5383b;background:rgb(229 56 59/.08)}.b-linha .x1-nft{position:static;display:inline-block;max-width:150px;vertical-align:middle;margin-left:4px}
.b-cartaimg.b-nf img{outline:3px solid #e5383b;outline-offset:-3px;box-shadow:0 0 10px rgb(229 56 59/.7)}.b-cartaimg .x1-nft{top:42%;left:6%;right:6%;font-size:11px;padding:2px 5px}
"""
RU = [
 ("const xAv=t=>{", "const xAv=t=>{/*V129u*/try{xNFLog(t);}catch(er){}"),
 ("function xLog(t){if(!X.cod)return;", "function xLog(t){/*V129u*/try{xNFLog(t);}catch(er){}if(!X.cod)return;"),
 ("function xEfeitos(", NFJS + "function xEfeitos("),
 ("X.__tcA=it.tc||null;X.__alA=it.al||[];X.__itA=it;", "X.__tcA=it.tc||null;X.__alA=it.al||[];X.__itA=it;/*V129u*/X.__nfCtx=it.nm||'';"),
 ("function xEfeitos(tx,n,nf,k){", "function xEfeitos(tx,n,nf,k){/*V129u*/X.__nfCtx=n||X.__nfCtx;"),
 ("  return `<button class=\"x1-c${c.tap?' tap':''}${cl}\" data-xc=\"${z}\"", "  /*V129u*/if(!c.tok&&xNF(c.n)){cl+=' x1-nf';b+=xNFTag(c.n);}\n  return `<button class=\"x1-c${c.tap?' tap':''}${cl}\" data-xc=\"${z}\""),
 ("w.innerHTML=xKwHtml(L);w.hidden=!L.length;}", "/*V129u*/let nf=null;try{const el=im.closest('[data-k],[data-xf]'),c=el&&el.dataset.k?xCartaDeK(el.dataset.k):null,nn=c?c.n:el&&el.dataset.xf;nf=nn&&!(c&&c.tok)?xNF(nn):null;}catch(er){}w.innerHTML=xNFBox(nf)+xKwHtml(L);w.hidden=!L.length&&!nf;}"),
 ("<button class=\"b-n\" data-carta=\"${h(x[0])}\">${h(x[0])}</button>", "<button class=\"b-n\" data-carta=\"${h(x[0])}\">${h(x[0])}</button>${xNFTag(x[0])}"),
 ("<div class=\"b-linha${BK.sel===x[0]?' sel':''}\"", "<div class=\"b-linha${BK.sel===x[0]?' sel':''}${xNF(x[0])?' b-nf':''}\""),
 ("<div class=\"b-cartaimg${BK.sel===x[0]?' sel':''}\"", "<div class=\"b-cartaimg${BK.sel===x[0]?' sel':''}${xNF(x[0])?' b-nf':''}\""),
 ("data-carta=\"${h(x[0])}\">${bViraBtn(x[0])}", "data-carta=\"${h(x[0])}\">${bViraBtn(x[0])}${xNFTag(x[0])}"),
 ("${bViraBtn(n)}</div>", "${bViraBtn(n)}</div>${xNFBox(xNF(n))}"),
]

def aplica(s):
    r = []
    if '/*V129a*/' in s: r.append('V129a já estava')
    else:
        for a, b in R:
            assert s.count(a) == 1, (s.count(a), a[:80])
            s = s.replace(a, b)
        r.append('V129a ok')
    if '/*V129u*/' in s: r.append('V129u já estava')
    else:
        for a, b in RU:
            assert s.count(a) == 1, (s.count(a), a[:80])
            s = s.replace(a, b)
        k = s.find('</style>'); assert k > 0; s = s[:k] + NFCSS + s[k:]
        r.append('V129u ok')
    return s, ' '.join(r)

if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    s = open(p, encoding='utf-8').read(); s, r = aplica(s)
    open(p, 'w', encoding='utf-8').write(s); print('129', r)
