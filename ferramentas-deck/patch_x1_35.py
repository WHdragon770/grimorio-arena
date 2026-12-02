#!/usr/bin/env python3
"""Lote de 02/12/2026 (4) do Claude do Deck no X1 (grimorio-arena), pedido do Edigar.
I1: o bloqueio passava sozinho. A sala muda pra cb='blq' antes do pub do atacante chegar com c.atk; nesse meio tempo
    a tela mostrava "ninguém te atacando" e um timer de 900 ms mandava blqok sem conferir de novo. Agora o timer espera
    2 s e só segue se continuar sem atacante contra você.
I2-I5: masmorra é ficha (token) com imagem: o mapa desenhado em HTML virou a carta de verdade (Scryfall, tafr/tclb),
    com as salas clicáveis por cima da imagem, a sala de cada jogador marcada e o ícone emoji trocado pela miniatura.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_35.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_34.py."""
import sys

DG = r'''/* I2 masmorra carta */
const FGDGID={'Lost Mine of Phandelver':'59b11ff8-f118-4978-87dd-509dc0c8c932','Dungeon of the Mad Mage':'6f509dbe-6ec7-4438-ab36-e20be46c9922','Tomb of Annihilation':'70b284bd-7a8f-4b60-8238-f746bdc5b236','Undercity':'2c65185b-6cf0-451d-985e-56aa45d9a57d'};
/* caixa de cada sala na imagem da carta, em % [esquerda, topo, largura, altura], na ordem de FGDG */
const FGDGBX={'Lost Mine of Phandelver':[[8.2,14.4,83.3,14.6],[8.2,30.1,41.4,18.2],[51.3,30.1,40.2,18.2],[8.2,49.4,25.7,22.8],[35.7,49.4,29.8,22.8],[67,49.4,24.6,22.8],[8.2,73.2,83.3,13.9]],
 'Tomb of Annihilation':[[8.2,14.4,83.3,14.4],[8.2,30.1,40.9,18.2],[50.6,30.1,40.9,37.7],[8.2,49.4,40.9,18.5],[8.2,68.9,83.3,18.2]],
 'Dungeon of the Mad Mage':[[8.2,14.7,83.3,6.4],[8.2,22.4,83.3,6.6],[8.2,30.1,40.9,14.5],[50.6,30.1,40.9,14.5],[8.2,45.7,83.3,6.6],[8.2,53.4,40.9,14.1],[50.6,53.4,40.9,14.1],[8.2,68.9,83.3,6.4],[8.2,76.4,83.3,10.7]],
 'Undercity':[[8.2,19.8,83.3,10.4],[8.2,31.5,40.9,9.9],[51.3,31.5,40.2,9.9],[8.2,42.7,30.8,14.4],[40.9,42.7,18.6,14.4],[61,42.7,30.5,14.4],[8.2,58.2,40.9,13.9],[51.3,58.2,40.2,13.9],[8.2,73.5,83.3,17.5]]};
function xDgImg(nm,t){const id=FGDGID[nm];return id?`https://cards.scryfall.io/${t||'large'}/front/${id[0]}/${id[1]}/${id}.jpg`:'';}
for(const n in FGDGID)FGDGIC[n]=`<img class="dgico" src="${xDgImg(n,'small')}" alt="" loading="lazy">`;
function xDgCarta(nm,op={}){const S=FGDG[nm],B=FGDGBX[nm]||[],G=xDgGente(),eu=G.find(g=>g.eu),vis=new Set(eu&&eu.d&&eu.d.d===nm?(eu.d.p||[eu.d.r]):[]);if(!S)return '';
  const sl=S.map((s,i)=>{const b=B[i];if(!b)return '';const pc=G.filter(g=>g.d&&g.d.d===nm&&g.d.r===i),pd=(op.pode||[]).includes(i);
    return `<div class="dgz${vis.has(i)?' ja':''}${pc.length?' tem':''}${op.novo===i?' novo':''}${pd?' pode':''}" ${pd?`data-dgr="${i}" role="button" tabindex="0"`:''} title="${h(s[0])}: ${h(FGDGTX[s[0]]||s[1])}" style="left:${b[0]}%;top:${b[1]}%;width:${b[2]}%;height:${b[3]}%">${pc.length?`<span class="dgp">${pc.map(g=>`<i style="--pc:${g.cor}" title="${h(g.nome)}">${h(g.ini)}</i>`).join('')}</span>`:''}</div>`;}).join('');
  const lst=(op.pode||[]).length?`<div class="dgops">${op.pode.map(i=>`<button class="b-pri" data-dgr="${i}"><b>${h(S[i][0])}</b><small>${h(FGDGTX[S[i][0]]||S[i][1])}</small></button>`).join('')}</div>`:'';
  return `<div class="dgk${op.mini?' mini':''}"><img src="${xDgImg(nm,op.mini?'normal':'large')}" alt="${h(nm)}" loading="lazy" draggable="false">${sl}</div>${lst}`;}
'''

