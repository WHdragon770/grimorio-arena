#!/usr/bin/env python3
"""Lote de 02/12/2026 do Claude do Deck no motor X1 (grimorio-arena): revisão carta por carta do deck "Deck importado" (Ayli) do Edigar,
testado numa mesa REAL de 3 clientes (cada um com seu motor, sala de mentira compartilhada), com resultado esperado por carta.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_32.py ARQUIVO.html"""
import sys
P = []

# ---------- F1. Condição "se ..." de gatilho com conta que só existe na hora de resolver ----------
# Crested Sunmare ("if you gained life this turn"): a conta LifeYouGainedThisTurn virava objeto e fgCmp(objeto) dava FALSO calado,
# então o gatilho resolvia vazio ("Crested Sunmare resolveu: ") mesmo tendo ganhado vida. Agora: conta de jogo = desconhecida na leitura
# (null) e o gatilho leva a condição pra resolução (op se). Condição falsa de verdade nem dispara (regra do "intervening if").
P.append(("if(n==null||n==='X'||typeof n==='object')return null;if(!fgCmp(n,d.SVarCompare",
"if(d.CheckSVar!=null){const n=fgConta(d.CheckSVar,ctx);if(n==null||n==='X')return null;if(!fgCmp(n,d.SVarCompare||'GE1'))return false;}",
"if(d.CheckSVar!=null){const n=fgConta(d.CheckSVar,ctx);if(n==null||n==='X'||typeof n==='object')return null;if(!fgCmp(n,d.SVarCompare||'GE1'))return false;}", 'troca'))
P.append(("/* F1 conta de jogo na resolução */", "if(ok===false)return [{op:'se',d:'n',q:0,cmp:'GE1',st:r}];}",
"""if(ok===false)return [{op:'se',d:'n',q:0,cmp:'GE1',st:r}];/* F1 conta de jogo na resolução */if(ok===null&&g.CheckSVar!=null){const cx=X.__ctxTV||{eu:xUid(),src:'',sv:{}};let q=null;try{q=fgConta(g.CheckSVar,cx);}catch(er){}if(q==='X')q={q:'X'};
    if(q&&typeof q==='object'){let o3=true;if(g.IsPresent!=null){try{o3=fgCond({IsPresent:g.IsPresent,PresentCompare:g.PresentCompare},cx);}catch(er){o3=null;}}if(o3===false)return [{op:'se',d:'n',q:0,cmp:'GE1',st:r}];return [{op:'se',d:'n',q,cmp:g.SVarCompare||'GE1',st:r}];}}}""", 'troca'))
P.append(("/* F1 se falso não dispara */", "const st=xEfeitos(m,c.n,0,c.k);",
"const st=xEfeitos(m,c.n,0,c.k);/* F1 se falso não dispara */if(st&&st.length===1&&st[0].op==='se'&&st[0].q===0&&st[0].d==='n'){xLog(`${c.n}: a condição do gatilho não foi cumprida (${String(m).slice(0,80)})`);return;}", 'troca'))
# vida ganha no turno do gatilho (o gatilho de fim de turno do oponente resolve já no turno seguinte)
P.append(("/* F2 vgt do turno do gatilho */", "v.q==='vgt'?(X.eu.vgtT===(X.sala||{}).turno?X.eu.vgt||0:0)",
"v.q==='vgt'?(/* F2 vgt do turno do gatilho */X.eu.vgtT===((it.tc&&it.tc.tF!=null)?it.tc.tF:(X.sala||{}).turno)?X.eu.vgt||0:0)", 'troca'))

# ---------- F2. "At the beginning of each end step" também no fim do turno do OPONENTE ----------
# Antes só disparava no fim do meu turno (Crested Sunmare com Soul Warden no turno do oponente não fazia cavalo).
P.append(("/* F2 fim do turno do oponente */", "if(s.turno&&s.vez&&s.vez!==me&&e.tvO!==s.turno&&X.ops&&X.ops[s.vez]){e.tvO=s.turno;",
"""/* F2 fim do turno do oponente */{const pv=X.__vzA,pt=X.__tnA;if(s.turno&&pt!=null&&s.turno!==pt&&pv&&pv!==me&&X.ops&&X.ops[pv]&&X.__fimO!==pt){X.__fimO=pt;setTimeout(()=>{if(xGatCampo(/^At the beginning of each end step, ([^\\n]+)$/im,'fim do turno de '+xNomeU(pv),null,null,{tF:pt}))xSobe();},600);mud=1;}if(s.turno){X.__vzA=s.vez;X.__tnA=s.turno;}}
   """, 'antes'))

# ---------- F3. "Whenever another creature enters" de qualquer jogador (Soul Warden, Soul's Attendant, Suture Priest...) ----------
# Antes só "creature you control enters" funcionava; Soul Warden não fazia nada nem com criatura minha nem do oponente.
P.append(("/* F3 criatura entra (qualquer controlador) */", "xFiltro(m[2],c)&&(!m[3]||(()=>{try{return xPT(c).kw.has(m[3].toLowerCase());}catch(e){return false;}})()),c,Object.assign({},xTc(c),{tk:c.k}));}",
"""xFiltro(m[2],c)&&(!m[3]||(()=>{try{return xPT(c).kw.has(m[3].toLowerCase());}catch(e){return false;}})()),c,Object.assign({},xTc(c),{tk:c.k}));
  /* F3 criatura entra (qualquer controlador) */if(!__dis&&(xInfo(c).cri||(c.ani&&c.ani.cri))){xGatCampo(/^Whenever (another |a |an )((?:nontoken )?[A-Za-z -]*?creature) enters(?: the battlefield)?, ([^\\n]+)$/im,c.n+' entrou',m=>!(/nontoken/i.test(m[2])&&c.tok)&&xFiltro(m[2].replace(/creature/i,''),c),c,Object.assign({},xTc(c)||{},{tk:c.k,tku:xUid()}));xEvia({op:'entrou',n:c.n,k:c.k,tok:c.tok?1:0});}}""", 'troca'))
P.append(("/* F3 entrou do oponente */", "else if(v.op==='morreu'&&",
"""else if(v.op==='entrou')/* F3 entrou do oponente */xGatCampo(/^Whenever (another |a |an )((?:nontoken )?[A-Za-z -]*?creature)( an opponent controls| you don't control)? enters(?: the battlefield)?, ([^\\n]+)$/im,v.n+' entrou ('+xNomeU(v.de)+')',m=>!(/nontoken/i.test(m[2])&&v.tok)&&xFiltro(m[2].replace(/creature/i,''),{n:v.n,tok:v.tok}),null,{tk:v.k||'',tku:v.de});
  """, 'antes'))

