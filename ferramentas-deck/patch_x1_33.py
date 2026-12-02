#!/usr/bin/env python3
"""Lote de 02/12/2026 (2) do Claude do Deck no X1 (grimorio-arena): interface estilo MTG Arena, pedido do Edigar.
G1-G6: explicação das habilidades do lado da carta (clicar/segurar), roleta de cartas grandes ao procurar no grimório
(e em toda escolha de cartas), cartas reveladas aparecem grandes na tela de todos da mesa.
Reaplicável: cada seção tem uma marca; se já estiver, pula. Uso: python3 -I patch_x1_33.py ARQUIVO.html
Aplicar DEPOIS do patch_x1_32.py."""
import sys
P = []
G1 = r'''/* ===== G1 (Deck 02/12): estilo Arena. Explicação das habilidades do lado da carta, roleta de cartas grandes na busca, cartas reveladas de verdade ===== */
(()=>{if(document.getElementById('x1-g1css'))return;const st=document.createElement('style');st.id='x1-g1css';st.textContent=`
.x1-kwl{display:flex;flex-direction:column;gap:8px;width:min(270px,40vw);max-height:min(78vh,640px);overflow:auto;pointer-events:auto;scrollbar-width:thin}
.x1-kw{background:linear-gradient(180deg,#1d2230,#141822);border:1px solid #3a4256;border-left:3px solid #e8b24a;border-radius:10px;padding:8px 11px;color:#e9ecf3;box-shadow:0 8px 22px rgb(0 0 0/.45);text-align:left;font-size:.92rem;line-height:1.3}
.x1-kw b{display:block;font-family:'Chakra Petch',sans-serif;font-size:1rem;color:#f2c46a;letter-spacing:.02em}
.x1-kw b i{font-style:normal;margin-right:6px}
.x1-kw small{display:block;color:#8f98ad;font-size:.74rem;text-transform:uppercase;letter-spacing:.06em;margin-top:-1px}
.x1-kw p{margin:4px 0 0;color:#dfe3ec}
.x1-kw.g{border-left-color:#4fd17a}.x1-kw.g b{color:#7ee3a0}
.x1-kw .ms{width:1em;height:1em;vertical-align:-.12em}
.x1-kwl.ff{width:auto;max-height:none}
#x1-zoom{grid-auto-flow:column;gap:18px;justify-content:center;align-content:center}#x1-zoom .x1-kwl{max-height:min(88vh,680px)}#x1-zoom .x1-kwl[hidden]{display:none}
.x1-insp{position:fixed;inset:auto;top:50%;transform:translateY(-50%);margin:0;padding:0;border:0;background:transparent;overflow:visible;z-index:95;display:flex;gap:14px;align-items:center;pointer-events:none;animation:x1z .14s ease-out;color:inherit}
.x1-insp.esq{left:14px}.x1-insp.dir{right:14px;flex-direction:row-reverse}
.x1-insp .x1-inspc{display:grid;gap:8px;justify-items:center;pointer-events:auto}
.x1-insp .x1-inspc img{height:min(70vh,540px);max-width:46vw;aspect-ratio:63/88;object-fit:contain;border-radius:16px;box-shadow:0 0 0 2px rgb(255 255 255/.18),0 18px 50px rgb(0 0 0/.7)}
.x1-insp .x1-tok{min-height:280px;min-width:200px}
.x1-inspf{font-size:.85rem;padding:5px 12px;border-radius:999px;border:1px solid #3a4256;background:#141822;color:#e9ecf3;cursor:pointer}
body.x1-gira .x1-insp{display:none}
body[data-aba=x1] #ficha{z-index:97}
dialog.x1-rold{width:min(1240px,97vw);max-width:97vw;background:radial-gradient(ellipse at 50% 30%,#232a3b 0%,#0d1017 70%);color:#eef1f6;border:1px solid #3a4256;padding:14px 16px}
dialog.x1-rold h3{color:#f2c46a}
dialog.x1-rold .nota{color:#aab2c4}
.x1-rolbar{display:flex;gap:12px;align-items:center;justify-content:space-between;margin:2px 0 4px}
.x1-rolf{flex:0 1 260px;padding:6px 10px;border-radius:8px;border:1px solid #3a4256;background:#0d1017;color:#eef1f6}
.x1-rolq{font-family:'Chakra Petch',sans-serif;color:#f2c46a;margin-left:auto}
.x1-rolw{display:flex;align-items:center;gap:6px}
.x1-rola{flex:0 0 auto;width:38px;height:96px;border-radius:10px;border:1px solid #3a4256;background:#141822;color:#f2c46a;font-size:2rem;line-height:1;cursor:pointer}
.x1-rolt{flex:1 1 auto;display:flex;gap:16px;overflow-x:auto;overflow-y:hidden;padding:22px 8px 14px;scroll-snap-type:x proximity;justify-content:safe center;scrollbar-color:#e8b24a #141822;outline:none}
.x1-rolc{flex:0 0 auto;position:relative;display:grid;gap:6px;justify-items:center;background:none;border:0;padding:0;cursor:pointer;scroll-snap-align:center;transform:translateY(var(--ry,0)) scale(var(--rz,1));opacity:var(--ro,1);transition:transform .16s ease,opacity .16s ease;color:inherit}
.x1-rolc[hidden]{display:none}
.x1-rolc img,.x1-rolc .x1-tok{height:clamp(200px,calc(100vh - 290px),520px);width:auto;aspect-ratio:63/88;object-fit:cover;border-radius:14px;box-shadow:0 10px 26px rgb(0 0 0/.6);display:block}
.x1-rolc .x1-tok{display:grid;place-content:center;background:#1d2230;padding:10px}
.x1-rolc{width:min-content}.x1-rolc small{font-size:.85rem;color:#cfd5e2}
.x1-rolc.nv{--ro:.42!important;filter:grayscale(.7);cursor:not-allowed}
.x1-rolc.on{--ry:-12px}
.x1-rolc.on img,.x1-rolc.on .x1-tok{box-shadow:0 0 0 3px #f2c46a,0 0 34px 6px rgb(232 178 74/.55),0 14px 30px rgb(0 0 0/.6)}
.x1-rolok{position:absolute;top:-10px;right:-8px;width:34px;height:34px;border-radius:50%;background:#f2c46a;color:#141822;font-weight:800;display:none;place-items:center;font-size:1.2rem;box-shadow:0 4px 12px rgb(0 0 0/.5)}
.x1-rolc.on .x1-rolok{display:grid}
.x1-rolav{color:#ff9b7a!important}
dialog.x1-dlgl.x1-rolL{width:min(1240px,97vw);max-width:97vw}
.x1-rolL .x1-lg{display:flex;grid-template-columns:none;overflow-x:auto;overflow-y:hidden;max-height:none;gap:16px;padding:10px 6px 14px;scroll-snap-type:x proximity;scrollbar-color:#e8b24a transparent}
.x1-rolL .x1-li{flex:0 0 auto;scroll-snap-align:center;justify-items:center}
.x1-rolL .x1-li .x1-c{width:auto}
.x1-rolL .x1-li{width:min-content}.x1-rolL .x1-li .x1-c img{height:clamp(180px,calc(100vh - 330px),470px);width:auto;aspect-ratio:63/88}
.x1-rolL .x1-ds{display:flex;flex-wrap:wrap;gap:4px;justify-content:center}
.x1-rev{position:fixed;inset:0;margin:0;padding:18px;border:0;width:100vw;height:100vh;max-width:none;max-height:none;background:rgb(5 7 12/.72);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;z-index:96;cursor:pointer;animation:x1z .18s ease-out;color:#fff;overflow:hidden}
.x1-rev.sai{opacity:0;transition:opacity .2s}
.x1-revt small{font-family:'Chakra Petch',sans-serif;font-size:1.05rem;text-transform:uppercase;letter-spacing:.08em;color:#f2c46a;background:rgb(0 0 0/.55);padding:4px 16px;border-radius:999px}
.x1-revl{display:flex;gap:14px;justify-content:center;align-items:flex-end;flex-wrap:nowrap;max-width:96vw}
.x1-revl figure{margin:0;display:grid;gap:6px;justify-items:center;animation:x1Rev .45s cubic-bezier(.2,1.2,.4,1) backwards}
.x1-revl img{height:min(56vh,480px,calc((92vw - (var(--n) - 1) * 14px) / var(--n) * 88 / 63));aspect-ratio:63/88;object-fit:cover;border-radius:14px;box-shadow:0 0 0 2px rgb(255 255 255/.25),0 0 46px 6px rgb(232 178 74/.45),0 18px 44px rgb(0 0 0/.8)}
.x1-revl figcaption{font-family:'Chakra Petch',sans-serif;background:rgb(0 0 0/.55);padding:2px 12px;border-radius:999px}
.x1-revx{margin:0;font-size:.8rem;color:#aab2c4}
@keyframes x1Rev{from{opacity:0;transform:rotateY(90deg) scale(.8)}}
/* celular com a mesa girada */
body.x1-gira #x1-zoom .x1-kwl{display:none}
body.x1-gira .x1-rev{inset:auto;top:0;left:100vw;width:100vh;height:100vw;transform-origin:0 0;transform:rotate(90deg)}
body.x1-gira .x1-revl img{height:min(56vw,480px,calc((92vh - (var(--n) - 1) * 14px) / var(--n) * 88 / 63))}
body.x1-gira dialog.x1-rold,body.x1-gira dialog.x1-dlgl.x1-rolL{width:94vh;max-width:94vh}
body.x1-gira .x1-rolc img,body.x1-gira .x1-rolc .x1-tok{height:clamp(150px,calc(100vw - 250px),520px)}
body.x1-gira .x1-rolL .x1-li .x1-c img{height:clamp(140px,calc(100vw - 290px),470px)}
@media (prefers-reduced-motion:reduce){.x1-revl figure,.x1-insp,.x1-rev{animation:none}.x1-rolc{transition:none}}
`;document.head.appendChild(st);})();
const XKWD={flying:'Só pode ser bloqueada por criaturas com voar ou alcance.',reach:'Pode bloquear criaturas com voar.',vigilance:'Atacar não faz esta criatura virar.',haste:'Pode atacar e usar habilidades com {T} no mesmo turno em que entra no campo.',
 deathtouch:'Qualquer quantidade de dano que ela causar a uma criatura é suficiente para destruí-la.',lifelink:'O dano causado por esta criatura também faz você ganhar essa mesma quantidade de vida.',
 trample:'Se ela causar dano de combate suficiente pra matar quem a bloqueou, o resto do dano vai pro jogador ou planeswalker que ela está atacando.','first strike':'Causa dano de combate antes das criaturas sem iniciativa.',
 'double strike':'Causa dano de combate duas vezes: junto com as de iniciativa e de novo no dano normal.',menace:'Não pode ser bloqueada exceto por duas ou mais criaturas.',defender:'Não pode atacar.',
 indestructible:'Dano e efeitos que dizem "destruir" não a destroem.',hexproof:'Não pode ser alvo de mágicas nem habilidades que seus oponentes controlam.',shroud:'Não pode ser alvo de mágicas nem habilidades (nem as suas).',
 flash:'Você pode conjurá-la a qualquer momento em que puder conjurar uma mágica instantânea.',infect:'Causa dano a criaturas na forma de marcadores -1/-1 e a jogadores na forma de marcadores de veneno (10 venenos = derrota).',
 wither:'Causa dano a criaturas na forma de marcadores -1/-1.',fear:'Só pode ser bloqueada por criaturas de artefato e/ou pretas.',intimidate:'Só pode ser bloqueada por criaturas de artefato e/ou criaturas que tenham uma cor em comum com ela.',
 shadow:'Só pode bloquear ou ser bloqueada por criaturas com sombra.',skulk:'Não pode ser bloqueada por criaturas com força maior que a dela.',horsemanship:'Só pode ser bloqueada por criaturas com equitação.',
 islandwalk:'Não pode ser bloqueada enquanto o jogador defensor controlar uma Ilha.',swampwalk:'Não pode ser bloqueada enquanto o jogador defensor controlar um Pântano.',forestwalk:'Não pode ser bloqueada enquanto o jogador defensor controlar uma Floresta.',
 mountainwalk:'Não pode ser bloqueada enquanto o jogador defensor controlar uma Montanha.',plainswalk:'Não pode ser bloqueada enquanto o jogador defensor controlar uma Planície.',
 unblockable:'Não pode ser bloqueada.',nbloq:'Não pode bloquear.',changeling:'Esta carta é de todos os tipos de criatura ao mesmo tempo.'};
const XKWEN={flying:'Flying',reach:'Reach',vigilance:'Vigilance',haste:'Haste',deathtouch:'Deathtouch',lifelink:'Lifelink',trample:'Trample','first strike':'First strike','double strike':'Double strike',menace:'Menace',defender:'Defender',indestructible:'Indestructible',hexproof:'Hexproof',shroud:'Shroud',flash:'Flash',infect:'Infect',wither:'Wither',fear:'Fear',intimidate:'Intimidate',shadow:'Shadow',skulk:'Skulk',horsemanship:'Horsemanship',islandwalk:'Islandwalk',swampwalk:'Swampwalk',forestwalk:'Forestwalk',mountainwalk:'Mountainwalk',plainswalk:'Plainswalk',unblockable:"Can't be blocked",nbloq:"Can't block",changeling:'Changeling'};
const XKWC={white:'branco',blue:'azul',black:'preto',red:'vermelho',green:'verde',everything:'tudo',artifacts:'artefatos',creatures:'criaturas',multicolored:'multicolorido',monocolored:'monocolorido','each color':'cada cor','all colors':'todas as cores',instants:'mágicas instantâneas',sorceries:'feitiços',enchantments:'encantamentos',planeswalkers:'planeswalkers','the color of your choice':'a cor que você escolher','the chosen color':'a cor escolhida',colorless:'incolor',dragons:'Dragões',humans:'Humanos',demons:'Demônios',vampires:'Vampiros',zombies:'Zumbis',goblins:'Goblins',elves:'Elfos'};
const xKwPro=s=>String(s).split(/,\s*(?:and\s+)?(?:from\s+)?|\s+and\s+(?:from\s+)?/).map(x=>x.trim()).filter(Boolean).map(x=>XKWC[x]||x).join(', ');
const xKwN=s=>s==='x'?'X':s;
/* [regex no texto em minúsculas sem lembrete, título PT, nome no card, explicação] */
const XKWX=[
 [/\bprotection from ([a-z ,]+?)(?=\.|$|\n|;)/m,m=>'Proteção contra '+xKwPro(m[1]),'Protection',m=>`Não pode ser bloqueada, ser alvo, ser encantada/equipada nem sofrer dano de nada que seja ${xKwPro(m[1])}.`],
 [/^ward(?:—|\s+)((?:\{[^}]+\})+|[^\n.]+)/m,m=>'Resguardo '+m[1].replace(/^pay /,''),'Ward',m=>`Sempre que virar alvo de mágica ou habilidade de um oponente, anule-a a menos que ele pague ${m[1].replace(/^pay /,'')}.`],
 [/^prowess\b/m,'Destreza','Prowess','Sempre que você conjura uma mágica que não seja de criatura, esta criatura recebe +1/+1 até o fim do turno.'],
 [/^equip\b/m,'Equipar','Equip','Pague o custo: anexe a uma criatura alvo que você controla. Só na velocidade de feitiço. Se a criatura sair, o equipamento fica no campo.'],
 [/^crew (\d+)/m,m=>'Tripular '+m[1],'Crew',m=>`Vire criaturas suas com força total ${m[1]} ou mais: este Veículo vira criatura de artefato até o fim do turno.`],
 [/\bscry (\d+|x)\b/,m=>'Vidência '+xKwN(m[1]),'Scry',m=>`Olhe as ${xKwN(m[1])} carta(s) do topo do seu grimório. Ponha quantas quiser no fundo e o resto no topo, na ordem que quiser.`],
 [/\bsurveil (\d+|x)\b/,m=>'Vigiar '+xKwN(m[1]),'Surveil',m=>`Olhe as ${xKwN(m[1])} carta(s) do topo do seu grimório. Ponha quantas quiser no cemitério e o resto no topo, na ordem que quiser.`],
 [/\bmills? (a|one|two|three|four|five|six|seven|eight|nine|ten|x|\d+) cards?\b/,'Moer','Mill','Pôr cartas do topo do grimório direto no cemitério.'],
 [/^cascade\b/m,'Cascata','Cascade','Ao conjurar, exile cartas do topo até achar uma que não seja terreno com valor de mana menor. Você pode conjurá-la de graça; o resto vai pro fundo em ordem aleatória.'],
 [/^convoke\b/m,'Convocar','Convoke','Cada criatura que você virar ao conjurar esta mágica paga {1} ou um mana da cor dela.'],
 [/^improvise\b/m,'Improvisar','Improvise','Cada artefato que você virar ao conjurar esta mágica paga {1}.'],
 [/^delve\b/m,'Escavar','Delve','Cada carta que você exilar do seu cemitério ao conjurar esta mágica paga {1}.'],
 [/^(?:multi)?kicker\b/m,'Reforçar','Kicker','Ao conjurar, você pode pagar um custo a mais pra ter o efeito extra.'],
 [/^flashback\b/m,'Recapitular','Flashback','Você pode conjurá-la do cemitério pagando o custo de recapitular. Depois disso ela é exilada.'],
 [/^(\w+)?cycling\b/m,m=>m[1]?'Reciclar ('+m[1]+')':'Reciclar',m=>m[1]?m[1][0].toUpperCase()+m[1].slice(1)+'cycling':'Cycling',m=>m[1]?`Pague o custo e descarte esta carta: procure no grimório uma carta do tipo indicado, revele e ponha na mão.`:'Pague o custo e descarte esta carta: compre uma carta.'],
 [/\blandfall\b/,'Chegada de terreno','Landfall','Dispara sempre que um terreno entra no campo sob seu controle.'],
 [/\btreasure tokens?\b/,'Tesouro','Treasure','Ficha de artefato: "{T}, sacrifique este artefato: adicione um mana de qualquer cor."'],
 [/\bfood tokens?\b/,'Comida','Food','Ficha de artefato: "{2}, {T}, sacrifique este artefato: você ganha 3 de vida."'],
 [/\b(?:clue tokens?|investigate)\b/,'Investigar / Pista','Investigate','Crie uma ficha de Pista: artefato com "{2}, sacrifique este artefato: compre uma carta."'],
 [/\bblood tokens?\b/,'Sangue','Blood','Ficha de artefato: "{1}, {T}, descarte uma carta, sacrifique este artefato: compre uma carta."'],
 [/^persist\b/m,'Persistir','Persist','Quando morre, se não tinha marcador -1/-1, volta ao campo com um marcador -1/-1.'],
 [/^undying\b/m,'Imortal','Undying','Quando morre, se não tinha marcador +1/+1, volta ao campo com um marcador +1/+1.'],
 [/^affinity for (\w+)/m,'Afinidade','Affinity',m=>`Custa {1} a menos pra conjurar para cada ${m[1]==='artifacts'?'artefato':m[1]} que você controla.`],
 [/^storm\b/m,'Tempestade','Storm','Ao conjurar, copie esta mágica uma vez pra cada mágica conjurada antes dela neste turno.'],
 [/^annihilator (\d+)/m,m=>'Aniquilador '+m[1],'Annihilator',m=>`Sempre que esta criatura ataca, o jogador defensor sacrifica ${m[1]} permanente(s).`],
 [/^exalted\b/m,'Exaltado','Exalted','Sempre que uma criatura sua ataca sozinha, ela recebe +1/+1 até o fim do turno.'],
 [/^madness\b/m,'Loucura','Madness','Se você descartar esta carta, pode conjurá-la pelo custo de loucura em vez de pô-la no cemitério.'],
 [/^(mega)?morph\b/m,m=>m[1]?'Megametamorfose':'Metamorfose','Morph','Pode ser conjurada virada pra baixo como criatura 2/2 por {3}. Vire pra cima a qualquer momento pagando o custo de metamorfose.'],
 [/^disguise\b/m,'Disfarce','Disguise','Pode ser conjurada virada pra baixo como 2/2 com resguardo {2} por {3}. Vire pra cima pagando o custo de disfarce.'],
 [/^evoke\b/m,'Evocar','Evoke','Pode ser conjurada pelo custo de evocar; se for, é sacrificada quando entra.'],
 [/^dash\b/m,'Disparada','Dash','Pode ser conjurada pelo custo de disparada: ganha ímpeto e volta pra sua mão no fim do turno.'],
 [/^unearth\b/m,'Desenterrar','Unearth','Do cemitério: pague o custo e devolva ao campo com ímpeto. Exile no fim do turno ou se fosse sair do campo. Só como feitiço.'],
 [/^escape\b/m,'Escapar','Escape','Você pode conjurá-la do cemitério pagando o custo de escapar (inclui exilar outras cartas do cemitério).'],
 [/^foretell\b/m,'Prever','Foretell','No seu turno, pague {2} e exile esta carta virada pra baixo. Depois pode conjurá-la pelo custo de prever.'],
 [/^encore\b/m,'Bis','Encore','Exile do cemitério pagando o custo: pra cada oponente, crie uma cópia que ataca aquele oponente neste turno. Sacrifique no fim do turno.'],
 [/^blitz\b/m,'Blitz','Blitz','Pode ser conjurada pelo custo de blitz: ganha ímpeto e "quando morrer, compre uma carta"; é sacrificada no fim do turno.'],
 [/\bninjutsu\b/,'Ninjutsu','Ninjutsu','Pague o custo e devolva à mão um atacante seu não bloqueado: ponha esta carta no campo virada e atacando.'],
 [/^partner\b/m,'Parceiro','Partner','Você pode ter dois comandantes se os dois tiverem parceiro.'],
 [/^embalm\b/m,'Embalsamar','Embalm','Exile do cemitério pagando o custo: crie uma ficha cópia dela, branca e Múmia. Só como feitiço.'],
 [/^eternalize\b/m,'Eternizar','Eternalize','Exile do cemitério pagando o custo: crie uma ficha cópia dela, 4/4 preta e Zumbi. Só como feitiço.'],
 [/^mutate\b/m,'Mutação','Mutate','Se conjurar pelo custo de mutação, ponha sobre ou sob uma criatura não Humana sua: viram uma criatura só com todas as habilidades.'],
 [/^disturb\b/m,'Perturbar','Disturb','Você pode conjurá-la transformada do cemitério pelo custo de perturbar.'],
 [/\bdaybound\b|\bnightbound\b/,'Dia / Noite','Daybound','Se um jogador não conjurar mágicas no próprio turno, vira noite; se alguém conjurar duas, vira dia. A carta muda de face junto.'],
 [/\bdevotion to\b/,'Devoção','Devotion','Conta os símbolos de mana da(s) cor(es) nos custos das permanentes que você controla.'],
 [/\bproliferate\b/,'Proliferar','Proliferate','Escolha quantos permanentes e jogadores quiser que tenham marcadores; cada um ganha mais um de um tipo que já tem.'],
 [/\bfights?\b/,'Lutar','Fight','Cada uma das duas criaturas causa dano igual à sua força na outra.'],
 [/\bregenerate\b/,'Regenerar','Regenerate','Da próxima vez que ela seria destruída neste turno, em vez disso vire-a, tire do combate e remova todo o dano.'],
 [/\bexplores?\b/,'Explorar','Explore','Revele a carta do topo. Se for terreno, vai pra mão. Se não, a criatura ganha um marcador +1/+1 e você escolhe deixar a carta no topo ou pôr no cemitério.'],
 [/\bconnives?\b/,'Conivência','Connive','Compre uma carta e descarte uma. Se descartou uma que não é terreno, ponha um marcador +1/+1 na criatura.'],
 [/\bthe monarch\b/,'Monarca','Monarch','No fim do seu turno, o monarca compra uma carta. Quem causar dano de combate ao monarca vira o monarca.'],
 [/\bthe initiative\b/,'Iniciativa (masmorra)','Initiative','Ao pegar a iniciativa e na manutenção de quem a tem, avance na Subcidade. Quem causar dano de combate a quem tem a iniciativa toma ela.'],
 [/\bventure into the dungeon\b/,'Aventurar-se na masmorra','Venture','Entre numa masmorra ou avance pra próxima sala dela e faça o efeito da sala.'],
 [/\bamass\b/,'Reunir','Amass','Ponha marcadores +1/+1 no seu Exército (se não tiver, crie uma ficha 0/0 de Exército).'],
 [/^adapt (\d+)|\badapt (\d+)/m,'Adaptar','Adapt','Se esta criatura não tiver marcador +1/+1, ponha o número indicado de marcadores +1/+1 nela.'],
 [/^riot\b/m,'Tumulto','Riot','Entra com sua escolha: um marcador +1/+1 ou ímpeto.'],
 [/^mentor\b/m,'Mentor','Mentor','Sempre que ataca, ponha um marcador +1/+1 numa criatura atacante alvo com força menor.'],
 [/^training\b/m,'Treinamento','Training','Sempre que ataca junto com outra criatura de força maior, ganha um marcador +1/+1.'],
 [/^toxic (\d+)/m,m=>'Tóxico '+m[1],'Toxic',m=>`Quando causa dano de combate a um jogador, ele também ganha ${m[1]} marcador(es) de veneno.`],
 [/^backup (\d+)/m,m=>'Reforço '+m[1],'Backup',m=>`Quando entra, ponha ${m[1]} marcador(es) +1/+1 numa criatura alvo; se for outra, ela ganha as habilidades desta até o fim do turno.`],
 [/^enlist\b/m,'Alistar','Enlist','Ao atacar, você pode virar uma criatura sua que não está atacando pra somar a força dela a esta até o fim do turno.'],
 [/^mobilize (\d+|x)/m,m=>'Mobilizar '+xKwN(m[1]),'Mobilize',m=>`Sempre que ataca, crie ${xKwN(m[1])} Guerreiro(s) 1/1 vermelhos virados e atacando. Sacrifique no fim do turno.`],
 [/^saddle (\d+)/m,m=>'Selar '+m[1],'Saddle',m=>`Vire criaturas suas com força total ${m[1]} ou mais: esta Montaria fica selada até o fim do turno. Só como feitiço.`],
 [/^level up\b/m,'Subir de nível','Level up','Pague o custo: ponha um marcador de nível. Só como feitiço.'],
 [/^reconfigure\b/m,'Reconfigurar','Reconfigure','Pague o custo: anexe a uma criatura sua ou solte. Enquanto anexada, não é criatura.'],
 [/^bestow\b/m,'Concessão','Bestow','Pode ser conjurada como Aura pelo custo de concessão. Se a criatura sair, vira criatura de novo.'],
 [/^emerge\b/m,'Emergir','Emerge','Pode conjurar pelo custo de emergir sacrificando uma criatura; fica mais barato no valor de mana dela.'],
 [/^casualty (\d+|x)/m,m=>'Baixa '+xKwN(m[1]),'Casualty',m=>`Ao conjurar, pode sacrificar uma criatura com força ${xKwN(m[1])} ou mais pra copiar esta mágica.`],
 [/^exploit\b/m,'Aproveitar','Exploit','Quando entra, você pode sacrificar uma criatura.'],
 [/^extort\b/m,'Extorquir','Extort','Sempre que conjura uma mágica, pode pagar {W/B}: cada oponente perde 1 de vida e você ganha essa vida.'],
 [/\bpopulate\b/,'Povoar','Populate','Crie uma ficha cópia de uma ficha de criatura que você controla.'],
 [/^afterlife (\d+)/m,m=>'Pós-vida '+m[1],'Afterlife',m=>`Quando morre, crie ${m[1]} Espírito(s) 1/1 brancos e pretos com voar.`],
 [/^afflict (\d+)/m,m=>'Afligir '+m[1],'Afflict',m=>`Sempre que é bloqueada, o jogador defensor perde ${m[1]} de vida.`],
 [/^fabricate (\d+)/m,m=>'Fabricar '+m[1],'Fabricate',m=>`Quando entra, ponha ${m[1]} marcador(es) +1/+1 nela ou crie ${m[1]} Servo(s) 1/1.`],
 [/^devour (\d+)/m,m=>'Devorar '+m[1],'Devour','Ao entrar, sacrifique quantas criaturas quiser: ganha marcadores +1/+1 por cada uma.'],
 [/^bushido (\d+)/m,m=>'Bushido '+m[1],'Bushido',m=>`Sempre que bloqueia ou é bloqueada, recebe +${m[1]}/+${m[1]} até o fim do turno.`],
 [/^flanking\b/m,'Flanquear','Flanking','Sempre que for bloqueada por uma criatura sem flanquear, a bloqueadora recebe -1/-1 até o fim do turno.'],
 [/^bloodthirst (\d+)/m,'Sede de sangue','Bloodthirst','Se um oponente tomou dano neste turno, entra com marcadores +1/+1.'],
 [/^evolve\b/m,'Evoluir','Evolve','Sempre que entra uma criatura sua com força ou resistência maior, ganha um marcador +1/+1.'],
 [/^battle cry\b/m,'Grito de guerra','Battle cry','Sempre que ataca, as outras criaturas atacantes recebem +1/+0 até o fim do turno.'],
 [/^living weapon\b/m,'Arma viva','Living weapon','Quando entra, crie um Germe 0/0 preto e anexe este Equipamento nele.'],
 [/^dethrone\b/m,'Destronar','Dethrone','Sempre que ataca o jogador com mais vida (ou empatado), ganha um marcador +1/+1.'],
 [/^myriad\b/m,'Miríade','Myriad','Sempre que ataca, pra cada outro oponente crie uma cópia atacando aquele jogador. Exile as cópias no fim do combate.'],
 [/^melee\b/m,'Corpo a corpo','Melee','Sempre que ataca, recebe +1/+1 até o fim do turno pra cada oponente que você atacou neste combate.'],
 [/\bthe ring tempts you\b/,'O Anel te tenta','The Ring tempts you','Escolha uma criatura sua como Portador do Anel; ela ganha habilidades a cada vez que o Anel te tenta.'],
 [/\bincubate (\d+|x)\b/,'Incubar','Incubate','Crie uma ficha de Incubadora com marcadores +1/+1; pague {2} pra transformá-la numa criatura Phyrexiana.'],
 [/\bdiscover (\d+)\b/,m=>'Descobrir '+m[1],'Discover',m=>`Exile do topo até achar uma carta não-terreno com valor de mana ${m[1]} ou menos. Conjure de graça ou ponha na mão; o resto vai pro fundo.`],
 [/^plot\b/m,'Tramar','Plot','Pague o custo e exile da mão. Num turno seu depois, pode conjurá-la de graça na velocidade de feitiço.'],
 [/^offspring\b/m,'Prole','Offspring','Se pagar o custo extra, ao entrar cria uma ficha 1/1 cópia desta criatura.'],
 [/^squad\b/m,'Esquadrão','Squad','Pague o custo de esquadrão quantas vezes quiser ao conjurar: crie uma ficha cópia pra cada vez.'],
 [/^cipher\b/m,'Cifrar','Cipher','Depois de resolver, pode codificar esta carta numa criatura sua: quando ela causar dano de combate a um jogador, copie a mágica.'],
 [/^overload\b/m,'Sobrecarga','Overload','Pelo custo de sobrecarga, troque "alvo" por "cada" no texto.'],
 [/^suspend (\d+)/m,m=>'Suspender '+m[1],'Suspend',m=>`Pague o custo e exile com ${m[1]} marcadores de tempo. Tire um em cada manutenção sua; ao tirar o último, conjure de graça.`],
 [/^split second\b/m,'Fração de segundo','Split second','Enquanto estiver na pilha, ninguém pode conjurar mágicas nem ativar habilidades que não sejam de mana.'],
 [/^cumulative upkeep\b/m,'Manutenção cumulativa','Cumulative upkeep','Na sua manutenção, ponha um marcador de idade e pague o custo uma vez pra cada marcador; se não pagar, sacrifique.'],
 [/^echo\b/m,'Eco','Echo','Na sua próxima manutenção depois que entrou, pague o custo de eco ou sacrifique.'],
 [/^vanishing (\d+)/m,'Desaparecer','Vanishing','Entra com marcadores de tempo; tira um a cada manutenção sua e é sacrificada quando tirar o último.'],
 [/^fading (\d+)/m,'Esvanecer','Fading','Entra com marcadores de desvanecimento; tira um a cada manutenção sua ou sacrifica se não puder.'],
 [/^modular (\d+)/m,'Modular','Modular','Entra com marcadores +1/+1. Quando morre, pode mover os marcadores pra uma criatura de artefato alvo.'],
 [/^graft (\d+)/m,'Enxertar','Graft','Entra com marcadores +1/+1. Sempre que outra criatura entra, pode mover um marcador pra ela.'],
 [/^soulbond\b/m,'Vínculo de alma','Soulbond','Pode formar par com outra criatura sem par sua quando uma das duas entra; as duas ganham o bônus enquanto pareadas.'],
 [/^undaunted\b/m,'Destemido','Undaunted','Custa {1} a menos pra cada oponente.'],
 [/^assist\b/m,'Auxílio','Assist','Outro jogador pode pagar parte do mana genérico desta mágica.'],
 [/^companion\b/m,'Companheiro','Companion','Se o seu deck cumprir a condição, ela fica fora do jogo e pode ir pra mão uma vez pagando {3}.'],
 [/\bemblem\b/,'Emblema','Emblem','Fica na zona de comando pra sempre e não pode ser removido.'],
];
const xKwTit=k=>{const t=KPT[k]||k;return t.charAt(0).toUpperCase()+t.slice(1);};
function xKwLista(c,tx0){const out=[],vis=new Set();let tx=tx0!=null?tx0:'',kws=null,kw=new Set();
  if(c){try{const i=xInfo(c);if(tx0==null)tx=i.tx||'';kws=i.kws||null;}catch(er){}
    if(Array.isArray(c.kw))for(const k of c.kw)kw.add(k);
    const noC=[(X.eu||{}).campo||[],...xOpCampos().map(([cp])=>cp)].some(cp=>cp.includes(c));if(noC){try{for(const k of xPT(c).kw)kw.add(k);}catch(er){}}}
  if(!kws||!kws.size)kws=xKwTx(tx);for(const k of kws)kw.add(k);
  for(const k of [...kw].sort((a,b)=>xKwOrd(a)-xKwOrd(b))){const d=XKWD[k];if(!d||vis.has(k))continue;vis.add(k);out.push({t:xKwTit(k),en:XKWEN[k]||'',d,ic:KIC[k]||'',g:!!(c&&!kws.has(k)&&!(Array.isArray(c.kw)&&c.kw.includes(k)))});}
  const t=String(tx||'').replace(/\([^)]*\)/g,'').toLowerCase();
  for(const [re,ti,en,de] of XKWX){const m=t.match(re);if(!m)continue;const T=typeof ti==='function'?ti(m):ti;if(vis.has(T))continue;vis.add(T);out.push({t:T,en:typeof en==='function'?en(m):en,d:typeof de==='function'?de(m):de});}
  return out;}
const xKwHtml=L=>L.map(o=>`<div class="x1-kw${o.g?' g':''}"><b>${o.ic?`<i>${o.ic}</i>`:''}${h(o.t)}${o.g?' <span style="font-weight:400;font-size:.8em">(ganhou)</span>':''}</b>${o.en?`<small>${h(o.en)}</small>`:''}<p>${simb(h(o.d))}</p></div>`).join('');
function xCartaDeK(k){if(!k||typeof k!=='string')return null;const Z=['campo','mao','bib','cem','exi','cmdz'];for(const p of [X.eu,...Object.values(X.ops||{}),X.op])if(p)for(const z of Z){const l=p[z];if(Array.isArray(l)){const c=l.find(q=>q&&q.k===k);if(c)return c;}}
  for(const p of (X.sala&&X.sala.pilha)||[])if(p&&p.c&&p.c.k===k)return p.c;return null;}
const xInspImg=c=>String((c.face&&c.img2?c.img2:c.img)||(typeof xTokSrc==='function'&&xTokSrc(c))||(c.tok&&!c.cp?'':xImg(c.n))||''),xHQ=u=>String(u||'').replace('/normal/','/large/').replace('version=normal','version=large');
function xTopo(d){document.body.appendChild(d);try{if(d.showPopover){d.popover='manual';d.showPopover();}}catch(er){}}
function xInspFecha(){const d=document.getElementById('x1-insp');if(d){try{if(d.matches(':popover-open'))d.hidePopover();}catch(er){}d.remove();}}
function xInsp(c,x){xInspFecha();if(!c||XBOT)return;const L=xKwLista(c),src=xInspImg(c),d=document.createElement('div');d.id='x1-insp';d.className='x1-insp '+(x!=null&&x<innerWidth/2?'dir':'esq');
  d.innerHTML=`<div class="x1-inspc">${src?`<img src="${h(src)}" alt="${h(c.n)}">`:xFace(c)}${!c.tok||c.cp?`<button class="x1-inspf" data-inspf="${h(c.n)}">📖 Texto em português</button>`:''}</div>${L.length?`<div class="x1-kwl">${xKwHtml(L)}</div>`:''}`;
  {const g=d.querySelector('.x1-inspc img'),u=xHQ(src);if(g&&u!==src){const p=new Image();p.onload=()=>{if(g.isConnected)g.src=u;};p.src=u;}}d.addEventListener('click',ev=>{const b=ev.target.closest('[data-inspf]');if(b){const n=b.dataset.inspf;xInspFecha();abreFicha(n);}});xTopo(d);}
/* menu de ações não fica embaixo da carta grande */
function xInspMenu(){const d=document.getElementById('x1-insp'),m=document.getElementById('x1-menu');if(!d||!m||m.hidden)return;const ir=d.getBoundingClientRect(),mr=m.getBoundingClientRect();if(mr.right<ir.left||mr.left>ir.right)return;
  const x=d.classList.contains('dir')?ir.left-mr.width-10:ir.right+10;m.style.left=Math.max(8,Math.min(x,innerWidth-mr.width-8))+'px';}
document.addEventListener('click',ev=>{if(!document.getElementById('x1-insp'))return;if(ev.target.closest('#x1-insp,[data-xc]'))return;xInspFecha();});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape')xInspFecha();});
/* zoom de segurar a carta: explicação das habilidades do lado */
function xZoomKw(ov,im){let w=ov.querySelector('.x1-kwl');if(!w){w=document.createElement('div');w.className='x1-kwl';ov.appendChild(w);}let L=[];try{const el=im.closest('[data-k],[data-xf]');const c=el&&el.dataset.k?xCartaDeK(el.dataset.k):null;L=c?xKwLista(c):el&&el.dataset.xf?xKwLista(null,(acharDB(el.dataset.xf)||[])[6]||''):[];}catch(er){}w.innerHTML=xKwHtml(L);w.hidden=!L.length;}
/* roleta: escolha de cartas com a arte grande (busca no grimório, cemitério, topo...) */
function xRolCartas(it){if(!it||!it.length)return null;const cs=[];for(const o of it){let c=o.c||xCartaDeK(o.k);if(!c&&typeof o.k==='string'&&o.k.length>2){const r=acharDB(o.k);if(r&&r[0]===o.k)c={n:o.k,k:'n:'+o.k,img:xImg(o.k)};}if(!c||!c.n)return null;cs.push(c);}return cs;}
const xRolFace=c=>{const s=(c.face&&c.img2?c.img2:c.img)||(typeof xTokSrc==='function'&&xTokSrc(c))||(c.tok&&!c.cp?'':xImg(c.n));return s?`<img loading="lazy" decoding="async" src="${h(s)}" alt="${h(c.n)}">`:xFace(c);};
function xRolGira(T){const r=T.getBoundingClientRect();if(!r.width)return;const cx=r.left+r.width/2;for(const b of T.children){if(b.hidden)continue;const q=b.getBoundingClientRect();if(q.right<r.left-300||q.left>r.right+300)continue;const d=Math.min(1,Math.abs(q.left+q.width/2-cx)/(r.width/2+1));b.style.setProperty('--rz',(1-d*.12).toFixed(3));b.style.setProperty('--ro',(1-d*.3).toFixed(3));}}
function xRoleta(tit,it,cs,mn,mx){return new Promise(res=>{const dl=bDlg('x1-rol');dl.classList.add('x1-rold');let ok=0;const um=mx===1,e=X.eu||{},bib=e.bib||[];
  const ix=it.map((o,i)=>i),naBib=cs.every(c=>bib.includes(c)),topo=naBib&&cs.every((c,i)=>bib[i]===c);
  /* procurando no grimório: em ordem de valor de mana e nome (não entrega a ordem do grimório) */
  if(naBib&&!topo)ix.sort((a,b)=>((xMVc(cs[a])||0)-(xMVc(cs[b])||0))||cs[a].n.localeCompare(cs[b].n));
  const sel=new Set(it.map((o,i)=>o.on?i:-1).filter(i=>i>=0).slice(0,mx)),cap=(o,c)=>o.rot&&o.rot!==c.n?String(o.rot):'';
  dl.innerHTML=`<div class="b-dlgtop"><h3>${h(tit)}</h3><button class="b-x" data-xfecha aria-label="Fechar">✕</button></div>
   <div class="x1-rolbar">${cs.length>8?'<input type="search" class="x1-rolf" placeholder="Filtrar pelo nome…" aria-label="Filtrar pelo nome">':''}<span class="x1-rolq" aria-live="polite"></span></div>
   <div class="x1-rolw"><button class="x1-rola" data-rv="-1" aria-label="Anterior">‹</button><div class="x1-rolt" tabindex="0">${ix.map(i=>{const c=cs[i],o=it[i],cp=cap(o,c);const nv=/\(não vale\)$/.test(String(o.rot||''));return `<button class="x1-rolc${nv?' nv':''}" data-ri="${i}"${nv?' aria-disabled="true"':''} data-nm="${h(c.n.toLowerCase())}" title="${h(c.n)}">${xRolFace(c)}<span class="x1-rolok" aria-hidden="true">✓</span>${cp?`<small>${h(cp)}</small>`:''}</button>`;}).join('')}</div><button class="x1-rola" data-rv="1" aria-label="Próxima">›</button></div>
   <p class="nota x1-roln">${um?'Clique na carta e confirme (ou clique duas vezes).':'Clique nas cartas pra marcar.'} Botão direito ou segurar: ver as habilidades.</p>
   <div class="b-edpe"><button data-xfecha>Cancelar</button><button data-rok class="b-pri prim">Confirmar</button></div>`;
  const T=dl.querySelector('.x1-rolt'),q=dl.querySelector('.x1-rolq'),bo=dl.querySelector('[data-rok]');
  const pinta=()=>{dl.querySelectorAll('.x1-rolc').forEach(b=>{const on=sel.has(+b.dataset.ri);b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);});const n=sel.size;q.classList.remove('x1-rolav');q.textContent=`${n} de ${mn===mx?mx:(mn?mn+' a '+mx:'até '+mx)} escolhida${mx>1?'s':''}`;bo.disabled=n<mn||n>mx;};
  const fim=v=>{ok=1;dl.onclose=()=>{xInspFecha();res(v);};dl.close();};
  const conf=()=>{if(sel.size<mn||sel.size>mx)return;fim(it.map((o,i)=>sel.has(i)?o.k:null).filter(v=>v!=null));};
  let lp=0;
  dl.onclick=ev=>{if(lp){lp=0;return;}const b=ev.target.closest('.x1-rolc');if(b){xInspFecha();if(b.classList.contains('nv')){q.textContent='Essa carta não serve pra este efeito.';q.classList.add('x1-rolav');return;}const i=+b.dataset.ri;if(sel.has(i))sel.delete(i);else{if(um)sel.clear();else if(sel.size>=mx){q.textContent=`No máximo ${mx}. Desmarque uma antes.`;q.classList.add('x1-rolav');return;}sel.add(i);}pinta();return;}
    if(ev.target.closest('#x1-insp'))return;xInspFecha();
    const a=ev.target.closest('[data-rv]');if(a){T.scrollBy({left:+a.dataset.rv*T.clientWidth*.8,behavior:'smooth'});return;}
    if(ev.target.closest('[data-rok]'))return conf();if(ev.target.closest('[data-xfecha]'))dl.close();};
  dl.ondblclick=ev=>{const b=ev.target.closest('.x1-rolc:not(.nv)');if(b&&um){sel.clear();sel.add(+b.dataset.ri);pinta();conf();}};
  dl.oncontextmenu=ev=>{const b=ev.target.closest('.x1-rolc');if(!b)return;ev.preventDefault();xInsp(cs[+b.dataset.ri],ev.clientX);};
  let tm=0;dl.onpointerdown=ev=>{const b=ev.target.closest('.x1-rolc');clearTimeout(tm);if(!b||ev.pointerType==='mouse')return;tm=setTimeout(()=>{lp=1;xInsp(cs[+b.dataset.ri],ev.clientX);},450);};
  dl.onpointerup=dl.onpointercancel=()=>clearTimeout(tm);
  T.addEventListener('wheel',ev=>{if(Math.abs(ev.deltaY)>Math.abs(ev.deltaX)){T.scrollLeft+=ev.deltaY;ev.preventDefault();}},{passive:false});
  T.addEventListener('scroll',()=>{clearTimeout(tm);xRolGira(T);},{passive:true});
  const f=dl.querySelector('.x1-rolf');if(f)f.oninput=()=>{const v=f.value.trim().toLowerCase();dl.querySelectorAll('.x1-rolc').forEach(b=>b.hidden=!!v&&!b.dataset.nm.includes(v));T.scrollLeft=0;xRolGira(T);};
  dl.onkeydown=ev=>{if(ev.target.matches('input'))return;if(ev.key==='ArrowRight'||ev.key==='ArrowLeft'){ev.preventDefault();T.scrollBy({left:(ev.key==='ArrowRight'?1:-1)*T.clientWidth*.5,behavior:'smooth'});}};
  dl.onclose=()=>{xInspFecha();if(!ok)res(null);};pinta();dl.showModal();
  /* começa mostrando a primeira marcada (ou a primeira) */
  requestAnimationFrame(()=>{const b=T.querySelector('.x1-rolc.on');if(b)b.scrollIntoView({inline:'center',block:'nearest'});else T.scrollLeft=0;xRolGira(T);try{T.focus({preventScroll:true});}catch(er){}});});}
/* lista do grimório (procurar à mão, olhar o topo) também em fila grande e rolando de lado */
document.addEventListener('wheel',ev=>{const T=ev.target.closest&&ev.target.closest('.x1-rolL .x1-lg');if(T&&Math.abs(ev.deltaY)>Math.abs(ev.deltaX)&&T.scrollWidth>T.clientWidth){T.scrollLeft+=ev.deltaY;ev.preventDefault();}},{passive:false});
/* cartas reveladas: aparecem grandes na tela de TODO mundo da mesa (campo rev no pub) */
const XREV={f:[],on:0};
function xRevLog(t){const e=X.eu,s=String(t||'');if(!e||!/revel/i.test(s))return;const m=s.match(/^([^:\n]{1,90}): /);let body=m?s.slice(m[0].length):s;const src=m?m[1].replace(/ resolveu$/,''):'';
  const vis=new Map();for(const z of ['mao','bib','campo','cem','exi','cmdz'])for(const c of e[z]||[])if(c&&c.n&&c.n.length>2&&!vis.has(c.n))vis.set(c.n,c);
  const cs=[];for(const n of [...vis.keys()].sort((a,b)=>b.length-a.length)){if(cs.length>=12)break;if(body.includes(n)){cs.push(vis.get(n));body=body.split(n).join(' ');}}
  if(!cs.length)return;cs.sort((a,b)=>s.indexOf(a.n,m?m[0].length:0)-s.indexOf(b.n,m?m[0].length:0));e.rev={id:xId(),ts:Date.now(),src,cs:cs.map(c=>({n:c.n,img:(c.face&&c.img2?c.img2:c.img)||xImg(c.n)}))};xRevMostra(xUid(),e.rev);xSobe();}
function xRevVigia(){if(XBOT)return;const V=X.__revV||(X.__revV={});for(const [u,p] of Object.entries(X.ops||{})){const r=p&&p.rev;if(!r||!r.id||V[u]===r.id)continue;const nov=V[u]!==undefined||Math.abs(Date.now()-(r.ts||0))<20000;V[u]=r.id;if(nov)xRevMostra(u,r);}}
function xRevMostra(u,r){if(XBOT||!r||!(r.cs||[]).length)return;XREV.f.push([u,r]);if(XREV.f.length>4)XREV.f.splice(0,XREV.f.length-4);if(!XREV.on)xRevProx();}
function xRevProx(){const p=XREV.f.shift();if(!p){XREV.on=0;return;}XREV.on=1;const [u,r]=p,eu=u===xUid(),n=r.cs.length;
  const d=document.createElement('div');d.className='x1-rev';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cartas reveladas');d.style.setProperty('--n',n);
  d.innerHTML=`<div class="x1-revt"><small>👁 ${eu?'Você revelou':h(xNomeU(u))+' revelou'}${r.src?' · '+h(r.src):''}</small></div><div class="x1-revl">${r.cs.map((c,i)=>`<figure style="animation-delay:${i*90}ms"><img src="${h(c.img||xImg(c.n))}" alt="${h(c.n)}"><figcaption>${h(c.n)}</figcaption></figure>`).join('')}</div><p class="x1-revx">toque pra fechar</p>`;
  let fe=0,tm=0;const fim=()=>{if(fe)return;fe=1;clearTimeout(tm);d.classList.add('sai');setTimeout(()=>{try{if(d.matches(':popover-open'))d.hidePopover();}catch(er){}d.remove();xRevProx();},220);};
  d.onclick=fim;xTopo(d);tm=setTimeout(fim,Math.min(9000,(eu?1800:3400)+1100*n));}'''

