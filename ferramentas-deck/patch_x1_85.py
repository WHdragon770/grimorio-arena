#!/usr/bin/env python3
"""Lote 85 de 03/12/2026 (reports R0010 e R0011, deck Jonas Indiano):
O1 (R0010): casamento texto↔script do Forge ignora o que está entre aspas (habilidade dada a ficha/criatura).
    O gatilho do Replicating Ring ("...tokens named Replicated Ring with \"{T}: Add one mana of any color.\"")
    casava com a habilidade de mana da própria carta e virava "1 mana de uma cor" em vez de marcador noturno.
O2 (R0011): fim de partida trava a mesa: cena curta do golpe final, painel com Ver a mesa / Jogar de novo (bot) / Sair,
    barra no topo no modo de ver; conjurar, ativar, atacar, menus de ação e botões de jogo ficam bloqueados.
Reaplicável, depois do patch_x1_84.py."""
import sys

# ---------- O1 ----------
O1A_ANC = "if(t.length<5)return null;"
O1A_NEW = """if(t.length<5)return null;/*R85a*/const tq=/["“][^"”\\n]*["”]/.test(String(tx))?nr(String(tx).replace(/["“][^"”\\n]*["”]/g,' ')):t;"""
O1B_ANC = "let M=P.filter(p=>t.includes(p.nd));"
O1B_NEW = "let M=P.filter(p=>t.includes(p.nd));/*R85b*/if(tq!==t&&M.length&&!M.some(p=>tq.includes(p.nd))){const tg=P.filter(p=>p.tipo==='T'&&p.nd.includes(t)).sort((a,b)=>a.nd.length-b.nd.length);if(tg.length)M=tg.slice(0,1);}"

# ---------- O2 ----------
FIM_OLD = "el.querySelector('button').onclick=()=>el.remove();document.body.appendChild(el);xLog(ganhei?'🏆 você venceu':'☠ fim de jogo');}"
FIM_NEW = """/*R85c*/xFimMostra(el,ganhei,j.filter(u=>!v.includes(u)));xLog(ganhei?'🏆 você venceu':'☠ fim de jogo');}
/* fim de partida: cena do golpe final, depois painel (ver a mesa / jogar de novo / sair); a mesa fica só pra ver */
function xAcabou(){return !!X.fimF&&!!X.cod&&X.fimC===X.cod&&String(location.hash).includes(X.cod);}
function xFimMotivo(u){const p=xPub(u)||{};return p.bibV?['📚','comprou com o grimório vazio']:p.vida<=0?['💀','vida '+p.vida]:(p.dc||0)>=21?['⚔️','21 de dano de comandante']:['🧪',(p.ven||10)+' de veneno'];}
function xFimMostra(el,ganhei,mortos){X.fimC=X.cod;document.body.classList.add('x1-acabou');const bot=xEsBot(X.cod);
  el.innerHTML=el.innerHTML.replace(/<button type="button">Fechar<\\/button>/,`<span class="x1-fimbt"><button type="button" data-f="ver">👁 Ver a mesa</button>${bot?'<button type="button" data-f="novo">🔁 Jogar de novo</button>':''}<button type="button" data-f="sair">🚪 Sair</button></span>`);
  const age=f=>{if(f==='ver'){el.remove();xFimBarra(ganhei,el);}else if(f==='novo')xDeNovo();else if(f==='sair')location.hash='#x1';};
  el.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>age(b.dataset.f));
  if(XBOT){document.body.appendChild(el);return;}
  const mo=mortos.map(u=>{const [ic,tx]=xFimMotivo(u);return {ic,tx:(u===xUid()?'Você':xNomeU(u))+' · '+tx};});const cn=document.createElement('div');cn.className='x1-cena'+(ganhei?' win':'');
  cn.innerHTML=`<div><i>${(mo[0]||{ic:'💀'}).ic}</i><span>${mo.map(m=>h(m.tx)).join('<br>')}</span></div>`;document.body.appendChild(cn);
  const x1=document.getElementById('x1');if(x1){x1.classList.remove('x1-treme');void x1.offsetWidth;x1.classList.add('x1-treme');}
  setTimeout(()=>{cn.remove();if(x1)x1.classList.remove('x1-treme');if(xAcabou())document.body.appendChild(el);},1800);}
function xFimBarra(ganhei,el){document.querySelectorAll('.x1-fimbar').forEach(q=>q.remove());const b=document.createElement('div');b.className='x1-fimbar'+(ganhei?' win':'');
  b.innerHTML=`<b>${ganhei?'🏆 VITÓRIA':'☠ DERROTA'}</b><span>partida encerrada · só pra ver</span>${xEsBot(X.cod)?'<button type="button" data-f="novo">🔁 Jogar de novo</button>':''}<button type="button" data-f="sair">🚪 Sair</button><button type="button" data-f="res">🏁</button>`;
  b.querySelectorAll('[data-f]').forEach(q=>q.onclick=()=>{const f=q.dataset.f;if(f==='novo')xDeNovo();else if(f==='sair')location.hash='#x1';else{b.remove();document.body.appendChild(el);}});document.body.appendChild(b);}
async function xDeNovo(){const s=X.sala||{};if(!xEsBot(X.cod)){location.hash='#x1';return;}const nb=s.nbot||1;
  if(!s.botDeck||!(BK.lst||[]).some(d=>d.id===s.botDeck))return xCriaBot(nb===3?3:1);window.__xmk=xMock();const me=xUid()||(CT.u?CT.u.uid:'voce');
  const cs='ABCDEFGHJKMNPQRSTUVWXYZ23456789';let c='BOT';for(let i=0;i<4;i++)c+=cs[Math.random()*cs.length|0];const nm=CT.u?ctNome(CT.u):'Você';
  await window.__xmk.collection('x1').doc(c).set(Object.assign({dono:me,jog:[me],nomes:{[me]:nm},botDeck:s.botDeck,ts:Date.now()},nb>1?{max:nb+1,nbot:nb}:{}));location.hash='#x1/'+c;}"""