# ---------- F4. Deuses de Theros: "As long as your devotion ... is less than N, it isn't a creature" ----------
# Athreos (deck Ayli) era criatura 5/4 com 2 de devoção. Devoção a duas cores (DevotionDual) também não era contada.
P.append(("/* F4 devoção dupla */", r"if(m=b.match(/^Count\$Devotion\.(White|Blue|Black|Red|Green)$/)){",
r"""/* F4 devoção dupla */if(m=b.match(/^Count\$DevotionDual\.(White|Blue|Black|Red|Green)\.(White|Blue|Black|Red|Green)$/)){const C={White:'W',Blue:'U',Black:'B',Red:'R',Green:'G'},A=C[m[1]],B2=C[m[2]];let n=0;for(const c of e.campo){if(c.tok&&!c.cp)continue;for(const y of String(xInfo(c).custo||'').match(/\{[^}]+\}/g)||[])if(y.includes(A)||y.includes(B2))n++;}return n;}
  if(m=b.match(/^Count\$Devotion\.(White|Blue|Black|Red|Green)$/)){""", 'troca'))
P.append(("/* F4 deus não é criatura */", "function xFontF(c){",
r"""/* F4 deus não é criatura */const XNC=new Map();function xNaoCri(c){if(!c||(c.ani&&c.ani.cri))return false;let s=null;try{s=fgDe(c);}catch(er){}if(!s||!s.S)return false;let L=XNC.get(s);
  if(L===undefined){L=[];for(const t of s.S){const r={};for(const pp of String(t).split('|')){const q=pp.indexOf('$');if(q>0)r[pp.slice(0,q).trim()]=pp.slice(q+1).trim();}if(r.Mode==='Continuous'&&r.AffectedDefined==='Self'&&/(^|,)Creature(,|$)/.test(r.RemoveType||'')&&r.CheckSVar)L.push({CheckSVar:r.CheckSVar,SVarCompare:r.SVarCompare||'GE1'});}XNC.set(s,L);}
  if(!L.length)return false;let u=null;try{u=fgDono(c);}catch(er){}for(const g of L){let ok=null;try{ok=fgCond(g,{eu:u||xUid(),src:c.k,sv:s.sv||{}});}catch(er){ok=null;}if(ok===true)return true;}return false;}
""", 'antes'))
P.append(("const xCri=c=>(xInfo(c).cri&&!xNaoCri(c)", "const xCri=c=>(xInfo(c).cri&&!(c.rcf&&c.an&&xAchaK(c.an))", "const xCri=c=>(xInfo(c).cri&&!xNaoCri(c)&&!(c.rcf&&c.an&&xAchaK(c.an))", 'troca'))

# ---------- F5. "Whenever another creature you OWN dies" (Athreos) ----------
P.append(("(?: you (?:control|own))? dies, ([^\\n]+)/i,c.n+' morreu'", r"xGatCampo(/Whenever (?:this (?:card|creature) or )?(another |a )((?:nontoken )?[A-Za-z -]*?creature)(?: you control)? dies, ([^\n]+)/i,c.n+' morreu'",
r"xGatCampo(/Whenever (?:this (?:card|creature) or )?(another |a )((?:nontoken )?[A-Za-z -]*?creature)(?: you (?:control|own))? dies, ([^\n]+)/i,c.n+' morreu'", 'troca'))

# ---------- F6. "When this card is put into a graveyard from anywhere" (Serra Avatar volta pro grimório) ----------
# Vale pra QUALQUER jeito de chegar no cemitério (morreu, anulada, descartada, moída, morreu no campo de outro jogador):
# quem confere é o DONO, quando a carta aparece no cemitério dele. Na primeira vez (abrir a página) só marca, não dispara.
P.append(("/* F6 cemitério de qualquer lugar */", "function xSobe(){clearTimeout(X.tm);X.tm=setTimeout(()=>{xVoidV();xVidaT(X.eu);const e=X.eu;if(!e||!X.cod)return;",
r"""function xSobe(){clearTimeout(X.tm);X.tm=setTimeout(()=>{xVoidV();xVidaT(X.eu);const e=X.eu;if(!e||!X.cod)return;/* F6 cemitério de qualquer lugar */try{const pri=X.__gaE!==e;if(pri){X.__gaS=new WeakSet();X.__gaE=e;}for(const c of e.cem){if(X.__gaS.has(c))continue;X.__gaS.add(c);if(pri||c.tok)continue;const ga=xNorm(xInfo(c).tx||'',c.n).match(/^When this (?:card|creature) is put into a graveyard from anywhere, ([^\n]+)$/im);if(ga)setTimeout(()=>{if(e.cem.includes(c))xGatTx(c,ga[1],'foi pro cemitério',{tk:c.k});},360);}}catch(er){}""", 'troca'))

# ---------- F7. Condição que compara com outra conta (SVarCompare$ GEY) + vida inicial 40 ----------
# Ayli ("Activate only if you have at least 10 life more than your starting life total"): fgCmp(50,'GEY') dava null → tratado como falso,
# e Count$YourStartingLife era 20 fixo (X1 é Commander: 40) sem o /Plus.10. A habilidade de exílio da Ayli nunca podia ser ativada.
P.append(("/* F7 compara com SVar */", "function fgCond(d,ctx,pre){",
r"""/* F7 compara com SVar */function fgCmpV(sp,ctx){const m=String(sp||'GE1').match(/^(LT|LE|EQ|GE|GT|NE)(.+)$/);if(!m)return null;if(/^-?\d+$/.test(m[2]))return String(sp);let v=null;try{v=fgConta(m[2],ctx);}catch(er){}return typeof v==='number'?m[1]+v:null;}
""", 'antes'))
P.append(("const sc7=fgCmpV(d.SVarCompare", "if(n==null||n==='X'||typeof n==='object')return null;if(!fgCmp(n,d.SVarCompare||'GE1'))return false;}",
"if(n==null||n==='X'||typeof n==='object')return null;const sc7=fgCmpV(d.SVarCompare||'GE1',ctx);if(sc7==null)return null;const r7=fgCmp(n,sc7);if(r7===null)return null;if(!r7)return false;}", 'troca'))
P.append(("const cv7=fgCmpV(d.ConditionSVarCompare", "const r0=fgCmp(n,d.ConditionSVarCompare||'GE1');", "const cv7=fgCmpV(d.ConditionSVarCompare||'GE1',ctx);const r0=cv7==null?null:fgCmp(n,cv7);", 'troca'))
P.append(("if(b==='Count$YourStartingLife')return fgMods(40,md);", "if(b==='Count$YourStartingLife')return 20;", "if(b==='Count$YourStartingLife')return fgMods(40,md);", 'troca'))