# ---------- G1. Núcleo: CSS + explicações (XKWD/XKWX), painel xInsp, roleta xRoleta, revelar xRevLog/xRevMostra ----------
# Funções novas antes do xVisPrevia. Popover (camada de cima) pra ficar por cima das janelas abertas.
P.append(("/* ===== G1 (Deck 02/12)", "function xVisPrevia(src,quem,nm,tx){", G1 + "\n", 'antes'))

# ---------- G2. Clicar numa carta: carta grande + explicação das habilidades do lado (sua: junto com o menu; do oponente: no lugar da ficha) ----------
P.append(("/* G2 insp */", "xMenuAbre(h(c.n),xOpcoes(z,c),z,k,x,y);}",
"xMenuAbre(h(c.n),xOpcoes(z,c),z,k,x,y);/* G2 insp */if(!document.body.classList.contains('x1-gira')){xInsp(c,x);xInspMenu();}}", 'troca'))
P.append(("/* G2 insp op */", "if(q&&(!q.tok||q.cp))abreFicha(q.n);return;}",
"if(q){/* G2 insp op */if(document.body.classList.contains('x1-gira')){if(!q.tok||q.cp)abreFicha(q.n);}else xInsp(q,ev.clientX);}return;}", 'troca'))

# ---------- G3. Escolher cartas (procurar no grimório, cemitério, topo...): roleta com a arte grande ----------
# Toda escolha do xMarca em que todos os itens são cartas vira roleta. Busca no grimório ordena por valor de mana (não entrega a ordem).
P.append(("/* G3 roleta */", "\n  const p=XQE.then(()=>new Promise(res=>{const dl=bDlg('x1-esc');let ok=0;const um=mx===1;",
"/* G3 roleta */{const cs=xRolCartas(it);if(cs){const p=XQE.then(()=>xRoleta(tit,it,cs,mn,mx));XQE=p.catch(()=>{});return p;}}", 'antes'))
P.append(("/* G3 lista roleta */", "function xListaPinta(){const L=X.lst,dl=$('#x1-dlg');if(!L||!dl)return;",
"/* G3 lista roleta */dl.classList.toggle('x1-rolL',L.z==='bib'||!!L.busca||!!L.n);", 'depois'))