ENTRA_ANC = "async function xEntra(cod){"
ENTRA_NEW = "async function xEntra(cod){/*R85d*/if(cod!==X.cod){X.fimF=0;document.body.classList.remove('x1-acabou');document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());}"

AV = "xAv('A partida acabou: dá pra ver a mesa, Sair ou Jogar de novo.')"
GUARDS = [
 ("/*R85e*/", "async function xAcao(z,k,op){const e=X.eu;if(!e)return;",
  "async function xAcao(z,k,op){const e=X.eu;if(!e)return;/*R85e*/if(xAcabou()&&op!=='txt'){const q=e[z]&&e[z].find(x=>x.k===k);if(q)abreFicha(q.n);return;}"),
 ("/*R85f*/", "function xMenu(z,k,x,y){",
  "function xMenu(z,k,x,y){/*R85f*/if(xAcabou()){const q=X.eu&&X.eu[z]&&X.eu[z].find(c=>c.k===k);if(q)abreFicha(q.n);return;}"),
 ("/*R85g*/", "function xDuplo(z,k,m){", "function xDuplo(z,k,m){/*R85g*/if(xAcabou())return;"),
 ("/*R85h*/", "async function xConjura(z,k,cv,cus,mod){", f"async function xConjura(z,k,cv,cus,mod){{/*R85h*/if(xAcabou())return {AV};"),
 ("/*R85i*/", "async function xAtiva(k,j){", f"async function xAtiva(k,j){{/*R85i*/if(xAcabou())return {AV};"),
 ("/*R85j*/", "async function xAtivaMao(k,j){", f"async function xAtivaMao(k,j){{/*R85j*/if(xAcabou())return {AV};"),
 ("/*R85k*/", "async function xAtivaCem(k,j){", f"async function xAtivaCem(k,j){{/*R85k*/if(xAcabou())return {AV};"),
 ("/*R85l*/", "async function xAtkOk(at){", f"async function xAtkOk(at){{/*R85l*/if(xAcabou())return {AV};"),
 ("/*R85m*/", "async function xAtkTodas(){", f"async function xAtkTodas(){{/*R85m*/if(xAcabou())return {AV};"),
 ("/*R85n*/", "async function xGratis(a,z,exi,rot){", f"async function xGratis(a,z,exi,rot){{/*R85n*/if(xAcabou())return {AV};"),
 ("/*R85o*/", "function xBotao(a){",
  "function xBotao(a){/*R85o*/if(xAcabou()&&!/^(sair|hist|report|link|lado|dg:|opcem|opexi|opcmdz|bot|bot3|criar|criar4)$|^dg:/.test(String(a))){" + AV + ";return;}"),
]