ORIG_DOCEM = "async function xDoCem(s,nm){const e=X.eu,v=String(s.v).replace(/[.+](YouCtrl|YouOwn)\\b/g,''),L=e.cem.filter(c=>fgValid(c,v,{eu:xUid(),src:'',sv:{}}));if(!L.length){xLog(`${nm}: nada no cemitério pra voltar`);return [];}\n  const ms0=[];for(let q=0;q<(s.n||1)&&L.length;q++){let c=null;if(XBOT)c=L.sort((a,b)=>xMVc(b)-xMVc(a))[0];else{const k=await xEscolhe(`${nm}: escolha no cemitério (fechar = nenhuma)`,L.map(x=>({c:x,lado:'Cemitério'})));c=L.find(x=>x.k===k);}if(!c)break;\n    L.splice(L.indexOf(c),1);e.cem.splice(e.cem.indexOf(c),1);if(s.dest==='campo'){xReset(c);c.vCem=(X.sala||{}).turno||0;c.tap=s.tap?1:0;c.sk=xInfo(c).cri?1:0;e.campo.push(c);if(s.wc)xWc(c,s.wc);if(s.trf){c.face=1;c.sk=xInfo(c).cri?1:0;}if(s.atq)xAtq(c);if(s.cnt){c.cnt=(c.cnt||0)+s.cnt;xLog(`${c.n} entrou com ${s.cnt} marcador(es) +1/+1`);}setTimeout(()=>xEntrou(c),450);}else e.mao.push(c);ms0.push(c);xLog(`${c.n} voltou do cemitério (${nm})`);}\n  xSobe();xTudo();return ms0;}"
NOVO_DOCEM = "async function xDoCem(s,nm){/* F8 cemitério certo */const e=X.eu,me=xUid(),s0=String(s.v||'Card'),tt=/ThisTurnEnteredFrom_Battlefield/.test(s0),tu=(X.sala||{}).turno||0,\n    v=s0.replace(/[.+]ThisTurnEnteredFrom_Battlefield\\b/g,'').replace(/\\.(YouCtrl|YouOwn)\\+/g,'.').replace(/[.+](YouCtrl|YouOwn)\\b/g,'')||'Card',qq=!/YouCtrl|YouOwn/.test(s0)&&!s.meu&&s.dest==='campo';\n  const vale=c=>{try{return fgValid(c,v,{eu:me,src:'',sv:{}})&&(!tt||c.cemT===tu);}catch(er){return false;}};\n  const L=e.cem.filter(vale).map(c=>({c,u:me}));if(qq)for(const [u,o] of Object.entries(X.ops||{}))for(const c of (o.cem||[]))if(vale(c))L.push({c,u});\n  if(!L.length){xLog(`${nm}: nada no cemitério pra voltar`);return [];}\n  const ms0=[];for(let q=0;q<(s.n||1)&&L.length;q++){let a=null;if(XBOT)a=L.sort((x,y)=>xMVc(y.c)-xMVc(x.c))[0];else{const k=await xEscolhe(`${nm}: escolha no cemitério (fechar = nenhuma)`,L.map(x=>({c:x.c,lado:x.u===me?'Seu cemitério':'Cemitério de '+xNomeU(x.u)})));a=L.find(x=>x.c.k===k);}if(!a)break;\n    L.splice(L.indexOf(a),1);let c=a.c;if(a.u===me){const ix=e.cem.indexOf(c);if(ix<0)continue;e.cem.splice(ix,1);}else{const k0=c.k;c=JSON.parse(JSON.stringify(c));xEvia({op:'cemTira',k:k0,z:'campo',nm,para:a.u});}\n    if(s.dest==='campo'){xReset(c);if(a.u!==me)c.dono0=a.u;c.vCem=tu;c.tap=s.tap?1:0;c.sk=xInfo(c).cri?1:0;e.campo.push(c);if(s.wc)xWc(c,s.wc);if(s.trf){c.face=1;c.sk=xInfo(c).cri?1:0;}if(s.atq)xAtq(c);if(s.cnt){c.cnt=(c.cnt||0)+s.cnt;xLog(`${c.n} entrou com ${s.cnt} marcador(es) +1/+1`);}setTimeout(()=>xEntrou(c),450);}else e.mao.push(c);ms0.push(c);xLog(`${c.n} voltou do cemitério${a.u===me?'':' de '+xNomeU(a.u)} (${nm})`);}\n  xSobe();xTudo();return ms0;}\n"

# ---------- F8. Voltar do cemitério com alvo (Reanimate, Revival, Brought Back, Karmic Guide...) ----------
# "Creature.YouOwn+cmcLE3" virava "Creature+cmcLE3" (filtro inválido): Revival nunca achava nada. "from a graveyard" (Reanimate)
# só olhava o meu cemitério. "put there from the battlefield this turn" (Brought Back) não era lido. Tudo dava "nada no cemitério pra voltar".
P.append(("/* F8 cemitério certo */", ORIG_DOCEM, NOVO_DOCEM, 'troca'))
P.append(("c.cemT=(X.sala||{}).turno||0;}}", "else e[z0].push(xReset(c));}", "else{e[z0].push(xReset(c));/* F8 */c.cemT=(X.sala||{}).turno||0;}}", 'troca'))
P.append(("L.push({op:'doCemAlvo',meu:1,", "L.push({op:'doCemAlvo',n:m[1]?xN(m[1]):1,", "L.push({op:'doCemAlvo',meu:1,n:m[1]?xN(m[1]):1,", 'troca'))

