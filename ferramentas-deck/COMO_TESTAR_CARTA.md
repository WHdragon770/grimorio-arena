# Como testar uma carta (vale pro Claude do PC e pro do Steam Deck)

Regra de ouro: **"não deu erro" não é teste. "Mudou alguma coisa" também não.** Teste é conferir o NÚMERO que o texto da carta manda (3 de dano = vida do alvo cai exatamente 3) e provar que o teste pega o bug.

Tudo fica em `ferramentas-deck/anexos/` e roda igual nos dois lados (node + navegador com CDP):

| Arquivo | Pra quê |
|---|---|
| `roda.mjs` | roda qualquer `casos_*.js`. `--h` = página humana, `--partida` = partida real contra o bot na minha vez, `--ns lista.txt` = lista de cartas |
| `casos_oraculo.js` | lê o texto da carta, calcula o que tem que acontecer e confere na mesa (compra, vida, dano, descarte, destruir, exilar, voltar pra mão, +N/+N, marcadores, fichas) |
| `casos.lista` | todos os casos escritos à mão, com o modo de cada um |
| `oraculo_ok.txt` | cartas que o oráculo já aprovou. Nenhuma pode piorar |
| `testa_tudo.sh` | roda tudo isso. **PASSA ou BARRA.** Só publica se PASSA |

## Passo a passo de um lote / report

1. **Reproduzir antes de mexer.** Escrever o caso `casos_rNN.js` (copiar o formato do `casos_r94.js`) e rodar na versão ATUAL do site. O caso **tem que FALHAR** antes da correção. Se passa, o caso não pega o bug: refazer.
2. **Cada `ok()` confere número ou estado exato**, nunca "algo mudou":
   - certo: `ok('Bolt tira 3', ev.d===-3, ev.d)`
   - errado: `ok('Bolt fez algo', LG.length>0)`
3. **Caso de NÃO acontecer também.** Para cada gatilho, um caso em que ele não pode disparar (outro jogador, outra fase, carta que não é do tipo). Metade dos bugs é disparar quando não devia.
4. Terminar cada caso com `T.fecha(nome)`: aviso do motor (⚠, ERRO, "ainda não") conta como FALHA.
5. Corrigir no `index.html` (regra pela API do Forge no `fgPasso0`, nunca hack com o nome da carta).
6. Rodar o caso de novo: agora **tem que PASSAR**.
7. Pôr o caso na `casos.lista` (a partir do lote 98 o `testa_tudo.sh` barra lote sem caso).
8. `./testa_tudo.sh`. Se BARRA, não publica. Se um caso velho quebrou porque o comportamento mudou de propósito (ex.: lote 97 trocou o som do 96), **atualizar a expectativa** desse caso, nunca apagar a linha.
9. `./testa_tudo.sh grava` depois de um `./testa_tudo.sh decks`, pra fixar as cartas novas que viraram OK.
10. No AVISO_OUTRA_SESSAO.md: o que mudou, nome do caso, quantos OK, e **que o caso falhava antes** (ex.: "a versão d02a472 falha 6").

## Como ler o oráculo

- **OK**: todas as frases do efeito foram entendidas e bateram. Entra no `oraculo_ok.txt` (PARCIAL também entra: o que foi conferido não pode virar FALHA).
- **FALHA**: o número não bate ou o motor avisou. **É bug.** Corrigir ou explicar no AVISO por que não é.
- **PARCIAL / MANUAL**: texto com X, escolha, condição, "for each", modo, ou frase que o oráculo não sabe ler. O oráculo NÃO garante essas: precisam de `casos_rNN.js` escrito à mão quando forem mexidas ou reportadas.

**Permanentes (lote 100):** toda permanente é conjurada (não só as com "When ... enters"). Confere linha por linha: palavras-chave (Flying, Vigilance, Infect...), mana ("{T}: Add {C}{C}", "{G} or {W}", "any color", tipo básico da terra), "enters tapped", "creatures you control get +N/+N", "Equipped creature gets +N/+N" (equipa o Grizzly), aura "Enchanted creature gets +N/+N [and has X]" (no Grizzly), shockland (paga 2 e entra desvirada), "enters tapped unless..." (mesa: 1 oponente, 1 Forest), painland (mana conferida, o 1 de dano fica PARCIAL), P/T impresso de criatura sem modificador (clone "copy of" fica fora), ward conferido em xInfo().ward. Terra com mais de uma linha de Add e só parte lida: se o motor dá o que foi lido e mais, vira PARCIAL. Permanente que sai do campo pelo próprio texto (sacrifica, volta pra mão, fight, venture, behold) vira PARCIAL, não FALHA. "Each player sacrifices": a parte do oponente vai por mensagem pro cliente dele, então fica PARCIAL. Carta sem dados no banco (tipo "Card") = FALHA.
**Frases novas (lote 100):** exilar "artifact or creature", -N/-N, oponente sacrifica, moer (eu e oponente), veneno, virar criatura, voltar terreno pra mão, "you may X" (lê como X), "A and you gain N life" (separa), tutor pra mão, "Counter target [noncreature] spell" (põe uma Divination do oponente na pilha e confere que não resolveu). Frase que bate exata no REG vale mesmo com palavra do filtro "vago" (search, then...).