CSS_ANC = ".x1-fim button{"
CSS_NEW = """/*R85p*/.x1-fim .x1-fimbt{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
.x1-cena{position:fixed;inset:0;z-index:121;display:grid;place-items:center;pointer-events:none;animation:x1CenaBg 1.8s ease-out forwards}
.x1-cena>div{text-align:center;font-family:'Chakra Petch',sans-serif;color:#fff;text-shadow:0 0 18px #000,0 0 42px #c11;animation:x1CenaGolpe 1.8s cubic-bezier(.2,1.4,.4,1) forwards}
.x1-cena.win>div{text-shadow:0 0 18px #000,0 0 42px var(--ouro)}
.x1-cena i{display:block;font-style:normal;font-size:clamp(5rem,18vw,11rem);line-height:1.1}
.x1-cena span{font-size:clamp(1.1rem,3.5vw,2rem);letter-spacing:.05em}
@keyframes x1CenaGolpe{0%{transform:scale(3.2);opacity:0}16%{transform:scale(.88);opacity:1}24%{transform:scale(1.06)}32%,78%{transform:scale(1);opacity:1}100%{transform:scale(1.2);opacity:0}}
@keyframes x1CenaBg{0%{background:rgb(255 255 255/.75)}10%{background:rgb(200 0 0/.4)}100%{background:rgb(0 0 0/.65)}}
#x1.x1-treme{animation:x1Treme .5s .15s 1}
@keyframes x1Treme{0%,100%{transform:none}20%{transform:translate(-11px,6px)}40%{transform:translate(10px,-7px)}60%{transform:translate(-7px,-4px)}80%{transform:translate(5px,5px)}}
.x1-fimbar{position:fixed;top:8px;left:50%;transform:translateX(-50%);z-index:119;display:flex;gap:8px;align-items:center;padding:6px 12px;border-radius:999px;background:#160d0dee;border:1px solid #a33;font-family:'Chakra Petch',sans-serif;color:#fff;font-size:.9rem;white-space:nowrap}
.x1-fimbar.win{border-color:var(--ouro);background:#1a1508ee}
.x1-fimbar.win b{color:var(--ouro)}
.x1-fimbar span{opacity:.8}
.x1-fimbar button{padding:4px 12px;border-radius:999px}
@media (prefers-reduced-motion:reduce){.x1-cena,.x1-cena>div,#x1.x1-treme{animation-duration:.01s}}
.x1-fim button{"""

P = [
 ("/*R85a*/", O1A_ANC, O1A_NEW),
 ("/*R85b*/", O1B_ANC, O1B_NEW),
 ("/*R85c*/", FIM_OLD, FIM_NEW),
 ("/*R85d*/", ENTRA_ANC, ENTRA_NEW),
 *GUARDS,
 ("/*R85p*/", CSS_ANC, CSS_NEW),
]