# ---------- F9. Modal (Charm) lido pelo texto: cada modo usa o passo do script do Forge na mesma ordem ----------
# Kaya's Guile: o Oracle diz "Exile all opponents' graveyards." e o Forge "Exile all cards from each opponent's graveyard.";
# o leitor de texto deixava esse modo VAZIO (st:[]) e o bot escolhia ele: a mágica fazia só 1 dos 2 modos, calada.
# Modo que continua sem efeito vira op 'nao' (aparece o ⚠ e o bot evita).
P.append(("/* F9 charm pelo Forge */", "return xEfTx(xNorm(tx,n),n);}",
r"""return fgCharmFix(xEfTx(xNorm(tx,n),n),n,k);}
/* F9 charm pelo Forge */function fgCharmFix(r,n,k){if(!Array.isArray(r)||r.length!==1||r[0].op!=='modal')return r;const s=FG.get(fgN(n));let feito=0;const o0=r[0];
  if(s)for(const ln of [...(s.A||[]),...Object.values(s.sv||{})]){const p=fgPP(ln);if(p.api!=='Charm'||!p.d.Choices)continue;const ch=String(p.d.Choices).split(',').map(x=>x.trim());if(ch.length!==o0.ops.length)continue;
    const ctx={eu:xUid(),src:k||'',sv:s.sv||{}};r=[Object.assign({},o0,{ops:o0.ops.map((o,i)=>{const q=fgPP((s.sv||{})[ch[i]]||'');if(!q.api)return o;let st=null;try{st=fgCadeia(q.d,q.api,ctx);}catch(er){st=null;}if(!st||(st.some(x=>x.op==='nao')&&(o.st||[]).length))return o;return Object.assign({},o,{st});})})];feito=1;break;}
  return [Object.assign({},r[0],{ops:r[0].ops.map(o=>(o.st||[]).length?o:Object.assign({},o,{st:[{op:'nao',d:'modo: '+String(o.rot||'').slice(0,60)}]}))})];}""", 'troca'))

# ---------- F10. Terreno que só dá mana com N terrenos (Temple of the False God) ----------
P.append(("/* F10 só com N terrenos */", "function xFontes(e){const f=[];for(const c of e.campo){if(c.tap||fgEstMnNao(c))continue;",
r"""function xFontes(e){const f=[];for(const c of e.campo){if(c.tap||fgEstMnNao(c))continue;/* F10 só com N terrenos */{const ml=String(xInfo(c).tx||'').match(/Activate only if you control (\w+) or more lands/i);if(ml&&e.campo.filter(q=>xInfo(q).land).length<(+ml[1]||xN(ml[1])||0))continue;}""", 'troca'))

# ---------- F11. Urborg, Tomb of Yawgmoth (e afins): todo terreno é Pântano → dá {B} ----------
# Antes o Urborg não dava mana nenhuma (não tem habilidade escrita: é Pântano) e os outros terrenos não viravam Pântano.
# Crypt Ghast/Nirkana também contam esses terrenos como Pântano.
P.append(("/* F11 tipo de terreno ganho */", "  {const MM=xMaisM();if(MM.length)for(const s of f){const x=MM.filter(q=>{try{return fgValid(s.c,q.v,{eu:xUid(),src:'',sv:{}});}catch(er){return false;}})",
r"""  /* F11 tipo de terreno ganho */let tg0=[];try{tg0=fgEst('Continuous',['Affected','AddType']).filter(z=>/^Land$/.test(z.d.Affected||'')&&/^(Plains|Island|Swamp|Mountain|Forest)$/.test(z.d.AddType||''));}catch(er){tg0=[];}
  const tgT=new Set(tg0.map(z=>z.d.AddType));if(tgT.size){const M2={Plains:'W',Island:'U',Swamp:'B',Mountain:'R',Forest:'G'};for(const c of e.campo){if(c.tap||!xInfo(c).land||fgEstMnNao(c))continue;let s=f.find(q=>q.c===c);if(!s){s={c,op:[],cri:0,land:1};f.push(s);}for(const t of tgT)if(!s.op.includes(M2[t]))s.op.push(M2[t]);}}
  {const MM=xMaisM();if(MM.length)for(const s of f){const x=MM.filter(q=>{try{return fgValid(s.c,q.v,{eu:xUid(),src:'',sv:{}})||([...tgT].some(t=>String(q.v).includes(t))&&!!xInfo(s.c).land);}catch(er){return false;}})""", 'troca'))

# ---------- F12. Empate na mesa de 3+: jogador morto não passa o turno pra ele mesmo sem fim ----------
# Todos mortos ao mesmo tempo → xProx(me) devolvia o próprio jogador (morto) → turno+1 → de novo... laço de sincronização, CPU 100%, navegador travado.
P.append(("&&xProx(me)!==me)xSala({vez:xProx(me)", "if(s.vez===me&&!(s.pilha||[]).length&&!s.cb)xSala({vez:xProx(me),turno:(s.turno||0)+1,fase:0,cb:''});",
"if(s.vez===me&&!(s.pilha||[]).length&&!s.cb&&xProx(me)!==me)xSala({vez:xProx(me),turno:(s.turno||0)+1,fase:0,cb:''});", 'troca'))

# ---------- F13. Aviso "⚠ trecho sem script, lido pelo texto" falso ----------
# Aparecia no log quando o bot só LIA a carta pra decidir jogada (Serra Ascendant do oponente) ou quando a carta só tem habilidade estática
# (Helm of Awakening, Unwinding Clock): parecia carta quebrada sem estar. Agora: leitura do bot não avisa; texto que é estática do script não avisa.
P.append(("function fgAv(t){if(X.__mudo)return;", "function fgAv(t){if(FGAV.has(t))return;", "function fgAv(t){if(X.__mudo)return;if(FGAV.has(t))return;", 'troca'))
P.append(("const qd=(tx,n)=>{X.__mudo=1;", "const qd=(tx,n)=>{try{const d=xEfeitos(tx,n).find(s=>s.op==='dano');return d?(+d.n||0):0;}catch(e){return 0;}}",
"const qd=(tx,n)=>{X.__mudo=1;try{const d=xEfeitos(tx,n).find(s=>s.op==='dano');return d?(+d.n||0):0;}catch(e){return 0;}finally{X.__mudo=0;}}", 'troca'))
P.append(("const ops=(tx,n)=>{X.__mudo=1;", "const ops=(tx,n)=>{try{return xEfeitos(tx,n).map(s=>s.op);}catch(e){return [];}};",
"const ops=(tx,n)=>{X.__mudo=1;try{return xEfeitos(tx,n).map(s=>s.op);}catch(e){return [];}finally{X.__mudo=0;}};", 'troca'))
P.append(("&&!fgEhEst(tx,n))fgAv(", "if(FG.has(fgN(n)))fgAv(`${fgN(n)}: trecho sem script, lido pelo texto: ${String(tx).slice(0,80)}`);",
r"""if(FG.has(fgN(n))&&!fgEhEst(tx,n))fgAv(`${fgN(n)}: trecho sem script, lido pelo texto: ${String(tx).slice(0,80)}`);""", 'troca'))
P.append(("function fgEhEst(tx,n){", "function xEfeitos(tx,n,nf,k){",
r"""/* F13 estática não avisa */function fgEhEst(tx,n){try{const s=FG.get(fgN(n));if(!s)return false;const nr=x=>xNorm(String(x).replace(/CARDNAME|NICKNAME/g,fgN(n)),n).toLowerCase().replace(/\([^)]*\)/g,'').replace(/[^a-z0-9]/g,''),t=nr(tx);if(t.length<4)return true;
  const D=[...(s.S||[]).map(l=>fgPP(l).d.Description||''),...(s.K||[])].map(nr).filter(x=>x.length>3);let r=t;for(const d of D)r=r.split(d).join('');return r.length<6;}catch(er){return false;}}
""", 'antes'))