CSS = r'''/* I3 css masmorra carta */
.dgk{position:relative;width:min(100%,360px);aspect-ratio:672/936;margin:10px auto 6px;border-radius:4.8%/3.4%;overflow:hidden;box-shadow:0 10px 30px rgb(0 0 0/.5)}
.dgk>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;user-select:none}
.dgk.mini{width:min(100%,230px);margin:4px auto}#x1-dgav .dgk.mini{width:150px}
.dgz{position:absolute;box-sizing:border-box;border-radius:5px;transition:box-shadow .2s,background .2s,transform .15s}
.dgz.ja{background:rgb(242 196 106/.10)}
.dgz.tem{background:rgb(242 196 106/.20);box-shadow:inset 0 0 0 3px var(--ouro),0 0 16px rgb(242 196 106/.8)}
.dgz.novo{background:rgb(242 196 106/.25);box-shadow:inset 0 0 0 3px var(--ouro);animation:dgPulK 1.1s ease-in-out 3}
.dgz.pode{cursor:pointer;background:rgb(127 209 255/.16);box-shadow:inset 0 0 0 3px #7fd1ff,0 0 14px rgb(127 209 255/.7);animation:dgPulK 1.6s ease-in-out infinite}
.dgz.pode:hover,.dgz.pode:focus-visible{outline:none;background:rgb(127 209 255/.32)}
@keyframes dgPulK{50%{box-shadow:inset 0 0 0 4px var(--ouro),0 0 24px rgb(242 196 106/.95)}}
.dgk .dgp{top:3px;right:3px}.dgk.mini .dgp i{width:16px;height:16px;font-size:.6rem}
.dgops{display:flex;flex-direction:column;gap:6px;margin:8px auto 0;width:min(100%,360px)}.dgops button{display:flex;flex-direction:column;align-items:flex-start;text-align:left;gap:2px;padding:8px 12px}.dgops small{font-weight:400;opacity:.85}
.dgico{height:1.7em;width:auto;vertical-align:middle;border-radius:3px;box-shadow:0 1px 3px rgb(0 0 0/.5)}
.dgic{background:none;border:0;width:auto;height:auto}.dgic .dgico{height:46px}
.dgchip .dgico{height:30px;margin-right:4px}
@media (prefers-reduced-motion:reduce){.dgz.novo,.dgz.pode{animation:none}}
'''

P = []
P.append(("/* I1 blq recheca */",
"setTimeout(()=>{const S=X.sala||{};if(S.cb==='blq'&&!(S.bq||[]).includes(me))try{xBotao('blqok')}catch(er){}},900);",
"setTimeout(()=>{/* I1 blq recheca */const S=X.sala||{},a2=(((X.ops||{})[S.vez]||{}).campo||[]).filter(c=>c.atk&&xDefDe(c)===me);if(S.cb==='blq'&&!a2.length&&!(S.bq||[]).includes(me))try{xBotao('blqok')}catch(er){}else if(a2.length)try{xTudo()}catch(er){}},2000);",
'troca'))
P.append(("/* I2 masmorra carta */", "function xDgNiv(nm){", DG, 'antes'))
P.append(("/* I4 mapa = carta */", "function xDgMapa(nm,op={}){", "function xDgMapa(nm,op={}){/* I4 mapa = carta */if(FGDGBX[nm])return xDgCarta(nm,op);", 'troca'))
P.append(("/* I3 css masmorra carta */", "@media (prefers-reduced-motion:reduce){.dgs.novo,.dgs.pode{animation:none}#x1-dgav{transition:none}}", CSS, 'depois'))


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
    return s, feitos, pulados, falhou


if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, p, x = aplica(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam {len(x)}')
    for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m[:60])