# ---------- O1 extra: Replicating Ring de ponta a ponta ----------
BR_FN = """/*R85q*//* Branch "Count$Valid Card.Self+counters_GE8_NIGHT": conta na hora da resolução (depois do marcador do passo anterior) */
function fgBrMk(v,ctx){let x=String(v||'').trim();if(/^[A-Za-z]\\w*$/.test(x)&&ctx&&ctx.sv&&ctx.sv[x]!=null)x=String(ctx.sv[x]).trim();const m=x.match(/^Count\\$Valid Card\\.Self\\+counters_(LT|LE|EQ|GE|GT|NE)(\\d+)_(\\w+)$/);if(!m)return null;return {q:'cmp',a:{q:'mkSi',t:m[3]==='P1P1'?'+1':m[3].toLowerCase()},o:m[1],c:+m[2],x:1,y:0,md:[]};}
function fgFicha(ts,n){"""
P += [
 ("/*R85q*/", "function fgFicha(ts,n){", BR_FN),
 ("/*R85s*/", "case 'Branch':{const v=fgConta(d.BranchConditionSVar,ctx),", "case 'Branch':{const v=/*R85s*/fgBrMk(d.BranchConditionSVar,ctx)||fgConta(d.BranchConditionSVar,ctx),"),
 ("/*R85r*/", "c_a_mutagen_sac:['Mutagênico',0]/*BQ1*/};", "c_a_mutagen_sac:['Mutagênico',0]/*BQ1*/,replicated_ring:['Replicated Ring',1]/*R85r*/};"),
 ("/*R85t*/", "const e=FGTK[t];if(e){o.push({op:'ficha',n,nome:e[0],p:null,t:null,kw:[],art:1,mana:e[1]});continue;}",
  "const e=FGTK[t];if(e){o.push({op:'ficha',n,nome:e[0],p:null,t:null,kw:[],art:1,mana:e[1],.../*R85t*/(t==='replicated_ring'?{manaT:1}:{})});continue;}"),
 ("/*R85u*/", "...(xx&&xx.tkD?{tkD:xx.tkD}:{}),", "...(xx&&xx.tkD?{tkD:xx.tkD}:{}),.../*R85u*/(xx&&xx.manaT?{manaT:1}:{}),"),
 ("/*R85v*/", "mana:c.mana?['W','U','B','R','G']:null,sacMana:!!c.mana,eq:'',aura:0,da:null};", "mana:c.mana?['W','U','B','R','G']:null,sacMana:!!c.mana&&!c.manaT/*R85v*/,eq:'',aura:0,da:null};"),
]

# R85w: "Jogar de novo" sai da sala velha antes de criar a nova (o xSaiLocal do xEntra apagava o __xmk da sala nova e caía no lobby)
P += [("/*R85w*/", "async function xDeNovo(){const s=X.sala||{};if(!xEsBot(X.cod)){location.hash='#x1';return;}const nb=s.nbot||1;",
  "async function xDeNovo(){const s=X.sala||{};if(!xEsBot(X.cod)){location.hash='#x1';return;}const nb=s.nbot||1;/*R85w*/xSaiLocal();")]

# R85x: trocar de partida fecha a ficha da carta e a carta grande que ficaram abertas da partida anterior
P += [("/*R85x*/", "document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());}",
  "document.querySelectorAll('.x1-fim,.x1-fimbar,.x1-cena').forEach(q=>q.remove());/*R85x*/{const f=document.getElementById('ficha');if(f)f.hidden=true;const z=document.getElementById('x1-zoom');if(z)z.hidden=true;}}")]

# R85y: sair da sala (Sair, Sair da sala, voltar do navegador) também fecha a ficha e a carta grande
P += [("/*R85y*/", "function xAnjoTx(",
  "/*R85y*/addEventListener('hashchange',ev=>{const a=String(ev.oldURL||'').split('#')[1]||'',b=location.hash.slice(1);if(/^x1\\//.test(a)&&a!==b){const f=document.getElementById('ficha');if(f)f.hidden=true;const z=document.getElementById('x1-zoom');if(z)z.hidden=true;}});\nfunction xAnjoTx(")]

def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou

if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