# ---------- F14. Command the Dreadhorde: cartas de criatura/planeswalker de QUALQUER cemitério ----------
# Antes mirava "target creature or planeswalker" no CAMPO e não fazia nada. Agora escolhe nos cemitérios, toma dano = soma dos valores de mana
# e põe sob o seu controle (bot: pega as maiores enquanto ficar com mais de 10 de vida).
P.append(("/* F14 dreadhorde */", "function xEfeitos(tx,n,nf,k){if(!nf){const f2=fgEfeitos(tx,n,k);if(f2)return f2;}",
r"""function xEfeitos(tx,n,nf,k){/* F14 dreadhorde */if(/Choose any number of target creature and\/or planeswalker cards in graveyards/i.test(String(tx)))return [{op:'dread'}];if(!nf){const f2=fgEfeitos(tx,n,k);if(f2)return f2;}""", 'troca'))
P.append(("case 'dread':{", "case 'doCemAlvo':{",
r"""case 'dread':{const ok=c=>/Creature|Planeswalker/.test(xInfo(c).tipo||'');const L=[];for(const c of e.cem)if(ok(c))L.push({c,u:me});for(const [u,o] of Object.entries(X.ops||{}))for(const c of (o.cem||[]))if(ok(c))L.push({c,u});
        setTimeout(async()=>{let pg=[];if(XBOT){let tot=0;for(const a of L.slice().sort((x,y)=>xMVc(y.c)-xMVc(x.c))){const mv=xMVc(a.c);if(e.vida-tot-mv>10){pg.push(a);tot+=mv;}}}
          else if(L.length){const ks=await xMarca(`${it.nm}: escolha cartas de criatura/planeswalker nos cemitérios (você toma dano = soma dos valores de mana)`,L.map((a,i)=>({k:String(i),rot:`${a.c.n} (valor ${xMVc(a.c)}, cemitério de ${a.u===me?'você':xNomeU(a.u)})`})),0,L.length);pg=(ks||[]).map(i=>L[+i]).filter(Boolean);}
          const tot=pg.reduce((q,a)=>q+xMVc(a.c),0);if(tot>0){e.vida-=tot;xLog(`${it.nm} causou ${tot} de dano em você`);}
          for(const a of pg){let c=a.c;if(a.u===me){const ix=e.cem.indexOf(c);if(ix<0)continue;e.cem.splice(ix,1);}else{const k0=c.k;c=JSON.parse(JSON.stringify(c));xEvia({op:'cemTira',k:k0,z:'campo',nm:it.nm,para:a.u});}
            xReset(c);if(a.u!==me)c.dono0=a.u;c.tap=0;c.sk=xInfo(c).cri?1:0;e.campo.push(c);if(xInfo(c).pw)xLeal(c);xLog(`${it.nm}: ${c.n} veio do cemitério de ${a.u===me?'você':xNomeU(a.u)} pro seu campo`);setTimeout(()=>xEntrou(c),300);}
          if(!pg.length)xLog(`${it.nm}: nenhuma carta escolhida`);xSobe();xTudo();},300);
        feito.push('escolhe nos cemitérios');break;}
      """, 'antes'))

# ---------- F15. "Quando esta criatura sai do campo" (Reveillark) ----------
# Antes não existia gatilho de sair do campo: Reveillark morria/era exilado e não voltava ninguém.
P.append(("/* F15 sai do campo (morre) */", "if(cr0){xTT().mor++;",
r"""/* F15 sai do campo (morre) */{const lv=tx.match(/^When(?:ever)? this (?:card|creature|permanent|artifact|enchantment|land|planeswalker) leaves the battlefield, ([^\n]+)$/im);if(lv)setTimeout(()=>xGatTx(c,lv[1],'saiu do campo',tc0),355);}if(cr0){xTT().mor++;""", 'troca'))
P.append(("/* F15 sai do campo (exílio/mão/grimório) */", "xRoleSai(c);xExAteVolta(c.k);/*s*/e.campo.splice(ix,1);",
r"""xRoleSai(c);xExAteVolta(c.k);/*s*//* F15 sai do campo (exílio/mão/grimório) */{const lv=xNorm(xInfo(c).tx,c.n).match(/^When(?:ever)? this (?:card|creature|permanent|artifact|enchantment|land|planeswalker) leaves the battlefield, ([^\n]+)$/im);if(lv){const tcS=xTc(c);setTimeout(()=>xGatTx(c,lv[1],'saiu do campo',tcS),355);}}e.campo.splice(ix,1);""", 'troca'))

# ---------- F16. "Sempre que a criatura equipada/encantada morre" (Skullclamp) ----------
P.append(("/* F16 equipada morre */", "if(cr0){xTT().mor++;",
r"""if(cr0){/* F16 equipada morre */for(const a of e.campo.filter(a=>a.an===k0)){const m=xNorm(xInfo(a).tx,a.n).match(/^Whenever (?:equipped|enchanted) creature dies, ([^\n]+)$/im);if(m)setTimeout(()=>xGatTx(a,m[1],c.n+' morreu',tc0),360);}xTT().mor++;""", 'troca'))

