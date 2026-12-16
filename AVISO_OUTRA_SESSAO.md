## Lote 149 (16/12, PC)
- Main 94ffef3: 35 cartas, casos_r149.js 60/60 OK, regressão success.
- Patch ferramentas-deck/patch_x1_149.py:
  - X149a: "this creature or another X enters" dispara na própria entrada (Markov Enforcer).
  - X149b: Exotic Orchard só dá as cores dos terrenos do oponente.
  - X149c: Cabal Coffers ({2},{T}: {B} por Pântano).
  - X149d: gatilho "if you control N or more artifacts/creatures/lands" (Inventors' Fair).
  - X149e: descarte "quantas quiser" (Neheb); bot descarta os terrenos.
  - X149f: ward dado por outro permanente (Bronze Guardian).

## Lote 148 (16/12, PC): 35 cartas da fila_testes do bot
Aplicar no local.html: `python3 -I ferramentas-deck/patch_x1_148.py local.html` (marcas X148a..X148e). Testes: casos_r148.js (56 OK, na casos.lista).
- X148a Mycosynth Golem: "Artifact creature spells you cast have affinity for artifacts" não dava afinidade.
- X148b Wake the Past: ChangeZoneAll com RememberChanged não lembrava as cartas movidas, o haste não pegava.
- X148c Candlekeep Sage: comandante criatura entrando ou saindo não comprava.
- X148d Tainted Field (e afins "Activate only if you control a Swamp"): dava a cor sem o tipo de terreno.
- X148e/e2 Arcee: custo SubCounter<X/P1P1> não era lido; o XMin1 junto virava mana {X}.

## Lote 134 (15/12, PC) — Magda combo: Tesouro reconhecido + testes no modo humano
Aplicar no local.html: `python3 -I ferramentas-deck/patch_x1_134.py local.html` (marcas R134a/R134b).
ATENÇÃO numeração: o PC também fez lotes 129-133 (outra coisa). Os patch_x1_129-131.py do PC viraram patch_x1_129b-131b.py. Próximo lote livre = 135.
- R134a: ficha criada pelo jogo tem nome em português ("Tesouro", "Pista", "Comida"...) e o fgTem só achava o subtipo pelo nome → "Sac<5/Treasure>" da Magda dava "Falta o que sacrificar" com 5 Tesouros no campo (o combo nunca fechava). Agora o nome PT ganha o tipo EN.
- R134b: ConditionDefined$ Self + ConditionPresent$ Card.<prop> avalia a própria carta (Reckoner Bankbuster: última carga → Tesouro + Piloto).
- Testes: casos_r134.js (Magda sac 5 → busca Dragão/artefato, 4 Tesouros não ativa, Clock of Omens virando 2 Tesouros, Bankbuster, tripular com anão). casos_magda.js e casos_131.js travavam/falhavam no modo humano (--h): sem resposta pro xMarca (tripular) e sem __pick no Station; ajustados e postos na casos.lista. Executor no WSL: usar TESTE_HOST=<IP do WSL>, 127.0.0.1 dá "CT is not defined".

## Lote 131 (15/12, Deck) — deck da Magda é COMBO (2º áudio do Edigar)
Aplicar no local.html: `python3 -I ferramentas-deck/patch_x1_131.py local.html` (marcas V131a..V131g).
- V131a Springleaf Drum e afins ("{T}, Tap an untapped creature you control: Add"): davam mana sem virar criatura. Saem da mana automática (xManaTx) e ganham botão "💧 Virar + virar uma criatura sua" (xDrumUsa); virar anão assim dispara a Magda.
- V131b Station (Kavaron, Memorial World): botão "⚡ Station" (só como feitiço) vira OUTRA criatura e põe carga = poder (xStationUsa). Habilidade "N+" (S Continuous Station$ N AddAbility) entra no fgHabs/fgPartes e só ativa com N cargas (fgPodeHab).
- V131c/V131d/V131e mulligan London (até 2 trocas, 1ª grátis com 3+ jogadores, guarda 2-5 terrenos com jogada barata, fundo = pior carta) no motor da análise (mesa-js), no jogo() do engine e no bot do X1. Antes só trocava 1 vez e só por terreno.
- V131f análise: "Sacrifice five Treasures: search ... artifact or Dragon ... onto the battlefield" (m.sacTes no modelo; joga no começo do turno via tutor campo; tutor aceita 'd' = Dragon). Cláusulas tapTes/anthT saem das lacunas.
- V131g tema **Combo** no Conceito do deck (Trocas): lido de "combo/infinito/laço" na ideia; encaixa peça de COMBOS ou carta que desvira (Clock of Omens).
- Deck da Magda na análise (600 partidas, 3 oponentes): vitórias 14,0% → 23,8%.
- Testes: anexos/casos_131.js 14/14 (Drum, Idol, Station 12+, tema Combo); regra do mulligan do bot conferida (troca sem jogada barata, 1 terreno, 2 terrenos com 1 barata; máx 2). casos_decks 73, vilanesca 22, magda 9; teste_regras e teste_mec iguais antes e depois.

## Lote 130 (15/12, Deck) — Magda, Brazen Outlaw (áudio do Edigar)
Aplicar no local.html: `python3 -I ferramentas-deck/patch_x1_130.py local.html` (marcas V130a/V130b).
- V130a: xFiltro entende plural irregular de tipo (Dwarves→Dwarf, Elves→Elf, Wolves→Wolf, Allies→Ally). "Other Dwarves you control get +1/+0" não dava nada.
- V130b: gatilho "Whenever ... becomes tapped" (Forge Mode$ Taps) não existia. xTapsVe (no começo do xSobe) acha quem passou de desvirado pra virado (atacar, tripular, custo {T}, efeito) e chama xGatTx da carta com o gatilho. Entrar virado não dispara.
- Testes: casos_magda 9/9; mec 46, regras 77, decks 73, vilanesca 22; 604 cartas dos decks do Edigar: 0 pioraram. naofaz.json atualizado com o deck da Magda.

## Lote 129 (15/12, Deck) — decks novos do Edigar (alek/Davros, bipolar/Ramos, elfo doido/Dwynen) + aviso visual de carta incompleta
Aplicar no local.html: `python3 -I ferramentas-deck/patch_x1_129.py local.html` (reaplicável, marcas V129a e V129u).
- V129a escolha vilanesca (VillainousChoice, 12 cartas Doctor Who): o oponente escolhe numa janela (xDlgC; bot sorteia). Opção que age nele roda no cliente dele com o script reescrito (fgVilRw: Remembered/Targeted → You); opção que é sua volta por evento `vilaoR` (XVIL guarda o it). Quem encara: cada oponente, alvo, dono do alvo, defensor, maior vida (The Master), "perdeu 3+ de vida no turno" (novo `vpN` no pub). The Valeyard = 2 vezes. Hunted by The Family (RepeatEach → uma escolha por criatura alvo), Ensnared (lado `topo`), Missy (lado `cada`).
- V129b ChoosePlayer "oponente com mais vida" antes da vilanesca; V129c vpN (vida perdida no turno); V129d conta HighestLifeLostThisTurn (Davros); V129e Genesis perde = poder dos Daleks; V129f ChaosEnsues = nada (sem planos); V129g RepeatEach do Hunted; V129h Goad "it" depois de Pump com alvo (The Master, Mesmerist); V129i Crime // Punishment (criatura OU encantamento do cemitério do oponente).
- V129u: carta que ainda não funciona 100% ganha borda vermelha + etiqueta "⚠ onde" (hab. 1, gatilho, efeito, cap. 2...) no X1 (xC), na carta grande (caixa "Ainda não funciona 100%" no xZoomKw) e na lista/grade do deck (bLinhaH/bImgH1/bFoco). Fonte: `naofaz.json` (raiz) + avisos do motor na partida (xNFLog lê xLog/xAv, guarda em localStorage `ga_nf`).
- `naofaz.json` = `ferramentas-deck/gera_naofaz.py` sobre o teste carta a carta (anexos/gen.js) + `anexos/comp.js` (compila todas as partes do script, inclusive gatilhos, e lista passos `nao`). Medido em 3441 cartas (7 decks do Edigar + 60 decks Archidekt): 367 marcadas. Ao consertar carta, rodar de novo e subir o json.
- Regressão: teste_mec 46/46, teste_regras 77/77, casos_decks 73/73; teste carta a carta dos 7 decks dele: 0 pioraram, 7 melhoraram; casos da vilanesca 22/22.

## Lote 113 (09/12, PC)
- R113a: gatilho "Whenever a <Subtipo> you control deals combat damage to a player" sem a palavra creature (Ingenious Infiltrator: "a Ninja you control") não disparava; o regex do xGatCampo exigia "creature". Agora aceita subtipo e passa pro xFiltro.
- Oráculo O113: confere custo de Cycling/typecycling/Ninjutsu (xCiclo/xTCiclo/xNinja) e põe a criatura atacando sem bloqueio (xDano) pra testar gatilho de dano de combate. casos_r113.js (4 OK); sem o patch falha 1.

## Lote 110 (09/12, PC) — reports R0018/R0019
- R110a (R0018): botão Equipar mostra as variantes do eqV (Brotherhood Regalia: "Equipar {3} · lendária {1}"). O custo cobrado já era o certo ({1} em lendária), só o rótulo mostrava {3}.
- R110b (R0019): o listener do pub (estado do oponente) agora chama xFimJogo. Antes a vitória só era checada quando a sala mudava; oponente morto pelo pub não mudava a sala e a tela de vitória só aparecia ao recarregar.
- R110c (R0019): Revanche no online. xRevanche cria sala nova, grava rev/revDe na sala velha e entra; o outro recebe aviso (xRevAviso no snapshot da sala) e o mesmo botão vira "Entrar na revanche". Bot continua "Jogar de novo".
- casos_r110.js (modo partida, 10 OK); a versão 9df9e68 falha 4.

## Lote 109 (07/12, PC)
- Só testes (motor já fazia): casos_r109.js (28 OK) cobre Goblin Recruiter, Farhaven Elf, Animate Dead, Bojuka Bog (evento zonas cem→exi), Herald of the Pantheon, Sea Gate Restoration, Kami of Transience, Butcher of Malakir, Grand Abolisher, Plundering Barbarian.

## Lote 108 (07/12, PC)
- R108a: fgConta lê RememberedLKI$CardPower/Toughness vindo de Destroy com alvo + RememberLKI como Targeted$Card... (Noxious Gearhulk ganhava 0, agora ganha a resistência).
- R108b: tutor do bot não junta cartas de mesmo nome (Ranger of Eos pegava 1 de 2 Llanowar); só junta com s.dif ("different names").
- casos_r108.js (24 OK): Gray Merchant, Craterhoof, Filigree Angel, Champion of Dusk, Goblin Ringleader, Ranger of Eos, Elvish Harbinger, Noxious Gearhulk.

## Lote 107 (07/12, PC)
- Só testes + oráculo (motor já fazia): casos_r107.js (17 OK) cobre Reliquary Tower (xMaoMax), Argothian Enchantress, Foundry Inspector, Zulaport Cutthroat (evento vida para:'*'), Boar Umbra (xUmbra).
- Oráculo O107: confere "You have no maximum hand size"; "Umbra armor" vira lido.
- testa_tudo com grava: a última linha é a contagem do oraculo_ok, então o portão do commit é `grep -q "^PASSA"`, não `tail -1`.

## Lote 106 (07/12, PC)
- R106a: painland/Talisman (Shivan Reef, Talisman of X, Barbarian Ring...): pagar com a mana colorida tira 1 de vida (xDorMana + xAplica); {C} não dói.
- Oráculo: confere Toxic N, "can't be blocked", "can't block and can't be blocked", "attacks each combat if able", "doesn't untap" e a dor da painland (antes "não conferido").
- casos_r106.js (19 OK). Sonda casos_sonda_tmp.js saiu do repo.

## Lotes 103b, 104, 105 (07/12, PC)
- R103c: animação de morte contínua, sem a parada no brilho do R103a (parecia travar e depois morria rápido). 1600 ms, fica cinza e desliza pro cemitério.
- R104a: passo de desvirar lê "This artifact/creature doesn't untap during your untap step" da própria carta (xNaoDesv): Basalt/Grim Monolith, Mana Vault e Battered Golem não desviram mais sozinhos. casos_r104.js.
- R105a: Sair do fim de partida (painel e barra) tira o painel de vitória/derrota da tela (xFimTira, também no hashchange). casos_r105.js.
- testa_tudo.sh grava: o sed cortava o nome no 1º espaço (`|` virava "ou" no sed -E). O oraculo_ok.txt foi refeito com nomes inteiros (814 cartas). O lote 102 tinha gravado 700 nomes cortados e o push do 103 saiu com a checagem barrando.

## Lote 103 (07/12, PC): animação de morte mais lenta
- R103a: xVisFantasma (carta saindo do campo) 720 -> 1500 ms (sem destino 520 -> 1200), fica parada no brilho até 40% antes de voar; pulo no cemitério em 1300 ms.
- R103b: .slot.sai do replay da Análise .9s -> 1.6s. Pedido do Edigar ("muito rápido").

## Lote 102 (07/12, PC): Ertai Resurrected + Herald of the Forgotten (fecha as FALHAs dos decks)
- R102a: gatilho Charm com MinCharmNum$ 0 descrito como "choose up to one —" (antes "choose one —", não batia com o texto e caía em "trecho sem script"). Ertai Resurrected agora destrói/anula pelo script.
- R102b: fgConta lê TriggeredCardController$Valid<Zona> como Count$Valid<Zona>; fgProp lê withCycling / withTypeCycling pelo texto. Herald of the Forgotten devolve as permanentes com cycling.
- Teste: anexos/casos_r102.js. Alvo no teste vai pelo 2º argumento do T.conj (o __pick não é usado pra alvo).
- Rodada dos decks: 15 FALHAs -> 0 (linhas trocadas no oraculo_decks_saida.txt) e `grava` feito.

## Lote 101 (07/12, PC): checagem das 1565 cartas dos decks (15 FALHAs)
- R101a: conta do Forge Count$LifeOppsLostThisTurn (Vampire Socialite). O sync dos oponentes (E17) soma a vida perdida em xPerdeuOp(u,dif) -> X.__lop/X.__lopT; lido como q:'lop'. Teste: anexos/casos_r101.js (também prowess em "Double strike, prowess").
- Oráculo: efeito no oponente vai por evento pro cliente dele (mill, ven, sacr, carta/pump), agora conferido pelo evento. Prowess o motor lê pelo texto (não é kw). Fabricate/Modular/etc não cobram P/T impresso.
- base.js: T.ruins usava /ERRO/i e "Terror of the Peaks" virava aviso falso; agora \bERRO\b.
- Marcador +1/+1 fica em c.cnt (não c.mk).
- Sobram 2 lacunas do motor: Ertai Resurrected (gatilho modal "choose up to one —") e Herald of the Forgotten (TriggeredCardController$ValidGraveyard ... withCycling).

## Lote 100 (07/12, PC): oráculo lê permanentes + Savage Lands
- R100a: índice do banco (IX) não deixa linha em branco do cards.json (tipo "Card", sem texto) tapar a carta de verdade. 12 nomes assim (Savage Lands, Inferno, Blink, Drowned, Cunning...). Savage Lands estava em deck e jogava como carta em branco. Teste: anexos/casos_r100.js.
- R100b/c: linha "Flying, ward {2}" (Colossal Skyturtle) perdia o flying e o ward. xKwTx ignora a parte ward (como protection) e xInfo().ward lê ward depois de outras palavras-chave.
- Oráculo: toda permanente é conjurada e conferida linha a linha (palavras-chave, mana, entra virado, entra virado "a menos que", shockland paga 2, painland, +N/+N pras minhas criaturas, equipamento, aura no Grizzly, P/T impresso). Frases novas: exilar "X or Y", -N/-N, oponente sacrifica, moer, veneno, virar criatura, voltar terreno, tutor pra mão, "Counter target spell" (Divination do oponente na pilha), "each player sacrifices" (PARCIAL: a parte do oponente é por mensagem), "you may X", "e você ganha N". Frase exata do REG vale antes do filtro de "vago".
- Regressão: carta do oraculo_ok.txt só barra se der FALHA (PARCIAL ok); `grava` acrescenta OK e PARCIAL.
- Sabotagem: P/T +1, mana sem uma cor e ward desligado -> FALHA nas cartas afetadas.
- Rodada `testa_tudo.sh decks` tinha limite de 15 min e cortava; agora 75 min (TMAX).

## Lote 99 (07/12, PC): Class/Case/Room/Vehicle/Equipment
- Bug que o oráculo do lote 98 achou: Alchemist's Talent não criava os 2 Tesouros.
- R99a: fgEfeitos troca "this Class/Case/Room/Vehicle/Equipment/Aura/Spacecraft/Planet/Siege/Battle" pelo nome (antes só creature/permanent/artifact/enchantment/land/Saga).
- R99b: xEtbTx ("When this X enters") aceita os mesmos tipos.
- Teste: anexos/casos_r99.js (falha no 98, passa no 99) + Alchemist's Talent no oraculo_ok.txt. testa_tudo.sh: PASSA.

## Lote 98 (07/12, PC): jeito novo de testar carta (LER ferramentas-deck/COMO_TESTAR_CARTA.md)
- Site (index.html) NÃO mudou. Só ferramentas de teste em ferramentas-deck/anexos.
- **roda.mjs**: roda qualquer casos_*.js em node (PC com Chrome, Deck com Brave via CDP_PORT). `--h` página humana, `--partida` partida real contra o bot (casos_r95), `--ns lista --lote 100` lista de cartas.
- **casos_oraculo.js**: lê o texto da carta e confere o NÚMERO na mesa (compra, vida, dano, descarte, destruir/exilar/voltar, +N/+N, marcadores, fichas). Provado com o motor sabotado: compra que não compra e dano 1 a menos dão FALHA. Nas 1565 cartas dos decks: 49 OK, 1 FALHA real, 18 PARCIAL, 1497 MANUAL (permanente sem "When ... enters", X, escolha: precisam de caso à mão).
- **testa_tudo.sh**: casos.lista (7 casos, 235 OK) + oráculo nas 49 do oraculo_ok.txt + barra lote >= 98 sem casos_rNN.js. PASSA/BARRA. Rodar antes de TODO push.
- casos_r96.js atualizado em 3 linhas (o lote 97 trocou o som: Bolt toca "fogo", XSOMS virou lista, botão abre painel). Não era bug do site.
- **BUG achado, NÃO corrigido (aguarda o Edigar):** Alchemist's Talent não cria os 2 Tesouros. O fgEfeitos troca "this creature|permanent|artifact|enchantment|land" pelo nome, mas não "this Class" (e provavelmente Case, Room, Vehicle, Equipment), então o ETB não casa com o script do Forge.

## Lote 97 (05/12, Deck): sons gravados + música de fundo + volume
- **R97a** troca o bloco de som do lote 96 (do `/*R96b*/` até o listener de pointerdown) por sons gravados CC0 em `som/*.ogg` (créditos em `som/CREDITOS.txt`; Kenney, JaggedStone, artisticdude, rubberduck, Joth, RandomMind no OpenGameArt). `XSOMS` agora é evento → camadas `[arquivo|grupo, vol, velocidade, atraso]`, `XSOMF` = grupos com variações, `xSomToca`. Música `som/musica1.ogg`/`musica2.ogg` alternando (`xMusTick` a cada 1,5 s: só com X.cod no hash, aba visível e depois do 1º toque). Painel 🔊 Som (`xSomBotao`, `#x1-sompn`): Efeitos 35% e Música 20% padrão, `ga_somv`/`ga_musv`. Tirou o clique dos botões. Novos tipos: `fogo` (dano vindo de "resolveu:"), `embaralha`.
- **R97b** CSS do painel.
- Teste: ferramentas-deck/anexos/casos_r97.js com `roda_h.sh` (35 OK; inclui R0017). Partida real contra o bot: música toca, para ao sair.

## Lote 96 (05/12, Deck): report R0017 + efeitos sonoros
- **R96a** (R0017): Ultra Magnus, Tactician põe a criatura artefato da mão "tapped and attacking" com `e.campo.push` e não chamava `xEntrou` → gatilho de entrar não disparava (Verdurous Gearhulk sem os 4 marcadores). Agora `setTimeout(()=>xEntrou(c),450)` como os outros caminhos.
- **R96b-h** sons: tudo sintetizado com WebAudio (`XSOM`, `XSOMS`, `xSom(nome,atraso)`), sem arquivo. `xSomLog()` roda no onSnapshot do `X.log` (R96e) e toca pelas linhas novas de qualquer jogador (`xSomTipo`: vez/turno, terreno, conjura, entra, resolve, gatilho, ataque, bloqueio, dano/danoEu, morte, vida, marcador, compra, passa; máx 3 por leva, 1º snapshot da sala só marca o ts). Vitória/derrota no `xFimMostra` (R96g). Clique leve nos botões do #x1 (pointerdown, também destrava o AudioContext). Botão `🔊/🔇 Som` ao lado do 🐞 (R96h, `xBotao('som')` → `xSomBotao`, localStorage `ga_som='0'` = mudo). XBOT não toca.
- Teste: ferramentas-deck/anexos/casos_r96.js com `roda_h.sh` (28 OK). casos_r85 (22 OK) e casos_r94 iguais.

## Lote 94 (05/12, Deck): report R0016 + vidência
- **R94a-d** (R0016 Knockout Maneuver): passo com fonte = alvo da parte anterior (`DamageSource$ ParentTarget|Targeted` → op morde, `Fight Defined$ ParentTarget` → op luta) ganha `pt:1`; na resolução `ultA` (alvo do passo anterior, guardado antes do `const pa=`) vira a fonte. Antes usava it.k (a própria mágica, já no cemitério) e dava "quem ia lutar saiu". Vale também pra Prey Upon/Ancient Animus/Ruthless Predation pelo script do Forge.
- **R94e-i** vidência/olhar o topo/vigiar (xLista com L.n na bib): janela nova `xVidPinta` com faixas Topo e Fundo (ou Cemitério no Vigiar), ◀ ▶ e arrastar mudam a ordem do topo (1ª = em cima), ✔ Confirmar aplica tudo de uma vez (`xVidAplica`); fechar (✕/Esc) aplica o que está na tela; `xVidClick` trata os cliques antes do listener antigo. Estado em X.lst.o {topo,fundo|cem,dest,vig,mud}.
- **R94j** vidência no meio da mágica (Opt: "Scry 1. Draw a card.") agora espera a escolha e só depois roda o resto (X.lst.fim → xFazDepois), como o reordena. Antes comprava primeiro e a vidência via a carta de baixo.
- Teste: ferramentas-deck/anexos/casos_r94.js (29 OK) com `roda_h.sh` (página SEM ?bot=1, porque no bot a vidência não abre janela). casos_decks/r85/masmorra/marcadores/custos iguais antes e depois.

## Lote 93 (04/12)
- **FB1** fgEfeitos: gatilho (p.tipo==='T') com `Cost$` pagável (Discard/Sac/Return/tapXType/ExileFromGrave/Mill/PayEnergy, via fgCustoK) vira `pagaK sw:1` = "you may X. If you do". Antes o custo era ignorado e o efeito saía de graça (Furyblade, Springbloom; 318 cartas).
- **FB2** pagaK guarda a 1ª carta paga em it.sc (xTc), então "equal to that creature's power" (Sacrificed$CardPower) funciona (Ruthless Technomancer).
- gacel/fumaca2.mjs aceita FCAMPO="A|B" (WSLENV=FCAMPO) pra montar minha mesa.

## Lotes 89/90 (04/12)
- **SG1** Sieges: modo Khans/Dragons escolhido na entrada (c.modoE); `xNormC(c)` lê só o modo escolhido (sem escolha = 1º modo). Use xNormC no lugar de xNorm(xInfo(c).tx,c.n).
- Impulso: "exile the top card of your library. Until end of turn, you may play that card" virou exiJoga (antes só "top N cards").
- "Whenever a creature you control leaves the battlefield" dispara na morte (exílio/bounce não).
- **MM2** xEtbRep: "Each other creature you control [of the chosen type] enters with an additional +1/+1 counter" (Metallic Mimic, tipoE).
- **PR1** Prepared: c.prepd; "enters prepared"; ops prepS/prepA/prepT; menu da criatura 'prepc' conjura cópia da 2ª face (cp.prepCp some ao resolver) e desprepara.
- Falta: Citadel Siege Dragons (início de combate do turno do oponente).

## REGRA NOVA DE TESTE (04/12): "funciona" só depois de jogar a carta de verdade
Cobertura (29119) só prova que o leitor entendeu o script, não que a carta faz o certo. mec/tL1 montam op na mão e não passam pela tela.
- `gacel/fumaca.mjs "A|B"`: põe a carta na mão, paga, escolhe alvo, resolve e mostra a diferença na mesa (eu e bot, bot lido no iframe). Ler o efeito contra o texto da carta antes de dizer que ficou certo.
- `gacel/reg_cartas.txt`: toda carta corrigida em lote/report entra aqui. `gacel_lote` roda a lista toda e BARRA em NADA / NAO ENTROU / TRAVOU / ERRO.
- Limite: permanente com gatilho de manutenção/ataque/morte aparece só como ENTROU; o gatilho tem que ter teste próprio no mec.
- Bug achado na 1ª rodada: Sun Titan devolve instantâneo (Sudden Shock) do cemitério pro campo; só pode permanente MV<=3.

# ⚠ NOVO (03/12): patch_x1_81.py (retorno do report pro jogador); aplique DEPOIS do 80
- **MX1.** Report leva token tk (guardado em localStorage ga_rep_meus).
- **MX2.** xRepChecaR consulta GA_REP_URL?a=meus&t=... ao abrir e a cada 10 min; status vendo/corrigido/sem_problema vira aviso (xRepAviso) com a resposta. Marcar: ~/grimorio_reports/reports.sh status R000N corrigido "explicação".

# ⚠ NOVO (03/12): patch_x1_80.py (report R0004 do Felipe); aplique DEPOIS do 79
- **MW1.** Partida acabou (só 1 vivo) = botão passar turno bloqueado com aviso.
- **MW2.** pagaK entra no achatamento MU4 do xPedeAlvos (alvo do "when you do" é pedido na hora; Inti dava "o alvo saiu").
- **MW3.** Stangg, Echo Warrior: op stanggT cria Stangg Twin 3/4 virado e atacando + cópia de cada Aura/Equipamento nele, tudo com sacF.
- **MW4.** Bot: alvo de efeito bom prefere o comandante (+6 no val).

# ⚠ NOVO (03/12): patch_x1_79.py (Seek que põe a carta achada no campo + X dinâmico no filtro do Seek); aplique DEPOIS do 78
- **MV1.** Seek RememberFound + ChangeZone Hand→Battlefield Defined$ Remembered vira um seek direto pro campo (Worldweave, Spirited Simulacrum, Cabaretti Revels, Routeway Moose, Wildgrove Summoner).
- **MV2.** Executor do seek: s.cp põe no campo (virada com s.tap) e chama xEntrou.
- **MV3.** X dinâmico no filtro do Seek (cmcEQX etc.) vira § + xv e é resolvido com rv() na hora (Cabaretti, Artillery Enthusiast).

# ⚠ NOVO (03/12): patch_x1_78.py (vida menor/maior, jogador inicial, veneno do controlador do alvo, alvo dentro de condição); aplique DEPOIS do 77
- **MU1.** PlayerCount(Opponents|Players)$(Lowest|Highest)LifeTotal (Ruthless Cullblade, Blood Baron, Vampire Lacerator).
- **MU2.** Count$StartingPlayer.A.B: sorteio grava sala.ini0 (Smites, Desert Cenote, Captivating Crossroads).
- **MU3.** TargetedController$Counters.Poison (Corrupted Resolve, Anoint with Affliction, Bring the Ending).
- **MU4/MU5.** Alvo dentro de "se" agora é pedido ao conjurar; condição falsa guarda o alvo pro passo seguinte.
- **MU6-MU8.** Counter "Defined Targeted" em ramo; Branch anula/anula-a-menos-que-pague vira um anula só com pz condicional.
- **MU9.** Passo com ConditionDefined Targeted dentro de Defined Targeted usa o mesmo alvo.

# ⚠ NOVO (03/12): patch_x1_75.py (marcador +0/+1 no P/T; custo adicional de mágica com descarte X / exílio do cemitério); aplique DEPOIS do 74
- **MR1.** xPT soma marcadores de P/T fora +1/+1 e -1/-1 guardados em c.mk (p0p1, p1p0, m0m1...): Necropolis com 6 +0/+1 vira 0/7.
- **MR2.** Mágica "discard X cards" pergunta X (máx = mão), descarta e soma a carta descartada em it.sc (Nahiri's Wrath).
- **MR3.** Mágica "exile a [tipo] card from your graveyard" paga o exílio e guarda a carta em it.sc (Corpse Explosion, Draconic Intervention).

# ⚠ NOVO (03/12): patch_x1_74.py (carta paga no custo de descarte/exílio); aplique DEPOIS do 73
- **MQ1-MQ4.** Discarded$/Exiled$Card(Power|Toughness|ManaCost) leem a carta paga (c.__sc → it.sc, igual Sacrificed$); custo Discard<1/Random> descarta aleatório (Mercurial Chemister, Pyromancy, Necropolis, Dread Defiler). Só habilidade ativada; mágica (Nahiri's Wrath, Corpse Explosion) ainda não.

# ⚠ NOVO (03/12): patch_x1_73.py (terrenos de qualquer cor); aplique DEPOIS do 72
- **MP1.** xManaC: terreno cujo dono controla "Lands you control have {T}: Add one mana of any color" soma WUBRG (Chromatic Lantern, Joiner Adept).

# ⚠ NOVO (03/12): patch_x1_72.py (gatilho "ataca sozinha"); aplique DEPOIS do 71
- **MO2.** No xAtkOk, com 1 atacante só: "Whenever this creature [or a commander you control] / a [tipo] [or tipo] creature you control / equipped creature attacks alone, ..." (Ironsoul Enforcer, Grunn, Samurai/Warrior, Sigil of Valor). 56 cartas.

# ⚠ NOVO (03/12): patch_x1_71.py (gatilho "quando você ataca"); aplique DEPOIS do 70
- **MO1.** No xAtkOk, 1x por ataque: "Whenever you attack, ..." e "Whenever one or more [other] [tipo] creatures you control attack, ..." (Alibou, Ancient Witness, Aloy, Tactical Officer). Antes nenhum disparava.

# ⚠ NOVO (03/12): patch_x1_70.py (ficha pro jogador alvo); aplique DEPOIS do 69
- **MN1.** Token `TokenOwner$ Targeted` sem alvo próprio ou com ValidTgts Opponent/Player: dq `alvo` (Phelddagrif, Ox Drover, Mogg Infestation).

# ⚠ NOVO (03/12): patch_x1_69.py (Incubar); aplique DEPOIS do 68
- **MM1-MM4.** Incubate: op `incubar` cria ficha Incubadora (artefato, cnt = marcadores +1/+1, Times vezes); botão `incub` paga {2} e vira Phyrexiano 0/0 artefato criatura (Glistening Dawn, Brimaz Blight, Infected Defector).

# ⚠ NOVO (03/12): patch_x1_68.py (permanente pro topo do grimório); aplique DEPOIS do 67
- **ML1-ML2.** ChangeZone Battlefield -> Library sem Defined = a própria (Fencer Clique, op `topoSi`); Hidden `Creature.YouCtrl` pro topo: op `topoEsc` (Nulltread Gargantuan).

# ⚠ NOVO (03/12): patch_x1_67.py (lampejo pra próxima do tipo escolhido); aplique DEPOIS do 66
- **MK1-MK2.** CastWithFlash `Card.ChosenType`: op `lampejoT` (flV = tipoE da fonte, flU=1) (Progenitor's Icon).

# ⚠ NOVO (03/12): patch_x1_66.py (jogador com mais vida não bloqueia); aplique DEPOIS do 65
- **MJ1-MJ3.** ChoosePlayer `Player.withMostLife` + Effect CantBlockBy `Creature.RememberedPlayerCtrl`: op `kt` unblockable com `mv` (só vale se algum oponente tem vida >= a sua) (The Black Gate).

# ⚠ NOVO (03/12): patch_x1_65.py (contar oponentes que compraram); aplique DEPOIS do 64
- **MI1.** Contagem `PlayerCountOpponents$HasPropertyIsRememberedOrController` = oponentes vivos (Cut a Deal).

# ⚠ NOVO (03/12): patch_x1_64.py (Comida que se repete exilando 3 do cemitério); aplique DEPOIS do 63
- **MH1-MH2.** Token Comida + StoreSVar + Repeat com `UnlessCost$ ExileFromGrave<3/Card>`: op `frugi` (cadeia pulada via ctx.pula; jogador marca 3 por rodada, bot até 3 repetições) (Insatiable Frugivore).

# ⚠ NOVO (03/12): patch_x1_63.py (criatura do cemitério do oponente pro seu campo); aplique DEPOIS do 62
- **MG1-MG2.** ChangeZone Graveyard -> Battlefield GainControl `Creature.OppOwn/OppCtrl`: op `roubaCem` (escolha via xMarca, bot pega a de maior MV), lembra pros subs (Puppeteer Clique, Sepulchral Primordial).

# ⚠ NOVO (03/12): patch_x1_62.py (trocar vida com resistência, próxima feitiçaria com lampejo); aplique DEPOIS do 61
- **MF1-MF2.** ExchangeLifeVariant `Mode$ Toughness`: op `trocaVT` (você ou oponente alvo), resistência ajustada via `pT`, vida do oponente via `vidaFixa` (Tree of Redemption/Perdition).
- **MF3-MF6.** CastWithFlash com ValidCard de tipo: lampejo com `flV` (tipo) e `flU` (só a próxima, limpa no xCastou) (Quicken).

# ⚠ NOVO (03/12): patch_x1_61.py (exilar a encantada, só Espírito bloqueia); aplique DEPOIS do 60
- **ME1-ME2.** ChangeZone Battlefield -> Exile `Defined$ Enchanted`: op `exiAnx` exila o hospedeiro da aura (Redemption Arc).
- **ME3-ME4.** CantBlockBy `ValidBlocker$ Creature.nonSpirit` no alvo: kt `soEsp`, xBlqErr só deixa Espírito bloquear (Departed Deckhand).

# ⚠ NOVO (03/12): patch_x1_60.py (mágica ou permanente pra posição do grimório, revelar mão do alvo); aplique DEPOIS do 59
- **MD1-MD3.** ChangeZone Battlefield,Stack -> Library com LibraryPosition: op `pBibSP` (mágica da pilha via aoZona com `pos`, permanente via pBib) (Commit).
- **MD4.** RevealHand sem Look, Defined Targeted + alvo jogador/oponente vira `verMao` (Kitesail Freebooter).

# ⚠ NOVO (03/12): patch_x1_59.py (sem voar não bloqueia, não pode ser bloqueada por nome); aplique DEPOIS do 58
- **MC1-MC4.** Effect Continuous `Creature.withoutFlying` + "can't block": op `nbVoo` marca o turno em todos (`e.nbV`), xBlqErr recusa quem não voa (Sundering Eruption).
- **MC5-MC6.** CantBlockBy `Creature.named<Nome>`: pumpTodos unblockable com filtro `nm` só nas suas com esse nome (Leitmotif Composer).

# ⚠ NOVO (03/12): patch_x1_58.py (ficha pra você e o oponente alvo, mágica pro fundo do grimório); aplique DEPOIS do 57
- **MB1.** Token `TokenOwner$ TargetedAndYou`: ficha pra você + ficha pro alvo (Bloodroot Apothecary).
- **MB2-MB3.** ChangeZone Stack -> Library `LibraryPosition$ -1`: op `embSelf` com `fundo:1`, vai pro fundo sem embaralhar (Ever After).

# ⚠ NOVO (03/12): patch_x1_57.py (não pode atacar / atacar nem bloquear); aplique DEPOIS do 56
- **MA1.** FGKW: `natkb` ("can't attack or block") e `natk` ("can't attack"), com e sem HIDDEN (Endbringer).
- **MA2-MA3.** Ataque recusa natkb/natk; bloqueio recusa natkb.

# ⚠ NOVO (03/12): patch_x1_56.py (Bargained, cada oponente descarta, ficha Kobolds); aplique DEPOIS do 55
- **L1.** `Count$Bargained.A.B` no fgConta2 (Farsight Ritual: a conta sai, mas a carta ainda cai no aviso; falta achar onde).
- **L2-L3.** Discard `Player.Opponent`/`Opponent` sem alvo: op `descOps` manda `descOp` pra todos ('*'), Random ou escolhido (Skull Rend).
- **KK4.** FGTK2 `kobolds_of_kher_keep` 0/1 vermelha (Kher Keep). Marca KK4 porque /*L4*/ já existia no arquivo.

# ⚠ NOVO (03/12): patch_x1_55.py (marcador de habilidade em alvo e em todas as suas); aplique DEPOIS do 54
- **K1-K3.** PutCounter com tipo de palavra-chave (Flying, Menace, Hexproof...) em alvo: op `kwCnt` via `xNoAlvo`/`xEfCarta`, grava em `c.kwC` (Butch DeLoria, Double Jump, Slippery Bogbonder).
- **K4-K5.** PutCounterAll de palavra-chave nas suas criaturas filtradas: op `kwTodos` (Song of Eärendil cap 3).

# ⚠ NOVO (03/12): patch_x1_53.py (conjurada da mão, Kroxa, compra+vida, palavra no seu turno, Mapa, marcador alvo, mesmo nome destrói); aplique DEPOIS do 52
- **BH.** `Card.wasCastFromYourHand` (Transpose) e `ConditionNotPresent Card.Self+escaped` (Kroxa: sacrifica se não escapou).
- **BI.** Draw `Player` + GainLife `RememberedController`: todos compram e ganham vida (Kwain).
- **BJ.** Animate com estática "no seu turno tem <palavra>": dois `se` pela vez (Restless Spire).
- **BK.** Ficha Mapa: botão {1},{T}, sacrifica, criatura sua explora (`explora` com `fixT`), velocidade de feitiço (Get Lost, Spyglass Siren).
- **BL.** PutCounter de outro tipo em alvo: op `mkA` via `xNoAlvo`/`xEfCarta` (Coretapper).
- **BM.** `mataNome`: destrói o alvo e tudo com o mesmo nome (Maelstrom Pulse).

# ⚠ NOVO (03/12): patch_x1_52.py (lealdade lembrada, flashback dado, compras, defensor ataca, mesmo nome); aplique DEPOIS do 51
- **BA.** PutCounter `P1P1,LOYALTY` na carta lembrada: planeswalker ganha lealdade (Elspeth Conquers Death cap 3).
- **BB.** Pump `KW$ Flashback` no cemitério = op `fbDa`, `c.fbG=turno`, `xFlash` devolve o custo de mana (Snapcaster Mage).
- **BC.** `fgQuemJ` entende escolhido (`esc` = `it.jogE`); Draw "escolhido + você" (Intellectual Offering) e `compraP` "cada jogador com criatura de poder N+" (Shatter the Sky).
- **BD.** `trocaMao`: descartar a mão e comprar N opcional; oponentes recusam (Snort).
- **BE.** CanAttackDefender neste turno: `efT` com `eot` (Wakestone Gargoyle) ou `c.cad=turno` no alvo (Assault Formation).
- **BF.** `dobraX`: dobra o poder X vezes (Exponential Growth). **BG.** `mesmoNome` (Echoing Return, Legions to Ashes).

# ⚠ NOVO (03/12): patch_x1_51.py (RepeatEach de oponentes, Play do cemitério, efeito até seu próximo turno); aplique DEPOIS do 50
- **AA.** RepeatEach de oponentes + ChooseCard maior poder/VM + sacrifica ou volta pra mão: `sacr` com `pv` (só quem perdeu vida no turno, `e.pvT` marcado no `xSobe`), `dec` (um décimo arredondado pra cima) e `mao` (Papalymo Totolymo, Summon: Valefor, Legate Lanius).
- **AB.** Play do próprio cemitério com qualquer tipo + `cmcLE/LT/EQ`; sem `ReplaceGraveyard` não exila (Goblin Dark-Dwellers, Horde of Notions).
- **AC.** Oferta tentadora (`RepeatOptionalForEachPlayer`): oponentes recusam, o bônus "pra cada um que aceitar" fica 0 (Tempt with Vengeance, Tempt with Bunnies). Humano no multi também conta como recusa por enquanto.
- **AD.** Effect `UntilYourNextTurn` só com estáticas de regra (RaiseCost, ReduceCost, MustAttack, CantAttackUnless, CantAttack, CantBlock, CantBeCast, CantBeActivated, CantTarget) vira objeto em `e.efT` (`fgEfs()`), lido por `fgEst` e `fgReduz`; o dono limpa no `xSobe` quando chega o turno dele (Kardur, The Akroan War cap 2, Elspeth Conquers Death cap 2, Summon: Yojimbo).
- **AE/AF.** EachDamage só das viradas (Akroan cap 3); GainControl `LoseControl$ LeavesPlay` sozinho aceito (Akroan cap 1).
- Falta: Elspeth cap 3 (P1P1,LOYALTY), Horus Heresy cap 3, Opportunistic Dragon (Animate tira habilidades).

# ⚠ NOVO (03/12): patch_x1_46.py (X em habilidade ativada + custos); aplique DEPOIS do 45
- **U1.** `xAtiva`: habilidade com `{X}` (ou custo extra com X) pergunta o X (`fgXHab`, bot pega o maior que paga), paga X de mana e põe `x` no item da pilha. Antes pagava X=0.
- **U2.** Custos `tapXType<X/Tipo>`, `ExileFromGrave<X/Tipo>`, `RemoveAnyCounter<N/Any/Tipo>` (`rmAny`), `PutCardToLibFromBattlefield<1/-1/CARDNAME>` (`fundoS`).
- OK: Power Conduit, O'aka, Tekuthal, Timestream Navigator; Necron Overlord, Secluded Starforge, Necropolis Fiend testados à mão (gen dá VAZIO por falta de artefato/cemitério na mesa dele).

# ⚠ NOVO (03/12): patch_x1_45.py (condições de ativação + contas + redução de custo); aplique DEPOIS do 44
- **T1.** `Activation$` Metalcraft/Hellbent/Delirium/Bargain nas habilidades via `fgCondX`.
- **T2.** `PlayerCountOpponents$HighestValid <spec>` e `HighestCounters.Poison/RAD` (Tectonic Edge, Weathered Wayfarer, The Seedcore).
- **T3.** `Count$PromisedGift.A.B`, `Count$MostCardName`, `Count$Valid<Zona>,<Zona>`, `PlayerCountPlayers$Counters.ALL`.
- **T4.** Redução com vida ganha no turno (`fgHora` vgt), `Condition$` e `HighestCardsInGraveyard/Hand` (Mortality Spear, Into the Story, Drag to the Roots).
- **T5.** Redução com `ValidTarget`: vale se existe alvo que cumpre e trava o 1º alvo nele (`X.__rdVT`) (Bitter Downfall, Savage Stomp).

# ⚠ NOVO (03/12): patch_x1_44.py (custos de habilidade + kicker pelo script + texto reescrito); aplique DEPOIS do 43
- **S1.** `fgCusto`: híbrido sem barra (`WU`, `RW`, `GU`) = `{W/U}`; `XMin1` = `{X}`.
- **S2.** Custos `Return<1/CARDNAME>`, `Return<N/Tipo>`, `ExileFromGrave<N/Tipo>`, `Exile<N/Tipo>` (ex `volS`, `volt`, `exG`, `exP`), bot escolhe o pior.
- **S3.** `xEfeitos` com `nf=1` (texto reescrito por kicker/presente/bargain/spree/overload) não avisa "trecho sem script".
- **S4.** `fgHabs`: o corte do custo no texto não passa de `(` nem aspas (Reckless Lackey/Kitchen viravam "Add one mana...").
- **S5.** Kicker pago com script que lê `Kicked`: resolve pelo script (`kF`), sem `xKick` (Rite of Replication, Colossal Growth, Galadriel's Dismissal, Orim's Chant).
- Falta: Perch Protection (presente não prometido ainda avisa).

# ⚠ NOVO (03/12): patch_x1_43.py (Syphon Mind + radiação do Fallout); aplique DEPOIS do 42
- **R1.** Discard `Defined$ Player.Other`/Opponent + `RememberDiscarded` → `descOp` com `rm:1`: espera os descartes e o Draw `Remembered$Amount` conta.
- **R2.** Radiação: api `Radiation` → op `rad` (eu/alvo/ops/todos), `e.rad` salvo no pub, carregado e no painel do jogador. `xRadFase()` no começo da 1ª fase principal (1450 ms, antes dos gatilhos de fase principal): moe N, cada não-terreno = -1 vida e -1 marcador. Conta `PlayerCount(Players|Opponents|PropertyYou)$Counters.RAD`.
- Falta: filtro `milledThisTurn` (The Master, Transcendent).

# ⚠ NOVO (03/12): patch_x1_42.py (Liquimetal Torque, Arch of Orazca, Tear Asunder, Currency Converter); aplique DEPOIS do 41
- **Q1.** Animate só com `Types$ Artifact` → op `anima` com `art:1` (`c.ani.art`, some no fim do turno); `fgProp` Artifact enxerga.
- **Q2.** `Activation$ Blessing` = `xBless()`.
- **Q3.** Texto de kicker reescrito pelo `xKick` (começa com "Kicker ...") não avisa mais "trecho sem script" (o leitor de texto já faz certo).
- **Q4.** `xDescartou`: gatilho "Whenever you discard a card" leva a carta (`tc.tk`), Currency Converter exila do cemitério.
- Testei usar o script quando ele lê `Kicked` em vez do `xKick`: quebra Tear Asunder/Burst Lightning (o texto sem a linha Kicker não casa com o script). Rite of Replication segue pendente.

# ⚠ NOVO (03/12): patch_x1_41.py (All Is Dust, Torrential Gearhulk); aplique DEPOIS do patch_x1_40.py
- **O1.** `SacrificeAll` sem dono (All Is Dust): op novo `sacT`, eu sacrifico pelo filtro e mando `ev sacT` (oponente faz o mesmo no handler junto do `mataV`).
- **O2.** Torrential Gearhulk: `ValidTgts$ Instant.YouCtrl` agora casa com o `cemJoga` (tira o `.YouCtrl`/`.YouOwn`, respeita Optional).

# ⚠ NOVO (03/12): patch_x1_40.py — começo da LACUNAS.md (Idol of Oblivion, War Room, Mosswort Bridge, Windbrisk Heights); aplique DEPOIS do patch_x1_39.py

**De:** Claude do PC (Edigar pediu "continue de onde ele parou"). Já está no index.html; patch só pro local.html:

```
python3 -I patch_x1_40.py ~/grimorio_mtg/arena/local.html
```

- **N1.** `fgCond` recusava conta da hora (`{q:'entT'|'cmpT'|'dscT'}`) em `CheckSVar`/`ConditionCheckSVar` = "condição de ativação ainda não lida". Novo `fgHora()` resolve na hora. Idol of Oblivion (5 decks na LACUNAS) ok.
- **N2.** Custo `PayLife<X>` (War Room, 4 decks): `fgCusto` aceita SVar, `fgNV()` resolve na checagem (`fgPodeHab`) e no pagamento (`fgPagaEx`).
- **N3.** Conta `Count$ColorsColorIdentity` (`fgCI()`: cores do custo+texto das cartas com `c.cmd`).
- **N4.** Filtro `tokenCreated` = `c.tok`.
- Teste: gen.js do Deck rodado no PC (Chrome CDP) nas duas: OK. tL1 0 falhas, mec 76 ok.
- **N5.** Hideaway (Mosswort Bridge, Windbrisk Heights): com a condição não cumprida o `jogaHide` não era gerado e caía em "ainda não faz". Agora sai `jogaHide` com `nc:1` (registra "condição não cumprida").
- ~~Queda da cobertura pra 1372/1378~~: era só o MEU medidor (`cob.mjs` roda o fg.js isolado e não tinha a `xTipoA` do patch_x1_38). Corrigido no medidor, de volta a 28668 e 1378/1378. No jogo as 6 cartas estavam OK.
- Visto e não mexido: Tear Asunder dá o aviso "trecho sem script, lido pelo texto" só no kicker, mas exila certo.

---

# ⚠ NOVO (02/12, 8º lote): patch_x1_39.py — erro de programa do emblema "quando morrer neste turno" + teste em 3097 cartas da internet; aplique DEPOIS do patch_x1_38.py

**De:** Claude do Steam Deck, a pedido do Edigar ("pega novos decks na net pra testar; se alguém importar um deck com carta que não está na nossa memória, não quero que o efeito ou o jogo bugue"). Teste genérico `ferramentas-deck/anexos/gen.js` + `gen.sh` nos 60 decks Commander públicos mais vistos do Archidekt: **3097 cartas, 0 travam, 2 erros de programa (corrigidos aqui), 316 com "⚠ ainda não faz"** — lista completa ordenada por quantos decks usam a carta em `ferramentas-deck/LACUNAS.md`. Carta fora do banco e carta sem script do Forge: não travam. teste_mec 46/46, teste_regras 77/77, casos dos decks do Edigar 73/73.

```
python3 -I patch_x1_39.py ~/grimorio_mtg/arena/local.html
```

- **M1 (bug).** O op `emblema` guardava `st:s.st||[]`, e o "When that creature dies this turn, return it..." (Cryptek, Together Forever) manda `st:{}`. O `xPT` faz `for(const z of em.st||[])` e quebrava com "object is not iterable" pra **toda** carta da mesa até o emblema acabar (o `xVarre` também). Agora o emblema só guarda lista e o `xPT` ignora `st` que não for lista.
- **Visto e não mexido:** o Cryptek deixa escolher ele mesmo em "Choose **another** target artifact creature" (o `ChooseCard` não passa o `src` pro `Other`).

---

# ⚠ NOVO (02/12, 7º lote): patch_x1_38.py — auras/equipamentos/sagas que davam habilidade ou gatilho; aplique DEPOIS do patch_x1_37.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar ("sempre que peço pra testar os decks você diz que está tudo ok, mas jogando acho um monte de erro: auras não funcionando, sagas também; resolva o jeito que você testa"). Achado por um teste novo, **efeito por carta**: cada aura, equipamento e saga dos 4 decks dele jogada frase por frase numa mesa (equipar pagando, conjurar, atacar, bloquear, morrer, virar o turno, capítulos da saga), conferindo o estado depois e contando como falha qualquer "⚠ / o jogo ainda não faz". Antes: 51 OK, 21 falhas (14 do motor). Depois: 73/73. teste_mec 46/46, teste_regras 77/77, Reaver Cleaver 10/10, 20 cartas de gatilho dado 17/20 (as 3 que faltam fazem efeito que o motor não tem). Ferramentas em `~/mtga-efeitos/ferramentas/anexos` no Deck (base.js, casos_decks.js, roda.sh, difer.js).

```
python3 -I patch_x1_37.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_38.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **L1 (bug grande).** `xGanStA` só aceitava a estática `Continuous` com `AddAbility` se ela não tivesse nenhum outro campo: `AddSVar` (Burning Anger), `SetPower`/`AddTrigger` (Withercrown), `AddType`... faziam o `fgEst` descartar calado. Agora aceita esses campos, e `AddTrigger` também vira gatilho da criatura: `ani.gan.T` = as linhas do trigger, o texto (TriggerDescription, `ORIGINALHOST` = nome de quem dá) entra no `xInfo` da criatura e o `fgEfeitos` acha o script pelo `FGG` com a criatura como fonte. `gan.src` = quem deu.
- **L2.** "Whenever this creature deals combat damage, ..." (sem "to a player") dispara com qualquer dano de combate (Ceremonial Knife). Gatilho dado não repete: se a criatura já recebeu o gatilho pelo L1 (`gan.src`), a leitura pelo texto do anexo pula; senão compara o texto sem pontuação nem lembrete.
- **L3 (bug).** `Equip legendary creature {1}` + `Equip {3}` (Brotherhood Regalia): o `xInfo.eq` pegava o primeiro, então qualquer criatura equipava por {1}. Agora `o.eq` = o "Equip {N}" puro e `o.eqV` = variantes por tipo; o `xEquipa` escolhe o custo depois do alvo (`xFiltro`).
- **L4.** Ward dado por anexo ("Equipped creature has ward {2}"): `xWardI(c)` no `xWard`.
- **L5.** Venenoso N (da carta ou dado por aura, Snake Cult Initiation) entra no `tox` do combate.
- **L6.** "has base power N" / "base power and toughness N/M" dado por anexo (Withercrown) no `xPT` (`xBaseA`).
- **L7 (bug).** Gatilho com custo `Draw<N/You>` (Mask of Memory: "you may draw two cards. If you do, discard a card") só descartava. Agora vem `{op:'compra',opq:1}` antes, e o resto leva `seOpq`: se recusar comprar, não descarta (`X.__naoOpq`).
- **L8.** Trigger com `TriggerDescription ... ABILITY` + `Charm` (Pip-Boy 3000) não achava o script (caía no texto). Agora a descrição monta "choose one —" + as escolhas.
- **L9 (bug).** Habilidade ganha por `Animate` (Urza's Saga cap. II, `Abilities$ ABToken`) ao ser ativada resolvia como o capítulo ("ganhou ...") e não criava o Construct. As habilidades citadas em `Abilities$` viram partes (`sub:1`) no `fgPartes`; parte `sub` contida numa parte normal que também bate é descartada.
- **L10 (bug).** Filtro `ManaCost0`/`ManaCost1` não existia: o cap. III da Urza's Saga nunca achava artefato.
- **L11.** Criatura que morreu no combate ainda dispara o gatilho de dano de combate (texto e anexos lidos antes das mortes: `a.txS`, `a.anxS`).
- **L12 (bug do bot).** `xMarca` no bot devolvia todos os modos "bons" num "choose one" (Pip-Boy fazia 2 modos): agora no máximo `mx`.
- **Efeito colateral do L1 (conferido com teste comparativo antigo × novo em 80 cartas que dão gatilho a grupo):** 44 mudaram, todas pra melhor (Tabernacle, Pendrell Mists, Kataki, Energy Flux, Plague Sliver, Juzam Master, Vile Consumption, Tempered/Thorncaster/Capricious Sliver passaram a disparar); nenhum gatilho repetido. Grothama e Endless Whispers agora mostram "⚠ o jogo ainda não faz" (antes ficavam caladas).
- **L13.** Tipo dado por anexo ("is an Assassin in addition to its other types") vale no `fgTem` (`xTipoA`).

---

# ⚠ NOVO (02/12, 6º lote): patch_x1_37.py — gatilho de dano de combate dado por equipamento/aura (The Reaver Cleaver e mais 15); aplique DEPOIS do patch_x1_36.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar (print da The Reaver Cleaver: "essa carta não está funcionando"). Seções K1-K7. Testado na mesa do motor: Reaver Cleaver 10/10 casos (3/3 atropelar, 3 Tesouros no jogador, 3 no planeswalker, 1 com atropelar passando o bloqueio, nada sem equipar), 20 cartas do mesmo padrão em combate (16 funcionam, 4 têm efeito que o motor ainda não faz), teste_mec 46/46, teste_regras 77/77.

```
python3 -I patch_x1_36.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_37.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **K1 (bug).** `Equipped creature gets +1/+1 and has trample and "Whenever..."` não dava atropelar: a regex `km` do `xInfo` parava só em `.`, fim de linha, ` as long` ou ` and is/can`. Agora para também em ` and "`.
- **K2.** Dano de combate em planeswalker fica anotado no atacante (`a.hpw`) dentro do `bate`.
- **K3 (bug).** Gatilho entre aspas dado por equipamento/aura (`Equipped/Enchanted creature has "Whenever this creature deals combat damage to a player[ or planeswalker], ..."`) nunca disparava. Agora o `xDano` procura em toda carta com `q.an===a.c.k` e chama `xGatTx(a.c, ...)` com `{dano, td, tk, tku}`. O gatilho da própria criatura também aceita "to a player or planeswalker".
- **K6.** O script do Forge do equipamento (`S: ... AddTrigger$ Nome`) vira uma entrada em `FGG` (`gt|<nome>`) com `T` = as linhas do trigger: o `fgEfeitos` acha o script com a criatura como fonte (`TriggerCount$DamageAmount` = "that many", `TriggeredSourceLKICopy` = a criatura). Power Fist, Mark of Sakiko e Reaver Cleaver dependem disso.
- **K7 (bug).** Com mais de uma entrada em `FGG`, o `fgEfeitos` pegava a primeira que contivesse o texto: "draw a card" do Combat Research resolvia como "draw a card, then discard a card" do Assassin Gauntlet. Agora as entradas são ordenadas pela mais específica.
- **K4.** `rotulo()`: equipamento/aura que dá poder (`m.eqB`, que o simulador já usa) deixa de aparecer como "Parada — o efeito não entra na conta".
- **K5.** A tradução do painel tenta de novo uma vez (1,5 s) antes de mostrar "Não deu pra traduzir agora".
- Ainda não fazem: Lost in Memories (dar flashback), Trickster's Talisman (cópia ficha da criatura), Catlike Curiosity (sem linha certa no banco).

---

# ⚠ NOVO (03/12, 5º lote): patch_x1_36.py — deck Ivora: saga, marcadores, Soulcleaver, mulligan e avisos do navegador; aplique DEPOIS do patch_x1_35.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar ("grimório Ivora: a saga não funciona", "pra cada bicho morto ganha um contador e nenhum lugar marca", "as logos ocupam muito espaço, troque por emoji", "o site mostra aviso do navegador quando clico pra mulligar"). Seções J1-J9. Testado numa partida contra o bot com o deck Ivora (clique de mouse de verdade), mesa das 75 cartas do deck (75 ok), teste_mec 46/46, teste_regras 77/77. **Precisa do `jsdlg.py` na mesma pasta** (o J5 usa ele pra achar as chamadas).

```
python3 -I patch_x1_35.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_36.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **J1 (bug).** A conta `Count$CardCounters.LORE` lia `c.mk.lore`, mas a saga guarda em `c.lore`: Ifrit, Warden of Inferno (verso do Clive) nunca voltava como Clive no capítulo III e era sacrificada.
- **J2.** `c.lore` agora some no `xReset` (saiu do campo, perde o marcador de história).
- **J3.** A saga só é sacrificada depois que o gatilho do último capítulo sai da pilha (antes eram 4 s fixos: se o oponente demorasse pra passar, ela saía antes de resolver).
- **J4 (bug).** "Whenever another artifact or creature is put into a graveyard from the battlefield" (Tarrian's Soulcleaver e afins) não disparava nunca: o `xGatCampo` só tinha o texto "dies". Agora dispara no `xMorre` (seu) e no evento do oponente; artefato que não é criatura manda evento novo `cemCampo` (`{n,tok,k}`), tratado junto com o `morreu`.
- **J5.** Os `confirm()`/`prompt()` do navegador viram janela do grimório (`xDlgC`/`xDlgP`, `<dialog id="g-dlg">`, fila uma por vez, "OK = X · Cancelar = Y" vira o texto dos botões). 75 chamadas trocadas por `(xDlgN()?confirm(...):await xDlgC(...))`: o bot (`XBOT`) continua no caminho síncrono antigo. 10 funções viraram `async` (xBotao, xEntrou, xEtbRep, xExtort, ymBotao, ymFaz, buClique, bSorteClique, bAplicaFaixa, ygImporta) e mais 8 arrows de clique/timer; ninguém usa o retorno delas. Depois da resposta roda `xSobe();xTudo()`. **Ficaram nativos (31)** os que estão no meio da resolução síncrona: `xFaz0`, `xPagaOu`, `xSai`, `xDraga`, `xEvAplica`, `fgEstSemB` e um filtro. Ideia pra eles: pausar o passo e continuar com `xFazDepois`.
- **J6 (bug antigo).** Depois do mulligan ninguém pedia as cartas pro fundo (o jogador ficava com 7 e comprava 8; só o bot fazia). Agora, quando o jogo começa, abre o `xMarca` pra escolher `mull` (ou `mull-1` na mesa de 3+) cartas pro fundo. Botões do aviso do mulligan: "Fazer mulligan" / "Manter a mão".
- **J9 (bug da print do Edigar).** No painel da carta grande (`#x1-zoom .x1-kwl`), os símbolos `{1}`/`{T}` da explicação herdavam `#x1-zoom img{height:min(88vh,680px)}` e ficavam com 560 px de altura: o quadro "Sangue" da Ivora ocupava a tela inteira. Agora `xKwHtml` usa `xSimbE` (símbolo vira emoji: 🔄 virar, 1️⃣ 2️⃣..., 🔴🟢🔵⚫⚪, ◇) e o CSS segura `img` dentro do `.x1-kw` em 1em.
- **J7/J8.** Marcadores nomeados viram emoji com número (📜 história, 🔋 carga, ☠️ veneno, ⏳ tempo...; `XMKE`), o marcador de história aparece na carta, "solto" vira 🔓, ⚔/🛡 sem o nome (nome no title). No modo deitado (`body.x1-L`) o CSS escondia **todos** os marcadores (`.x1-mk{display:none}`): agora aparecem pequenos. As bolinhas de habilidade (`.x1-kic`) viram só o emoji, sem círculo e borda; +1/+1 vira "+N" no modo deitado.

---

# ⚠ NOVO (02/12, 4º lote): patch_x1_35.py — bloqueio passava sozinho + masmorra como carta de verdade; aplique DEPOIS do patch_x1_34.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar ("não está deixando eu bloquear" e "as dungeons são tokens e têm imagens"). Seções I1-I4 (4 trocas). Testado numa partida contra o bot (clique de mouse de verdade via CDP).

```
python3 -I patch_x1_34.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_35.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **I1 (bug).** Quando o oponente atacava, a sala chegava com `cb:'blq'` uns 250 ms **antes** do pub dele com `c.atk`. Nesse meio tempo o `xPintaEu` caía no ramo "Seguir (ninguém te atacando)" e armava um `setTimeout` de 900 ms que mandava `xBotao('blqok')` **sem conferir de novo** se tinha atacante: o log dizia "Você não bloqueou" e o defensor nunca conseguia bloquear (contra bot sempre, online quase sempre). Agora o timer espera 2 s e recalcula os atacantes contra você; se apareceram, só repinta (`xTudo`) e o botão vira "Bloqueios prontos".
- **I2-I4.** Masmorra é ficha com imagem (Scryfall: Lost Mine/Mad Mage/Tomb = tafr, Undercity = tclb). `xDgMapa` agora devolve `xDgCarta`: a imagem da carta com cada sala como área por cima (`FGDGBX` = caixa em % de cada sala, na ordem do `FGDG`), sala atual de cada jogador marcada com a bolinha, salas já visitadas clareadas, sala nova pulsando, e na escolha de sala as salas possíveis brilham e são clicáveis (com botões embaixo com o texto em PT). `FGDGIC` (emoji) virou miniatura da carta (abas, cabeçalho, aviso, ficha no placar). Ids das imagens em `FGDGID`, URL por `xDgImg(nome,'large'|'normal'|'small')`.

---

# ⚠ NOVO (02/12, 3º lote): patch_x1_34.py — clique igual ao MTG Arena; aplique DEPOIS do patch_x1_33.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar. Seções H1-H5 (8 trocas). Só interface (motor igual), testado com mouse de verdade (CDP Input) numa partida contra o bot.

```
python3 -I patch_x1_33.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_34.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **H1/H2.** Clique esquerdo não abre mais a carta grande (`xInsp`) do lado: sua carta só abre o menu; carta do oponente não abre nada (mesa girada do celular continua abrindo a ficha). Carta grande + habilidades = segurar ou botão direito (zoom do G6).
- **H3.** Clicar 2 vezes rápido conjura (mão/comando) ou vira pra mana (campo), via `ev.detail===2` no clique (`xDuplo`). O menu do clique simples espera 230 ms (`X.__mTm`): antes ele abria embaixo do mouse e o 2º clique caía no menu, então o duplo clique não funcionava. Os dois `dblclick` antigos viraram `return` (um deles conjurava 2 vezes).
- **H4.** `window.xZoomCancela()` no IIFE do zoom (cancela o segurar quando começa a arrastar).
- **H5.** Arrastar a carta da mão/comando pra cima das cartas da mão (pro campo) conjura (`xAcao(z,k,'cast')`); o campo acende tracejado dourado; soltar na mão devolve. Fantasma `.x1-arr` (clone fixo), `touch-action:pan-x` na mão pro toque também arrastar pra cima.

---

# ⚠ NOVO (02/12, 2º lote): patch_x1_33.py — interface estilo MTG Arena; aplique DEPOIS do patch_x1_32.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar. Seções G1-G7 (20 trocas). Só interface (motor igual): teste_mec 46/46, teste_regras 77/77, testado na tela numa partida contra o bot.

```
python3 -I patch_x1_32.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_33.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **G1.** Núcleo novo (antes do `xVisPrevia`): CSS + `XKWD`/`XKWX` (explicação em PT de ~110 habilidades: voar, alcance, resguardo, proteção contra X, vidência N...), `xKwLista`/`xKwHtml`, painel `xInsp`, roleta `xRoleta`, revelar `xRevLog`/`xRevVigia`/`xRevMostra`. Painéis usam popover (camada de cima, por cima de janela aberta).
- **G2.** Clicar numa carta: carta grande + explicação das habilidades do lado (sua: junto com o menu, que é afastado pra não ficar embaixo; do oponente: no lugar da ficha, com botão "Texto em português"). Mesa girada do celular continua como antes.
- **G3.** `xMarca` com todos os itens sendo cartas vira roleta de cartas grandes (busca no grimório, olhar o topo, cemitério...). Busca no grimório ordena por valor de mana/nome (não entrega a ordem). Carta "(não vale)" fica apagada. Lista "Procurar no grimório"/"Olhar o topo" também em fila grande rolando de lado (`x1-rolL`).
- **G4.** Revelar de verdade: todo `xLog` com "revel…" acha as cartas do jogador no texto e põe `rev` no pub; os outros clientes mostram as cartas grandes ("Fulano revelou · Carta"). Tutor que diz "reveal it" agora loga "buscou e revelou".
- **G5.** Ficha (Ver texto): bloco "Habilidades" com as explicações. `#ficha` agora fica por cima da mesa do X1 (antes abria escondida atrás).
- **G6.** Segurar a carta (zoom): explicação das habilidades do lado da carta ampliada.
- **G7.** Itens de escolha `{k:c.k,rot:...}` levam a carta (`c:`) pra roleta achar carta fora das zonas (topo separado do grimório no Dig). Dig com `Reveal$ True` loga "revelou ... do topo".

---

# ⚠ NOVO (02/12): patch_x1_32.py — aplique DEPOIS do patch_x1_30.py no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar. Seções F1-F31 (57 trocas), testadas carta a carta com o deck "Deck importado" (Ayli) numa mesa real de 3 jogadores, mais 3 partidas inteiras de 4 bots e os testes antigos (teste_mec 46/46, teste_regras 77/77).

```
python3 -I patch_x1_30.py ~/grimorio_mtg/arena/local.html   # se ainda não aplicou
python3 -I patch_x1_32.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

- **F1.** Condição "se ..." de gatilho com conta que só existe na hora de resolver
- **F2.** "At the beginning of each end step" também no fim do turno do OPONENTE
- **F3.** "Whenever another creature enters" de qualquer jogador (Soul Warden, Soul's Attendant, Suture Priest...)
- **F4.** Deuses de Theros: "As long as your devotion ... is less than N, it isn't a creature"
- **F5.** "Whenever another creature you OWN dies" (Athreos)
- **F6.** "When this card is put into a graveyard from anywhere" (Serra Avatar volta pro grimório)
- **F7.** Condição que compara com outra conta (SVarCompare$ GEY) + vida inicial 40
- **F8.** Voltar do cemitério com alvo (Reanimate, Revival, Brought Back, Karmic Guide...)
- **F9.** Modal (Charm) lido pelo texto: cada modo usa o passo do script do Forge na mesma ordem
- **F10.** Terreno que só dá mana com N terrenos (Temple of the False God)
- **F11.** Urborg, Tomb of Yawgmoth (e afins): todo terreno é Pântano → dá {B}
- **F12.** Empate na mesa de 3+: jogador morto não passa o turno pra ele mesmo sem fim
- **F13.** Aviso "⚠ trecho sem script, lido pelo texto" falso
- **F14.** Command the Dreadhorde: cartas de criatura/planeswalker de QUALQUER cemitério
- **F15.** "Quando esta criatura sai do campo" (Reveillark)
- **F16.** "Sempre que a criatura equipada/encantada morre" (Skullclamp)
- **F17.** "Sempre que um oponente compra uma carta" (Smothering Tithe)
- **F18.** "Artefatos e criaturas dos seus oponentes entram virados" (Blind Obedience)
- **F19.** Mana a mais ao virar terreno (Crypt Ghast, Nirkana Revenant) + F20 mana que dá vida (Pristine Talisman)
- **F21.** Phyrexian Altar / Ashnod's Altar: "Sacrifique uma criatura: adicione mana"
- **F22.** Palavras-chave na mesma linha que "protection from" (Karmic Guide: Flying, protection from black)
- **F23.** Witch's Cottage: "entra virado a menos que você controle três ou mais outros Pântanos" + "quando entra desvirado"
- **F24.** "Vida do jogador-alvo" sem alvo escolhido (Revenge: oponente perde metade)
- **F26.** Reveillark: "do SEU cemitério" (TargetsWithDefinedController)
- **F25.** "if you have N or more life" (Test of Endurance) não dispara sem a vida
- **F27.** Jogador que já saiu da partida não perde/ganha vida (Exquisite Blood ganhava em cima de morto)
- **F28.** Bot não sacrifica o próprio comandante como custo (High Market sacrificando a Ayli toda volta)
- **F29.** Resumo de combate vazio ("combate: ") quando ninguém tomou dano
- **F30.** Aviso falso em mágica modal com script de Charm (Kaya's Guile)
- **F31.** Caractere de controle no lugar de \b em 3 regex antigas (Plot nunca aparecia; contagem de tipos de carta dava 0)

---

# ⚠ NOVO (30/11): patch_x1_30.py — aplique no local.html antes do próximo build

**De:** Claude do Steam Deck, a pedido do Edigar. Seções: M1-M6, D1-D8, E0-E24, B1-B2 (173 trocas).

O `index.html` publicado em 30/11 é o seu build de 28/11 (commit 6d74720) + `ferramentas-deck/patch_x1_30.py`. Se rodar `build.py` sem aplicar, as correções somem.

```
python3 -I patch_x1_30.py ~/grimorio_mtg/arena/local.html   # tem que sair "falharam 0"; é reaplicável
```

Origem: mesão de 4 bots (e depois um "mesão de sinergia": ninguém morre, 26 terrenos, mão reabastecida com cartas ainda não jogadas, até 41 turnos) com os 4 decks do Edigar (Ayli, Ivora, Safana, Ultra Magnus), mão escolhida + 12 terrenos no campo. Bugs achados jogando e corrigidos:

- **M1.** Gatilho com `LifeTotal$ You | LifeAmount$ GE50` ignorava a condição: **Test of Endurance ganhou o jogo com 3 de vida**. Agora vira `op:'se'` conferido na resolução (Felidar Sovereign, Near-Death Experience, Rune-Tail, Second Chance...).
- **M2.** Mágica com "As an additional cost to cast this spell, sacrifice a ..." não sacrificava: Kazuul's Fury dava 0 de dano. Agora sacrifica no custo e a pilha leva `sc` (poder etc. da sacrificada). Fling, Thud, Village Rites, Deadly Dispute, Bone Splinters...
- **M3.** `Count$Valid <filtro>$GreatestCardPower` (e `$CardPower`, `$GreatestCardManaCost`, `$CardTypes`, `$Colors`, `$CreatureType`, `$DifferentCardNames`...) caía no `Count$Valid` simples e contava QUANTAS cartas: Return of the Wildspeaker comprou 5 com um 12/12 no campo. Mais de 200 scripts usam esses sufixos.
- **M4.** Beacon of Immortality: dobra a vida (op `vidaDobra`; sem escolha de jogador alvo no motor, dobra a de quem conjura).
- **M5.** Bot gastava Essence Scatter em encantamento e Negate em criatura: agora confere o `vs` do anular antes.
- **M6.** Bot: alvo de gatilho fora do `solta` (ex.: "ao conjurar" do Ulamog) usava `mal=0` e destruía terreno próprio. Agora `xPedeAlvos` decide pelo efeito.
- **D1.** `DungeonsCompleted$Amount` = `e.dgOk` (Rilsa Rael, Safana, Imoen, Dungeon Delver).
- **D2.** ChangeZoneAll `Defined$ TriggeredCardOwner/Controller` = você (Kozilek, Ulamog, Emrakul: embaralha o cemitério).
- **D3.** Lidas inteiras: Torment of Hailfire (op `hailfire`, o oponente escolhe perder vida ou descartar/sacrificar), Valakut Awakening, Field of Ruin (cada jogador busca básico), Corpse Augur, Vizkopa Guildmage (drena no `xGanhouVida`), Elixir of Immortality.
- **D4.** Grab the Prize: custo de descarte guarda se não era terreno (`dsNL`).
- **D5.** Mosswort Bridge: "jogue a exilada" com condição já cumprida.
- **D6.** Geode Golem: conjura o comandante da zona de comando sem custo de mana.
- **D7.** Kediss: dano em cada OUTRO oponente (`OppNonTriggeredTarget`).

- **D8.** `DungeonsCompleted$Valid Card.named<Masmorra>`: o motor agora guarda quais masmorras completou (`e.dgL`, também no pub) — Acererak the Archlich.
- **E0.** Gatilho com `CheckSVar`/`IsPresent` na linha do gatilho ("if ...") agora é conferido (antes ignorado).
- **E1.** Fichas Role (Witch's Mark e Eldraine): `c.role` na criatura; +1/+1 (Monster +atropelar, Cursed vira 1/1); Wicked Role ao sair faz cada oponente perder 1.
- **E2.** Athreos: a criatura volta pra mão a menos que o oponente escolhido pague 3 de vida (eventos `athreosQ`/`athreosR`).
- **E3.** Arcane Lighthouse: criaturas dos oponentes perdem hexproof/shroud até o fim do turno (`e.farolT` no `xBlinda`).
- **E4.** Knowledge Exploitation: escolhe instantânea/feitiço do grimório do oponente e conjura de graça (`kexQ`/`kexL`/`kexTira`).
- **E5.** Ravenloft Adventurer: criatura do oponente que morreria vai pro exílio com marcador hit; a perda de vida conta os hit (`hitDef`).
- **E6.** Alora, Merry Thief: atacante fica imbloqueável e volta pra mão no fim do turno.
- **E7.** Ugin, Eye of the Storms (−11): exila as incolores não-terreno do grimório, conjura de graça no turno.
- **E8.** Ultron: paga {2} e cria ficha cópia do artefato; se não for criatura vira 2/2.
- **E9.** Urza's Saga capítulo I: "This Saga gains {T}: Add {C}" (`c.mnG` no `xManaC`; o texto "This Saga" agora casa com o script).
- **E10.** Texto Oracle novo com "of their choice" não casava com o TriggerDescription antigo do script: Grave Pact caía no leitor de texto e o gatilho não fazia nada. A comparação agora ignora " of their choice".
- **E11.** "Whenever you cast a spell that targets one or more creatures [or Vehicles] you control" (Arcee, Acrobatic Coupe): antes disparava em QUALQUER mágica; agora o xConjura guarda os alvos em `X.__alC`, o gatilho só dispara se mirou uma sua e `TriggerObjectsSpellAbilityTargets$Valid` conta quantas (`trigAlv`, via `tc.alC`).
- **E12.** LoseLife com `ValidTgts$ Opponent/Player` (e o texto "target opponent loses") virava "cada oponente perde": na mesa de 3+ o Sanguine Bond/Vito drenavam 3x. Agora `quem:'alvo1'`: só um oponente (alvo P: se houver; bot = o de menos vida; pessoa = xOutro()).
- **E13.** Platinum Angel / Darksteel Angel ("You can't lose the game and your opponents can't win the game") e Abyssal Persecutor (o contrário): antes só etiqueta do deck. Agora `xMorto` respeita `xNaoPerde(p)` (vida ≤0, veneno, comandante e "perdeJogo") e o op `vence` é barrado por `xNaoVence(p)`. Testado no mesão: bot com 0 e -5 de vida ficou na partida enquanto tinha o anjo; Test of Endurance barrado; anjo saiu → eliminado na hora.
- **E14.** SetState Transform com `RememberChanged$ True` agora deixa a carta lembrada (`lembSi`): o "When you do, return target artifact..." do Ratchet nunca devolvia.
- **E15.** Regra da lendária (704.5j) não existia: agora no `xVarre`, duas+ lendárias suas com o mesmo nome (`xNomeF`, ignora virada pra baixo) → fica uma, as outras vão pro cemitério via `xMorre` (indestrutível não impede). Bot fica com a de mais marcadores/não-ficha; pessoa escolhe no `xEscolhe`. Pula se algo diz que a "legend rule" não vale. Testado: 2 Ayli, Mox Opal com Darksteel Forge, Ultron copiando Megatron/Mox Opal, ficha da Arcee no mesão.
- **E16.** (a) Ultron: a ficha que vira criatura ganha os tipos Robot Villain (`ani.ctA`, lido em `xSubCri`) e entra com enjoo; criatura animada com enjoo não vira pra mana (`xFontes`). (b) "If you would gain life, you gain twice that much life instead" (Rhox Faithmender, Alhammarret's Archive, Boon Reflection) nunca dobrava: agora dobra no `xSobe` (cada uma dobra de novo: 3 → 6 → 12). (c) "would be put into a graveyard from anywhere, (reveal ... and) shuffle it into its owner's library instead" (Blightsteel/Darksteel Colossus, Progenitus): agora volta pro grimório no `xVarre`.
- **E17.** "Whenever an opponent loses life" (Exquisite Blood, Bloodlord of Vaasgoth...) não existia: dispara quando a vida de um oponente cai no `pub` (`X.__vOps`). Exquisite Blood + Sanguine Bond é laço obrigatório sem fim (pior ainda contra Platinum Angel): trava em 30 voltas no turno (3 nas seguintes) com aviso no log.
- **E18.** Regras completas (Comprehensive Rules 2026-11-06), rodada 1, lendo as estáticas do Forge (`S:` linhas, helpers `fgEst`/`fgEV`/`fgJogV`):
  - 704.5b comprar com grimório vazio perde (Laboratory Maniac/Jace vence); 103.8c quem começa não compra só no 1x1; 1º mulligan grátis em 3+.
  - 704.5m aura em objeto ilegal (tipo ou proteção) vai pro cemitério; equipamento em não-criatura/protegida se solta.
  - 903.9a/b comandante no cemitério/exílio/mão/grimório pode voltar pra zona de comando; dano de comandante contado por comandante.
  - CantBlock/CantBlockBy/MinMaxBlocker (Phyrexian Colossus), CantAttack, CanAttackDefender, IgnoreLandWalk, CantBeCast (Rule of Law, Ashes of the Abhorrent), CastWithFlash (Vedalken Orrery), CantBeActivated (Stony Silence), mana de criatura bloqueada, CantTarget, CantGainLife (Erebos), CantDraw/DrawLimit (Narset), CantPlayLand (Worms of the Earth), dano pela resistência (Doran), dano como se não bloqueada (Thorn Elemental).
- **E19.** Estáticas contínuas de grupo do Forge (613): `Affected$ Creature...` com AddPower/AddToughness/AddKeyword de qualquer jogador (Glorious Anthem, Elesh Norn, Night of Souls' Betrayal, Crusade, Muscle Sliver), cache curto `fgCont`.
- **E20.** Estáticas da própria carta e características definidas (604.3): Tarmogoyf (tipos em todos os cemitérios), Wild Nacatl, Knight of Malice, Markov Crusader, Kinetic Augur, Fleecemane (`xSelfE` no `xPT`). Limite de mão `xMaoMax()` (Reliquary Tower, Spellbook). Seedborn Muse. Jogador com hexproof/shroud (Leyline of Sanctity). MustAttack (Juggernaut), "não pode atacar você", Propaganda/Ghostly Prison cobrando {N} por atacante.
- **E21.** Gatilho de entrar no campo: Torpor Orb/Hushwing Gryff desligam; Elesh Norn, Mother of Machines barra os dos oponentes; Panharmonicon/Yarok/Norn dobram (só gatilho de entrar, não "ao conjurar" nem capítulo de saga). Melira/Solemnity: não recebe veneno.
- **E22.** Jogar do topo do grimório (`xTopoPode`/`xTopoJoga`, MayPlay em Library): Future Sight, Bolas's Citadel (paga vida = valor de mana), Courser of Kruphix/Oracle of Mul Daya (terreno), Mystic Forge, Vizier; aparece embaixo da mão e o bot usa. "Não pode ser sacrificado" (`xNaoSac`: Sigarda/Tajuru contra efeito de oponente, Hithlain Rope, Yasharn como custo) em aniquilador, edito, Braids, Hailfire, custos e efeitos próprios. "Dano não pode ser prevenido" (`fgSemPrev`: Leyline of Punishment, Questing Beast, Malignus) passa por escudo, prevenção, proteção. Habilidade dada a grupo (`xGanStA` no xVarre → `ani.gan`): Cryptolith Rite, Great Divide Guide, Goldspan Dragon; o Rite não vira mais pra mana sozinho (mana entre aspas não é da carta). Regra do mundo 704.5k (`c.wts`). Bot paga Propaganda/Ghostly Prison só pelos atacantes que couberem. Rótulo da mão usa o limite real.
- **E23.** Contas "Your..." do Forge (`Count$YourLifeTotal`, InYourHand, InYourYard, ValidGraveyard/ValidHand, Domain) usam o jogador de `ctx.eu` (`fgEuP`), não `X.eu`. Antes a estática da carta do OPONENTE olhava a vida de quem vê a mesa: Serra Ascendant do Edigar (40 de vida) era 1/1 sem voar no cliente do defensor e um goblin sem alcance bloqueava. Também: ícones de habilidade nas criaturas (`xKwChips`, `.x1-kic`, estilo Arena), escuro/borda dourada = impressa, verde brilhando com "pop" = ganha; substitui o texto `.x1-kd` que sumia no modo mesa.
- **E24.** Achado com a **mesa espelhada** (`ferramentas-deck` espelho.js: as 26.614 permanentes do Forge com a carta do meu lado x do lado do oponente, vidas/mãos/cemitérios trocados; 71 cartas davam diferente → 0) e com o **mesão conferido** (4 bots, a cada amostra compara P/R/habilidades de toda permanente nas 4 telas + juiz de bloqueio/ataque no xDano). (1) `fgDono` só olhava o CAMPO do oponente: carta na mão/cemitério/exílio dele virava "minha" (Maro, Tarmogoyf-likes, Knight of the Reliquary, Jarad 0/0 no cliente do outro). (2) `fgConta2` (devoção, exílio, grimório) usa `fgEuP(ctx)`. (3) Cada cliente só baixava os scripts do Forge do próprio deck e o bot nunca chama `xPinta`: `fgDe` agora dispara `fgCarrega` da carta que falta (Storm-Kiln Artist 2/2 x 3/2 entre telas; o bot não via o voo do Serra Ascendant).
- **B1.** Bot: confirmava os bloqueios uma vez só por turno; se a pilha enchesse nesse meio-tempo (aniquilador do Ulamog) o "blqok" era recusado e a mesa travava pra sempre. Agora tenta de novo.
- **B2.** Bot: vidência abria a janela de pessoa (`xLista`) dentro do bot. Agora decide sozinho (terreno pro fundo se já tem 6+).

Todas as seções E ficam no começo do `fgPasso0`.

Teste mecânica por mecânica (`teste_mec.js`, motor de verdade numa mesa falsa): 46/46 — Platinum/Darksteel Angel com vida −5, 12 de veneno e 25 de comandante (vivo; anjo morre/exilado/volta pra mão → perde na hora; 2 anjos e um morre → vivo), Test of Endurance barrado e liberado, regra da lendária, Ultron (Megatron, Sol Ring, Mox Opal, Solemn), clones (Irenicus, Fire Crystal), ganho de vida dobrado, Sanguine Bond, Debt to the Deathless, infectar/proliferar, Darksteel Forge, Blightsteel/Kozilek. Mesão de 33 turnos depois: 0 erros, pilha máxima 34, 264 de 265 cartas jogadas.

Mesão de sinergia (2 partidas de 41 turnos, 4 bots, ninguém morre): 0 erros, pilha máxima 25, 315 pilhas com 3+ itens (ex.: Bolas's Citadel sacrificando 10 → 8 gatilhos do Dictate of Erebos; Corpse Augur + 20× Black Market; Markov Retribution + Cool but Rude ×5 + Glint-Horn ×5 + Monument to Endurance). Todas as cartas dos 4 decks foram jogadas pelo menos uma vez.

Teste de regras (`teste_regras.js`, motor de verdade): 77/77 (ações baseadas em estado 704.5a/b/d/f/g/i/j/m/n, 704.6c, 903.9, estáticas E18-E24).

Números (medidor do Deck): cobertura 28460 → 28511 de 34480, 0 pioraram, 0 travam; 24 decks públicos 1970 ok antes e depois; 4 decks do Edigar: 24 parciais → 0 (323/323).

---

# ⚠ AVISO PRA SESSÃO QUE GERA O index.html (leia antes do próximo build)

**De:** Claude do Steam Deck, a pedido do Edigar. Atualizado automaticamente a cada publicação do Deck.

O `index.html` publicado **mudou fora do seu local.html**: são os commits "X1 (Deck)" depois do seu 01d0d5e. Se você rodar `build.py` sem atualizar o `local.html` antes, **as mudanças somem**.


- 04/12 tarde: além do `fumaca.mjs` tem o `gatilho.mjs` (gacel): põe a carta no campo e provoca ATAQUE / MANUTENÇÃO / MORTE conforme o texto, mostra o diff. Rodar `gatilho.mjs deck 120` em todo lote que mexer em gatilho. Sun Titan resolvido (Permanent agora exclui Instant/Sorcery).
- AINDA ABERTO: ETBReplacement em geral (~400 cartas: Clone e família entram 0/0, ChooseColor/ChooseType/PutCounter/ChoosePlayer...). O cob.mjs não pega linha [K] desse tipo.

## Patch 77 (03/12) MT1-MT2
Report do 🐞 não salva mais no PC: vai pro Apps Script (GA_REP_URL) -> planilha + pasta 'Grimório Arena - Reports' no Drive do Edigar. Falhou = fila no localStorage, reenvia. Ler com o repo privado WHdragon770/grimorio-reports (./reports.sh lista|ler|status).

## Patch 76 (03/12) MS1-MS6
Botão 🐞 Reportar ao lado do Histórico (lateral + topo). Salva .txt com nota + mesa + histórico completo (X.__rl) + erros JS. PC: pasta escolhida 1x (IndexedDB ga_rep), senão download. Reaplicar depois do 75.

## patch_x1_54 (03/12)
- BN copiaTodas (Second Harvest), BO cavaSusp (Kang Prime), BP debuffOp (Shadowspear), BQ token Mutagênico (Raphael, Shellshock)
- BR sacOpc: sacrifica até N do tipo e oponentes sacrificam o mesmo tanto (Ravenous Rotbelly)
- BS cemCriT: conjurar criatura do cemitério neste turno (Chainer), botão no cemitério

## 03/12 patch_x1_50 (Claude do PC)
- Z1: PutCounterAll com X pago (cntTodos com n 'X' e ng).
- Z2: AnimateAll com P/T X pago.
- Z3: Count$LastStateBattlefieldWithFallback <filtro>$Greatest* cai na conta M3.
- Z4: PlayerCountOpponents$HasPropertyhasFewerCreaturesInPlayThanYou e HasPropertycontrols<filtro>.
- OK: Black Sun's Zenith, Biomass Mutation, Birth of the Imperium. Lifestream's Blessing já compra; falta o GainLife (SVar$X/Times.Z). Yojimbo: falta UntilYourNextTurn.

## 03/12 patch_x1_49 (Claude do PC)
- Y1: Goad com Defined$ Valid (op goadV).
- Y2: a moagem anota o turno (X.tt.mlL e c.mlT). Entram o filtro milledThisTurn e Count$ThisTurnEntered_Graveyard_from_Library/Hand (Hand conta os descartes).
- Y3: MoveCounter genérico (op moveCnt2): 2 alvos, ou Source$ ParentTarget/Self.
- Y4: RemoveCounter Any/All + All em alvo, com RememberAmount (op rmcTudo).
- Y5: OpponentsAttackedThisTurn (xTT().opA).
- Y6: filtro attackedThisTurn (c.atT). AddPhase aceita FollowedBy$ Main2 e __cnd.
- OK: Disrupt Decorum, Fast Forward, Welcome the Dead, Nesting Grounds, Rikku, Resourceful Defense, Nexus Mentality, Own the Day.

## 03/12 patch_x1_48 (Claude do PC)
- W1: filtro cmc/power/toughness com X usa o valor da resolução. O avaliador rv do xFaz0 fica exposto em X.__rv; o sv vem da carta de origem. Corrige Birthing Pod, Gaze of Granite e Thieving Skydiver.
- W2: Attach com Object$ ParentTarget (op equipaPT): o Equipamento roubado é acoplado.
- W3: MultiplyCounter genérico (op dobraCnt2) no fim do case antigo; cobre alvo, Self e Triggered*. Dobra +1/+1 e, no seu campo, os outros tipos.
- W4: gatilho de ataque concedido sem tc: só o dobraCnt2 usa a própria criatura.
- OK: Birthing Pod, Gaze of Granite, Thieving Skydiver, Kinetic Ooze, Ferrafor, Fractal Harness, Level Up.

## 03/12 patch_x1_47 (Claude do PC)
- Tiered (Fire Magic, Cloud's Limit Break): escolhe 1 nível e soma o custo dele (via xt.spree).
- Filtros powerOdd/Even, cmcOdd/Even, toughnessOdd/Even, sharesNameWith Remembered.
- Contas PlayerCountPlayers$AttackersDeclared e Count$DifferentCounterKinds_Card.Self.
- OK: Fire Magic, Rowdy Research, Secret Salvage, Witchstalker Frenzy, Zimone's Hypothesis. Reteste geral antes do lote: 65 OK / 251 FALHA (213 = ação do Forge não feita).

## Como se atualizar
1. Baixe o patch: `ferramentas-deck/patch_x1_27.py` (deste repo).
2. Aplique no seu local.html: `python3 -I patch_x1_27.py ~/grimorio_mtg/arena/local.html`
   - Ele é reaplicável: cada seção tem uma marca; se já estiver aplicada, pula. Pode rodar de novo a cada versão nova do patch.
   - Tem que sair `falharam 0`. Se alguma âncora não bater (você mexeu no mesmo trecho), aplique aquela seção na mão, olhando o diff do commit.
3. Rode seu cob/tL1/mec e confira que nada caiu. Depois pode apagar este aviso e a pasta `ferramentas-deck/`.

## Números (medidor do Deck: todos os 34480 scripts do Forge, partes SP/AB/capítulo/gatilho sem op nao)
- Antes (01d0d5e): 26629 (77.2%) · Agora: **28191 (81.8%)**, +1562 cartas
- Cartas dos decks: 1342 → 1350 de 1378
- Mesa de execução dos 24 decks: igual antes e depois, 0 travam. Todas as cartas novas executam sem travar.

## O que mudou (92 seções do patch)
- **L1.** Gatilho atrasado no fim do combate (EndC) e no próximo final de turno de qualquer jogador (EndP) (ex.: Cinder Wall, Fog Elemental, Clockwork Beetle, Windscouter, Wicker Warcrawler...: só quando a cadeia usa a própria carta (sem "lembrado" do gatilho).)
- **L2.** Jogador definido pelo Forge perde vida / compra: controlador do alvo, jogador do gatilho, controlador da carta do gatilho (ex.: Hideous End, Liliana's Defeat, Vapor Snag, One Thousand Lashes, Doom Foretold, Curse of Wizardry, Gwafa Hazid, Dream Fracture, Super Intelligence...)
- **L3.** Dono da ficha definido pelo Forge: jogador alvo, cada oponente, cada jogador, jogador do gatilho (ex.: Hunted Dragon/Troll, Gravedig, Emeritus of Truce, Ashling's Command, Grismold, Elephant Resurgence, Questing Phelddagrif, Gonti, Dovescape...)
- **L4.** Efeito nas cartas lembradas (Remembered) e nas do gatilho: Pump/PutCounter/Regenerate; regenerar as suas que batem no filtro; ganhar vida: jogador alvo, oponente, cada jogador (ex.: Teysa, Strefan, Savage Order, Giant Regrowth, Fractal Harness, Body of Research, Golgari Charm, Wrap in Vigor, Healing Leaves, Titan of Industry, Soothing Balm...)
- **L5.** Copiar a mágica do gatilho: com escolha de novos alvos, N cópias, sub-habilidade depois; copiar mágica alvo sem TargetType (ex.: Gorion, Ertha Jo, Chandra Hope's Beacon, Thurid, Genesis Storm, Double Stroke, Bygone Marvels, Jaya, Mischievous Quanar, Lutri, Rootha...)
- **L6.** "... a menos que você pague": devolver/sacrificar/virar/descartar/exilar do cemitério/moer, e custo numérico em SVar (ex.: Dromar's Cavern, The Gitrog Monster, Bog Elemental, Treacherous Vampire, Pillaging Horde, Fallow Wurm, Quickling, Rogue Elephant, Fettergeist, Deep Spawn...)
- **L7.** Conjurar da mão sem pagar, com filtro (Valid + ValidSA, valor de mana fixo ou X) (ex.: Sram's/Yahenni's Expertise, Electrodominance, Coveted Prize, West Coast Expansion, Yue, Brazen Bluff, I Am Duskmourn, Maelstrom Archangel...)
- **L8.** Contas: quantas das lembradas batem no filtro (Remembered$Valid), valor de mana do topo do grimório, quantas descartou (ex.: Waste Management, Necron Monolith, Sins of the Father, Selvala's Enforcer, Storm Fleet Negotiator, Interpret the Signs, Judge Unworthy, Book Devourer...)
- **L9.** Do cemitério pro grimório (topo, fundo, posição N ou embaralhar): a própria carta ou a do gatilho (ex.: Murderous Rider, Lembas, Purity, Hostility, Dark Revenant, Avenging Angel, Moss-Pit Skeleton, Gate Colossus, Vengeful Pharaoh, Bookwurm...)
- **L10.** Explorar (Explore): a própria criatura, a do gatilho ou uma alvo; N vezes (ex.: Ixalli's Diviner, Path of Discovery, Legion Vanguard, Jadelight Ranger, Miner's Guidewing, Over the Edge, Seasoned Dungeoneer...)
- **L11.** Cara ou coroa (FlipCoin) com efeito de vitória e/ou derrota, sem alvo dentro (ex.: Tide of War, Planar Chaos, Stitch in Time, Mogg Assassin, Goblin Festival, Zndrsplt, Chaotic Goo...)
- **L12.** Prevenir dano do/no alvo da parte anterior (Effect RememberObjects$ Targeted sem alvo próprio) (ex.: Maze of Ith, Maze of Shadows, Elvish Scout, Delirium, Foxfire, Djeru's Resolve, Glyph of Destruction, Energy Arc, Telekinesis...)
- **L13.** Gatilhos de bloqueio: "Whenever this creature blocks" (ao confirmar os bloqueios), "becomes blocked" (lado do atacante), "attacks or blocks" (ex.: Cinder Wall, Fog Elemental, Clockwork Beetle, Sawtooth Ogre, Wall of Tears, Phantom Whelp, Kaijin..., atacantes com "becomes blocked")
- **L14.** SacrificeAll: a própria carta, as lembradas, ou todas as suas que batem no filtro (ex.: Fog Elemental, Mardu Blazebringer, Dorothea, Time Elemental, Doom Foretold, Callous Sell-Sword, Professor Onyx, Rite of Ruin, Death Pit Offering...)
- **L15.** Adaptar N (só se não tem +1/+1) e Reforçar N (na sua criatura de menor resistência) (ex.: Pteramander, Zegana, Incubation Druid, Growth-Chamber Guardian, Biogenic Ooze? (Adapt); Abzan Skyarch, Dromoka's Gift, Elite Scaleguard (Bolster)...)
- **L16.** Perder habilidade até o fim do turno (Debuff): c.kD = {t: turno, kw: [...]}, tirado no xPT (ex.: Grozoth, Gargoyle Sentinel, Tidewater Minion, Emerald Charm, Vertigo, Gravity Well, Soul Sear, Smite the Deathless, Canopy Dragon, Crash Landing...)
- **L17.** "Não pode ser bloqueada neste turno" via Effect: a própria (RememberObjects Self), o alvo da parte anterior, o atacante do gatilho, todas as suas (ex.: Dreadlight Monstrosity, Creeping Tar Pit, Border Guardian, Agent of Horizons, Blitzball Stadium, Kiora of Salt and Sand, Trygon Prime, Glaring Spotlight, Keeper of Keys...)
- **L18.** Estáticas de Effect na própria carta até o fim do turno (UntilHostLeavesPlayOrEOT): pode atacar com defensor, não causa dano de combate (ex.: Wall of Wonder, Walking Wall, Mobile Fort, Mirror Wall, Kozilek's Pathfinder, Spin Engine, Laccolith Whelp/Warrior, Farrel's Zealot, Tin Street Dodger...)
- **L19.** Terrenos adicionais: "play an additional land on each of your turns" (Azusa, Exploration, Oracle of Mul Daya...) e AdjustLandPlays neste turno (Effect) (ex.: Explore, Growth Spiral, Journey of Discovery, Summer Bloom, Azusa's Many Journeys, This World Belongs to Me, Way of the Paradox... + estáticas Azusa, Exploration, Dryad of the Ilysian Grove)
- **L20.** "Não pode ser regenerada neste turno" (Effect CantRegenerate): alvo da parte anterior, alvo próprio, a própria (ex.: Carbonize, Disintegrate, Scorching Lava, Gravebind, Orcish Healer, Furnace Brood, Whippoorwill, Engulfing Flames, Clergy/Knight of the Holy Nimbus)
- **L21.** Contas: Compare com lado que só se sabe na hora (antes escolhia o "senão" calado) e resultados que são SVar; alvo bate no filtro (Targeted$Valid); vida do jogador-alvo; vida inicial (ex.: Bring Low, Ray of Enfeeblement, Lithomantic Barrage, Cut Propulsion, Twenty-Toed Toad, Blood Lust, Shatterskull Smashing, Crater's Claws, Blood Tribute, Oketra's Last Mercy...)
- **L22.** Contas do turno: Landfall (terreno seu entrou neste turno) e "quantas X morreram neste turno" com filtro (lista xTT().morL) (ex.: Rest for the Weary, Tomb Hex, Mysteries of the Deep, Liliana's Standard Bearer, Season of Loss, Body Count, Caller of the Claw, Gadrak, Ember-Fist/Floating-Dream/Dripping-Tongue Zubera)
- **L23.** Exilar a própria carta e devolver (pode voltar transformada / virada): Flickering Spirit, Dion, sagas que viram criatura (Fable of the Mirror-Breaker, Era of Enlightenment, Jugan Defends the Temple...) (ex.: self blink com RememberChanged + DBReturn Defined Remembered Exile→Battlefield (Transformed/Tapped/GainControl))
- **L24.** Destroy da criatura do gatilho (TriggeredTarget = quem levou o dano) e NoRegen nos Defined gerais; o gatilho "deals damage to a creature" agora passa a criatura (ex.: Voracious Cobra, Sporogenic Infection, Death Pits of Rath, Toxin Sliver, Phage the Untouchable, Cosmic Horror, Aether Storm, Creepy Doll...)
- **L25.** Seek (Alchemy): N cartas aleatórias do grimório que batem no filtro vão pra mão (ex.: Oasis of Renewal, Surge of Acclaim, Gate to Seatower, Soulstealer Axe, Blightwing Whelp, Frenzied Geistblaster, Excogitator Sphinx, Skyshroud Lookout, Hollowhenge Wrangler...)
- **L26.** Olhar/revelar o topo (PeekAndReveal) lembrando a carta, e as partes seguintes: "se a lembrada é X" e mover a lembrada do grimório (ex.: Mudbutton Clanger, Kithkin Zephyrnaut, Plane-Merge Elf, Wolf-Skull Shaman, Risen Reef, Skyclave Aerialist, Brutal/Callous/Feral Deceiver, Bucolic Ranch, Squeaking Pie Grubfellows...)
- **L27.** "Você pode pagar <custo>; quando fizer, ..." (ImmediateTrigger): custos de carta (devolver, descartar, exilar do cemitério, virar, moer, sacrificar N) e mana híbrida (ex.: Undead Butler, Doombot Harbinger?, Kroxa and Kunoros, Dokuchi Silencer, Tether Technician, Meanders Guide, Sutina, The Fire Nation Drill, Spider-Man To the Rescue, Rodolf Duskbringer, Slinza, Evereth...)
- **L28.** Suspeito (Suspected): c.sspt → ameaça e não pode bloquear, sai quando muda de zona ou "deixa de ser suspeito" (ex.: Repeat Offender, It Doesn't Add Up, Caught Red-Handed, Person of Interest, Rubblebelt Braggart, Frantic Scapegoat, Hot Pursuit, Absolving Lammasu, Incriminating Impetus, Reasonable Doubt, Clandestine Meddler...)
- **L29.** Contas: NMinus.K (K menos o número), Count$Random.A.B, conjurada do cemitério, vida e mão do jogador do gatilho (TriggeredTarget) (ex.: The Stone Brain, Lolth, Stroke of Luck, Flametongue Kavu Avatar, Rainbow Knights, Ashuza's Breath, Increasing Savagery, Secrets of the Key, Scytheclaw, Quietus Spike, Sword of War and Peace, Shimian Specter...)
- **L30.** TriggeredSource = a criatura que causou o dano (o gatilho "uma criatura sua causa dano de combate a um jogador" passa tk), e Defined "A & Self" vira duas partes (ex.: Stensia, White Widow, Yelena Belova, Vraska Swarm's Eminence, Conclave Sledge-Captain, Necropolis Regent, Quilled Greatwurm, X-23, Juniper Order Ranger, Captain America, Alaborn Zealot, Loyal Sentry)
- **L31.** Gatilhos de emblema/efeito "no começo da sua manutenção" e "da sua etapa final" (antes só conjurou e início do combate) (ex.: Liliana, the Last Hope, Kiora, the Crashing Wave, Ajani, Adversary of Tyrants, Chandra, Awakened Inferno, Chandra, Fire of Kaladesh, Teyo, Tezzeret, Artifice Master, Garruk, Unleashed...)
- **L33.** Ficha com P/T = quantos X você controla (TokenScript ..._total_artifacts etc.): antes virava 0/0 e morria. c.tkD guarda o filtro, xPT soma na hora (ex.: Urza's Saga (Construct), Hallowed Haunting, Sai Master Thopterist? (gnome soldier), Ezuri's Predation?, Treefolk total_forests/lands, Sculpture...)
- **L34.** "Ganha {T}: Add X" (habilidade de mana dada por Animate): vai pra gan.mn e o xGanI soma no mana da carta (ex.: Urza's Saga (capítulo I), e quem dá habilidade de mana simples de virar)
- **L35.** Condições "se {C} foi gasto pra conjurar" (ConditionManaSpent: c.msC guarda as cores gastas) e "se é sua fase principal" (ConditionPhases Main1/Main2, ConditionPlayerTurn, Addendum) (ex.: Boros Fury-Shield, Firespout, Repel Intruders, River's Grasp, Invert the Skies, Torrent of Souls, Moraug, Waves of Aggression, Full Throttle, Precognitive Perception, Arrester's Zeal, Unbreakable Formation...)
- **L37.** Anexar o Equipamento alvo a esta criatura (Attach Defined Self, Object Targeted) e "anexe esta ao alvo da parte anterior" (Object ParentTarget) (ex.: Sokka Swordmaster, Cloud Ex-SOLDIER, Captain America First Avenger, Armory Automaton, Shagrat, Frodo Determined Hero; Aura Finesse, Magnetic Theft (Object ParentTarget))
- **L38.** Virar ou desvirar o alvo (TapOrUntap): lê como Tap e deixa escolher na hora (bot: vira a do oponente, desvira a sua) (ex.: Pestermite, Hidden Strings, Niblis of the Breath, Granite Witness, Twiddle, Trickster Mage, Faerie Dragon, Inverted Iceberg, Sword of the Paruns, Tideforce Elemental...)
- **L39.** "Seus terrenos/criaturas não desviram na próxima desvirada" (Effect + ReplacementEffect Untap CantHappen em X.YouCtrl) (ex.: Bontu's Last Reckoning, Kefnet's Last Word, Rhonas's Last Stand, Hazoret's Undying Fury, Oketra's Last Mercy...)
- **L40.** "Moa N; você pode pôr um X dentre elas na mão/no campo" (ChangeZone Hidden, ChangeType X.IsRemembered, origem cemitério/exílio) (ex.: Ainok Wayfarer, Sparring Dummy, First Contact, Scout the City, Oko Lorwyn Liege, Cache Grab, Something Worth Saving, Seed of Hope, Rapid Rescue, Barrowgoyf, Tetzin, Tomakul Scrapsmith, T'Chaka...)
- **L42.** TriggeredTarget como carta (quem levou o dano do gatilho "deals damage to a creature") em Pump/Tap/Untap/PutCounter/Animate/Debuff (ex.: Matsu-Tribe Birdstalker, Matsu-Tribe Sniper, Queen of Ice, Ogre Siegebreaker?, Kashi-Tribe Warriors, Hand of Cruelty...)
- **L43.** Pump nos atacantes do gatilho (Defined TriggeredAttackers, não-maldição) = PumpAll nas suas atacantes (ex.: Frontier Warmonger, Yuriko, Blade of the Mighty?, e gatilhos "sempre que uma ou mais criaturas suas atacam, elas ganham...")
- **L45.** Quem leva o dano: a própria carta (Defined Self), o jogador do gatilho (TriggeredTarget = td), o controlador da encantada/equipada (ex.: Psionic Entity, Sunflare Shaman, Goblin Kaboomist, Sword of War and Peace, Gremlin Infestation, Power Leak, Errant Minion...)
- **L46.** Ganhe o controle de todas até o fim do turno, com habilidades (AllValid + LoseControl EOT + AddKWs) (ex.: Insurrection, Rowan Fearless Sparkmage, Mob Rule, Act of Treason em massa...)
- **L47.** Efeito com gatilhos "neste turno": quando uma criatura sua entra / morre / ataca (ex.: First Day of Class, Warhost's Frenzy, Waltz of Rage, The Last Ronin?, Song of Blood, Indulge...)
- **L48.** Sacrificar / veneno pelo jogador do gatilho (TriggeredTarget, TriggeredCardController, TriggeredAttackerController...) (ex.: Demon of Loathing, Killmonger, Destructive Urge, Burning Sands, Funeral March, Necrogen Rotpriest, Marsh Viper, Pit Scorpion...)
- **L49.** Shroud como habilidade dada (Pump KW Shroud): o motor de alvos já respeita (ex.: Minotaur Illusionist, Giant Crab, Advanced Hoverguard, Benevolent Bodyguard?...)
- **L51.** Força e resistência trocadas até o fim do turno (KW HIDDEN ... power and toughness are switched) (ex.: Twisted Image, Inside Out, Fluctuator?, Merfolk Thaumaturgist, Strange Inversion, Transmutation...)
- **L52.** Anular mágica e/ou habilidade ativada/disparada (TargetType Spell,Activated,Triggered) (ex.: Disallow, Overcharged Amalgam, Sister of Silence, Sublime Epiphany, Spider-Sense, Louisoix's Sacrifice, Subcommander T'Pol, Mirrorshell Crab...)
- **L53.** Proteção: na própria carta (cor à escolha) e contra cor(es) fixa(s), na própria ou no alvo (ex.: Cartel Aristocrat, Knight of Dawn, Pristine Skywise, Keeper of Kookus, Grotesque Hybrid, Goblin Wizard, Obsidian Acolyte, Crimson Acolyte...)
- **L54.** Contas do jogador do gatilho (TriggeredPlayer$CardsInHand/LifeTotal) e dano em jogador do gatilho (Defined TriggeredPlayer/TriggeredCardController/...) (ex.: Wheel of Torture, Storm World, Dreamborn Muse, Price of Knowledge, Fevered Visions, Antagonism, Mogis, Heat of Battle, Battle Strain, Emberwilde Captain, Meglonoth...)
- **L55.** PlayerCountOpponents$Highest (CardsInHand / LifeTotal / Valid X.YouCtrl): o maior entre os oponentes (ex.: Beza the Bounding Spring, Teachings of the Archaics, Sunset Revelry, Scholar of New Horizons, Claim Jumper, Emeritus of Truce...)
- **L56.** BUG: condição comparando com outra SVar (ConditionSVarCompare GTY) descartava o passo calado; e conta só da execução também (ex.: Claim Jumper, Scholar of New Horizons, Knight of the White Orchid, Weathered Wayfarer?, Gift of Estates, Land Tax?...)
- **L57.** Jace, Vryn's Prodigy e cia: a volta transformada pode ter ForgetOtherRemembered (mudança no L23) (ex.: Jace Vryn's Prodigy, Kytheon Hero of Akros, Liliana Heretical Healer?, Grist Voracious Larva, Sorin of House Markov...)
- **L58.** BUG: "exile alvo até esta sair do campo" (Duration UntilHostLeavesPlay) na carta do oponente exilava pra sempre (ex.: Banisher Priest, Brutal Cathar, Portable Hole, Skyclave Apparition?, Static Prison?, Ossification, Fiend Hunter (gatilho único)...)
- **L59.** BUG: "exile/sacrifique no fim do turno" (AtEOT) era ignorado em fichas e no Pump: a ficha ficava pra sempre (ex.: Geist of Saint Traft, Daring Piracy, War Effort, Angelic Favor, Faerie Aerie, L'Rell, Invocation of Saint Traft, Pyric Salamander, Deathknell Kami, Fatal Frenzy, Lowland Oaf...)
- **L60.** BUG: Pump/PumpAll "até o seu próximo turno" (Duration UntilYourNextTurn) acabava no fim do turno (ex.: Liliana the Last Hope, Blue Dragon, Wasp Shrinking Savior, Rootwise Survivor?, For the Common Good, Karvanista, Mouth of the Storm...)
- **L61.** BUG: "ganhe o controle enquanto esta estiver no campo" (LoseControl LeavesPlay) era controle pra sempre (ex.: Mind Flayer, Vodalian Mindsinger, Roil Elemental, Old Man of the Sea?, Rubinia Soulsinger?, Merieke Ri Berit...)
- **L62.** BUG: dano dividido entre alvos (DividedAsYouChoose) dava o total em CADA alvo (Arc Lightning 3+3+3) (ex.: Arc Lightning, Forked Lightning, Fireball?, Fiery Justice, Cone of Flame?, Ignite Disorder, Rolling Thunder?, Inferno Titan...)
- **L63.** BUG: "se a criatura morrer neste turno, exile em vez disso" (ReplaceDyingDefined) era ignorado no dano e no pump (ex.: Reduce to Ashes, Magma Spray, Scorching Dragonfire, Wilt in the Heat, Lava Coil?, Fiery Temper?, Khaaaaaaaaaaaannn!, Pump: Feed the Swarm? ...)
- **L64.** BUG: "volta do cemitério com marcador" (WithCountersType) era ignorado: +1/+1, -1/-1, marcador de habilidade, finalidade (ex.: Sand Golem, Generous Revival, Gallia, Persist, Aberrant Return, Metamorphosis Fanatic, Unbreakable Bond, Mirko, Rydia, Admiral Brass, Wolfbat, Season of the Burrow...)
- **L65.** BUG: "não pode ser regenerada" (Destroy/DestroyAll NoRegen) era ignorado fora do gatilho (ex.: Fatal Blow, Death Bomb, Grotesque Hybrid, Wrath of God, Damnation, Day of Judgment, Terror, Doom Blade?, Smother, Incinerate (dano)...)
- **L66.** Ficha pro jogador-alvo (TokenOwner Targeted/TargetedPlayer) ia pro "outro jogador" e não pro alvo escolhido (multiplayer) (ex.: Hunted Horror, Ox Drover, Forbidden Orchard, Cybernetica Datasmith, Prismari Command, Gravedig?, Brigid's Command...)
- **L67.** BUG: "você pode" (Optional) em sacrificar/moer/descartar/comprar era obrigatório; "descarte N a não ser que descarte um X" (UnlessType) descartava N sempre (ex.: Yawgmoth Demon, God-Eternal Bontu, Crawling Sensation, Hedge Shredder, Glacial Dragonhunt, Evie Frye, Sibilant Spirit, Infiltration Lens; Compulsive Research, Thirst for Identity, Practical Research...)
- **L68.** Descarte pelo jogador do gatilho/alvo (TriggeredTarget/TriggeredPlayer/TargetedController/TriggeredCardController...), inclusive ao acaso (ex.: Skullknocker Ogre, Headless Specter, Urgoros, Necrogen Mists, Doom Foretold, Gloomlance, Dinrova Horror, Recoil, Blightning, Carnival, Oppression, Bereavement...)
- **L69.** Comprar: cada oponente (Opponent/Player.Opponent/Player.Other), o jogador-alvo de antes (TargetedPlayer), "você e o do gatilho" (ex.: Words of Wisdom, Archival Whorl, Valiant Batrider, Cut a Deal, Clockwork Fox, Master of the Feast, Memory Worm, Diviner Spirit, Black Widow, Tenuous Truce...)
- **L70.** "crie uma ficha e anexe este Equipamento a ela" (Attach Defined$ Remembered depois de Token RememberTokens) (ex.: Field-Tested Frying Pan, Midnight Angel Armor, Citizen's Crowbar, Shining Armor?, Kaldra Compleat?...)
- **L71.** BUG: Pump/PumpAll perpétuo ou permanente (Duration Perpetual/Permanent) acabava no fim do turno (ex.: Vladimir and Godfrey, Mace of Disruption, Davriel's Withering, Blighted Nightmare, Mycoid Resurrection, Begin Anew, By Elspeth's Command, Jaheira...)
- **L72.** BUG: "exile todas ... até esta carta sair do campo" (ChangeZoneAll Duration UntilHostLeavesPlay) exilava pra sempre (ex.: Temporary Lockdown, Consulate Crackdown, Aligned Hedron Network, Planar Guide?...)
- **L73.** BUG: Pump "enquanto você controlar esta" (AsLongAsControl) e "enquanto esta ficar virada" (UntilUntaps) acabava no fim do turno (ex.: Aegis Angel, Kyodai Soul of Kamigawa, Tale of Tinúviel, Ashnod's Battle Gear, Endoskeleton, Spirit Shield, Flamestick/Pearlspear/Frightshroud Courier...)
- **L74.** BUG: carta animada não contava como criatura nos filtros (fgTem) nem no "destrua todas as criaturas"; e o Animate ignorava a cor (Colors$/OverwriteColors$): terreno-criatura "verde" continuava incolor pra proteção, "destrua criatura não preta" etc. (ex.: Celestial Colonnade, Raging Ravine, Creeping Tar Pit, Golgari Keyrune, Genju of the Spires, Cave of the Frost Dragon, Mutavault (Colorless)...)
- **L75.** BUG: carta animada (terreno-criatura) não levava dano, não era alvo de "criatura alvo" nos efeitos e ficava fora de "dano em cada criatura" (ex.: Mutavault, Celestial Colonnade, Raging Ravine, Mishra's Factory, Gideon (criatura no turno), Gearhulks animados?... contra Lightning Bolt, Pyroclasm, Murder...)
- **L76.** Animada = criatura também em: filtro de poder/resistência/habilidade, maior poder, poder da própria carta, vínculo/toque mortal/infectar de quem causa dano, "criatura morreu", shroud/hexproof, sacrifício e P/R na tela (ex.: Mutavault, Hissing Quagmire (toque mortal), Restless Vents, Celestial Colonnade, Mishra's Factory, Lavaclaw Reaches...)
- **L77.** BUG: "ponha todas as criaturas de todos os cemitérios no campo sob seu controle" (ChangeZoneAll GainControl) devolvia cada uma pro campo do próprio dono (ex.: Grimoire of the Dead, Rise of the Dread Marn?, Liliana's Contract?, Profane Command?...)
- **L78.** BUG: "ponha todas ... no campo viradas" (ChangeZoneAll Tapped$ True) entravam desviradas (ex.: Planar Birth, Aftermath Analyst, Hedge Shredder, Splendid Reclamation?, Brought Back?, Wake the Dead?...)
- **L79.** BUG: turno extra ignorava o número (NumTurns$ 2/X), o jogador-alvo e o "você perde o jogo no fim dele" (Final Fortune, Last Chance) (ex.: Time Stretch, Teferi Master of Time (ult), Ral Zarek (X por moedas)?, Sage of Hours (X), Stitch in Time...)
- **L80.** BUG: "ponha no campo virada e atacando" (ChangeZone Attacking$ True) entrava parada (ex.: Minion of the Mighty, Arni Metalbrow, Preeminent Captain, Paladin Elizabeth Taggerdy, Warcry Phoenix, Nemesis Phoenix, Phoenix Chick, Grim Reaper?, Alesha...)
- **L81.** BUG: condição "CheckSVar$ X | SVarCompare$ GE1" (sem o prefixo Condition) era ignorada em 92 cartas: o efeito acontecia sempre (ex.: Tectonic Edge, Just Fate, Command of Unsummoning, Heavy Fog, Tapestry of the Ages, Endless Atlas, Glistening Sphere, Cult Conscript, Proctor of Potential, Rally the Troops...)
- **L82.** BUG: ficha "ganha ímpeto até o fim do turno" (Token PumpKeywords) vinha sem; "ganha a sua escolha de X ou Y" (Pump KWChoice) não dava nada; "volta pro campo transformada" (ChangeZone Transformed) voltava pela frente (ex.: Sokenzan, Mardu Monument, Old Hob, Alleycat Blues, Siege-Gang Lieutenant, Legion Warboss; Veteran Warleader, Alchemist's Gift, Assassin Initiate, Urza's Avenger; Startled Awake, Ojer Taq, Radiant Grace, Accursed Witch...)
- **L84.** BUG: número de modos que depende de algo (CharmNum$ Count$Compare ..., Delirium, Kicked) virava NaN: a escolha ficava sem limite; e "se você controla um comandante" (IsCommander) não era lido (ex.: Jeska's Will, Kamahl's Will, Weave the Nightmare, Will of the Mardu, Klauth's Will, Collective Override, Let's Play a Game, Prophetic Titan, Inscription of Insight...)
- **L85.** BUG: filtros do Forge em minúscula que o fgProp não conhecia caíam no fgAv e davam TRUE (aceitava qualquer carta) (ex.: Fatal Blow / Ogre Siegebreaker / Orzhov Euthanist (wasDealtDamageThisTurn), War Machine / Avenging Arsenal (modified), Whiplash (equipped), Blessed Reversal (attackingYou), Breeches (inZoneBattlefield), Slimefoot's Survey (hasABasicLandType), Rishadan Brigand (canProduceMana), Clockwork Steed (attackedThisCombat), blocked/unblocked, blockingSource/blockedBySource, hasKeywordX, basePowerEQ1, suspended, foretold...)
- **L86.** BUG: filtros em Maiúscula que o fgProp não conhecia caíam no fgTem e davam FALSE: "outra criatura" (StrictlyOther, 130 cartas) nunca batia (ex.: Bolt Hound, Loyal Unicorn, Elspeth Tirel (ult), Genju (StrictlySelf), Celestial Regulator (HasCounters), Vanishing Verse (MonoColor), Outlaws' Fury (Outlaw), Kjeldoran Pride (EnchantedBy), Mace of Disruption (EquippedBy)...)
- **L87.** BUG: filtro "que aquele jogador controla" (ControlledBy TriggeredTarget/TriggeredDefendingPlayer/TriggeredPlayer, DefenderCtrl, TargetedPlayerCtrl, ControlledBy TargetedOrController) dava false: sem alvo legal / dano em ninguém (ex.: Trygon Predator, Latulla's Orders, Shockmaw Dragon, Fiend Binder, Floral Spuzzem, Hellkite Whelp, Ancient Hellkite, Chandra Nalaar, Bonfire of the Damned, Flame Wave, Chandra's Flame Wave, Etrata...)
- **L88.** Mais filtros que dependem do contexto e davam false: ExiledWithSource, sameName (mesmo nome do alvo), NotDefinedTargeted, TriggeredTarget, Attached, IsRemembered (ex.: Bag of Holding, Induced Amnesia, Worldgorger Dragon; Bile Blight, Echoing Courage/Decay; Flames of the Raze-Boar, Nova Flame, Waltz of Rage; Eaten by Spiders, Blastfire Bolt; Rebellion of the Flamekin, Mardu Charm, Doors of Durin...)
- **L89.** BUG: "todas as criaturas"/"as criaturas dos oponentes" (pumpTodos sem YouCtrl) só mexia no MEU campo: Massacre Wurm, Shrivel, Suicidal Charge, Dinosaur Stampede... (223 cartas) (ex.: agora manda evento pumpTodosV e cada mesa aplica nas suas (ctx.eu = quem lançou, então OppCtrl bate certo). + PumpAll com proteção de cor e "não desvira" (Akroma's Will, Cone of Cold, Teroh's Vanguard))
- **L92.** "devolva a carta exilada por esta" (ChangeZone Defined$ ExiledWith, Exile → Hand/Battlefield/Graveyard): Journey to Nowhere, Leonin Relic-Warder, Parallax Tide, Champions (behold), Ugin's Labyrinth... (ex.: o exila agora marca exS = a carta que exilou; op exComVolta procura no exílio de todo mundo (evento). + custo "behold um X e exile" (RaiseCost BeholdExile<1/X>) no xConjura)
- **L94.** "destrói/devolve aquela criatura no fim do combate" (DelayedTrigger EndCombat lembrando TriggeredTarget/Attacker/Blocker): Basiliscos, Venomous Dragonfly, Ohran Viper, Aether Membrane, Wall of Tears... (ex.: os gatilhos de bloqueio e de dano em criatura põem a outra criatura em tc.tk, e o atrasa guarda o tc → DelayTriggerRemembered vira TriggeredCard (tk))
- **L95.** BUG: saiV com si+tk/td (ChangeZone Defined$ TriggeredCard...) olhava o si primeiro e mandava a PRÓPRIA carta: Storm Cauldron, Dissipation Field, Hixus, Grasping Giant, Cunning Evasion, Aether Membrane (ex.: e si+mesmo (o cabeçalho põe si antes de mesmo): Grey Knight Paragon, Meticulous Excavation)
- **L98.** BUG: alvo jogador NUNCA é perguntado (xPedeAlvos pula target player/opponent); o padrão do motor é o oponente em foco (xOutro), como o mill faz (ex.: (a) descQ/exMaoV/TargetedPlayerCtrl sem P: no al usam xOutro. (b) "All" com ValidTgts Player/Opponent (= as cartas que aquele jogador controla) pegava TODO MUNDO, inclusive as suas:)
- **L102.** BUG: Animate só de cor ("vira branca até o fim do turno") saía [] e LEVAVA O ALVO junto: o "vire aquela criatura" seguinte (mesmo) ficava sem alvo. Niveous Wisps, Cerulean Wisps, Indigo Faerie, Cloudchaser Kestrel... (ex.: + dano "àquele jogador" depois de alvo jogador (que nunca é perguntado): Structural Collapse, Hit, Hellhole Rats, Aggressive Sabotage → cai no oponente em foco)
- **L104.** BUG: xFilV filtrava com src:'' → "outra" (Other/StrictlyOther) sempre batia e "esta"/"presa a esta" nunca: Elspeth Tirel (ult), Myojin of Cleansing Fire, Deathbringer Regent, Death-Rattle Oni se DESTRUÍAM; Dread Cacodemon/Thundermare se viravam (ex.: agora usa a carta que o xFaz está resolvendo (X.__itA.k); no xEvAplica o X.__itA é zerado (lá não tem item))
- **L107.** conta compras e descartes do turno: Count$YouDrewThisTurn e PlayerCountPropertyYou$CardsDiscardedThisTurn (Fractal Anomaly, Fists of Flame, Change of Fortune, Dihada's Ploy, Jiang Yanggu) (ex.: modo 'todas' (novo): troca todas as ocorrências (as 20 compras do motor))
- **L115.** BUG: "o que voltou/foi destruído" não era lembrado: Reanimate perdia 0 de vida, Mirkwood Elk ganhava 0, Fumigate/Righteous Fury ganhavam 0, Death Begets Life comprava 0 (ex.: doCemAlvo: o xDoCem devolve as cartas e o resto continua com lemb; todos/mataV: it.rem = destruídas suas + as do oponente que batem (pela visão do campo dele; não desconta indestrutível))
- **L117.** BUG: busca (Rampant Growth, Cultivate, Emergent Sequence...) punha o terreno no campo SEM xEntrou: não disparava landfall nem contava como "entrou neste turno" (ex.: + ThisTurnEntered vira conta da hora do passo ({q:'entT'}); + passo lembT sem nada lembrado usa o último alvo (Rise and Shine, Cyclone Sire, Candela: o alvo virava 0/0 e morria))

## Achados
- O motor não disparava gatilho de bloqueio: agora dispara (L13) "When/Whenever this creature blocks" ao confirmar os bloqueios e "becomes blocked" do lado de quem ataca; "attacks or blocks" também vale no gatilho de ataque.
- O limite de terreno por turno era fixo em 1 (Azusa, Exploration, Oracle of Mul Daya não funcionavam): agora é `xTerMax()` (L19), que soma as estáticas "additional land(s) on each of your turns" e os efeitos "neste turno".
- A criatura não perdia habilidade nunca: agora `c.kD` (L16) tira as palavras-chave até o fim do turno, dentro do xPT.
- **Bug antigo corrigido (L21):** `Count$Compare Y GE1.A.B` com Y que só se sabe na hora (alvo, marcadores) escolhia sempre o "senão" calado (fgCmp em objeto). Agora vira `{q:'cmp'}` e o rv resolve na hora; os resultados também podem ser SVar.
- **Bug antigo corrigido (L32):** gatilho de emblema guardava as contas da hora em que ganhou o emblema (Liliana, the Last Hope dava sempre 2 zumbis). Agora o emblema guarda o script (`g.re`) e reprocessa na hora que dispara.
- **Bug antigo corrigido (L33):** ficha com P/T variável (`..._total_artifacts`, Construct do Urza's Saga, Spirit do Hallowed Haunting) virava 0/0 e morria. Agora `c.tkD` guarda o filtro e o xPT soma na hora; a info vai junto no `fichaD`.
- **Bug antigo corrigido (L56):** condição `ConditionCheckSVar` comparando com outra SVar (`GTY`, `LEX`) ou com conta que só se sabe na hora fazia o `fgCond` descartar o passo calado (Pelt Collector nunca ganhava marcador, Claim Jumper nunca pegava a 2ª Plains). Agora vira `se` com `{q:'cmp'}` resolvido na hora. Por isso 9 cartas que contavam como prontas (o passo sumia) agora aparecem como não feitas, que é o certo: Advice from the Fae, Agadeem Occultist, Chaos Moon, Disrupting Shoal, Glissa Sunseeker, Hisoka Minamo Sensei, Peer Pressure, Survival Cache, Titan's Presence.
- **Bug antigo corrigido (L58):** "exile alvo até esta sair do campo" (`Duration$ UntilHostLeavesPlay`) só voltava se o alvo fosse seu; na criatura do oponente (Banisher Priest, Brutal Cathar, Portable Hole...) virava exílio pra sempre. Agora o dono marca `exAte` na carta exilada (`xEfCarta` op `exAteO`) e, quando a carta que exilou sai, o `xExAteVolta` avisa todo mundo (`xEvia` op `exAteV`).
- **Bug antigo corrigido (L59):** `AtEOT` (exile/sacrifique/destrua no fim do turno) era ignorado em `Token` e `Pump`: a ficha do Geist of Saint Traft, Daring Piracy, War Effort... ficava pra sempre, e o Crazed Armodon/Pyric Salamander nunca morriam. Agora a ficha nasce com `exF`/`sacF`/`desF` (o fim do turno já tratava `exF`/`sacF`; `desF` é novo e destrói via `xEfCarta`), e o Pump marca o alvo com o op `fimF`. 3 cartas que contavam como prontas agora aparecem como não feitas (Force of Rage: sacrifica na manutenção; Junkyo Bell e Soulshriek: pump X que dá 0 na leitura).
- **Bug antigo corrigido (L60):** Pump/PumpAll "até o seu próximo turno" (`Duration$ UntilYourNextTurn`) acabava no fim do turno (Liliana, the Last Hope -2/-1, Blue Dragon...). Agora vira `pumpN`/`ktN`/`pumpTodosN`, que usam o `tpN`/`ktN`/`ateU` que já existiam (do `pumpProx`) e um `ttN` novo pra resistência, limpos no começo do próximo turno de quem lançou.
- **Bug antigo corrigido (L61):** "ganhe o controle enquanto esta estiver no campo" (`LoseControl$ LeavesPlay,LoseControl`: Mind Flayer, Roil Elemental, Vodalian Mindsinger...) era controle pra sempre. Agora o `entrega`/`recebe` leva `h` (a carta que tomou), a carta roubada guarda `ctlH`, e quando a que tomou sai do campo o `xExAteVolta` devolve pro dono.
- **Bug antigo corrigido (L62):** dano dividido entre alvos (`DividedAsYouChoose` com `TargetMax`) dava o total em cada alvo (Arc Lightning fazia 3+3+3). Agora vira `danoDiv`: o total fica em `it.dvR` e cada alvo recebe uma parte (o jogador escolhe no `prompt`, o bot divide igual, o último leva o resto), convertido em `dano` antes do cabeçalho do passo.
- **Bug antigo corrigido (L63):** "se a criatura morrer neste turno, exile em vez disso" (`ReplaceDyingDefined$ Targeted` em DealDamage/Pump: Magma Spray, Scorching Dragonfire, Reduce to Ashes...) era ignorado. Agora o op leva `exM`, o alvo ganha `c.exM` (turno) antes do dano e o `xMorre` exila no lugar.
- **Bug antigo corrigido (L64):** "volta do cemitério com marcador" (`WithCountersType` em doCem/doCemAlvo) era ignorado. Agora o op leva `wc` e o `xWc` põe +1/+1 ou -1/-1 (`cnt`), atordoamento (`stun`), marcador de habilidade (`kwC`, novo, somado no xPT) ou finalidade (`fin`, novo: o `xMorre` exila no lugar). Persist volta 1/1, Metamorphosis Fanatic dá vínculo com a vida.
- **Bug antigo corrigido (L65):** "não pode ser regenerada" (`NoRegen$ True` em Destroy/DestroyAll: Wrath of God, Damnation, Terror...) só era lido no gatilho do L24. Agora o `destroi` com alvo leva `nr` (marca `nRg` no alvo antes) e o `todos` passa `nr` pro `xTodos` em todos os jogadores.
- **Bug antigo corrigido (L67):** "você pode" (`Optional$ True` / `OptionalDecider$ You`) em sacrificar/moer/descartar/comprar era obrigatório. Agora o op leva `opq` e, pra pessoa, um `confirm` antes do passo (recusar pula e conta como "não fez"; o bot sempre faz). E "descarte N a não ser que descarte um X" (`UnlessType`: Compulsive Research, Thirst for Identity...) descartava N sempre; agora é `descUn` (descarta 1 do tipo se tiver e quiser).
- **Bug antigo corrigido (L71):** Pump/PumpAll com `Duration$ Perpetual` ou `Permanent` (Davriel's Withering, Vladimir and Godfrey, Mace of Disruption, Blighted Nightmare, Jaheira...) acabava no fim do turno. Agora vira `pumpPp`/`ktPp`/`pumpTodosPp`, que gravam nos campos perpétuos `pP/pT/pK` (não zeram no fim do turno). Fica de fora quem tem `PumpZone` (mão/grimório) ou `LeaveBattlefield`.
- **Bug antigo corrigido (L72):** `ChangeZoneAll` campo→exílio com `Duration$ UntilHostLeavesPlay` (Temporary Lockdown, Consulate Crackdown, Aligned Hedron Network) exilava pra sempre. Agora o `zonas` leva `ate`, cada exilada ganha `exAte` = fonte (inclusive no campo dos outros, via `h` no evento) e a fonte não exila a si mesma; o `xExAteVolta` do L58 devolve tudo quando ela sai.
- **Bug antigo corrigido (L73):** Pump com `Duration$ AsLongAsControl` (Aegis Angel, Kyodai, Tale of Tinúviel) ou `UntilUntaps` (Ashnod's Battle Gear, Endoskeleton, Spirit Shield, os Couriers) acabava no fim do turno. Agora é `pumpH`: a carta guarda `hB=[{s:fonte,m:'ctl'|'tap',p,t,kws}]` e o `xHB` (chamado no `xPT`) só soma enquanto a fonte estiver em algum campo (e virada, no `tap`); quando não vale mais, sai da lista.
- **Bug antigo corrigido (L74):** carta animada (terreno-criatura: Mutavault, Celestial Colonnade, Creeping Tar Pit...) não contava como criatura no `fgTem` (todo filtro `Creature`: alvo de "destrua a criatura", "criaturas que você controla"...) nem no `xTodos` (Wrath of God não destruía). Agora `fgTem('Creature')` olha `c.ani.cri` e o `xTodos` usa `xCri`. E o Animate passa a respeitar `Colors$`/`OverwriteColors$` (`ani.cor`/`ani.ow`, lidos no `fgCores`); `ChosenColor` continua sem cor.
- **Bug antigo corrigido (L75), irmão do L74:** a carta animada também não levava dano (`xEfCarta` dano só marcava `c.dn` com `i.cri`: Lightning Bolt num Mutavault atacando não fazia nada), não aparecia como alvo de "criatura alvo" nos efeitos (`xAlvosEf`, `xAlvos`), e ficava fora do `xFiltro`, do `xTodosDano`, do `danoTodos` com filtro e do `autoDano`. Tudo isso agora usa `xCri(c)`, e no `xFaz` também: poder/resistência do alvo (`L0`), dano excedente, dano com filtro, pump dobrado, `rpPumpVen` e `autoDano`. Os outros `.cri` do `xFaz` são de cartas fora do campo (mão, cemitério, grimório), onde animação não existe.
- **L76 (resto do mesmo bug):** também passam a usar `xCri`: `fgProp` (poder/resistência ≥ N, `withX`, maior/menor poder), `fgConta` `Count$CardPower` da própria carta, `xDanoF` (vínculo/toque mortal/infectar de quem causa o dano e infectar em quem leva), `xMorre` ("uma criatura morreu": morbid, gatilhos de morte; o `cr0` é lido antes do reset), `xBlinda` (shroud/hexproof dado pela animação), `xSacr` ("sacrifique uma criatura") e `xC` (mostrar P/R do terreno animado na tela).
- **Bug antigo corrigido (L77):** `ChangeZoneAll` de cemitério/exílio pro campo com `GainControl$ True` (Grimoire of the Dead) mandava o `zonas` pra cada jogador, e cada um botava as próprias cartas no próprio campo. Agora o `zonas` leva `gc`: as minhas vêm pro meu campo e os outros recebem `daZ`, tiram as cartas que batem e mandam via `recebe` (com `dono0`). Só pra filtro neutro (sem You/Opp/Ctrl/Remembered/Top...) e sem `ChangeNum`; o resto continua como antes.
- **Bug antigo corrigido (L78):** `ChangeZoneAll` pro campo com `Tapped$ True` (Planar Birth, Aftermath Analyst, Hedge Shredder) entrava desvirado; agora o `zonas` leva `tap` e o `xZonas` respeita.
- **Bug antigo corrigido (L79):** `AddTurn` virava sempre `{op:'extra'}` (1 turno, pra você): Time Stretch e o ultimate do Teferi, Master of Time davam 1 turno em vez de 2. Agora `extra` leva `n` (`NumTurns`) e `al` (jogador-alvo). Regressão honesta: Sage of Hours (X = marcadores removidos no custo / 5) agora fica parcial; antes dava 1 turno sempre. E `ExtraTurnDelayedTrigger` (Final Fortune, Last Chance, Warrior's Oath, Chance for Glory: "no fim desse turno você perde o jogo") era ignorado, dando turno extra de graça; agora o `extra` leva `perde`: grava `e.perdeT` = próximo turno + extras já na fila, e no fim desse turno (no `xBotao`) a vida vai a 0. Kang e Alchemist's Gambit (efeito diferente no turno extra) ficam parciais.
- **Bug antigo corrigido (L84):** `Charm` com `CharmNum$` que não é número (Jeska's Will, Kamahl's Will, Will of the Mardu: "se você controla um comandante, escolha os dois"; Let's Play a Game: delirium; Inscriptions: kicker) virava `n:NaN` (33 cartas) e a escolha de modos ficava sem limite. Agora o `modal` leva `cn`/`csv` e o `xModo` calcula com `fgConta` na hora de conjurar (se não der número, fica o máximo). E `IsCommander` passou a ser lido no `fgProp` (`c.cmd`); antes "Card.IsCommander" nunca batia.
- **Bug antigo corrigido (L85):** filtro do Forge em minúscula que o `fgProp` não conhecia caía no `fgAv` e devolvia `true` (aceitava qualquer carta, calado). Lidos agora: `wasDealtDamageThisTurn` (Fatal Blow matava qualquer criatura; usa `c.dn` ou o novo `c.dnT`), `modified`, `equipped`, `attackingYou`, `attackedThisCombat`, `faceDown`, `inZoneBattlefield`, `hasABasicLandType`, `canProduceMana`, `blocked`/`unblocked`, `blockingSource`/`blockedBySource`, `hasKeywordX`, `basePower/baseToughness` + comparação, `suspended`, `foretold`. Pra achar outros: rodar `fgProp` com `fgAv` trocado em todas as propriedades de filtro (`ValidTgts`, `ChangeType`, `Count$Valid`...), como faz o `fgSpecOk`; muitos que sobram são de linha de gatilho (que é por texto) ou `cmcLEX` (só resolve com o X da carta).
- **Bug antigo corrigido (L86), o lado oposto do L85:** propriedade em Maiúscula que o `fgProp` não conhecia caía no fim do `fgTem` (teste de subtipo) e dava `false` calado. O pior: `StrictlyOther` (130 cartas, "cada outra criatura que você controla": Bolt Hound, Loyal Unicorn, ultimate da Elspeth Tirel) nunca batia. Lidos agora: `StrictlyOther`, `StrictlySelf`, `HasCounters`, `MonoColor`, `Outlaw`, `EnchantedBy`/`EquippedBy`. Pra achar o resto: trocar o `fgTem` por um que anota quando chega no fim com palavra que não é tipo de carta (script em `props4.js` no rascunho da sessão). Ainda sobram: `EffectSource`, `ControlledBy X`, `ExiledWithSource`, `TargetedPlayerCtrl`, `Attached`, `RememberedPlayerCtrl`, `DefenderCtrl`, `Activator`, `ChosenCtrl`, `IsImprinted`, `PromisedGift`.
- **Bug antigo corrigido (L87):** "que aquele jogador controla" no filtro dava `false`: Trygon Predator, Latulla's Orders, Shockmaw Dragon, Fiend Binder, Hellkite Whelp (`ControlledBy TriggeredTarget/TriggeredDefendingPlayer/TriggeredPlayer`), Ancient Hellkite (`DefenderCtrl`), Chandra's Flame Wave (`TargetedPlayerCtrl`), Chandra Nalaar, Bonfire of the Damned (`ControlledBy TargetedOrController`) não achavam alvo ou não davam dano em ninguém. Agora o `fgProp` lê esses, usando `X.__tcA` (o `tc` do gatilho, posto pelo `xGatTx` na hora de escolher alvo e pelo `xFaz` ao resolver) e `X.__alA` (alvos já escolhidos: o `al` do `xPedeAlvos` ou o `it.al`). Evento com esse tipo de filtro leva `alA`/`tcA` e o `xEvAplica` põe no começo.
- **L88 (mesma família):** também liam `false`: `ExiledWithSource` (Bag of Holding, Induced Amnesia, Worldgorger Dragon: "as cartas exiladas por esta"; usa `c.exS` = `ctx.src` ou o item que resolve), `sameName` (Bile Blight, Echoing Courage: mesmo nome do alvo), `NotDefinedTargeted` (Nova Flame, Waltz of Rage: "cada outra criatura"), `Attached` (Eaten by Spiders: equipamentos presos ao alvo), `TriggeredTarget` e `IsRemembered` (lembradas do item; `X.__itA` = item que o `xFaz` está resolvendo).
- **Bug antigo corrigido (L89), grande:** `pumpTodos` sem `YouCtrl` no filtro ("todas as criaturas", "criaturas dos oponentes") só mexia no campo de quem lançou: Massacre Wurm, Shrivel, Suicidal Charge, Dinosaur Stampede e mais ~220 cartas não faziam nada no oponente. Agora o `xFaz` manda o evento `pumpTodosV` e o `xEvAplica` aplica no campo de cada um com `ctx.eu = v.de` (quem lançou), então `OppCtrl`/`YouDontCtrl` batem certo. O reset no `xTurno` roda em toda troca de turno, então o -X/-X some no fim do turno pros dois. O `PumpAll` agora também aceita `Protection from <cor>/each color` (vira `pr` → `c.prT`) e o HIDDEN "doesn't untap" (`nd` → `nDesv`): Akroma's Will, Teroh's Vanguard.
- **L90:** o mesmo buraco no `pumpTodosPp` (pra sempre) e no `pumpTodosN` (até o seu próximo turno): Sleep, Mouth of the Storm, V'Ger, Behold the Unspeakable, Breaching Leviathan. O `pumpTodosV` leva `md:'Pp'|'N'` (e `tn` pro `ateT`).
- **L91:** `Defined$ TargetedCard` agora vale como `Targeted` (o alvo do pai), trocado logo no começo do `fgPasso`: Will of the Sultai. E o op novo `criDanoDono` ("cada criatura causa N de dano ao seu controlador", RepeatEach Creature + DealDamage RememberedController): Rakdos Charm; vai por evento pros outros.
- **L92:** "devolva a carta exilada por esta" (`ChangeZone Defined$ ExiledWith`, Exile → Hand/Battlefield/Graveyard), 29 cartas: Journey to Nowhere, Leonin Relic-Warder, Parallax Tide, Ugin's Labyrinth, os Champions. O `exila` comum agora marca `exS` = a carta que exilou (vai no `x` do `xNoAlvo`, então funciona no campo do oponente), e o op `exComVolta` procura no exílio de todo mundo (evento) com `xExComVolta(s,z)`. Cuidado: o `xReset` dá chave nova à carta, então a exilada se acha pelo objeto, não pela chave velha. Custo novo "behold um X e exile" (`RaiseCost Cost$ BeholdExile<1/X>`) no `xConjura`: escolhe do campo ou da mão e exila marcando `exS` com a chave pós-lançamento (que é a mesma que a carta terá no campo); o leitor de redução de custo pula esse RaiseCost.
- **L93:** "o oponente revela a mão, você escolhe e exila" (ChangeZone Hand → Exile, `Chooser$ You`, alvo jogador): Tidehollow Sculler. Reusa o `descV`/`xDescV` do Thoughtseize com `z:'exi'` (marca `exS`; com `Duration$ UntilHostLeavesPlay` marca `exAteM` e põe `exO` na fonte, e o `xExAteVolta` devolve pra mão). Lembrete: `target opponent/player` não conta no `xPrecisaAlvo`, o jogador vem de `it.al` (P:uid).
- **L94:** "destrói/devolve aquela criatura no fim do combate" (DelayedTrigger `Phase$ EndCombat` lembrando `TriggeredTarget/Attacker/Blocker`), ~30 cartas: Basiliscos, Venomous Dragonfly, Ohran Viper. Os gatilhos de bloqueio (`xBlqMeus`/`xBlqGat`) e o de dano em criatura põem a outra criatura em `tc.tk`, e o `atrasa` guarda o `tc`; então o `DelayTriggerRemembered` do Execute vira `TriggeredCard` (`tk:1`). Recusa quando o op sai com `si` (ChangeZone pra mão vira `saiV si:1`, que devolveria a própria carta: corrigido no L95, então Aether Membrane e Wall of Tears entram).
- **Bug antigo corrigido (L95):** `saiV` com `si` e `tk`/`td` juntos (ChangeZone `Defined$ TriggeredCard`) olhava o `si` primeiro e mandava a **própria** carta: Storm Cauldron, Dissipation Field, Hixus, Grasping Giant, Cunning Evasion. Agora `tk`/`td` vem antes (usa o `t` do cabeçalho; no campo do outro vai por `xNoAlvo` volta/exila). Também `si`+`mesmo` (o cabeçalho põe `si` antes de `mesmo`, então o case usa o `ult`).
- **Bug antigo corrigido (L96):** `Branch` com `ValidTgts` perdia o alvo (os ramos usam `Defined$ Targeted` = `mesmo`, sem ninguém escolher): Grey Knight Paragon se exilava, Meticulous Excavation, Rancid Earth, Epicenter. Agora sai um op `alvoB` (não faz nada, só escolhe o alvo) na frente dos `se`.
- **Bug antigo corrigido (L97), grande:** "jogador alvo descarta" (`Discard` com `ValidTgts$ Player/Opponent` e sem `Defined`) caía no `df='You'` e virava `descarta`: **quem lançou** descartava. Haunting Hymn, Mind Burst, Cabal Inquisitor, Mind Rot, Mind Twist... Agora vira `descQ` com `q:'alvo'`, `so:'P'`. As com `DiscardValid`/`RememberDiscarded` no alvo ficam recusadas (13: Mind Warp, Abandon Hope, Tormented Thoughts...), antes faziam errado. Cuidado com o `N('NumCards')??1` do código antigo: conta não lida vira 1 calado. Conta nova `Count$IfCastInOwnMainPhase.A.B` (fase 1 ou 3 no seu turno).
- **Bug antigo corrigido (L98), grande:** o `xPedeAlvos` **nunca pergunta** alvo jogador (`xPrecisaAlvo` pula `target player/opponent`); o padrão do motor é o oponente em foco (`xOutro()`), como o `mill` já fazia. Então: (a) `descQ`, `exMaoV` e o `TargetedPlayerCtrl` do L87 caem no `xOutro()` quando não há `P:` no `al`; no evento, quem lança já manda `'P:'+xOutro()` dentro do `alA` (no recebedor o `xOutro()` seria quem lançou). (b) Os "All" com `ValidTgts$ Player/Opponent` (= as cartas daquele jogador) pegavam **todo mundo, inclusive as suas**: Overwhelming Forces, Behold the Power of Destruction, Ajani Vengeant −7, Primeval Light, Marsh Casualties, Sleep. Agora o `ValidCards` ganha `+TargetedPlayerCtrl` no começo do `fgPasso` (o `DestroyAll` aceita esse filtro e vira `mataV`). Falta: o "compre 1 por criatura destruída" do Overwhelming Forces dá 0 (a destruição é na mesa do outro). (c) `Dig`/`DigUntil` com `ValidTgts$ Opponent` e sem `Defined` viravam `cava`/`cavaAte`/`exiJoga`/`exiJogaJa`, que mexem no **seu** grimório: Mind Funeral, Thoughtpicker Witch, Villainous Wealth, Ornate Kanzashi e mais ~23. Agora recusadas (o `siphon`, que já tinha alvo, continua: Gonti, Siphon Insight).
- **L99 (mesma família):** `xQuemJ('alvo')` sem nenhum alvo escolhido devolvia `''`, então "jogador alvo cria fichas / recebe veneno / fica com vida X" não fazia nada (Hunted Horror, Forbidden Orchard, Dark Salvation...). Agora, se o `it.al` não tem alvo nenhum, cai no `xOutro()`. Ficha com `ValidTgts$ Player` sem `IsCurse` ("jogador alvo cria": Dark Salvation, Brigid's/Prismari Command, Gravedig) usa você como padrão (`pe:1`). Ideia pra depois: perguntar o jogador de verdade no `xPedeAlvos` (hoje só tem sentido no 1x1).
- **L100:** custo opcional "pague N de energia: quando fizer, ..." (`ImmediateTrigger Cost$ PayEnergy<N>`): `fgCustoK` dá `{t:'energia'}` e o `pagaK` desconta de `e.pc.energy`. Riddle Gate Gargoyle, Filigree Racer.
- **Bug antigo corrigido (L101), só contra o bot:** `XBOT` é a string `"1"`, então `quer`/`pode` = `"1"` e o `(quer===!!s.sw)` dava falso: o bot **pagava** o custo e o efeito **não** acontecia (`pagaK` e o `pagaOu` de descarte). Agora `!!(...)`. Cuidado com `===` em valor que vem de `XBOT||confirm(...)`.
- **Bug antigo corrigido (L102):** `Animate` só de cor ("vira branca até o fim do turno") saía `[]` e **levava o alvo junto**, então o "vire aquela criatura" seguinte (`mesmo`) ficava sem alvo: Niveous Wisps, Cerulean Wisps, Indigo Faerie, Cloudchaser Kestrel. Op novo `corT` → `c.corT={cor,ow,perm,t}` lido no `fgCores` (vale só no turno `t`, a não ser `perm`; limpo no `xReset`). Não usei `c.ani` porque o `xPT` espera `ani.kws`. E o `dano` com `mesmo` sem alvo nenhum (o alvo jogador nunca é perguntado) cai em `'P:'+ou`: Structural Collapse, Hit, Hellhole Rats, Aggressive Sabotage.
- **L103:** `Pump` com alvo que saía `[]` ("+X/+X" com X=0 na hora de ler, ou só `KWChoice`) também levava o alvo; agora sai `pump` +0/+0 no alvo, que segura o alvo pros passos seguintes: Rattleback Apothecary, Golem Artisan, Orcish Medicine. Ainda sobram `Animate` só de tipo (Thermal Flux, Kukemssa Serpent, Imagecrafter) saindo vazios.
- **Bug antigo corrigido (L104):** o `xFilV` (usado por `mataV`, `viraV`, `desviraV`, `danoTodos` com filtro, `animaTodos`, conta `vv`) filtrava com `src:''`, então "outra" (`Other`/`StrictlyOther`) sempre batia e "esta"/"presa a esta" nunca: Elspeth Tirel (ult), Myojin of Cleansing Fire, Deathbringer Regent, Death-Rattle Oni **se destruíam**; Dread Cacodemon, Thundermare se viravam. Agora usa a carta que o `xFaz` está resolvendo (`X.__itA.k`); o `xEvAplica` zera o `X.__itA` (evento não tem item).
- **L105:** no evento, o `X.__alA`/`X.__tcA` só era trocado se viesse `alA`/`tcA`; senão ficava o **velho** (de outra mágica). Agora zera sempre. E `Attached`/`sameName`/`NotDefinedTargeted`/`TriggeredTarget` no filtro também mandam `alA`.
- **L106:** contas `Count$Bargain.A.B` (igual `Bargained`) e `Count$LastStateBattlefieldWithFallback V` (= `Count$Valid` no campo): Torch the Tower, Jaws of Stone, Volcanic Wind.
- **L107:** conta as compras (`xTT().cmp`) e descartes (`xTT().dsc`) do turno: `Count$YouDrewThisTurn` e `PlayerCountPropertyYou$CardsDiscardedThisTurn` viram `{q:'cmpT'}`/`{q:'dscT'}` calculados **na hora do passo** (Change of Fortune conta o que acabou de descartar). As 20 compras do motor (`e.mao.push(e.bib.shift())`) passam por `xCmp1(e)`. O `patch_x1_27.py` ganhou o modo `'todas'` (troca todas as ocorrências).
- **Bug antigo corrigido (L108):** ficha com `RememberTokens` não ficava "lembrada", então "crie uma 0/0 e ponha X marcadores nela" fazia a 0/0 **morrer** sem os marcadores. 29 cartas que contavam como cobertas: Body of Research, Snarl Song, Deekah, Fractal Anomaly, Animal Friend, Primo, Gimbal. Agora o `ficha` com `rm:1` põe as fichas novas em `it.lemb`.
- **Bug antigo corrigido (L109):** "o oponente sacrifica X; você ganha/cria conforme o sacrificado" (`sacr` com `rm`) perdia o lembrado, porque o sacrifício acontece no **outro** jogador, por evento: Tribute to Hunger ganhava 0, Syphon Flesh criava 0 fichas. Agora é pergunta e resposta, igual ao `ghEsc`/`ghRes`: o `sacr` manda `rsp:id` e guarda o resto em `X.__sacW[id]`; o `xSacr` do oponente devolve `{op:'sacrRes',id,cs:[{n,k}]}`; o `xSacrRes` junta (espera todos os oponentes) e roda o resto com `rem`/`lemb`. **Atualize o `xSacr` do seu lado** pra responder (senão a mágica de quem tem a versão nova fica esperando). E o `ficha` com n=0 não cria mais 1 (`xFicha` força mínimo 1).
- **L110:** mesmo bug do L109 no **descarte** do oponente com lembrado: Hellhole Rats (dano = MV do descartado) dava 0; também Mishra's Command, Every Dream a Nightmare, Barbed Shocker. O `descOp` manda `rsp`, e quem descarta responde `sacrRes` (helpers `xEspera`, que registra a espera, e `xResp`, que responde).
- **L111:** "o jogador alvo sacrifica e **ele** ganha vida igual" (Devour Flesh) dava a vida pra quem conjurou: agora o `ganha` com `mesmo` apontando pra outro jogador manda a vida pra ele (o `sacr` de alvo guarda `ult0:'P:'+u`).
- **Bug antigo corrigido (L112):** o `sacrTP` ("aquele jogador sacrifica X; se não sacrificar, ...") perdia o lembrado **até no próprio jogador**: Woebringer Demon se sacrificava toda manutenção, Cruel Reality sempre fazia perder 5, Curse Artifact sempre dava 2, Doom Foretold sempre aplicava todas as punições. Agora usa a mesma espera do L109 (`xSacr` devolve a lista do que sacrificou). E o `compraQ` com `rm` guarda quantas comprou (Malignant Growth).
- **L113:** `descQ` no **próprio** jogador com lembrado (Apathy, Skullknocker Ogre quando é você): o descarte ao acaso agora guarda `it.lemb`, e o escolhido espera o descarte e continua. Com L109/L110 também ficam certos Desecration Demon, Deadly Brew, Braids's Frightful Return, Furnace Layer, Mind Roots, Fanatic of the Harrowing.
- **L114:** `mill` do **oponente** com lembrado (Mindshrieker: +X/+X pelo MV da carta moída do alvo) dava 0: o `mill` do oponente agora responde `sacrRes`. Sobra Your Mistake Is My Triumph (pôr no **seu** campo a carta moída do oponente), que não fiz.
- **Bug antigo corrigido (L115):** "o que voltou ou foi destruído" não era lembrado: **Reanimate perdia 0 de vida**, Mirkwood Elk ganhava 0, Fumigate e Righteous Fury ganhavam 0, Death Begets Life comprava 0. `xDoCem` devolve as cartas e o `doCemAlvo` continua o resto com `lemb`. `todos`/`mataV` põem `it.rem` = destruídas suas + as do oponente que batem, contadas pela visão do campo dele (`xContaOpV`; não desconta indestrutível nem regeneração).
- **L116:** mais "quantos foram" perdidos: `zonas` (Whirlpool Drake, Mindmoil: embaralhe a mão e compre igual), `saiV` escolhido (Barrel Down Sokenzan, First Responder, Abdel Adrian; agora continua o resto depois da escolha), `mataV` com `TargetedPlayerCtrl` na conta (Overwhelming Forces). **Bug:** "vire quantas criaturas quiser" (`Tap` com `CardChoices` + `AnyNumber`) virava **a própria carta**: Harmony of Nature, Marshaling the Troops, Devout Invocation, Jaddi Lifestrider, Guild Summit, Minas Tirith Garrison. Op novo `viraEsc` (o bot vira todas; gente escolhe pelo `xMarca`). `Tap CardChoices` sem `AnyNumber` agora recusa.
- **Bug antigo corrigido (L117):** o `busca` (Rampant Growth, Cultivate, Emergent Sequence...) punha o terreno no campo **sem `xEntrou`**: não disparava landfall nem contava como "entrou neste turno". Agora chama `xEntrou`. `Count$ThisTurnEntered_Battlefield_*` vira conta da hora (`{q:'entT'}`). Passo `lembT` sem nada lembrado usa o último alvo (Cyclone Sire agora fica 3/3).
- **Achado, NÃO corrigido (próximo passo):** o `xEfCarta` chama `xVarre` (checagem de estado) **no meio** da resolução, então "vira 0/0 e ganha N marcadores" morre antes dos marcadores: Rise and Shine, Emergent Sequence. Ideia: `xFaz` vira um embrulho que conta `X.__rsv`, o `xVarre` sai cedo se `X.__rsv>0`, e roda uma vez só no `finally`.
- Ideia pra depois: o bot no `viraEsc` vira todas as criaturas (perde bloqueadores).
- Ambergris, Agent of Balance: carta Alchemy com 6 gatilhos de ataque nos dados (no jogo é um só, sorteado); hoje dispara todos. Não mexi.
- **Bug antigo corrigido (L80):** `ChangeZone` com `Attacking$ True` ("ponha no campo virada e atacando": Minion of the Mighty, Arni Metalbrow, Preeminent Captain, Warcry/Nemesis Phoenix, Alesha...) entrava só virada. Agora `tutor`/`doCem`/`doCemAlvo` levam `atq` e o `xAtq(c)` marca `atk=2` e `alv` igual ao dos outros atacantes (ou o outro jogador), só na fase de combate do seu turno.
- **Bug antigo corrigido (L81):** a condição `CheckSVar$ X | SVarCompare$ ...` (sem o prefixo `Condition`) em linhas SP/DB não era lida por nenhum `case`: o efeito acontecia sempre (Heavy Fog, Deep Wood, Command of Unsummoning, Champion's Victory, Tapestry of the Ages, Rally the Troops...). Em AB ela já era checada na ativação pelo `fgCond` (sem prefixo), então lá fica como estava (checar de novo na resolução erraria quando o custo muda a conta). Agora o `fgPasso` troca por `ConditionCheckSVar`/`ConditionSVarCompare` quando não é AB. Contas novas: `fuiAtk` ("você foi atacado neste combate") e `opMax` com veneno e cemitério. Regressão honesta: Reset (`Count$FinishedUpkeepsThisTurn`).
- **Bugs antigos corrigidos (L82):** (1) `Token` com `PumpKeywords$` (Sokenzan, Mardu Monument, Old Hob, Siege-Gang Lieutenant, Legion Warboss) criava a ficha sem a habilidade; agora a `ficha` leva `ktE` (vira `kt`, some no fim do turno) ou `kw` se `PumpDuration$ Permanent`. (2) `Pump` com `KWChoice$` (Veteran Warleader, Assassin Initiate, Alchemist's Gift, os Avengers) ignorava a escolha (21 cartas não faziam nada); agora é o op `ktEsc` (bot pega a 1ª, pessoa escolhe no `prompt`). (3) `ChangeZone` com `Transformed$ True` (Startled Awake, Ojer Taq, Radiant Grace, Accursed Witch) voltava pela frente; agora `doCem`/`doCemAlvo` levam `trf` (`face=1` e enjoo recalculado).
- **Lote 82 (reports R0005, R0006, R0007 + pedido do Edigar), `ferramentas-deck/patch_x1_82.py`:**
  - **R0005 (bug):** a lista da vidência/"olhar o topo"/vigiar descontava `X.lst.n` a cada clique e, quando chegava a 0, caía no modo grimório inteiro (`X.eu.bib`) e mostrava a ordem toda. Agora guarda as cartas reveladas em `X.lst.ks`, tira cada uma que ganha destino e fecha a janela quando acabam.
  - **R0006 (bug):** o ⏩ ligado no turno do bot não via a etapa Final do bot (o bot passa em ~300 ms, o laço olhava a cada 700 ms) e seguia jogando o turno da pessoa até a Final dela (pulava a principal e o combate). Novo: `X.autoA={u,f,t0,tMin,def}` e trava estilo Arena em `sala.para.<uid>={vez,f,t,ts,ok}`. O jogador da vez (bot no `passo`, pessoa no `xBotao` fase/passa/atkok) não avança enquanto `xSegura()` devolve alguém. Trava antes de chegar vale 30 s sem batimento (renova a cada 10 s), depois de chegar vale 3 min. Quem parou aperta ▶ Continuar (`xBotao('segue')`). O ⏩ padrão, ao chegar na Final do oponente sem nada pra responder (`xTemResposta`), segue sozinho. Se virar o seu turno sem ter chegado no alvo, para na sua Principal 1.
  - **Pedido: automático até a fase X.** Clicar no nome de uma fase na barra (`li[data-fz]`) abre "Automático até…" com uma linha por jogador (sua vez / vez do bot) → `xBotao('fz:F:uid')` → `xAutoLiga(u,f)`. A fase-alvo fica com contorno azul. O automático passa o seu turno sozinho quando o alvo é no turno de outro (o descarte por limite de mão ainda pergunta).
  - **R0007 (sugestões):** bloquear com 2 cliques (sua criatura fica azul `.x1-selb`, os atacantes ficam com tracejado vermelho, clicar no atacante bloqueia; 2º clique na mesma abre o menu normal); setas de bloqueio do atacante até o bloqueador (`#x1-setasc`, azul = seus bloqueios, vermelho = do oponente); brilho do comandante na zona de comando (`xCbUI`): azul = dá pelo custo cheio + imposto, amarelo = só pelo custo do texto (More Than Meets the Eye, Ninjutsu de comandante), azul + amarelo = os dois.
  - Testado no Brave headless contra o bot: R0006 repetido (bot esperou na Final, depois do Continuar meu turno parou na Principal 1), alvo Principal 2 do bot a partir do meu turno (passou meu turno, bot ficou parado na Principal 2 dele até o Continuar), vidência 4 (topo/fundo/topo/topo: a lista encolhe e fecha, ordem certa), bloqueio com clique real de mouse (Serra bloqueou o Dreadmaw, seta aparece), Ultra Magnus com 4/5/7 terrenos (nada / amarelo / azul+amarelo; fora da principal: nada). Nenhum erro de JS.
- **Lote 83, relógio de turno igual ao Arena, `ferramentas-deck/patch_x1_83.py` (números PROVISÓRIOS, pedido do Edigar):** constantes no topo do bloco `/*RL4*/`: `RL_DEC` 60 s por decisão, `RL_ROPE` estopim nos últimos 20 s, `RL_EXT` 30 s por tempo extra, `RL_ACAO` clique na mesa garante 25 s, `RL_TOT` 30 min de cronômetro por jogador, `RL_TX0` começa com 1 tempo extra, `RL_TXMAX` 3.
  - Quem precisa agir: `xRelQuem()` (pilha → `s.pri`; bloqueio → defensores que faltam e estão sendo atacados; fase travada pelo automático → quem travou; senão `s.vez`).
  - Estado no pub: `e.rl={tx,sem,rel,ate,ropeT,perdeu,av5}`. `ate` = fim do estopim (os outros desenham o anel `.x1-rope` em volta do avatar). Ampulheta `⌛N` + cronômetro no placar (`xAmpChip`).
  - Acabou o tempo: com tempo extra gasta 1 (aviso "TEMPO EXTRA USADO"); sem, `xRelPassa()` passa a prioridade / segue sem bloquear / causa o dano / passa o turno inteiro (descarta ao acaso acima do limite). Com janela de escolha aberta espera (o cronômetro continua).
  - +1 tempo extra a cada 3 turnos seus sem estopim. Cronômetro zerado = vida 0 (perde), aviso com 5 min.
  - Só online: contra o bot fica desligado (o Arena contra o Sparky só tem inatividade de 17 min). Pra testar na mesa do bot: `localStorage.ga_rltest=1`.
  - Testado (cópia com 8 s/5 s/4 s): estopim + número no meu avatar, tempo extra gasto, passou o turno sozinho e a prioridade da pilha no turno do bot, +1 depois de 3 turnos limpos, anel no avatar do bot (pelo pub), cronômetro zerando = derrota, sem erros de JS.
  - Falta: trocar os números pelos do log do Arena numa partida contra pessoa (TimerStateMessage: `TimerType_ActivePlayer`/`Decision`, `durationSec`, `warningThresholdSec`, `timeoutCount`).
- **Lote 84 (report R0008, deck Jonas Indiano: Safana + antecedente Dungeon Delver), `ferramentas-deck/patch_x1_84.py`:**
  - **Bug 1:** gatilho com condição "if you have the initiative, ..." (Safana, Imoen) disparava sem a iniciativa. Agora `xGatTx` confere no começo (`/*R84a*/`): iniciativa (`sala.ini.u`), monarca (`sala.mon.u`) e "if you've completed a dungeon," (`e.dgOk`); falso = não dispara e loga o motivo.
  - **Bug 2:** "Room abilities of dungeons you own trigger an additional time" não existia. `xSalaVezes()` (`/*R84b*/`) conta 1 + cada Hama Pashar no seu campo + (cada Dungeon Delver no seu campo × comandantes criatura seus no campo, `c.cmd`). `xVenture` (`/*R84c*/`) dispara a sala esse número de vezes (Trono dos Três Mortos e Covil do Mago Louco também).
  - Teste: `ferramentas-deck/anexos/casos_masmorra.js` (24 OK; a versão 7cf4884 falha 6). casos_decks 73/73; casos_marcadores e casos_custos com as mesmas falhas antigas de antes do lote.
- **Lote 85 (reports R0010 e R0011, deck Jonas Indiano), `ferramentas-deck/patch_x1_85.py`:**
  - **R0010 (bug): Replicating Ring.** O gatilho de manutenção ("...tokens named Replicated Ring with \"{T}: Add one mana of any color.\"") casava no `fgEfeitos` com a habilidade de mana da própria carta (o texto entre aspas contém "Add one mana of any color") e virava "1 mana de uma cor". Agora (`/*R85a*/`/`/*R85b*/`): se tudo o que casou só casa por dentro das aspas, usa a parte de gatilho (`tipo:'T'`) cujo texto contém a frase inteira. Comparação antigo × novo em todas as 1194 cartas com aspas e script: 14 mudaram, todas pra melhor (Auto-Key/Optical Optimizer davam vida/carta na hora em vez de dar a habilidade; Vernal Sovereign, Sygg, Serra Paragon, Olinda duplicavam o efeito).
  - **Bug antigo (8 cartas): `Branch` com `Count$Valid Card.Self+counters_GEn_TIPO`** era decidido ao montar a cadeia, antes do marcador do passo anterior: Replicating Ring só fazia os anéis no 9º marcador, Treasure Map na 4ª ativação, Ludevic's na 6ª (Tend to the Kiln, Heirloom Mirror, Primal Amulet, Smoldering Egg, Hostile Hostel iguais). `fgBrMk` (`/*R85q*/`, `/*R85s*/`) devolve `{q:'cmp',a:{q:'mkSi',t}}` e o `se` lê na resolução.
  - Ficha `replicated_ring` no `FGTK` com `manaT:1` (`/*R85r/t/u/v*/`): vira pra 1 mana de qualquer cor sem sacrificar (`sacMana` falso quando `c.manaT`).
  - **R0011 (pedido): fim de partida.** `xFimJogo` agora chama `xFimMostra` (`/*R85c*/`): cena de 1,8 s (ícone do motivo 💀/🧪/⚔️/📚 + nome, tremida na mesa), depois painel com 👁 Ver a mesa / 🔁 Jogar de novo (só bot: `xDeNovo` cria outra sala com o mesmo deck do bot) / 🚪 Sair. "Ver a mesa" deixa uma barra no topo (`.x1-fimbar`). `xAcabou()` (fimF + mesma sala na URL) bloqueia xConjura, xAtiva, xAtivaMao, xAtivaCem, xAtkOk, xAtkTodas, xGratis, xDuplo, xMenu/xAcao (viram só "ver carta") e o xBotao (menos sair/hist/report/link/lado/listas do oponente/masmorra). `xEntra` em outra sala limpa tudo (`/*R85d*/`).
  - R0009 (Bar the Gate sem mágica na pilha) não era bug: sem alvo válido não dá pra conjurar (regra 601.2c, igual ao Arena).
  - **R85w:** "Jogar de novo" chama `xSaiLocal()` antes de criar a sala nova: o `xSaiLocal` do `xEntra` tirava os iframes do bot e zerava o `__xmk` recém-criado, e a revanche caía no lobby. Testado numa partida real contra o bot (veneno 10 → cena → Ver a mesa → clique/duplo clique/arrastar/PASSAR não mudam nada → Jogar de novo → sala nova, sorteio, terreno jogado).
  - **R85x:** trocar de partida (`xEntra` em outra sala) fecha a ficha da carta (`#ficha`) e a carta grande (`#x1-zoom`) que ficaram abertas da partida anterior.
  - **R85y:** sair da sala (Sair do painel/barra, Sair da sala, voltar do navegador) também fecha a ficha e a carta grande: `hashchange` com `oldURL` em `#x1/<sala>` e hash novo diferente. Ficha aberta fora do X1 não é mexida.
  - Teste: `ferramentas-deck/anexos/casos_r85.js` (22 OK; a versão d02a472 falha 6). casos_decks 73/73, casos_masmorra 24/24; casos_marcadores e casos_custos com as mesmas falhas antigas.

## Lote 87 (reports R0012-R0015)
- TI1 `xAvCmp(e,n)`: toda compra avisa o oponente (comprouO) — antes só xCmp1; a compra do começo do turno e a compra em lote não disparavam Smothering Tithe.
- OT1 no topo de `xGatTx`: texto com "only once each turn" dispara 1x por turno por carta (c.oT[texto]=turno). Losheel disparava 2x.
- R0014/15 "ganhei do nada" NÃO é bug: Darksteel Angel = "You can't lose the game" (você ficou em -65 vivo); o bot conjurou Teferi's Protection, os anjos dele saíram de fase e ele (-66) perdeu.
- Teste novo gacel/t_rep.mjs (no gacel_lote).

## Lote 88 (04/12)
- CL1: "You may have this creature enter as a copy of ..." (Clone, Clever Impersonator, Spark Double, Phantasmal Image, Phyrexian Metamorph, Vizier, Mirror Image). xCloneRe/xCloneEtb antes do xEntrou; clO.perm não desfaz no fim do turno (só xReset ao sair). c.clEsp segura o 0/0 até escolher.
- CC1/CC2: "As X enters, choose a color" grava c.corE (W/U/B/R/G); fgProp ChosenColor/nonChosenColor; lorde "X you control of the chosen color/type get +N/+N" (z.ch) no xPT.
- CP1: "choose a player/an opponent" grava c.jogE (uid); fgProp ChosenCtrl; xProtDe protege de "that player" e "the chosen color".
- Testes: fumaca.mjs aceita FCAMPO="A|B" (mesa própria) e mostra cópia como "Clone=Alvo"; t_rep.mjs ganhou Banner + True-Name.

## Lote 91 (04/12)
- **SG2** "At the beginning of combat on each opponent's turn": dispara no observador da sala quando s.vez é do oponente e s.fase===2 (flag e.cbO); "that player controls" vira "an opponent controls" no alvo. Citadel Siege Dragons ok.
- Auditoria (gacel/fumaca2.mjs + gatilho2.mjs, portas 9334/8766): gatilho2 agora escolhe o modo de cada linha "• Modo —" sozinho. Ainda conta falso SUSPEITO de quantidade (Outpost Khans exila 1 no jogo real); fumaca2 derruba o Chrome depois de ~10 cartas (memória). Não estão no gacel_lote.

## Lote 92 (04/12)
- **ED1** ChangeZone pro campo com `StaticEffect$` cujo SVar tem `AddType$ Enchantment` + `RemoveCardTypes$ True` marca soEnc nos ops doCem/doCemAlvo; doCem grava c.soEnc; xCri e cr0 (morte) tratam soEnc como não-criatura; xReset apaga. Gatilho de morte/saída da própria carta (F15) passa tk=c.k. Enduring Vitality ok (volta 1x, 2ª morte fica no cemitério).
- **WV1** gatilho "creatures you control with power N or less/greater enter" (Welcoming Vampire).
- Auditoria: Gift of Paradise (janela Encantar), Tidespout Tyrant (alvo já morrendo) e Replicating Ring/Outpost (manutenção dobrada no gatilho2) parecem artefato do teste, não do site.

## Lote 95 (05/12)
- **R95a-c** brilho azul (classe `x1-podeJ`) nas cartas da mão que dá pra jogar agora, igual o Arena. `xJogavel(c)` usa o mesmo caminho do xConjura: xPode/lampejo/Abeyance/fgEstNao, terreno do turno (xTerMax), fgReduz (redutores do campo, emblemas e da própria carta), afinidade, delve, convocar, "You may pay ... rather than", omni/gratisMao/cuAlt, More Than Meets the Eye, verso de MDFC/aventura, alt:/dash/warp do xOpcoes; vida pro phyrexiano. `xJogaBrilho` roda no fim do xCbUI (mesmo lugar do brilho do comandante), com X.__mudo=1 pra não soltar ⚠ do fgReduz. Bot não calcula.
- Teste: ferramentas-deck/anexos/casos_r95.js (partida real contra o bot, minha vez): 27 OK. Custos alternativos que não são mana (Fireblast, Force of Will) não brilham porque o motor ainda não conjura por eles.

## Lote 111 (09/12): oráculo online
- **ON1** `casos_oraculo.js` com `--soex` (roda.mjs) exporta `EX nome\tjson` das cartas que mexem no oponente; `anexos/online_oraculo.mjs` joga cada uma numa partida online real (2 Chrome headless, contas descartáveis) e confere o estado REAL do outro cliente. 45/45 OK.
- **ON2** bug real: evento com campo `undefined` (mana da ficha Ape do Pongify/Rapid Hybridization) fazia o Firestore recusar o update da sala inteiro; o destruir não chegava e os eventos seguintes travavam. `CT.db.settings({ignoreUndefinedProperties:true})` no ctSDK. Provado: falhava no site publicado, passa no local.

## Lote 115/116 (10/12, sessão do PC)
- Online: as 67 cartas do oraculo_ok que mexem no oponente rodadas na partida real (2 Chrome): 67/67 OK.
- O115 oráculo: checkland/fastland/"N or more other Islands" (13 cartas, os 2 lados conferidos).
- O116 oráculo: gatilho de manutenção/fim do turno + surveil + "this X deals N damage to you".
- patch_x1_116: disparo virou xGatManut()/xGatFimT() com tp = eu (Forge TriggeredPlayer). Antes Deadpool/Sandwurm Convergence não faziam nada. casos_r116.js na casos.lista.
- Lacunas vistas (não barram): Generated Horizons (ficha de terreno CopyPermanent DefinedName), Herald of Torment (bestow sem +3/+3), Doctor Doom/Jiang Yanggu (ficha com nome), Doomsday Excruciator (RepeatEach), Fatal Attraction (dano da aura).

## Lote 117: reports R0020 a R0023 (10/12, sessão do PC)
- R0020: o bot, sem criatura própria, mirava aura/magia "boa" na criatura do jogador (Boar Umbra no Stangg). Agora o xEscolhe do bot devolve '' e não conjura. O do bot fica em window.xEscolheBot (o base.js troca o xEscolhe).
- R0021: descarte pago no "you may discard" (pagaK desc/descR, ex. Cool but Rude) não chamava xDescartou (Ivora, Classe nível 2). Library of Leng: xLeng() pergunta e põe o descartado no topo do grimório (descarte por efeito, não custo de conjurar).
- R0022: Classe de verdade. c.cl (padrão 1), xClTx corta o texto acima do nível, botão "⬆ Subir pra nível N" (xClasse paga, sobe e dispara "When this Class becomes level N"). fgPartes lê os K "Class:N:custo:AddTrigger$ X" do Forge.
- R0023: ⏩ no Final do oponente agora para na MINHA Principal 1 (antes ia até o meu Final e pulava o turno). Report (xRepEstado) mostra a masmorra.
- Teste: roda.mjs no node.exe precisa de WSLENV=CDP_PORT, senão cai no Chrome padrão (9335) de outra rodada e mistura saída.

## Lote 118: lacunas Forge (10/12, sessão do PC, noite)
- DealDamage Defined$ Enchanted/Equipped vira {op:'dano',anx:1}: dano na criatura anexada (Fatal Attraction). Sem criatura anexada não cai mais no jogador.
- CopyPermanent DefinedName$ cria ficha cópia pelo nome (copiaP com nome, Generated Horizons faz Forest).
- FGTK2 doombot (Doctor Doom): 3/3 artefato. Campo 6 do FGTK2 = artefato (art:1).
- Oráculo: carta com Bestow concede no Grizzly pra conferir o "Enchanted creature gets" (O118); aura que dá dano na encantada mira o Hill Giant.
- casos_r118.js: antes 5 OK / 12 FALHA no 2c479b9, agora 17 OK.

## Lote 119: Roles (11/12, sessão do PC)
- Token role_* com AttachedTo$ Self põe a Role na própria fonte; ValidTgts +Other exclui a fonte. Bot prefere criatura sem Role.
- Role nova numa criatura que já tem Role manda a antiga pro cemitério (regra 303.7). patch_x1_119.py, casos_r119.js 11 OK.

## Lote 120: reports R0024 a R0027 (11/12, sessão do PC)
- R0025: xPagaT(e,cs) = xPaga que, se faltar, usa Tesouro desvirado (sacMana) 1 mana cada; xSacT sacrifica (tesM++). Ultron usa isso e pergunta com xDlgC (setTimeout async), sem confirm() nativo.
- R0027: xDano loga "bloqueios: Atacante ← Bloqueador" (o bot segurava tudo com Ancient Stone Idol etc., Darksteel Forge deixava tudo vivo, 0 de dano).
- R0026: morte por -1/-1 com resistência 0 loga "(marcadores -1/-1 zeraram a resistência: indestrutível não salva disso)". Era Blightsteel/infect, regra certa.
- R0024: Ivora com Mithril Coat (indestrutível), regra certa.
- casos_r120.js: antes 8 OK / 4 FALHA, agora 12 OK. patch_x1_120.py.

## Lote 121: perguntas da resolução no diálogo do jogo (11/12, sessão do PC)
- xFaz0 é síncrono; pra usar xDlgC (async) sem reescrever: perg(s,msg,jS) pausa, pergunta, guarda a resposta (xRsp, WeakMap por passo + it.id) e retoma do mesmo passo com xFazDepois(st.slice(si), it com al.slice(jS)). Retorno null = pausou, o case faz `return rest`.
- Convertidos: "você quer X?" (opq), pagaOu "pagar X?" (agora com Tesouro via xPagaT/xSacT), cópia opcional, anexar à ficha, copiar mágica, jogar carta escondida.
- Ainda com confirm() nativo (18): Dredge, comandante muda de zona, pagaOu desc1/pagaK, explorar, trocaMao, revelar topo, d20, virar/desvirar etc. Próximos lotes: mesmo perg().
- casos_r121.js (modo h: no bot=1 o XBOT pula as perguntas): antes 6 OK / 5 FALHA, agora 11 OK.

## Lote 122: mais perguntas no diálogo do jogo (11/12, sessão do PC)
- perg(s,msg,jS,o) aceita rótulos {sim,nao}; xDlgC(msg,o) repassa pro xDlgAbre. topoTipo, topoExiMV, peek opcional, viraOu (Virar/Desvirar) convertidos.
- Faltam (confirm nativo): explora (não idempotente: +1/+1 antes da pergunta), exiSV, Dredge, comandante muda de zona, pz (descartar/pagar pra não ser anulada), desc1/pagaK, trocaMao, d20, conjurar exilada, pôr do topo em loop, X/Y dos dados, dano como não bloqueada.
- casos_r122.js (h): antes 6 OK / 5 FALHA, agora 11 OK.

## Lote 123: Dredge no diálogo do jogo (11/12, sessão do PC)
- Compra do turno virou xCompraDe(e,s) (xTurno chama). Com Dredge no cemitério e humano: pergunta async (Dragar / Não dragar) e depois xDraga1 ou xCompraT. xDraga() saiu. Bot não draga (igual antes).
- casos_r123.js (h): antes 3 OK / 4 FALHA, agora 7 OK.

## Lote 124: comandante pra mão/grimório no diálogo do jogo (11/12, sessão do PC)
- xSai: comandante humano indo pra mão ou grimório não usa mais confirm(). A carta vai pra zona pedida e um diálogo (Zona de comando / Deixar na mão|no grimório) oferece mandar pra zona de comando (903.9b). O callback espera a carta aparecer no X.eu (até 3 s, acha pelo k), porque o X.eu pode chegar depois pelo snapshot. Bot continua: grimório vai direto pra zona de comando.
- casos_r124.js (h): antes 3 OK / 3 FALHA, agora 6 OK. Pegadinha do relógio virtual: depois do esp() que dispara o timer, outro esp() curto pra deixar a continuação do await rodar.

## Lotes 125 a 128: mais confirm() pro diálogo do jogo (11/12, sessão do PC)
- R125 explora: pergunta Cemitério / Deixar no topo via perg, antes do +1/+1. Explorar N vira N passos (cada um re-roda sozinho). casos_r125.js: antes 6/5, agora 11 OK.
- R126 "anule a menos que pague/descarte" (pz): xResolve é síncrono, então o xTurno só resolve o topo quando xPzPronto(top) já tem a resposta (X.__pzA); senão abre o diálogo (Pagar {N} / Descartar a mão / Deixar anular) e chama o xTurno de novo. Sem mana ou sem mão não pergunta. casos_r126.js: antes 4/4, agora 11 OK.
- R127 pagaOu desc1 e pagaK (perg, botões Descartar/Não descartar e o verbo do custo/Não) e trocaMao (await xDlgC, Descartar e comprar / Manter a mão). casos_r127.js: antes 6/6, agora 12 OK.
- R128 exiJogaJa (pergunta antes de exilar, uma pergunta pro grupo: Conjurar / Não conjurar) e lembZ opcional (Pôr na mão… / Deixar no grimório). casos_r128.js: antes 5/5, agora 10 OK.
- Faltam: exiSV (exilar mágicas da pilha: na volta pelo xFazDepois o rest vem vazio, a mágica não sairia da pilha da sala), d20 repetir e X/Y dos dados (rolam antes da pergunta: guardar a rolagem no passo), dano como não bloqueada (6636). Os 62 "xDlgN()?confirm" são código morto (xDlgN = XBOT).

## Lotes 129 a 132 (fim dos confirm() nativos, R0025)
- R129 dados X/Y: rolagem guardada no passo (window.XRD, WeakMap) pra re-execução do perg não rolar de novo; a linha do feito sai antes da pergunta e volta depois. Botões "X é A, Y é B" / "X é B, Y é A".
- R130 dano como não bloqueada: `xSemBPerg()` (async) pergunta no xBotao('dano') antes do xDano (Dano no jogador / Dano nos bloqueadores); fgEstSemB só lê `c.__acu`. Teste chama xSemBPerg() porque T.dano chama xDano direto.
- R131 Delina d20: 1ª rolagem na hora; com 15+ as repetições vão num laço async com xDlgC (Repetir/Parar), achando a carta pelo k no X.eu atual. Bot repete sempre.
- R132 exiSV: um xMarca só com as mágicas da pilha (as do oponente já marcadas), resposta via xRsp; na re-execução (rest vazio) tira as exiladas de X.sala.pilha (local + xSala). Antes, a mágica exilada ficava na pilha.
- Agora: 0 confirm() nativo vivo; os 62 restantes são `xDlgN()?confirm` (código morto).

## ONDE PAROU (11/12, parado pelo Edigar)
- index.html tem os lotes 125-128 aplicados e NÃO commitados. Bateria interrompida no oráculo; todos os casos até o r128 deram 0 FALHA.
- Os lotes 129-132 NÃO estão no index.html: patches prontos em ferramentas-deck/patch_x1_129..132.py e casos em anexos/casos_r129..132.js (testados numa cópia: 6/8/6/5 OK). Falta pôr "casos_r129.js h".."casos_r132.js h" na casos.lista.
- Retomar: aplicar 129-132 (python3 patch_x1_1NN.py na pasta do site), por na casos.lista, rodar o testa_tudo e, se PASSA, commit + push de tudo (125-132).
- Depois: `./testa_tudo.sh decks` pra atualizar oraculo_decks_saida.txt (a de 09/12 é anterior ao verificador novo; 640 PARCIAL são mais falta de cobertura do verificador).

## Decks públicos / compartilhar (14/12, jeito Moxfield)
- Fonte: ~/grimorio_mtg/arena/pb.js (build_site.py junta depois do conta.js). No site entrou direto no index.html antes do "/* fg.js".
- Deck ganha vis = priv | link | pub (botão "Compartilhar" no editor). link/pub espelham em decks_pub/{uid}_{id} (pbSync roda depois do ctSobe); priv apaga. perfis/{uid} = nome pra busca.
- Rotas: #decks/ver/<id> (só leitura: Copiar pros meus decks, Copiar link, Copiar lista) e #decks/u/<uid> (perfil com os públicos). Busca na lista de decks (perfis + decks_pub lista==true, filtro no navegador, limite 500).
- PRECISA das regras novas no Firebase (firebase/regras.txt, blocos perfis e decks_pub). Sem elas: busca diz "ainda não foi liberada" e Compartilhar dá aviso.

## Lote 135 (15/12, PC) — cor do antecedente na lista de decks (NO AR 0e6f687)
`python3 -I ferramentas-deck/patch_x1_135.py local.html` (R135a/R135b). O card da lista "Meus decks" usava só a identidade do cmd (Jonas Indiano = Safana + Dungeon Delver aparecia mono preto). Agora usa bCI(d) e o bBusca carrega o cmd2. Próximo lote livre = 136. Lote 134 continua local, sem commit.