# ---------- G4. Carta revelada aparece de verdade pra mesa toda ----------
# Todo xLog com "revel..." procura os nomes das cartas do jogador no texto e publica e.rev no pub; os outros mostram grande.
P.append(("/* G4 revelou */", "function xLog(t){if(!X.cod)return;", "/* G4 revelou */try{xRevLog(t);}catch(er){}", 'depois'))
P.append(("/* G4 pub rev */", "mm:e.mm||[],dg:", "mm:e.mm||[],/* G4 pub rev */rev:e.rev||null,dg:", 'troca'))
P.append(("/* G4 vigia */", "X.__vOps=nv0;}xDgVigia();", "X.__vOps=nv0;}/* G4 vigia */try{xRevVigia();}catch(er){}xDgVigia();", 'troca'))
# tutor que diz "reveal it" (Worldly Tutor, Enlightened Tutor...) revela a carta buscada
P.append(("/* G4 tutor revela */", "xLog(`${nm}: ${pg.length?(s.dest==='topo'?'buscou e pôs no topo ':'buscou ')+",
"/* G4 tutor revela */const rvT=pg.length&&/\\breveal (?:it|them|that card|those cards|the chosen cards?)\\b/i.test(String((acharDB(nm)||[])[6]||''));xLog(`${nm}: ${pg.length?(s.dest==='topo'?(rvT?'buscou, revelou e pôs no topo ':'buscou e pôs no topo '):(rvT?'buscou e revelou ':'buscou '))+", 'troca'))