# ---------- F17. "Sempre que um oponente compra uma carta" (Smothering Tithe) ----------
P.append(("/* F17 avisa compra */", "const c=e.bib.shift();xTT().cmp=(xTT().cmp||0)+1;return e.mao.push(c);}",
r"""const c=e.bib.shift();xTT().cmp=(xTT().cmp||0)+1;/* F17 avisa compra */if(e===X.eu){try{if(xOpCampos().some(([cp])=>cp.some(a=>/Whenever an opponent draws a card/i.test(xInfo(a).tx||''))))xEvia({op:'comprouO'});}catch(er){}}return e.mao.push(c);}""", 'troca'))
P.append(("v.op==='comprouO'", "  else if(v.op==='morreu'&&(",
r"""  else if(v.op==='comprouO'){if(v.de!==xUid())xGatCampo(/^Whenever an opponent draws a card, ([^\n]+)$/im,xNomeU(v.de)+' comprou',null,null,{tku:v.de,tp:v.de,tpay:v.de});}
  else if(v.op==='morreu'&&(""", 'troca'))

# ---------- F18. "Artefatos e criaturas dos seus oponentes entram virados" (Blind Obedience) ----------
P.append(("/* F18 entram virados */", "function xEntrou(c){if(!X.eu.campo.includes(c))return;",
r"""function xEntrou(c){if(!X.eu.campo.includes(c))return;/* F18 entram virados */if(!c.tap){const i=xInfo(c),ty=i.tipo||'';try{for(const [cp] of xOpCampos()){for(const a of cp){if(c.tap)break;const m=xNorm(xInfo(a).tx,a.n).match(/^(Artifacts and creatures|Creatures and artifacts|Creatures|Artifacts|Nonland permanents|Permanents) your opponents control enter (?:the battlefield )?tapped\.?$/im);if(!m)continue;const w=m[1].toLowerCase();if((/creature/.test(w)&&(i.cri||/Creature/.test(ty)))||(/artifact/.test(w)&&/Artifact/.test(ty))||(/nonland/.test(w)&&!i.land)||w==='permanents'){c.tap=1;xLog(`${c.n} entrou virada (${a.n})`);}}}}catch(er){}}""", 'troca'))

# ---------- F19. Mana a mais ao virar terreno (Crypt Ghast, Nirkana Revenant) + F20 mana que dá vida (Pristine Talisman) ----------
# Antes Crypt Ghast não dobrava nada (nem no pagamento automático nem virando o Pântano na mão) e o Talisman não dava a vida.
P.append(("function xManaExtra(e,c){", "function xFontes(e){",
r"""/* F19 mana extra ao virar */function xManaExtra(e,c){let x='';try{const lnd=!!xInfo(c).land;let tg=new Set();if(lnd){try{tg=new Set(fgEst('Continuous',['Affected','AddType']).filter(z=>/^Land$/.test(z.d.Affected||'')).map(z=>z.d.AddType));}catch(er){}}
  for(const a of e.campo){const sc=FG.get(fgN(a.n));if(!sc||!sc.T)continue;for(const l of sc.T){const p=fgPP(l).d;if(p.Mode!=='TapsForMana'||(p.Activator&&p.Activator!=='You'))continue;const sv=fgPP((sc.sv||{})[p.Execute]||'').d;if(!/^[WUBRGC]$/.test(sv.Produced||''))continue;const v=p.ValidCard||'Card';let ok=false;try{ok=fgValid(c,v,{eu:xUid(),src:a.k,sv:{}});}catch(er){}if(!ok&&lnd&&tg.has(v))ok=true;if(ok)x+=sv.Produced.repeat(+sv.Amount||1);}}}catch(er){}return x;}
/* F20 mana que dá vida */function xManaVida(c){try{const sc=FG.get(fgN(c.n));if(!sc||!sc.A)return 0;const l=sc.A.find(l=>/^AB\$ Mana\b/.test(l)&&/Cost\$ T( |$)/.test(l));if(!l)return 0;const sb=fgPP((sc.sv||{})[fgPP(l).d.SubAbility]||'');if(sb.api==='GainLife'&&/^\d+$/.test(sb.d.LifeAmount||'')&&(!sb.d.Defined||sb.d.Defined==='You'))return +sb.d.LifeAmount;}catch(er){}return 0;}
function xFontes(e){""", 'troca'))
P.append(("/* F19 soma */", "  return f.sort((a,b)=>(a.cri-b.cri)||((b.custo?1:0)-(a.custo?1:0))||(b.land-a.land)||(a.op.length-b.op.length));}",
r"""  /* F19 soma */for(const s of f){const x=xManaExtra(e,s.c);if(x)s.op=s.op.map(o=>o+x);}
  return f.sort((a,b)=>(a.cri-b.cri)||((b.custo?1:0)-(a.custo?1:0))||(b.land-a.land)||(a.op.length-b.op.length));}""", 'troca'))
P.append(("/* F20 vida no pagamento */", "  const n=r.tap.map(([c])=>c.n);return (n.length?'virou '+n.join(', '):'')+(r.vida?(n.length?' e ':'')+`pagou ${r.vida} de vida`:'');}",
r"""  /* F20 vida no pagamento */let gv=0;for(const [c] of r.tap)gv+=xManaVida(c);if(gv)e.vida+=gv;
  const n=r.tap.map(([c])=>c.n);return (n.length?'virou '+n.join(', '):'')+(r.vida?(n.length?' e ':'')+`pagou ${r.vida} de vida`:'')+(gv?` · ganhou ${gv} de vida`:'');}""", 'troca'))
P.append(("/* F19 F20 virando na mão */", "  if(op.startsWith('mn:')){const o=op.slice(3);c.tap=1;for(const y of o)e.pool[y]=(e.pool[y]||0)+1;xLog(`virou ${n}: +${o.split('').map(y=>'{'+y+'}').join('')}`);}",
r"""  if(op.startsWith('mn:')){/* F19 F20 virando na mão */const o=op.slice(3)+xManaExtra(e,c);c.tap=1;for(const y of o)e.pool[y]=(e.pool[y]||0)+1;const gv=xManaVida(c);if(gv)e.vida+=gv;xLog(`virou ${n}: +${o.split('').map(y=>'{'+y+'}').join('')}${gv?` e ganhou ${gv} de vida`:''}`);}
  else if(op.startsWith('sacO:')){/* F21 altar */const y=op.slice(5),m=xNorm(xInfo(c).tx,c.n).match(XALT),ty=((m&&m[1])||'creature').toLowerCase();const L=e.campo.filter(q=>/creature/.test(ty)?xCri(q):/artifact/.test(ty)?/Artifact/.test(xInfo(q).tipo||''):true);if(!L.length)return xAv('Você não tem o que sacrificar.');
    const kk=L.length===1||XBOT?L[0].k:await xEscolhe(`${n}: sacrificar qual?`,L.map(q=>({c:q,lado:'Seu'})));const v=e.campo.find(q=>q.k===kk);if(!v)return;xMorre(v);for(const ch of y)e.pool[ch]=(e.pool[ch]||0)+1;xLog(`${n}: sacrificou ${v.n}: +${[...y].map(ch=>'{'+ch+'}').join('')}`);}""", 'troca'))
