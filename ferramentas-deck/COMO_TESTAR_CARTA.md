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

- **OK**: todas as frases do efeito foram entendidas e bateram. Entra no `oraculo_ok.txt`.
- **FALHA**: o número não bate ou o motor avisou. **É bug.** Corrigir ou explicar no AVISO por que não é.
- **PARCIAL / MANUAL**: texto com X, escolha, condição, "for each", modo, ou frase que o oráculo não sabe ler. O oráculo NÃO garante essas: precisam de `casos_rNN.js` escrito à mão quando forem mexidas ou reportadas.

O oráculo foi provado contra sabotagem: com o motor quebrado de propósito (compra não compra, dano sai com 1 a menos) ele dá FALHA em todas. Ao ensinar uma frase nova pra ele (lista `REG` no `casos_oraculo.js`), fazer o mesmo teste: quebrar e ver a FALHA.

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

## O que nenhum teste garante

O oráculo cobre os efeitos simples e fixos. Carta com escolha, X ou condição só fica garantida pelo caso escrito à mão. Por isso o report do jogador (🐞) sempre vira caso na `casos.lista`: o mesmo bug não volta nunca mais sem barrar o push.