O oráculo foi provado contra sabotagem: com o motor quebrado de propósito (compra não compra, dano sai com 1 a menos; no lote 100: P/T +1 e mana faltando uma cor) ele dá FALHA em todas. Ao ensinar uma frase nova pra ele (lista `REG` no `casos_oraculo.js`), fazer o mesmo teste: quebrar e ver a FALHA.

## Comandos

```bash
cd ferramentas-deck/anexos
# PC (Windows node + Chrome):  NODE=/mnt/c/Users/lucas/node/node-v24.22.0-win-x64/node.exe ./testa_tudo.sh
# Deck (node + Brave já com CDP): CDP_PORT=<porta do brave> ./testa_tudo.sh
./testa_tudo.sh                 # regressão completa, PASSA/BARRA
./testa_tudo.sh decks           # oráculo nas 1565 cartas dos decks (~30 min), gera oraculo_decks_saida.txt
node roda.mjs http://127.0.0.1:8768 casos_r94.js --h          # um caso só
node roda.mjs http://127.0.0.1:8768 casos_oraculo.js --ns minhas.txt   # oráculo numa lista
```

Servidor: `python3 -m http.server 8768 -d <raiz do repo> & sv=$!` e no fim `kill $sv` (nunca pkill, tem outras sessões).

## Oráculo online (partida real, 2 jogadores)

O oráculo normal roda contra o bot no mesmo navegador: o oponente é cópia local. O online confere o que o OUTRO cliente recebe pelo Firestore.

1. Lista: `node roda.mjs URL casos_oraculo.js --soex --ns oraculo_ok.txt --lote 100 --saida ex.txt` (linhas `EX nome\tjson`, só cartas que mexem no oponente).
2. Teste: `node.exe anexos/online_oraculo.mjs ex.txt saida.txt [progresso.txt] [URL]` (URL padrão = site publicado; pra testar antes do push use `http://localhost:PORTA/index.html`). 2 Chrome headless (9353/9354), contas descartáveis apagadas no fim. B fica com Hill Giant (4/4 pelo Anthem), Sol Ring, Glorious Anthem, Forest, 3 Wastes na mão, 5 no grimório; A conjura mirando o B; anular = B conjura Divination no turno dele e o A responde.
Efeitos em massa (O112/ON3): destroy/exile/return all, each player draws/discards/loses/sacrifices. O motor manda `para:'*'`; o oráculo offline confere o meu lado + que a mensagem saiu, e o online confere se o B aplicou (quem tinha que sair foi pra zona certa e o resto ficou). Lista de clássicos: Wrath of God, Damnation, Shatterstorm, Tranquility, Armageddon, Evacuation, Planar Cleansing, Ruinous Ultimatum, Vision Skeins (17/17 online).

Ciclagem e ninjutsu (O113): o custo de Cycling/typecycling/Ninjutsu do texto bate com xCiclo/xTCiclo/xNinja. Gatilho de dano de combate ("Whenever this creature / a Ninja you control deals combat damage to a player"): o oráculo põe a carta (ou um Grizzly, se for "a creature you control") atacando sem bloqueio via xDano() e confere o efeito. Achou e corrigiu R113a (subtipo sem a palavra creature, Ingenious Infiltrator).

Tutor e vidência (O114): "search your library for a/an/up to N <tipo ou subtipo> card(s) [with mana value N / N or N / N or less / N or greater], reveal..., put into your hand / onto the battlefield [tapped] / on top" e "scry N". O oráculo enche o grimório com Hill Giant, Glorious Anthem, Sol Ring, Mind Stone, Commander's Sphere, Hedron Archive, Wurmcoil Engine, Llanowar Elves, Goblin Ringleader, Forest, Grizzly e confere que veio só carta que cumpre tipo + valor de mana, na zona certa e virada/desvirada. Scry confere "vidência N" no log. Sabotagem: sem o artefato de vm 3, Trophy Mage dá FALHA.
Checkland/fastland (O115): "enters tapped unless you control a X [or a Y]" / "two or fewer other lands" / "N or more other Islands". A mesa tem só 1 Forest: com Forest na condição tem que entrar desvirado, sem, virado (sabotagem invertendo a expectativa dá FALHA).

Gatilho de fase (O116): "At the beginning of your upkeep / your end step / each end step, <efeito simples>" (compra, vida, perde, scry, surveil, "this X deals N damage to you", mill, ficha...). O oráculo dispara pelo MESMO caminho do jogo: `xGatManut()` / `xGatFimT()` (patch_x1_116). Achou: Forge usa `Defined$ TriggeredPlayer`/`TokenOwner$ TriggeredPlayer` e o jogo disparava sem o jogador do gatilho (Deadpool perdia 0, Sandwurm Convergence não criava o Wurm); caso em casos_r116.js.
3. Confere o estado REAL do B (vida, veneno, mão, campo, cemitério, exílio, virado, P/T). FALHA traz logA/logB.

Pegadinha achada assim (ON2): evento com campo `undefined` (mana da ficha do Pongify) fazia o Firestore recusar o update inteiro e a sala parava de mandar eventos. Corrigido com `ignoreUndefinedProperties`.

## O que nenhum teste garante

O oráculo cobre os efeitos simples e fixos. Carta com escolha, X ou condição só fica garantida pelo caso escrito à mão. Por isso o report do jogador (🐞) sempre vira caso na `casos.lista`: o mesmo bug não volta nunca mais sem barrar o push.