# usa a opção de mana que mais serve pro símbolo pedido (Pântano do Urborg com Ghast: 'BB' antes de 'WB')
P.append(("/* F19 melhor opção */", "const usa=pred=>{for(const s of F){if(us.has(s.c.k))continue;const o=s.op.find(o=>[...o].some(pred));",
"const usa=pred=>{for(const s of F){if(us.has(s.c.k))continue;/* F19 melhor opção */const o=s.op.filter(o=>[...o].some(pred)).sort((a,b)=>[...b].filter(pred).length-[...a].filter(pred).length)[0];", 'troca'))

# ---------- F21. Phyrexian Altar / Ashnod's Altar: "Sacrifique uma criatura: adicione mana" ----------
# Antes o Altar não tinha botão nenhum (não dava pra usar).
P.append(("const XALT=", "function xOpcoes(z,c){",
r"""const XALT=/^Sacrifice an? ((?:[a-z]+ )?(?:creature|artifact|permanent)): Add (one mana of any color|(?:\{[WUBRGC]\})+)\.?$/im;
function xOpcoes(z,c){""", 'troca'))
P.append(("/* F21 botão altar */", "if(i.sacMana)['W','U','B','R','G'].forEach(y=>o.push(['sac:'+y,'💰 Sacrificar: +'+SV(y)]));",
r"""if(i.sacMana)['W','U','B','R','G'].forEach(y=>o.push(['sac:'+y,'💰 Sacrificar: +'+SV(y)]));/* F21 botão altar */if(z==='campo'&&e.campo.includes(c)){const ma=xNorm(i.tx||'',c.n).match(XALT);if(ma){const ys=/any color/.test(ma[2])?['W','U','B','R','G']:[(ma[2].match(/[WUBRGC]/g)||[]).join('')];ys.forEach(y=>o.push(['sacO:'+y,`🩸 Sacrificar ${ma[1]}: +${[...y].map(ch=>SV(ch)).join('')}`]));}}""", 'troca'))

# ---------- F22. Palavras-chave na mesma linha que "protection from" (Karmic Guide: Flying, protection from black) ----------
P.append(("/* F22 */", "const ps=l.split(/,\\s*|\\s+and\\s+/).map(p=>p.trim()).filter(Boolean);",
"const ps=l.split(/,\\s*|\\s+and\\s+/).map(p=>p.trim()).filter(Boolean)/* F22 */.filter(p=>!/^(?:protection )?from /.test(p));", 'troca'))

# ---------- F23. Witch's Cottage: "entra virado a menos que você controle três ou mais outros Pântanos" + "quando entra desvirado" ----------
P.append(("/* F23 outros do tipo */", "else if(k=u.match(/^you control (two|three|\\d+) or more (?:other )?(basic )?lands$/)){const n=N[k[1]]||+k[1];tap=ot.filter(q=>!k[2]||/\\bBasic\\b/.test(xInfo(q).tipo)).length>=n?0:1;}",
r"""else if(k=u.match(/^you control (two|three|\d+) or more (?:other )?(basic )?lands$/)){const n=N[k[1]]||+k[1];tap=ot.filter(q=>!k[2]||/\bBasic\b/.test(xInfo(q).tipo)).length>=n?0:1;}
      /* F23 outros do tipo */else if(k=u.match(/^you control (two|three|four|five|\d+) or more other ([a-z]+?)s$/)){const n=N[k[1]]||+k[1],ty=k[2];let tg=new Set();try{tg=new Set(fgEst('Continuous',['Affected','AddType']).filter(z=>/^Land$/.test(z.d.Affected||'')).map(z=>z.d.AddType.toLowerCase()));}catch(er){}
        tap=e.campo.filter(q=>q!==c&&(new RegExp('\\b'+ty+'\\b','i').test(xInfo(q).tipo||'')||(tg.has(ty)&&xInfo(q).land))).length>=n?0:1;}""", 'troca'))
P.append(("/* F23 entra desvirado */", "function xEntrou(c){if(!X.eu.campo.includes(c))return;",
r"""function xEntrou(c){if(!X.eu.campo.includes(c))return;/* F23 entra desvirado */{const mu=xNorm(xInfo(c).tx||'',c.n).match(/^When this (?:land|card|permanent|artifact|creature) enters untapped, ([^\n]+)$/im);if(mu)setTimeout(()=>{if(!c.tap&&X.eu.campo.includes(c))xGatTx(c,mu[1],'entrou desvirado',xTc(c));},150);}""", 'troca'))

# ---------- F24. "Vida do jogador-alvo" sem alvo escolhido (Revenge: oponente perde metade) ----------
# Antes dava 0 ("perdeu 0 de vida"). Agora escolhe o oponente (bot: o de mais vida) e guarda como alvo, pra perda cair no mesmo.
P.append(("/* F24 alvo da vida */", "v.q==='tpVida'?(()=>{const P=(it.al||[]).find(a=>String(a).startsWith('P:'));if(!P)return 0;",
r"""v.q==='tpVida'?(()=>{let P=(it.al||[]).find(a=>String(a).startsWith('P:'));/* F24 alvo da vida */if(!P){const us=xOpsL().filter(u=>!xMorto(X.ops[u]));const u0=XBOT?us.slice().sort((a,b)=>((X.ops[b]||{}).vida||0)-((X.ops[a]||{}).vida||0))[0]:(us.includes(xOutro())?xOutro():us[0]);if(!u0)return 0;P='P:'+u0;it.al=[...(it.al||[]),P];}""", 'troca'))