# ---------- G5. Ficha da carta (Ver texto): bloco "Habilidades" com as explicações ----------
P.append(("/* G5 ficha kw */", "<div class=\"linha\"><span class=\"chip-f f-${slug(ro.k)}\">",
"${/* G5 ficha kw */typeof xKwLista==='function'?(()=>{let L=[];try{L=xKwLista(null,r[6]||'');}catch(er){}return L.length?`<div class=\"ff-bloco\"><span class=\"rot\">Habilidades</span><div class=\"x1-kwl ff\">${xKwHtml(L)}</div></div>`:'';})():''}", 'antes'))

# ---------- G6. Segurar a carta (zoom): explicação das habilidades do lado da carta ampliada ----------
P.append(("/* G6 zoom kw */", "      ov.hidden=false;};\n  const SEL=", "      /* G6 zoom kw */try{xZoomKw(ov,im);}catch(er){}ov.hidden=false;};\n  const SEL=", 'troca'))

# ---------- G7. A roleta acha a carta mesmo fora das zonas (topo separado do grimório na hora de escolher) + Dig com Reveal$ True revela ----------
for v,cv in [('c','c'),('q','q'),('x','x'),('y','y'),('a','a')]:
    P.append(("({k:%s.k,c:%s,rot:" % (v,cv), "({k:%s.k,rot:" % v, "({k:%s.k,c:%s,rot:" % (v,cv), 'todas'))
for v in ['x','q']:
    P.append(("({k:%s.c.k,c:%s.c,rot:" % (v,v), "({k:%s.c.k,rot:" % v, "({k:%s.c.k,c:%s.c,rot:" % (v,v), 'todas'))
P.append(("/* G7 dig revela */", "ate:all||d.Optional==='True'?1:0,auto:d.ChangeNum==='All'?1:0,lb:lbD}];}",
"ate:all||d.Optional==='True'?1:0,auto:d.ChangeNum==='All'?1:0,lb:lbD,/* G7 dig revela */rv:d.Reveal==='True'?1:0}];}", 'troca'))
P.append(("/* G7 cava revela */", "xLog(`${nm}: olhou ${top.length} do topo, ${pg.length?",
"/* G7 cava revela */xLog(`${nm}: ${s.rv?'revelou '+top.map(c=>c.n).join(', ')+' do topo':'olhou '+top.length+' do topo'}, ${pg.length?", 'troca'))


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
