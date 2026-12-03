#!/usr/bin/env python3
"""Lote de 02/12/2026 (5) do Claude do Deck no X1 (grimorio-arena), pedido do Edigar (deck Ivora).
J1: saga contava "lore counters" pelo campo errado (c.mk.lore em vez de c.lore): Ifrit, Warden of Inferno nunca voltava
    como Clive no capítulo III e era sacrificada.
J2: marcador de história (c.lore) agora some quando a carta sai do campo (xReset).
J3: a saga só é sacrificada depois que o gatilho do último capítulo sair da pilha (antes: 4 s fixos).
J4: "Whenever another artifact or creature is put into a graveyard from the battlefield" (Tarrian's Soulcleaver e afins)
    não disparava. Agora dispara quando morre carta sua ou do oponente (artefato também manda evento cemCampo).
J5: avisos nativos do navegador (confirm/prompt) viram janela do próprio grimório (xDlgC/xDlgP). O bot continua com o
    caminho síncrono antigo. Ficam nativos só os que estão no meio da resolução síncrona do motor (xFaz0, xPagaOu, xSai,
    xDraga, xEvAplica, fgEstSemB), por enquanto.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_36.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_35.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jsdlg

RE_GY = r"/Whenever (?:this (?:card|creature) or )?(another |a |an )((?:nontoken )?[A-Za-z ,-]*?)(?: you control| an opponent controls| you don't control)? is put into a graveyard from the battlefield, ([^\n]+)/i"

DLG = r'''/* J5 diálogo do grimório */
function xDlgN(){try{return !!XBOT;}catch(e){return false;}}
const XDLG={q:Promise.resolve()};
function xDlgAbre(msg,op){const run=()=>new Promise(res=>{let d=document.getElementById('g-dlg');if(!d){d=document.createElement('dialog');d.id='g-dlg';d.className='b-dlg';document.body.appendChild(d);}
  let tx=String(msg==null?'':msg),sim=op.sim||'OK',nao=op.nao||'Cancelar';
  const mo=tx.match(/\(?\s*OK\s*=\s*([^·\n)]+?)\s*(?:[·,]|\n|$)\s*Cancelar\s*=\s*([^\n)]+?)\s*\)?\s*$/i);if(mo&&op.c){sim=mo[1].trim();nao=mo[2].trim();tx=tx.slice(0,mo.index).trim();}
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);const lg=op.p&&/^Cole /.test(tx);
  d.innerHTML=`<div class="b-dlgtop"><h3>${op.c?'❓':'✏️'} ${esc(op.t||'Grimório')}</h3><button class="b-x" data-gd="0" aria-label="Fechar">✕</button></div><p class="g-dlgtx">${esc(tx).replace(/\n/g,'<br>')}</p>${op.p?(lg?`<textarea class="g-dlgin" rows="8"></textarea>`:`<input class="g-dlgin" type="text" autocomplete="off">`):''}<div class="g-dlgbt"><button data-gd="0">${esc(nao)}</button><button class="prim" data-gd="1">${esc(sim)}</button></div>`;
  const inp=d.querySelector('.g-dlgin');if(inp)inp.value=op.def==null?'':String(op.def);let feito=0;
  const fim=v=>{if(feito)return;feito=1;try{d.close();}catch(e){}res(v);setTimeout(()=>{try{if(typeof X!=='undefined'&&X.sala&&X.eu){xSobe();xTudo();}}catch(e){}},0);};
  d.onclick=ev=>{const b=ev.target.closest('[data-gd]');if(b)fim(b.dataset.gd==='1'?(op.p?inp.value:true):(op.p?null:false));};
  d.oncancel=ev=>{ev.preventDefault();fim(op.p?null:false);};
  d.onkeydown=ev=>{if(ev.key==='Enter'&&!(inp&&inp.tagName==='TEXTAREA'&&!ev.ctrlKey)){ev.preventDefault();fim(op.p?inp.value:true);}};
  try{d.showModal();}catch(e){d.setAttribute('open','');}setTimeout(()=>{(inp||d.querySelector('.prim')).focus();if(inp&&inp.select)inp.select();},30);});
  const p=XDLG.q.then(run,run);XDLG.q=p.catch(()=>{});return p;}
function xDlgC(msg){const mu=/^Mulligan: /.test(String(msg));return xDlgAbre(msg,mu?{c:1,sim:'Fazer mulligan',nao:'Manter a mão',t:'Mulligan'}:{c:1});}
/* J6 mulligan fundo */setInterval(()=>{try{if(xDlgN()||typeof X==='undefined'||!X.sala||!X.eu||!(X.sala.turno>=1))return;const e=X.eu;if(!e.mull||e.mullF)return;e.mullF=1;const q=Math.min(e.mao.length,xMax()>2?e.mull-1:e.mull);if(q<1)return;
  xMarca(`Mulligan: escolha ${q} carta${q>1?'s':''} pra pôr no fundo do grimório`,e.mao.map(c=>({k:c.k,c,rot:c.n,on:0})),q,q).then(ks=>{ks=(ks||[]).slice(0,q);if(ks.length<q)for(const c of e.mao.slice().reverse())if(ks.length<q&&!ks.includes(c.k))ks.push(c.k);
   for(const k of ks){const c=e.mao.find(z=>z.k===k);if(c){e.mao.splice(e.mao.indexOf(c),1);e.bib.push(c);}}xLog(`pôs ${ks.length} no fundo do grimório (mulligan)`);xSobe();xTudo();});}catch(er){}},1200);
function xDlgP(msg,def){return xDlgAbre(msg,{p:1,def});}
'''

CSS = r'''/* J5 css diálogo */
/* J9 símbolos no painel */
#x1-zoom .x1-kw img,body.x1-L #x1-zoom .x1-kw img,body.x1-gira #x1-zoom .x1-kw img{height:1em;width:1em;max-width:none;aspect-ratio:auto;border-radius:50%;box-shadow:none;transform:none;vertical-align:-.12em}
#x1-zoom .x1-kw .sE{font-style:normal;white-space:nowrap}
/* J8 selos compactos */
body .x1-kic{gap:0}
body .x1-kic i{background:none;border:0;box-shadow:none;border-radius:0;width:auto;height:auto;font-size:max(10px,calc(var(--cw,86px)*.17));line-height:1.05;filter:drop-shadow(0 1px 1px #000) drop-shadow(0 0 2px rgb(0 0 0/.9))}
body .x1-kic i.g{background:none;box-shadow:none;filter:drop-shadow(0 0 2px #3fd27a) drop-shadow(0 0 4px rgb(80 255 150/.9))}
body .x1-c .x1-mk i{padding:0 4px;font-size:.62rem;line-height:1.35;background:rgb(20 24 40/.85);border:1px solid #7d93ff}
body.x1-L .x1-c .x1-mk{display:grid;top:13px;right:1px;gap:1px}
body.x1-L .x1-c .x1-mk i{font-size:.52rem;padding:0 2px;line-height:1.25}
body.x1-L .x1-c .x1-cnt{top:1px;right:1px;padding:0 3px;font-size:.55rem}body.x1-L .x1-cnt2{display:none}
body.x1-L .x1-c .x1-kic{left:1px;bottom:2px}body.x1-L .x1-c .x1-kic i{font-size:9px}
body.x1-L .x1-c .x1-sk{top:1px;left:1px;font-size:.6rem}body.x1-L .x1-c .x1-solto{top:1px;left:1px;font-size:.6rem;padding:0;background:none}
body .x1-c .x1-st{font-size:.85rem;background:rgb(0 0 0/.55);padding:0 4px}body.x1-L .x1-c .x1-st{font-size:.65rem}
#g-dlg{max-width:min(520px,94vw);z-index:2147483000}
#g-dlg .g-dlgtx{margin:12px 2px 14px;line-height:1.45;white-space:normal}
#g-dlg .g-dlgin{width:100%;box-sizing:border-box;margin:0 0 14px;padding:9px 11px;border-radius:9px;border:1px solid rgb(255 255 255/.18);background:rgb(0 0 0/.35);color:inherit;font:inherit}
#g-dlg .g-dlgbt{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}#g-dlg .g-dlgbt button{min-width:96px}
'''


XMKE = r"""/* J7 marcadores emoji */const XMKE={lore:'📜','história':'📜',historia:'📜',carga:'🔋',charge:'🔋',veneno:'☠️',poison:'☠️',tempo:'⏳',time:'⏳',sangue:'🩸',blood:'🩸',ki:'🌀',fade:'🌫️',age:'⌛',idade:'⌛',bore:'🕳️',escudo:'🛡️',shield:'🛡️',stun:'💫',oil:'🛢️','óleo':'🛢️',gold:'🪙',ouro:'🪙',divinity:'✨',xp:'⭐',experience:'⭐','experiência':'⭐',energy:'⚡',energia:'⚡',quest:'🗺️',level:'🎚️',nivel:'🎚️','nível':'🎚️',verse:'🎵',fuse:'🧨',egg:'🥚',slime:'🟢',flood:'🌊',ice:'🧊',gelo:'🧊',vitality:'💚',page:'📄',lucro:'💰',treasure:'💰','-1/-1':'🔻',devotion:'🙏',training:'🏋️',wish:'🌠',death:'💀',doom:'💀',hit:'🎯',arrowhead:'🏹',feather:'🪶',spore:'🍄',fungus:'🍄',blaze:'🔥',fire:'🔥',mining:'⛏️',plague:'🦠',corruption:'🦠',rad:'☢️',crank:'⚙️',study:'📚',dream:'💭',night:'🌙',fate:'🔮',omen:'🔮',page:'📄',velocity:'🏎️',speed:'🏎️'};"""

JS9 = r'''/* J9 símbolos emoji */const XSIE={T:'🔄',Q:'🔃',W:'⚪',U:'🔵',B:'⚫',R:'🔴',G:'🟢',C:'◇',S:'❄️',X:'✖️',E:'⚡',P:'Φ'},XSIN=['0️⃣','1️⃣','2️⃣','3️⃣','4️⃣','5️⃣','6️⃣','7️⃣','8️⃣','9️⃣','🔟'];
function xSimbE(t){return String(t).replace(/\{([^}]+)\}/g,(m,v)=>{const u=v.toUpperCase().replace('/','');const e=XSIE[u]||(/^\d+$/.test(u)?(XSIN[+u]||u):u.split('').map(x=>XSIE[x]||x).join(''));return `<i class="sE" title="${m}">${e}</i>`;});}
'''

P = []
P.append(("/* J1 lore */",
"return v.t==='+1'?Math.max(0,c.cnt||0):((c.mk||{})[v.t]||0);})():v.q==='tp'",
"return v.t==='+1'?Math.max(0,c.cnt||0):v.t==='lore'?/* J1 lore */((c.lore||0)||((c.mk||{}).lore||0)):((c.mk||{})[v.t]||0);})():v.q==='tp'",
'troca'))
P.append(("/* J2 lore sai */", "['fdM','fore','tm','susp',", "/* J2 lore sai */['lore','fdM','fore','tm','susp',", 'troca'))
P.append(("/* J3 saga espera pilha */",
"if(c.lore>=i.sagaMax)setTimeout(()=>{if(X.eu.campo.includes(c)&&(c.lore||0)>=i.sagaMax){xLog(`${c.n}: último capítulo, a saga é sacrificada`);xMorre(c);xSobe();xPintaEu();}},4000);}",
"if(c.lore>=i.sagaMax){/* J3 saga espera pilha */const k0=c.k;let nv=0;const fim=()=>{if(nv++<40&&((X.sala||{}).pilha||[]).some(q=>q.k===k0))return setTimeout(fim,1500);if(X.eu.campo.includes(c)&&c.k===k0&&(c.lore||0)>=i.sagaMax){xLog(`${c.n}: último capítulo, a saga é sacrificada`);xMorre(c);xSobe();xPintaEu();}};setTimeout(fim,2500);}}",
'troca'))
P.append(("/* J4 vai pro cemitério */",
"const cnt=c.cnt||0,i=xInfo(c),cr0=!!i.cri||!!(c.ani&&c.ani.cri),tx=xNorm(i.tx,c.n),tok=c.tok&&!c.cp;",
"const cnt=c.cnt||0,i=xInfo(c),cr0=!!i.cri||!!(c.ani&&c.ani.cri),tx=xNorm(i.tx,c.n),tok=c.tok&&!c.cp;/* J4 vai pro cemitério */xGatCampo(" + RE_GY + ",c.n+' foi pro cemitério',m=>xFiltro(m[2],c),c,Object.assign({},xTc(c)||{},{tk:c.k,tku:xUid()}));if(!cr0)xEvia({op:'cemCampo',n:c.n,tok:c.tok?1:0,k:c.k});",
'troca'))
P.append(("/* J4b evento cemitério */",
"else if(v.op==='morreu'&&(xEmbDispara('morreK'",
"else if((v.op==='morreu'||v.op==='cemCampo')&&v.de!==xUid()&&(/* J4b evento cemitério */xGatCampo(" + RE_GY + ",v.n+' foi pro cemitério',m=>xFiltro(m[2],{n:v.n,tok:v.tok}),null,{tk:v.k||'',tku:v.de}),v.op==='cemCampo')){}\n  else if(v.op==='morreu'&&(xEmbDispara('morreK'",
'troca'))
P.append(("/* J7 marcadores emoji */", "function xKwChips(c,v,i){", XMKE+"\n", 'antes'))
P.append(("/* J7b mk */",
"const mk=Object.entries(c.mk||{}).filter(([t])=>t!=='lealdade');if(mk.length)b+=`<span class=\"x1-mk\">${mk.map(([t,n])=>`<i>${h(t)} ${n}</i>`).join('')}</span>`;",
"/* J7b mk */const mk=Object.entries(c.mk||{}).filter(([t,n])=>t!=='lealdade'&&!(t==='lore'&&c.lore));if(c.lore)mk.unshift(['lore',c.lore]);if(mk.length)b+=`<span class=\"x1-mk\">${mk.map(([t,n])=>`<i title=\"${h(t==='lore'?'marcador de história':'marcador de '+t)}: ${n}\">${XMKE[String(t).toLowerCase()]||'🔹'}${n}</i>`).join('')}</span>`;",
'troca'))
P.append(("/* J7c st */",
"if(c.atk)b+=`<i class=\"x1-st\">⚔${c.alv?' '+h(xAlvoNome(c.alv)):''}</i>`;if(c.bl)b+=`<i class=\"x1-st\">🛡 ${h((xAchaK(c.bl)||{}).n||'')}</i>`;\n    if(i.equip&&!c.an)b+='<i class=\"x1-solto\">solto</i>';",
"/* J7c st */if(c.atk)b+=`<i class=\"x1-st\" title=\"Atacando${c.alv?' '+h(xAlvoNome(c.alv)):''}\">⚔️</i>`;if(c.bl)b+=`<i class=\"x1-st\" title=\"Bloqueando ${h((xAchaK(c.bl)||{}).n||'')}\">🛡️</i>`;\n    if(i.equip&&!c.an)b+='<i class=\"x1-solto\" title=\"Equipamento solto (sem criatura)\">🔓</i>';",
'troca'))
P.append(("/* J8b cnt curto */",
"if(c.cnt)b+=`<b class=\"x1-cnt\">${c.cnt>0?'+'+c.cnt+'/+'+c.cnt:c.cnt+'/'+c.cnt}</b>`;",
"if(c.cnt)b+=`<b class=\"x1-cnt\" title=\"${Math.abs(c.cnt)} marcador(es) ${c.cnt>0?'+1/+1':'-1/-1'}\">${c.cnt>0?'+'+c.cnt:c.cnt}<span class=\"x1-cnt2\">${c.cnt>0?'/+'+c.cnt:'/'+c.cnt}</span></b>`;/* J8b cnt curto */",
'troca'))
P.append(("/* J9 símbolos emoji */", "const xKwHtml=L=>L.map(", JS9, 'antes'))
P.append(("/* J9b painel */", "<p>${simb(h(o.d))}</p></div>`).join('');", "<p>${xSimbE(h(o.d))}</p></div>`).join('');/* J9b painel */", 'troca'))
P.append(("/* J5 diálogo do grimório */", "async function xGatTx(c,m,rot,tc){", DLG, 'antes'))
P.append(("/* J5 css diálogo */", "@keyframes x1KwPop{", CSS, 'antes'))

NATIVO = {'xFaz0', 'xPagaOu', 'xSai', 'xDraga', 'xEvAplica', 'fgEstSemB'}
MARCA_DLG = '/* J5 trocas */'


def troca_dialogos(s):
    """troca confirm/prompt por xDlgC/xDlgP (com await) e marca a função em volta como async"""
    if MARCA_DLG in s: return s, 0, 0, 'já estava'
    sites = jsdlg.tudo(s); ed = []; asy = set(); nat = 0
    for x in sites:
        f = x['f']
        if not f or f['t'] == 'carrow' or f['id'] in NATIVO or x['nm'].startswith('window.'):
            nat += 1; continue
        call = s[x['s']:x['e']]; args = s[x['ce']:x['e']]
        nm = 'xDlgC' if x['nm'] == 'confirm' else 'xDlgP'
        ed.append((x['s'], x['e'], f'(xDlgN()?{call}:await {nm}{args})'))
        if not f['a'] and f['ins'] not in asy:
            asy.add(f['ins']); ed.append((f['ins'], f['ins'], 'async '))
    ed.sort(key=lambda t: (t[0], t[1]), reverse=True)
    for a, b, t in ed: s = s[:a] + t + s[b:]
    s = s.replace('function xDlgN(){', MARCA_DLG + 'function xDlgN(){', 1)
    return s, len(ed) - len(asy), len(asy), nat


def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo, modo in P:
        if marca in s:
            if modo == 'troca' and anc in s and anc not in novo:
                falhou.append(('SUSPEITA (marca já existe mas a âncora da troca continua): '+marca, s.count(anc)))
            pulados.append(marca); continue
        if s.count(anc) != 1:
            falhou.append((marca, s.count(anc))); continue
        if modo in ('antes', 'depois') and anc.strip() and anc.strip() in novo:
            falhou.append(('TEXTO NOVO REPETE A ÂNCORA (modo '+modo+'): '+marca, 1)); continue
        if modo == 'antes': s = s.replace(anc, novo + anc)
        elif modo == 'depois': s = s.replace(anc, anc + '\n' + novo)
        else: s = s.replace(anc, novo)
        feitos.append(marca)
        if marca not in s: falhou.append(('MARCA NÃO APARECE no texto novo: '+marca, 1))
    s, n, na, nat = troca_dialogos(s)
    if n == 0 and na == 0 and nat == 'já estava': pulados.append(MARCA_DLG)
    else: feitos.append(f'{MARCA_DLG} {n} avisos trocados, {na} funções viraram async, {nat} ficaram nativos')
    return s, feitos, pulados, falhou


if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m in a: print('  ', m[:90])
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