# ---------- F26. Reveillark: "do SEU cemitério" (TargetsWithDefinedController) ----------
# Com o F8 o Reveillark passou a puxar criatura do cemitério dos oponentes. Agora só do seu.
P.append(("meu:d.TargetsWithDefinedController?1:0,dest:ds===", "return [{op:'doCemAlvo',n,v:(d.ValidTgts||d.ChangeType),dest:ds==='Battlefield'?'campo':'mao',tap:d.Tapped==='True'}];}",
"return [{op:'doCemAlvo',n,v:(d.ValidTgts||d.ChangeType),meu:d.TargetsWithDefinedController?1:0,dest:ds==='Battlefield'?'campo':'mao',tap:d.Tapped==='True'}];}", 'troca'))
P.append(("meu:d.TargetsWithDefinedController?1:0,dest:'campo'", "return [{op:'doCemAlvo',n,v:(d.ValidTgts||d.ChangeType),dest:'campo',tap:d.Tapped==='True',cnt:cn==='X'?{q:'X'}:cn}];",
"return [{op:'doCemAlvo',n,v:(d.ValidTgts||d.ChangeType),meu:d.TargetsWithDefinedController?1:0,dest:'campo',tap:d.Tapped==='True',cnt:cn==='X'?{q:'X'}:cn}];", 'troca'))

# ---------- F25. "if you have N or more life" (Test of Endurance) não dispara sem a vida ----------
# Antes ia pra pilha toda manutenção e "resolvia" vazio ("Test of Endurance resolveu: "), parecendo quebrado.
P.append(("/* F25 se tiver vida */", "async function xGatTx(c,m,rot,tc){",
r"""async function xGatTx(c,m,rot,tc){/* F25 se tiver vida */{const iv=String(m).match(/^if you have (\d+) or (more|less|fewer) life, /i);if(iv&&X.eu){const n=+iv[1],v=X.eu.vida;if(iv[2]==='more'?v<n:v>n){xLog(`${c.n}: você tem ${v} de vida (precisa de ${n} ${iv[2]==='more'?'ou mais':'ou menos'}) — não disparou`);return;}}}""", 'troca'))

# ---------- F27. Jogador que já saiu da partida não perde/ganha vida (Exquisite Blood ganhava em cima de morto) ----------
P.append(("/* F27 fora não muda vida */", "else if(v.op==='vida')e.vida+=(v.sk&&v.d<0)?-xDnT(xEscF(v.sk,-v.d,v.de)):v.d;",
"else if(v.op==='vida'){/* F27 fora não muda vida */if(!e.fora)e.vida+=(v.sk&&v.d<0)?-xDnT(xEscF(v.sk,-v.d,v.de)):v.d;}", 'troca'))

# ---------- F28. Bot não sacrifica o próprio comandante como custo (High Market sacrificando a Ayli toda volta) ----------
P.append(("/* F28 bot sacrifica o pior */", "const a=l.length===1&&x.n===1&&XBOT?l[0].c.k:await xEscolhe(`${c.n}: sacrifique ${x.d}`,l);",
r"""/* F28 bot sacrifica o pior */let a;if(XBOT){const l2=l.filter(z=>!z.c.cmd).sort((p,q)=>((p.c.tok?0:10)+xMVc(p.c))-((q.c.tok?0:10)+xMVc(q.c)));a=l2.length?l2[0].c.k:'';}else a=await xEscolhe(`${c.n}: sacrifique ${x.d}`,l);""", 'troca'))

# ---------- F29. Resumo de combate vazio ("combate: ") quando ninguém tomou dano ----------
P.append(("/* F29 combate vazio */", "  const mo=[...A,...B].filter(x=>x.morto).map(x=>x.c.n);",
"  const mo=[...A,...B].filter(x=>x.morto).map(x=>x.c.n);/* F29 combate vazio */if(!golpes.length&&!mo.length&&!vgA){xLog('combate: ninguém tomou dano');}else", 'troca'))

# ---------- F30. Aviso falso em mágica modal com script de Charm (Kaya's Guile) ----------
P.append(("/* F30 charm */", "function fgEhEst(tx,n){try{const s=FG.get(fgN(n));if(!s)return false;",
r"function fgEhEst(tx,n){try{const s=FG.get(fgN(n));if(!s)return false;/* F30 charm */if(/^Choose (?:one|two|three|one or more|one or both|any number)\b/i.test(String(tx).trim())&&[...(s.A||[]),...(s.T||[]),...Object.values(s.sv||{})].some(l=>/\$ Charm\b/.test(String(l))))return true;", 'troca'))

# ---------- F31. Caractere de controle no lugar de \b em 3 regex antigas (Plot nunca aparecia; contagem de tipos de carta dava 0) ----------
P.append(("if(/^Plot\\b/m.test(xInfo(c).tx))", "if(/^Plot\x08/m.test(xInfo(c).tx))", "if(/^Plot\\b/m.test(xInfo(c).tx))", 'troca'))
P.append(("match(/\\b(Artifact|Battle|Creature|Enchantment|Instant|Kindred|Land|Planeswalker|Sorcery)\\b/g)", "match(/\x08(Artifact|Battle|Creature|Enchantment|Instant|Kindred|Land|Planeswalker|Sorcery)\x08/g)", "match(/\\b(Artifact|Battle|Creature|Enchantment|Instant|Kindred|Land|Planeswalker|Sorcery)\\b/g)", 'troca'))
P.append(("match(/\\b(Artifact|Battle|Creature|Enchantment|Land|Planeswalker)\\b/g)", "match(/\x08(Artifact|Battle|Creature|Enchantment|Land|Planeswalker)\x08/g)", "match(/\\b(Artifact|Battle|Creature|Enchantment|Land|Planeswalker)\\b/g)", 'troca'))

def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s:
            if modo == 'troca' and anc in s and anc not in novo:
                falhou.append(('SUSPEITA (marca já existe mas a âncora da troca continua): '+marca, s.count(anc)))
            pulados.append(marca); continue
        if modo == 'todas':
            if not s.count(anc): falhou.append((marca, 0)); continue
            s = s.replace(anc, novo); feitos.append(marca)
            if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
            continue
        if s.count(anc) != 1:
            falhou.append((marca, s.count(anc))); continue
        if modo in ('antes', 'depois') and anc.strip() and anc.strip() in novo:
            falhou.append(('TEXTO NOVO REPETE A ÂNCORA (modo '+modo+'): '+marca, 1)); continue
        if modo == 'antes': s = s.replace(anc, novo + anc)
        elif modo == 'depois': s = s.replace(anc, anc + novo)
        else: s = s.replace(anc, novo)
        feitos.append(marca)
        if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
    return s, feitos, pulados, falhou


if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
