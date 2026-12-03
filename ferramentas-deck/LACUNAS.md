# Lacunas do motor X1 achadas no teste efeito-por-carta (02/12/2026)

Fonte: 60 decks Commander públicos mais vistos do Archidekt (3097 cartas distintas, todas no cards.json; só Baldin, Century Herdmaster sem script do Forge). Cada carta foi conjurada numa mesa com alvos, cada habilidade ativada (até 4), anexos em combate e sagas capítulo a capítulo, conferindo o estado depois.

- Travou: 0. Erro de programa: 2 (Cryptek, Together Forever: corrigidos no patch_x1_39, M1).
- Cartas em que o jogo avisa "⚠ ainda não faz" (efeito não acontece): 316 (10%). Média 6,7 por deck de 100.
- Carta fora do banco ("Carta Que Nao Existe") e carta sem script: entram, não travam.

| decks | carta | o que falta |
|---|---|---|
| 5 | Idol of Oblivion | MOTOR hab 1: AVISO Idol of Oblivion: condição de ativação ainda não lida |
| 4 | Lethal Scheme | MOTOR: Lethal Scheme resolveu: destruiu Grizzly Bears · ⚠ o jogo ainda não faz: Each creature that convoked CARDNAME connives. (Draw a card, then disc |
| 4 | Mosswort Bridge | MOTOR hab 1: Mosswort Bridge resolveu (⚠ o jogo ainda não faz: You may play the exiled card without paying its mana cost if creatures you control have / MOTOR hab 1: AVISO ⚠ Mosswort Bridge: o jogo ainda não faz esse efeito: You may play the exiled card without paying its mana cost if creatures you  |
| 4 | Plumb the Forbidden | MOTOR: ⚠ conta do Forge ainda não lida: CastSA>Count$xPaid / MOTOR: Plumb the Forbidden resolveu (⚠ o jogo ainda não faz: As an additional cost to cast this spell, you may sacrifice one or more creatures. When y / MOTOR: AVISO ⚠ Plumb the Forbidden: o jogo ainda não faz esse efeito: As an additional |
| 4 | Tear Asunder | MOTOR: ⚠ Tear Asunder: trecho sem script, lido pelo texto: Kicker {1}{B} Exile target nonland permanent. |
| 4 | War Room | MOTOR hab 1: AVISO War Room: custo ainda não lido pelo jogo: PayLife<X> |
| 3 | All Is Dust | MOTOR: All Is Dust resolveu: ⚠ o jogo ainda não faz: Each player sacrifices all permanents they control that are one or more colors. (ação SacrificeAl |
| 3 | Arch of Orazca | MOTOR hab 1: AVISO Arch of Orazca: condição ainda não lida: Blessing |
| 3 | Currency Converter | MOTOR hab 1: Currency Converter resolveu: sem a carta do gatilho |
| 3 | Liquimetal Torque | MOTOR hab 1: Liquimetal Torque resolveu (⚠ o jogo ainda não faz: Target nonland permanent becomes an artifact in addition to its other types until end / MOTOR hab 1: AVISO ⚠ Liquimetal Torque: o jogo ainda não faz esse efeito: Target nonland permanent becomes an artifact in addition to its other typ |
| 3 | Nesting Grounds | MOTOR hab 1: Nesting Grounds resolveu: ⚠ o jogo ainda não faz: None (ação MoveCounter) |
| 3 | Promise of Loyalty | MOTOR: Promise of Loyalty resolveu: ⚠ o jogo ainda não faz: Each player puts a vow counter on a creature they control and sacrifices the rest. Each of |
| 3 | Ripples of Potential | MOTOR: Ripples of Potential resolveu: proliferar · ⚠ o jogo ainda não faz: Phases (quem sai de fase) |
| 3 | Rite of Replication | MOTOR: ⚠ Rite of Replication: trecho sem script, lido pelo texto: Kicker {5} Create five of those tokens. / MOTOR: Rite of Replication resolveu (⚠ o jogo ainda não faz: Kicker {5} Create five of those tokens.) / MOTOR: AVISO ⚠ Rite of Replication: o jogo ainda não faz esse efeito: Kicker {5} Create  |
| 3 | Scholar of New Horizons | MOTOR hab 1: AVISO Scholar of New Horizons: custo ainda não lido pelo jogo: RemoveAnyCounter<1/Any/Permanent> |
| 3 | Syphon Mind | MOTOR: Syphon Mind resolveu: ⚠ o jogo ainda não faz: Each other player discards a card. You draw a card for each card discarded this way. (descarte de |
| 3 | The Mycosynth Gardens | MOTOR hab 1: The Mycosynth Gardens resolveu: ⚠ o jogo ainda não faz: CARDNAME becomes a copy of target nontoken artifact you control with mana value X |
| 3 | Torrential Gearhulk | MOTOR: Torrential Gearhulk resolveu: ⚠ o jogo ainda não faz: Play (ação Play) |
| 3 | Windbrisk Heights | MOTOR hab 1: Windbrisk Heights resolveu (⚠ o jogo ainda não faz: You may play the exiled card without paying its mana cost if you attacked with three  / MOTOR hab 1: AVISO ⚠ Windbrisk Heights: o jogo ainda não faz esse efeito: You may play the exiled card without paying its mana cost if you attacked |
| 2 | Biomass Mutation | MOTOR: Biomass Mutation resolveu: ⚠ o jogo ainda não faz: Creatures you control have base power and toughness X/X until end of turn. (número) |
| 2 | Clockspinning | MOTOR: Clockspinning resolveu: ⚠ o jogo ainda não faz: Choose a counter on target permanent or suspended card. Remove that counter from that permanent |
| 2 | Cut a Deal | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountOpponents$HasPropertyIsRememberedOrController / MOTOR: Cut a Deal resolveu: cada oponente comprou 1 · ⚠ o jogo ainda não faz: {p:You} draws a card for each opponent who drew a card this way. (número |
| 2 | Elspeth Conquers Death | MOTOR cap 2: Elspeth Conquers Death resolveu: ⚠ o jogo ainda não faz: Noncreature spells your opponents cast cost {2} more to cast until your next tur / MOTOR cap 3: Elspeth Conquers Death resolveu: ⚠ o jogo ainda não faz: PutCounter (quem) |
| 2 | Endbringer | MOTOR hab 2: Endbringer resolveu: ⚠ o jogo ainda não faz: Target creature can't attack or block this turn. (habilidade HIDDEN CARDNAME can't attack or |
| 2 | Endless Atlas | MOTOR hab 1: ⚠ conta do Forge ainda não lida: Count$MostCardName Land.YouCtrl / MOTOR hab 1: AVISO Endless Atlas: condição de ativação ainda não lida |
| 2 | Goldberry, River-Daughter | MOTOR hab 1: Goldberry, River-Daughter resolveu: ⚠ o jogo ainda não faz: Move a counter of each kind not on CARDNAME from another target permanent you / MOTOR hab 2: Goldberry, River-Daughter resolveu: ⚠ o jogo ainda não faz: Move one or more counters from NICKNAME onto another target permanent you  |
| 2 | Hunter's Insight | MOTOR: Hunter's Insight resolveu: ⚠ o jogo ainda não faz: Choose target creature you control. Whenever that creature deals combat damage to a player o |
| 2 | Inventors' Fair | MOTOR hab 1: AVISO Inventors' Fair: condição ainda não lida: Metalcraft |
| 2 | Kardur, Doomscourge | MOTOR: Kardur, Doomscourge resolveu: ⚠ o jogo ainda não faz: Effect (duração UntilYourNextTurn) |
| 2 | Mortality Spear | MOTOR: ⚠ Mortality Spear: condição da redução ainda não lida |
| 2 | Mutational Advantage | MOTOR: Mutational Advantage resolveu: suas criaturas ganham hexproof, indestructible · ⚠ o jogo ainda não faz: Prevent all damage that would be dealt  |
| 2 | Mysterious Stranger | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$HasPropertyHasCardsInGraveyard_Instant,Sorcery_GE1 / MOTOR: Mysterious Stranger resolveu: ⚠ o jogo ainda não faz: ChangeZone (número) · ⚠ o jogo ainda não faz: Play (ação Play) |
| 2 | Nightkin Ambusher | MOTOR: Nightkin Ambusher resolveu: ⚠ o jogo ainda não faz: Radiation (ação Radiation) |
| 2 | Nuclear Fallout | MOTOR: Nuclear Fallout resolveu: criaturas (Creature) -60/-60 · ⚠ o jogo ainda não faz: Each player gets X rad counters. (ação Radiation) |
| 2 | Oblivion Sower | MOTOR: Oblivion Sower resolveu: ⚠ o jogo ainda não faz: Dig (grimório do oponente) · ⚠ o jogo ainda não faz: ChangeZone (Exile → Battlefield) |
| 2 | Overpowering Attack | MOTOR: Overpowering Attack resolveu: ⚠ o jogo ainda não faz: Untap all creatures you control that attacked this turn. If it's your main phase, there i |
| 2 | Peerless Recycling | MOTOR: ⚠ conta do Forge ainda não lida: Count$PromisedGift.2.1 / MOTOR: ⚠ Peerless Recycling: trecho sem script, lido pelo texto: Return target permanent card from your graveyard to your hand. |
| 2 | Power Conduit | MOTOR hab 1: AVISO Power Conduit: custo ainda não lido pelo jogo: RemoveAnyCounter<1/Any/Permanent> |
| 2 | Progenitor's Icon | MOTOR hab 1: Progenitor's Icon resolveu: ⚠ o jogo ainda não faz: The next spell of the chosen type you cast this turn can be cast as though it had fla |
| 2 | Resourceful Defense | MOTOR hab 1: Resourceful Defense resolveu: ⚠ o jogo ainda não faz: Move any number of counters from target permanent you control to another target per |
| 2 | Satsuki, the Living Lore | MOTOR hab 1: Satsuki, the Living Lore resolveu: ⚠ o jogo ainda não faz: Put a lore counter on each Saga you control. Activate only as a sorcery. (marc |
| 2 | Sea Gate Wreckage | MOTOR hab 1: AVISO Sea Gate Wreckage: condição ainda não lida: Hellbent |
| 2 | Shigeki, Jukai Visionary | MOTOR hab 1: AVISO Shigeki, Jukai Visionary: custo ainda não lido pelo jogo: Return<1/CARDNAME> |
| 2 | Song of Eärendil | MOTOR cap 3: Song of Eärendil resolveu: ⚠ o jogo ainda não faz: Put a flying counter on each creature you control without flying. (marcador Flying) |
| 2 | Song of Freyalise | MOTOR: Song of Freyalise resolveu: ⚠ o jogo ainda não faz: Until your next turn, creatures you control gain "{T}: Add one mana of any color." (habilid / MOTOR cap 2: Song of Freyalise resolveu: ⚠ o jogo ainda não faz: Until your next turn, creatures you control gain "{T}: Add one mana of any color." |
| 2 | Spawning Bed | MOTOR hab 1: Spawning Bed resolveu (⚠ o jogo ainda não faz: Add {C}.") / MOTOR hab 1: AVISO ⚠ Spawning Bed: o jogo ainda não faz esse efeito: Add {C}." |
| 2 | Spinerock Knoll | MOTOR hab 1: ⚠ conta do Forge ainda não lida: Count$MaxOppDamageThisTurn |
| 2 | Tempt with Vengeance | MOTOR: Tempt with Vengeance resolveu: criou 30 fichas Elemental 1/1 · ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) · ⚠ o jogo ainda não faz: N |
| 2 | The Akroan War | MOTOR: The Akroan War resolveu: ⚠ o jogo ainda não faz: Gain control of target creature for as long as CARDNAME remains on the battlefield. (duração d / MOTOR cap 2: The Akroan War resolveu: ⚠ o jogo ainda não faz: Until your next turn, creatures your opponents control attack each combat if able. (d |
| 2 | The Horus Heresy | MOTOR: The Horus Heresy resolveu: ⚠ o jogo ainda não faz: For each opponent, gain control of up to one target nonlegendary creature that player contro / MOTOR cap 3: The Horus Heresy resolveu: ⚠ o jogo ainda não faz: Starting with you, each player chooses a creature. Destroy each creature chosen thi |
| 2 | The Master, Transcendent | MOTOR: The Master, Transcendent resolveu: ⚠ o jogo ainda não faz: Radiation (ação Radiation) / MOTOR hab 1: ⚠ filtro do Forge ainda não lido: milledThisTurn |
| 2 | The Phasing of Zhalfir | MOTOR: The Phasing of Zhalfir resolveu: Grizzly Bears saiu de fase (volta no próximo turno do dono) · ⚠ o jogo ainda não faz: Effect (duração AsLongAs / MOTOR cap 2: The Phasing of Zhalfir resolveu: Hill Giant saiu de fase (volta no próximo turno do dono) · ⚠ o jogo ainda não faz: Effect (duração As |
| 2 | The Trickster-God's Heist | MOTOR: The Trickster-God's Heist resolveu: ⚠ o jogo ainda não faz: You may exchange control of two target creatures. (ação ExchangeControl) / MOTOR cap 2: The Trickster-God's Heist resolveu: ⚠ o jogo ainda não faz: You may exchange control of two target nonbasic, noncreature permanents that  |
| 2 | The Wise Mothman | MOTOR: The Wise Mothman resolveu: ⚠ o jogo ainda não faz: Radiation (ação Radiation) |
| 2 | Tragic Arrogance | MOTOR: Tragic Arrogance resolveu: ⚠ o jogo ainda não faz: For each player, you choose from among the permanents that player controls an artifact, a cr |
| 2 | Ugin, the Ineffable | MOTOR hab 1: Ugin, the Ineffable resolveu: ⚠ o jogo ainda não faz: Exile the top card of your library face down and look at it. Create a 2/2 colorless |
| 2 | Vault 12: The Necropolis | MOTOR: Vault 12: The Necropolis resolveu: ⚠ o jogo ainda não faz: Each player gets three rad counters. (ação Radiation) / MOTOR cap 2: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$Counters.RAD / MOTOR cap 2: Vault 12: The Necropolis resolveu: ⚠ o jogo ainda não faz: Create X 2/2 black Zombie  |
| 1 | Abstract Performance | MOTOR: Abstract Performance resolveu: ⚠ o jogo ainda não faz: Exile the top four cards of your library in a face-down pile, (usa as cartas escolhidas) |
| 1 | All-Out Assault | MOTOR: All-Out Assault resolveu: ⚠ o jogo ainda não faz: AddPhase (ação AddPhase) · ⚠ o jogo ainda não faz: DelayedTrigger (gatilho atrasado) |
| 1 | Animist's Awakening | MOTOR: Animist's Awakening resolveu: ⚠ o jogo ainda não faz: Reveal the top X cards of your library. Put all land cards from among them onto the battl |
| 1 | Assault Formation | MOTOR hab 1: Assault Formation resolveu: ⚠ o jogo ainda não faz: Target creature with defender can attack this turn as though it didn't have defender. |
| 1 | Azlask, the Swelling Scourge | MOTOR hab 1: Azlask, the Swelling Scourge resolveu: suas criaturas · ⚠ o jogo ainda não faz: Scions and Spawns you control gain indestructible and ann |
| 1 | Azorius Locket | MOTOR hab 1: AVISO Azorius Locket: custo ainda não lido pelo jogo: WU |
| 1 | Baba Lysaga, Night Witch | MOTOR hab 1: ⚠ conta do Forge ainda não lida: Sacrificed$CardTypes |
| 1 | Benthic Anomaly | MOTOR: Benthic Anomaly resolveu: ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) · ⚠ o jogo ainda não faz: CopyPermanent (RemoveCardTypes) |
| 1 | Birth of the Imperium | MOTOR cap 3: ⚠ conta do Forge ainda não lida: PlayerCountOpponents$HasPropertyhasFewerCreaturesInPlayThanYou / MOTOR cap 3: Birth of the Imperium resolveu: ⚠ o jogo ainda não faz: Draw two cards for each opponent who controls fewer creatures than you. (número) |
| 1 | Birthing Pod | MOTOR hab 1: ⚠ conta do Forge ainda não lida: X |
| 1 | Bitter Downfall | MOTOR: ⚠ Bitter Downfall: redução de custo com "ValidTarget" ainda não lida |
| 1 | Black Sun's Zenith | MOTOR: Black Sun's Zenith resolveu: ⚠ o jogo ainda não faz: Put X -1/-1 counters on each creature. Shuffle CARDNAME into its owner's library. (número) |
| 1 | Blast Zone | MOTOR hab 2: Blast Zone resolveu: ⚠ o jogo ainda não faz: Destroy each nonland permanent with mana value equal to the number of charge counters on CAR |
| 1 | Blitzball Stadium | MOTOR: Blitzball Stadium resolveu: ⚠ o jogo ainda não faz: PutCounter (número) / MOTOR hab 1: ⚠ conta do Forge ainda não lida: Count$DifferentCounterKinds_Card.Self / MOTOR hab 1: Blitzball Stadium resolveu: ⚠ o jogo ainda não faz: Until end of turn, target creature gains "Whenever this creature dea |
| 1 | Bloodroot Apothecary | MOTOR: Bloodroot Apothecary resolveu: ⚠ o jogo ainda não faz: You and target opponent each create a Food token. (dono da ficha) |
| 1 | Blue Mage's Cane | MOTOR combate: Grizzly Bears resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Exile com alvo) · nada pra conjurar |
| 1 | Boomer Scrapper | MOTOR: Boomer Scrapper resolveu: perdeu 1 de vida · ⚠ o jogo ainda não faz: Token (ficha c_a_junk_sac_exileplay) |
| 1 | Boros Reckoner | MOTOR hab 1: AVISO Boros Reckoner: custo ainda não lido pelo jogo: RW |
| 1 | Bronzebeak Foragers | MOTOR hab 1: Bronzebeak Foragers resolveu: ⚠ o jogo ainda não faz: Put target card with mana value X exiled with CARDNAME into its owner's graveyard.  |
| 1 | Burning Curiosity | MOTOR: ⚠ conta do Forge ainda não lida: Count$OptionalGenericCostPaid.3.2 / MOTOR: Burning Curiosity resolveu: ⚠ o jogo ainda não faz: Exile the top two cards of your library. If this spell's additional cost was paid, exile th |
| 1 | Butch DeLoria, Tunnel Snake | MOTOR hab 1: Butch DeLoria, Tunnel Snake resolveu: ⚠ o jogo ainda não faz: Put a menace counter on another target creature. (marcador Menace) |
| 1 | Cactus Preserve | MOTOR hab 2: ⚠ conta do Forge ainda não lida: Count$ValidAll Card.IsCommander+YouOwn$GreatestCardManaCost / MOTOR hab 2: Cactus Preserve resolveu: ⚠ o jogo ainda não faz: Until end of turn, CARDNAME becomes an X/X green Plant creature with reach, where X is  |
| 1 | Call for Aid | MOTOR: Call for Aid resolveu: ⚠ o jogo ainda não faz: Gain control of all creatures target opponent controls until end of turn. Untap those creatures. |
| 1 | Cavernous Maw | MOTOR hab 1: ⚠ conta do Forge ainda não lida: Count$ValidGraveyard,Battlefield Cave.YouOwn+Other / MOTOR hab 1: AVISO Cavernous Maw: condição de ativação ainda não lida |
| 1 | Chainer, Nightmare Adept | MOTOR hab 1: Chainer, Nightmare Adept resolveu: ⚠ o jogo ainda não faz: You may cast a creature spell from your graveyard this turn. Activate only onc |
| 1 | Cloud's Limit Break | MOTOR: ⚠ Cloud's Limit Break: trecho sem script, lido pelo texto: Tiered • Cross-Slash — {0} — Destroy target tapped creature. • Blade Beam — {1}  |
| 1 | Coin of Fate | MOTOR hab 1: AVISO Coin of Fate: custo ainda não lido pelo jogo: ExileFromGrave<2/Creature/creature cards> |
| 1 | Colossal Growth | MOTOR: ⚠ Colossal Growth: trecho sem script, lido pelo texto: Kicker {R} that creature gets +4/+4 and gains trample and haste until end of tu / MOTOR: Colossal Growth resolveu (⚠ o jogo ainda não faz: Kicker {R} that creature gets +4/+4 and gains trample and haste until end of turn.) / MOTOR: AVISO  |
| 1 | Commander's Insight | MOTOR: ⚠ conta do Forge ainda não lida: TargetedPlayer$TotalCommanderCastFromCommandZone / MOTOR: Commander's Insight resolveu: ⚠ o jogo ainda não faz: Target player draws X cards plus an additional card for each time they've cast a commande |
| 1 | Commit // Memory | MOTOR: Commit // Memory resolveu: ⚠ o jogo ainda não faz: Put target spell or nonland permanent into its owner's library second from the top. (Battlef |
| 1 | Contaminated Drink | MOTOR: Contaminated Drink resolveu: comprou 30 · ⚠ o jogo ainda não faz: Radiation (ação Radiation) |
| 1 | Coretapper | MOTOR hab 1: Coretapper resolveu: ⚠ o jogo ainda não faz: Put a charge counter on target artifact. (marcador CHARGE) / MOTOR hab 2: Coretapper resolveu: ⚠ o jogo ainda não faz: Put two charge counters on target artifact. (marcador CHARGE) |
| 1 | Dark Intimations | MOTOR: Dark Intimations resolveu: comprou 1 · ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Exile) · não achou a carta do marcador |
| 1 | Deliver Unto Evil | MOTOR: Deliver Unto Evil resolveu: escolheu A · ⚠ o jogo ainda não faz: ChooseCard (ação ChooseCard) · a carta saiu do cemitério · Deliver Unto Evil f |
| 1 | Departed Deckhand | MOTOR hab 1: Departed Deckhand resolveu: ⚠ o jogo ainda não faz: Another target creature you control can't be blocked this turn except by Spirits. (es |
| 1 | Desecrate Reality | MOTOR: ⚠ conta do Forge ainda não lida: Count$Adamant.Colorless.1.0 / MOTOR: ⚠ filtro do Forge ainda não lido: cmcEven / MOTOR: Desecrate Reality resolveu: exilou Craw Wurm · ⚠ o jogo ainda não faz: Adamant — If at least three colorless mana was spent to cast this spell, |
| 1 | Diamond City | MOTOR hab 1: AVISO Diamond City: condição de ativação ainda não lida |
| 1 | Disrupt Decorum | MOTOR: Disrupt Decorum resolveu: ⚠ o jogo ainda não faz: Goad all creatures you don't control. (Until your next turn, those creatures attack each comb |
| 1 | Domri, Anarch of Bolas | MOTOR hab 1: Domri, Anarch of Bolas resolveu: 1 mana de uma cor à escolha · ⚠ o jogo ainda não faz: Creature spells you cast this turn can't be counte |
| 1 | Double Jump // Flying Kick | MOTOR: Double Jump // Flying Kick resolveu: ⚠ o jogo ainda não faz: Put a flying counter on target creature you control. Until end of turn, it has bas |
| 1 | Drag to the Roots | MOTOR: ⚠ Drag to the Roots: redução de custo com "Condition" ainda não lida |
| 1 | Echo Storm | MOTOR: ⚠ Echo Storm: trecho sem script, lido pelo texto: copy it for each time you've cast your commander from the command zone this game / MOTOR: gatilho de Echo Storm: copy it for each time you've cast your commander from the command zone this game. You may choose new targets for the cop / MOTOR:  |
| 1 | Echoing Return | MOTOR: Echoing Return resolveu: ⚠ o jogo ainda não faz: ChangeZoneAll (quais cartas) |
| 1 | Eldritch Immunity | MOTOR: Eldritch Immunity resolveu: ⚠ o jogo ainda não faz: Target creature you control gains protection from each color until end of turn. (habilidade |
| 1 | Electric Seaweed | MOTOR: Electric Seaweed resolveu: ⚠ o jogo ainda não faz: Effect (efeito com Triggers) |
| 1 | Empty the Laboratory | MOTOR: Empty the Laboratory resolveu: ⚠ o jogo ainda não faz: DigUntil (número) |
| 1 | Emrakul, the World Anew | MOTOR: Emrakul, the World Anew resolveu: ⚠ o jogo ainda não faz: GainControl |
| 1 | Emry, Lurker of the Loch | MOTOR hab 1: Emry, Lurker of the Loch resolveu: ⚠ o jogo ainda não faz: Choose target artifact card in your graveyard. You may cast that card this tur |
| 1 | Endless Detour | MOTOR: Endless Detour resolveu: ⚠ o jogo ainda não faz: The owner of target spell, nonland permanent, or card in a graveyard puts it on the top or bot |
| 1 | Ertai Resurrected | MOTOR: ⚠ Ertai Resurrected: trecho sem script, lido pelo texto: choose up to one — / MOTOR: gatilho de Ertai Resurrected: choose up to one — (o jogo ainda não faz esse gatilho) / MOTOR: AVISO ⚠ Ertai Resurrected (entrou): choose up to one — (o jogo ainda não faz esse gatilho) |
| 1 | Espers to Magicite | MOTOR: Espers to Magicite resolveu: do oponente: cartas cemitério → exílio · ⚠ o jogo ainda não faz: CopyPermanent (RemoveCardTypes) |
| 1 | Essence Anchor | MOTOR hab 1: ⚠ conta do Forge ainda não lida: Count$LeftGraveyardThisTurn Card.YouOwn / MOTOR hab 1: AVISO Essence Anchor: condição de ativação ainda não lida |
| 1 | Eventide's Shadow | MOTOR: ⚠ conta do Forge ainda não lida: Any / MOTOR: ⚠ conta do Forge ainda não lida: Count$RememberedNumber / MOTOR: Eventide's Shadow resolveu: ⚠ o jogo ainda não faz: Remove any number of counters from among permanents on the battlefield. You draw cards and  |
| 1 | Ever After | MOTOR: Ever After resolveu: ⚠ o jogo ainda não faz: Put CARDNAME on the bottom of its owner's library. (Stack → Library) |
| 1 | Exchange of Words | MOTOR: Exchange of Words resolveu: ⚠ o jogo ainda não faz: ExchangeTextBox (ação ExchangeTextBox) |
| 1 | Exponential Growth | MOTOR: Exponential Growth resolveu: ⚠ o jogo ainda não faz: Until end of turn, double target creature's power X times. (ação Repeat) |
| 1 | Farsight Ritual | MOTOR: ⚠ Farsight Ritual: trecho sem script, lido pelo texto: Look at the top four cards of your library. Put two of them into your hand and t / MOTOR: Farsight Ritual resolveu (⚠ o jogo ainda não faz: Look at the top four cards of your library. Put two of them into your hand and the rest on th / MO |
| 1 | Fast Forward | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPropertyYou$OpponentsAttackedThisTurn / MOTOR: Fast Forward resolveu: ⚠ o jogo ainda não faz: Goad all creatures your opponents control. (Until your next turn, those creatures attack each co |
| 1 | Fatal Push | MOTOR: Fatal Push resolveu: ⚠ o jogo ainda não faz: Destroy target creature if it has mana value 2 or less. Revolt — Destroy that creature if it has m |
| 1 | Fateful Tempest | MOTOR: Fateful Tempest resolveu: ⚠ o jogo ainda não faz: Council's dilemma — Starting with you, each player votes for past or present. You mill a card |
| 1 | Ferrafor, Young Yew | MOTOR hab 1: Ferrafor, Young Yew resolveu: ⚠ o jogo ainda não faz: Double the number of each kind of counter on target creature. (ação MultiplyCounter |
| 1 | Ferrous Lake | MOTOR: jogou o terreno Ferrous Lake |
| 1 | Fire Magic | MOTOR: ⚠ Fire Magic: trecho sem script, lido pelo texto: Tiered • Fire — {0} — Fire Magic deals 1 damage to each creature. • Fira — {2} — |
| 1 | Fire Nation Palace | MOTOR hab 1: Fire Nation Palace resolveu: ⚠ o jogo ainda não faz: Target creature you control gains firebending 4 until end of turn. (Whenever it atta |
| 1 | Flare of Fortitude | MOTOR: Flare of Fortitude resolveu: ⚠ o jogo ainda não faz: Until end of turn, your life total can't change, and permanents you control gain hexproof  |
| 1 | Foggy Swamp Visions | MOTOR: ⚠ Foggy Swamp Visions: redução de custo com "Cost" ainda não lida |
| 1 | Formless Genesis | MOTOR: Formless Genesis resolveu: ⚠ o jogo ainda não faz: Create an X/X colorless Shapeshifter creature token with changeling and deathtouch, where X  |
| 1 | Fractal Harness | MOTOR combate: Fractal Harness resolveu: ⚠ o jogo ainda não faz: MultiplyCounter (ação MultiplyCounter) |
| 1 | Full Throttle | MOTOR: Full Throttle resolveu: ⚠ o jogo ainda não faz: After this main phase, there are two additional combat phases. At the beginning of each combat  |
| 1 | Fury of the Horde | MOTOR: Fury of the Horde resolveu: ⚠ o jogo ainda não faz: Untap all creatures that attacked this turn. After this main phase, there is an additional  |
| 1 | Furygale Flocking | MOTOR: Furygale Flocking resolveu: ⚠ o jogo ainda não faz: For each opponent, create two 3/3 blue and red Elemental creature tokens with flying that a |
| 1 | Galadriel's Dismissal | MOTOR: ⚠ Galadriel's Dismissal: trecho sem script, lido pelo texto: Kicker {2}{W} Each creature target player controls phases out. / MOTOR: Galadriel's Dismissal resolveu (⚠ o jogo ainda não faz: Kicker {2}{W} Each creature target player controls phases out.) / MOTOR: AVISO ⚠ Galadriel's Dismissal:  |
| 1 | Game Over | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$ConditionLEY LifeTotal / MOTOR: ⚠ Game Over: condição da redução ainda não lida |
| 1 | Gatta and Luzzu | MOTOR: Gatta and Luzzu resolveu: ⚠ o jogo ainda não faz: Effect (efeito com ReplacementEffects) |
| 1 | Gaze of Granite | MOTOR: ⚠ conta do Forge ainda não lida: X |
| 1 | Get Lost | MOTOR: Get Lost resolveu: destruiu Grizzly Bears · ⚠ o jogo ainda não faz: Token (ficha c_a_map_sac_explore) |
| 1 | Ghouls' Night Out | MOTOR: Ghouls' Night Out resolveu: ⚠ o jogo ainda não faz: For each player, choose a creature card in that player's graveyard. Put those cards onto th |
| 1 | Gix, Yawgmoth Praetor | MOTOR hab 1: AVISO Gix, Yawgmoth Praetor: custo ainda não lido pelo jogo: Discard<X/Card/card> |
| 1 | Goblin Dark-Dwellers | MOTOR: Goblin Dark-Dwellers resolveu: ⚠ o jogo ainda não faz: Play (ação Play) |
| 1 | Goreclaw, Terror of Qal Sisma | MOTOR: conjurou Goreclaw, Terror of Qal Sisma / MOTOR: Goreclaw, Terror of Qal Sisma resolveu e entrou no campo |
| 1 | Green Slime | MOTOR: Green Slime resolveu: ⚠ o jogo ainda não faz: Counter |
| 1 | Grim Reaper's Sprint | MOTOR: Grim Reaper's Sprint resolveu: desvirou 2 permanentes · ⚠ o jogo ainda não faz: AddPhase (ação AddPhase) |
| 1 | Hall of Storm Giants | MOTOR hab 1: Hall of Storm Giants resolveu: ⚠ o jogo ainda não faz: Until end of turn, CARDNAME becomes a 7/7 blue Giant creature with ward {3}. It's  |
| 1 | Haunting Voyage | MOTOR: ⚠ conta do Forge ainda não lida: Count$Foretold.1.0 / MOTOR: Haunting Voyage resolveu: ⚠ o jogo ainda não faz: None (condição) |
| 1 | Herald of Amity | MOTOR: Herald of Amity resolveu: exilou Forest, Grizzly Bears, Sol Ring, Lightning Bolt, Plains, Hill Giant, Island, Divination (pode conjurar agora)  |
| 1 | Herald of the Forgotten | MOTOR: ⚠ conta do Forge ainda não lida: TriggeredCardController$ValidGraveyard Permanent.YouOwn+withCycling,Permanent.YouOwn+withTypeCycling |
| 1 | Hex Parasite | MOTOR hab 1: Hex Parasite resolveu: ⚠ o jogo ainda não faz: Remove up to X counters from target permanent. For each counter removed this way, CARDNAME |
| 1 | Hoarder's Greed | MOTOR: Hoarder's Greed resolveu: ⚠ o jogo ainda não faz: You lose 2 life and draw two cards, then clash with an opponent. If you win, repeat this proc |
| 1 | Homeward Path | MOTOR hab 1: Homeward Path resolveu: ⚠ o jogo ainda não faz: Each player gains control of all creatures they own. (ação GainControlVariant) |
| 1 | Horde of Notions | MOTOR hab 1: Horde of Notions resolveu: ⚠ o jogo ainda não faz: You may play target Elemental card from your graveyard without paying its mana cost. ( |
| 1 | Hostile Desert | MOTOR hab 1: AVISO Hostile Desert: custo ainda não lido pelo jogo: ExileFromGrave<1/Land> |
| 1 | Illusionist's Gambit | MOTOR: Illusionist's Gambit resolveu: ⚠ o jogo ainda não faz: Cast CARDNAME only on the declare blockers step on an opponent's turn. Remove all attack |
| 1 | Inkshield | MOTOR: Inkshield resolveu: ⚠ o jogo ainda não faz: Prevent all combat damage that would be dealt to you this turn. For each 1 damage prevented this wa |
| 1 | Insatiable Frugivore | MOTOR: Insatiable Frugivore resolveu: criou 1 ficha Comida · ⚠ o jogo ainda não faz: Repeat (ação Repeat) |
| 1 | Inscription of Abundance | MOTOR: ⚠ Inscription of Abundance: trecho sem script, lido pelo texto: Kicker {2}{G} Choose any number. • Put two +1/+1 counters on target creature. • |
| 1 | Inspired Skypainter // Maestro's Gift | MOTOR: Inspired Skypainter // Maestro's Gift resolveu: ⚠ o jogo ainda não faz: AlterAttribute (ação AlterAttribute) |
| 1 | Intellectual Offering | MOTOR: Intellectual Offering resolveu: escolheu A · ⚠ o jogo ainda não faz: Draw (quem compra) · escolheu A · desvirou 2 permanentes |
| 1 | Into the Flood Maw | MOTOR: ⚠ Into the Flood Maw: trecho sem script, lido pelo texto: Return target creature an opponent controls to its owner's hand. |
| 1 | Into the Story | MOTOR: ⚠ Into the Story: condição da redução ainda não lida |
| 1 | Intuition | MOTOR: Intuition resolveu: ⚠ o jogo ainda não faz: Search your library for three cards and reveal them. (separar as cartas buscadas) · ⚠ o jogo ainda  |
| 1 | Joint Exploration | MOTOR: ⚠ Joint Exploration: trecho sem script, lido pelo texto: Kicker {G} Scry 2, then draw a card. You may put a land card from your hand onto |
| 1 | Kang Dynasty | MOTOR: Kang Dynasty resolveu: virou Craw Wurm · ⚠ o jogo ainda não faz: Goad (provocar) · ⚠ o jogo ainda não faz: Effect (efeito com Triggers) · virou / MOTOR cap 2: Kang Dynasty resolveu: virou Craw Wurm · ⚠ o jogo ainda não faz: Goad (provocar) · ⚠ o jogo ainda não faz: Effect (efeito com Triggers |
| 1 | Kang Prime | MOTOR: Kang Prime resolveu: revelou 2: Grizzly Bears pro exílio · ⚠ o jogo ainda não faz: PutCounter (quem) · ⚠ o jogo ainda não faz: Pump (quem) |
| 1 | Kaya, Geist Hunter | MOTOR hab 2: Kaya, Geist Hunter resolveu: ⚠ o jogo ainda não faz: Until end of turn, if one or more tokens would be created under your control, twice  |
| 1 | Kher Keep | MOTOR hab 1: Kher Keep resolveu: ⚠ o jogo ainda não faz: Create a 0/1 red Kobold creature token named Kobolds of Kher Keep. (ficha kobolds_of_kher_kee |
| 1 | Kinetic Ooze | MOTOR: Kinetic Ooze resolveu: destruiu Ornithopter · ⚠ o jogo ainda não faz: MultiplyCounter (ação MultiplyCounter) |
| 1 | King Narfi's Betrayal | MOTOR cap 2: gatilho de King Narfi's Betrayal: Until end of turn, you may cast spells from among cards exiled with this Saga, and you may spend mana a / MOTOR cap 2: AVISO ⚠ King Narfi's Betrayal (capítulo II): Until end of turn, you may cast spells from among cards exiled with this Saga, and you ma |
| 1 | Kitchen | MOTOR hab 1: ⚠ Kitchen: trecho sem script, lido pelo texto: Draw a card.") |
| 1 | Kitesail Freebooter | MOTOR: Kitesail Freebooter resolveu: ⚠ o jogo ainda não faz: RevealHand (ação RevealHand) · nenhuma carta pra exilar da mão |
| 1 | Kitesail Larcenist | MOTOR: Kitesail Larcenist resolveu: ⚠ o jogo ainda não faz: Animate (habilidade dada) |
| 1 | Knollspine Dragon | MOTOR: ⚠ conta do Forge ainda não lida: TargetedPlayer$DamageThisTurn / MOTOR: Knollspine Dragon resolveu: ⚠ o jogo ainda não faz: Draw (número) |
| 1 | Kroxa, Titan of Death's Hunger | MOTOR: Kroxa, Titan of Death's Hunger resolveu: ⚠ o jogo ainda não faz: Sacrifice (condição) |
| 1 | Kwain, Itinerant Meddler | MOTOR hab 1: Kwain, Itinerant Meddler resolveu: cada jogador comprou 1 · ⚠ o jogo ainda não faz: GainLife (quem ganha) |
| 1 | Lair of the Hydra | MOTOR hab 1: AVISO Lair of the Hydra: custo ainda não lido pelo jogo: XMin1 |
| 1 | Legate Lanius, Caesar's Ace | MOTOR: Legate Lanius, Caesar's Ace resolveu: ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) |
| 1 | Legions to Ashes | MOTOR: Legions to Ashes resolveu: ⚠ o jogo ainda não faz: ChangeZoneAll (quais cartas) |
| 1 | Leitmotif Composer | MOTOR hab 1: Leitmotif Composer resolveu: ⚠ o jogo ainda não faz: Creatures named Leitmotif Composer can't be blocked this turn. (bloqueio) |
| 1 | Level Up | MOTOR combate: Grizzly Bears resolveu: ⚠ o jogo ainda não faz: MultiplyCounter (ação MultiplyCounter) |
| 1 | Lifestream's Blessing | MOTOR: Lifestream's Blessing resolveu: comprou 0 · ⚠ o jogo ainda não faz: GainLife (número) |
| 1 | Liquimetal Coating | MOTOR hab 1: Liquimetal Coating resolveu (⚠ o jogo ainda não faz: Target permanent becomes an artifact in addition to its other types until end of tur / MOTOR hab 1: AVISO ⚠ Liquimetal Coating: o jogo ainda não faz esse efeito: Target permanent becomes an artifact in addition to its other types unti |
| 1 | Littjara Mirrorlake | MOTOR hab 1: Littjara Mirrorlake resolveu: ⚠ o jogo ainda não faz: Create a token that's a copy of target creature you control, except it enters with  |
| 1 | Loamcrafter Faun | MOTOR: ⚠ conta do Forge ainda não lida: TriggerRemembered$Amount |
| 1 | Lodestone Bauble | MOTOR hab 1: Lodestone Bauble resolveu: ⚠ o jogo ainda não faz: ChoosePlayer (ação ChoosePlayer) · ⚠ o jogo ainda não faz: DelayedTrigger (gatilho atr |
| 1 | Lumbering Megasloth | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$Counters.ALL |
| 1 | Maelstrom Pulse | MOTOR: Maelstrom Pulse resolveu: ⚠ o jogo ainda não faz: DestroyAll (quais) |
| 1 | Magical Hack | MOTOR: Magical Hack resolveu: ⚠ o jogo ainda não faz: Change the text of target spell or permanent by replacing all instances of one basic land type w |
| 1 | Magosi, the Waterveil | MOTOR hab 1: Magosi, the Waterveil resolveu: +1 marcador eon · ⚠ o jogo ainda não faz: SkipTurn (ação SkipTurn) / MOTOR hab 2: AVISO Magosi, the Waterveil: custo ainda não lido pelo jogo: Return<1/CARDNAME> |
| 1 | Massacre Girl | MOTOR: Massacre Girl resolveu: criaturas (Creature.StrictlyOther) -1/-1 · ⚠ o jogo ainda não faz: Effect (efeito com Triggers) |
| 1 | Maze's End | MOTOR hab 1: AVISO Maze's End: custo ainda não lido pelo jogo: Return<1/CARDNAME> |
| 1 | Meloku the Clouded Mirror | MOTOR hab 1: AVISO Meloku the Clouded Mirror: custo ainda não lido pelo jogo: Return<1/Land> |
| 1 | Merrow Reejerey | MOTOR: conjurou Merrow Reejerey / MOTOR: Merrow Reejerey resolveu e entrou no campo |
| 1 | Mind Bend | MOTOR: Mind Bend resolveu: ⚠ o jogo ainda não faz: Change the text of target permanent by replacing all instances of one color word with another or on |
| 1 | Mines of Moria | MOTOR hab 1: AVISO Mines of Moria: custo ainda não lido pelo jogo: ExileFromGrave<3/Card/cards> |
| 1 | Mirelurk Queen | MOTOR: Mirelurk Queen resolveu: ⚠ o jogo ainda não faz: Radiation (ação Radiation) |
| 1 | Mishra's Bauble | MOTOR hab 1: Mishra's Bauble resolveu: ⚠ o jogo ainda não faz: Look at the top card of target player's library. (olhar o topo) · efeito guardado pra p |
| 1 | Moria Scavenger | MOTOR hab 1: Moria Scavenger resolveu: comprou 1 · ⚠ o jogo ainda não faz: Amass (condição) |
| 1 | Mutated Cultist | MOTOR: ⚠ conta do Forge ainda não lida: Count$RememberedNumber / MOTOR: Mutated Cultist resolveu: ⚠ o jogo ainda não faz: RemoveCounter (ação RemoveCounter) · ⚠ o jogo ainda não faz: Effect (condição) |
| 1 | Mystic Confluence | MOTOR: Mystic Confluence resolveu: ⚠ o jogo ainda não faz: Counter target spell unless its controller pays {3}. (custo do oponente) · voltou pra mão G |
| 1 | Mystic Reflection | MOTOR: Mystic Reflection resolveu: ⚠ o jogo ainda não faz: Choose target nonlegendary creature. The next time one or more creatures or planeswalkers e |
| 1 | Necron Overlord | MOTOR hab 1: AVISO Necron Overlord: custo ainda não lido pelo jogo: tapXType<X/Artifact> |
| 1 | Necropolis Fiend | MOTOR hab 1: AVISO Necropolis Fiend: custo ainda não lido pelo jogo: ExileFromGrave<X/Card> |
| 1 | Nexus Mentality | MOTOR: Nexus Mentality resolveu: ⚠ o jogo ainda não faz: Move all counters from target nonland permanent you control onto another target nonland perma |
| 1 | Nicol Bolas, Dragon-God | MOTOR hab 1: Nicol Bolas, Dragon-God resolveu: comprou 1 · ⚠ o jogo ainda não faz: ChangeZone (Battlefield,Hand → Exile) |
| 1 | Nicol Bolas, God-Pharaoh | MOTOR hab 1: Nicol Bolas, God-Pharaoh resolveu: ⚠ o jogo ainda não faz: Target opponent exiles cards from the top of their library until they exile a  |
| 1 | Nicol Bolas, the Deceiver | MOTOR hab 1: Nicol Bolas, the Deceiver resolveu: ⚠ o jogo ainda não faz: Each opponent loses 3 life unless that player sacrifices a nonland permanent  |
| 1 | Nissa's Pilgrimage | MOTOR: Nissa's Pilgrimage resolveu: ⚠ o jogo ainda não faz: Search your library for up to two basic Forest cards, reveal those cards, and put one onto |
| 1 | Not of This World | MOTOR: ⚠ Not of This World: redução de custo com "Relative" ainda não lida / MOTOR: Not of This World resolveu: ⚠ o jogo ainda não faz: Counter target spell or ability that targets a permanent you control. |
| 1 | Nuka-Nuke Launcher | MOTOR combate: Nuka-Nuke Launcher resolveu: ⚠ o jogo ainda não faz: Effect (efeito com Triggers) |
| 1 | O'aka, Traveling Merchant | MOTOR hab 1: AVISO O'aka, Traveling Merchant: custo ainda não lido pelo jogo: RemoveAnyCounter<1/Any/Permanent.nonLand/nonland permanent> |
| 1 | Observed Stasis | MOTOR: Observed Stasis resolveu: ⚠ o jogo ainda não faz: RemoveFromCombat (sem alvo) · comprou 0 |
| 1 | Oft-Nabbed Goat | MOTOR hab 1: Oft-Nabbed Goat resolveu: comprou 1 · ⚠ o jogo ainda não faz: GainControl · +-1 marcador +1/+1 |
| 1 | Open the Way | MOTOR: Open the Way resolveu: ⚠ o jogo ainda não faz: X can't be greater than the number of players in the game. Reveal cards from the top of your lib |
| 1 | Opportunistic Dragon | MOTOR: Opportunistic Dragon resolveu: ⚠ o jogo ainda não faz: GainControl (duração do controle) · ⚠ o jogo ainda não faz: Animate (habilidade dada) |
| 1 | Orim's Chant | MOTOR: ⚠ Orim's Chant: trecho sem script, lido pelo texto: Kicker {W} Target player can't cast spells this turn. Creatures can't attack thi / MOTOR: Orim's Chant resolveu (⚠ o jogo ainda não faz: Kicker {W} Target player can't cast spells this turn. Creatures can't attack this turn.) / MOTOR: AVISO  |
| 1 | Oversimplify | MOTOR: Oversimplify resolveu: todas as criaturas campo → exílio · ⚠ o jogo ainda não faz: Each player creates a 0/0 green and blue Fractal creature to |
| 1 | Own the Day | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPropertyYou$OpponentsAttackedThisTurn / MOTOR: Own the Day resolveu: ⚠ o jogo ainda não faz: Untap all creatures that attacked this turn. After this main phase, there is an additional combat |
| 1 | Papalymo Totolymo | MOTOR hab 1: Papalymo Totolymo resolveu: ⚠ o jogo ainda não faz: Each opponent who lost life this turn sacrifices a creature with the greatest power a |
| 1 | Patriarch's Bidding | MOTOR: Patriarch's Bidding resolveu: ⚠ o jogo ainda não faz: Each player chooses a creature type. Each player returns all creature cards of a type cho |
| 1 | Perch Protection | MOTOR: ⚠ Perch Protection: trecho sem script, lido pelo texto: Create four 2/2 blue Bird creature tokens with flying. Exile Perch Protection. |
| 1 | Protection Magic | MOTOR: Protection Magic resolveu: ⚠ o jogo ainda não faz: Put a shield counter on each of up to three target creatures. (If a creature with a shield c |
| 1 | Puppeteer Clique | MOTOR: Puppeteer Clique resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Battlefield com alvo) · nenhuma carta lembrada · nenhuma carta lembr |
| 1 | Pyre of Heroes | MOTOR hab 1: Pyre of Heroes resolveu: ⚠ o jogo ainda não faz: Search your library for a creature card that shares a creature type with the sacrificed  |
| 1 | Quicken | MOTOR: Quicken resolveu: ⚠ o jogo ainda não faz: The next sorcery spell you cast this turn can be cast as though it had flash. (estática CastWithFlash |
| 1 | Raphael, the Muscle | MOTOR: Raphael, the Muscle resolveu: ⚠ o jogo ainda não faz: Token (ficha c_a_mutagen_sac) |
| 1 | Ravenous Rotbelly | MOTOR: ⚠ conta do Forge ainda não lida: TriggerRemembered$Amount / MOTOR: Ravenous Rotbelly resolveu: ⚠ o jogo ainda não faz: Sacrifice (número) |
| 1 | Reckless Lackey | MOTOR hab 1: ⚠ Reckless Lackey: trecho sem script, lido pelo texto: Add one mana of any color.") / MOTOR hab 1: Reckless Lackey resolveu (⚠ o jogo ainda não faz: Add one mana of any color.")) / MOTOR hab 1: AVISO ⚠ Reckless Lackey: o jogo ainda não faz esse efeito: Add one mana of any color.") |
| 1 | Redemption Arc | MOTOR hab 1: Redemption Arc resolveu: ⚠ o jogo ainda não faz: Exile enchanted creature. (Battlefield → Exile) |
| 1 | Rejoin the Fight | MOTOR: Rejoin the Fight resolveu: moeu 3 · ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) · ⚠ o jogo ainda não faz: ChangeZoneAll (quais cartas) |
| 1 | Rescue from the Underworld | MOTOR: Rescue from the Underworld resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Battlefield) · Rescue from the Underworld foi exilada |
| 1 | Reset | MOTOR: ⚠ conta do Forge ainda não lida: Count$FinishedUpkeepsThisTurn / MOTOR: Reset resolveu: ⚠ o jogo ainda não faz: Cast CARDNAME only during an opponent's turn after their upkeep step. Untap all lands you control. (con |
| 1 | Restless Spire | MOTOR hab 1: Restless Spire resolveu: ⚠ o jogo ainda não faz: Until end of turn, CARDNAME becomes a 2/1 blue and red Elemental creature with "During y |
| 1 | Rikku, Resourceful Guardian | MOTOR hab 1: Rikku, Resourceful Guardian resolveu: ⚠ o jogo ainda não faz: None (ação MoveCounter) |
| 1 | Roar of Challenge | MOTOR: Roar of Challenge resolveu: ⚠ o jogo ainda não faz: All creatures able to block target creature this turn do so. Ferocious — That creature gain |
| 1 | Rootha, Mercurial Artist | MOTOR hab 1: AVISO Rootha, Mercurial Artist: custo ainda não lido pelo jogo: Return<1/CARDNAME> |
| 1 | Rowan's Grim Search | MOTOR: ⚠ Rowan's Grim Search: trecho sem script, lido pelo texto: You draw two cards and you lose 2 life. |
| 1 | Rowdy Research | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$AttackersDeclared |
| 1 | Sadistic Shell Game | MOTOR: Sadistic Shell Game resolveu: ⚠ o jogo ainda não faz: Starting with the next opponent in turn order, each player chooses a creature you don't c |
| 1 | Saheeli, the Gifted | MOTOR hab 2: Saheeli, the Gifted resolveu: ⚠ o jogo ainda não faz: The next spell you cast this turn has affinity for artifacts. (It costs {1} less to |
| 1 | Savage Stomp | MOTOR: ⚠ Savage Stomp: redução de custo com "ValidTarget" ainda não lida |
| 1 | Saw in Half | MOTOR: Saw in Half resolveu: destruiu Grizzly Bears · ⚠ o jogo ainda não faz: If that creature dies this way, its controller creates two tokens that a |
| 1 | Scriv, the Obligator | MOTOR: Scriv, the Obligator resolveu: ⚠ o jogo ainda não faz: Token (ficha contract) |
| 1 | Secluded Starforge | MOTOR hab 1: AVISO Secluded Starforge: custo ainda não lido pelo jogo: tapXType<X/Artifact> |
| 1 | Second Harvest | MOTOR: Second Harvest resolveu: ⚠ o jogo ainda não faz: For each token you control, create a token that's a copy of that permanent. (quem) |
| 1 | Secret Salvage | MOTOR: ⚠ filtro do Forge ainda não lido: sharesNameWith Remembered |
| 1 | Seize the Spotlight | MOTOR: Seize the Spotlight resolveu: ⚠ o jogo ainda não faz: Each opponent chooses fame or fortune. For each player who chose fame, gain control of a  |
| 1 | Selective Obliteration | MOTOR: Selective Obliteration resolveu: ⚠ o jogo ainda não faz: Each player chooses a color. (ação RepeatEach) · ⚠ o jogo ainda não faz: Then exile ea |
| 1 | Selvala's Stampede | MOTOR: Selvala's Stampede resolveu: ⚠ o jogo ainda não faz: Council's dilemma — Starting with you, each player votes for wild or free. Reveal cards fr |
| 1 | Selvala, Explorer Returned | MOTOR hab 1: Selvala, Explorer Returned resolveu: ⚠ o jogo ainda não faz: Each player reveals the top card of their library. For each nonland card rev |
| 1 | Sepulchral Primordial | MOTOR: Sepulchral Primordial resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Battlefield com alvo) |
| 1 | Setzer, Wandering Gambler | MOTOR: Setzer, Wandering Gambler resolveu: ⚠ o jogo ainda não faz: Token (ficha the_blackjack) |
| 1 | Shadowspear | MOTOR hab 1: Shadowspear resolveu: ⚠ o jogo ainda não faz: Permanents your opponents control lose hexproof and indestructible until end of turn. (quai |
| 1 | Shatter the Sky | MOTOR: Shatter the Sky resolveu: ⚠ o jogo ainda não faz: Each player who controls a creature with power 4 or greater draws a card. Then destroy all cr |
| 1 | Shellshock | MOTOR: Shellshock resolveu: 30 de dano em Craw Wurm · ⚠ o jogo ainda não faz: Token (ficha c_a_mutagen_sac) |
| 1 | Shelob, Dread Weaver | MOTOR hab 1: AVISO Shelob, Dread Weaver: custo ainda não lido pelo jogo: ExiledMoveToGrave<1/Creature.ExiledWithSource> / MOTOR hab 2: Shelob, Dread Weaver resolveu: ⚠ o jogo ainda não faz: Put target creature card with mana value X exiled with NICKNAME onto the battlefie |
| 1 | Siren Stormtamer | MOTOR hab 1: Siren Stormtamer resolveu: ⚠ o jogo ainda não faz: Counter target spell or ability that targets you or a creature you control. |
| 1 | Skull Rend | MOTOR: Skull Rend resolveu: 2 de dano (each opponent) · ⚠ o jogo ainda não faz: Discard (descarte de outro jogador) |
| 1 | Skyclave Relic | MOTOR: Skyclave Relic resolveu: sem a carta do gatilho |
| 1 | Slaughter the Strong | MOTOR: Slaughter the Strong resolveu: ⚠ o jogo ainda não faz: Each player chooses any number of creatures they control with total power 4 or less, the |
| 1 | Slippery Bogbonder | MOTOR: Slippery Bogbonder resolveu: ⚠ o jogo ainda não faz: PutCounter (marcador Hexproof) · ⚠ o jogo ainda não faz: MoveCounter (ação MoveCounter) |
| 1 | Snapcaster Mage | MOTOR: Snapcaster Mage resolveu: ⚠ o jogo ainda não faz: Pump (habilidade Flashback) |
| 1 | Snort | MOTOR: Snort resolveu: ⚠ o jogo ainda não faz: Draw (quem compra) · 5 de dano (each opponent) |
| 1 | Soratami Rainshaper | MOTOR hab 1: AVISO Soratami Rainshaper: custo ainda não lido pelo jogo: Return<1/Land> |
| 1 | Sozin's Comet | MOTOR: Sozin's Comet resolveu: ⚠ o jogo ainda não faz: Each creature you control gains firebending 5 until end of turn. (Whenever it attacks, add {R}{ |
| 1 | Spyglass Siren | MOTOR: Spyglass Siren resolveu: ⚠ o jogo ainda não faz: Token (ficha c_a_map_sac_explore) |
| 1 | Stilt-Man, Towering Terror | MOTOR: conjurou Stilt-Man, Towering Terror / MOTOR: Stilt-Man, Towering Terror resolveu e entrou no campo |
| 1 | Strago and Relm | MOTOR hab 1: Strago and Relm resolveu: ⚠ o jogo ainda não faz: Target opponent exiles cards from the top of their library until they exile an instant, |
| 1 | Suffer the Past | MOTOR: Suffer the Past resolveu: ⚠ o jogo ainda não faz: ChangeZone (número) · perdeu 0 de vida · ganhou 0 de vida |
| 1 | Summon: Esper Valigarmanda | MOTOR: ⚠ Summon: Esper Valigarmanda: trecho sem script, lido pelo texto: Exile an instant or sorcery card from each graveyard. / MOTOR: gatilho de Summon: Esper Valigarmanda: Exile an instant or sorcery card from each graveyard. (o jogo ainda não faz esse gatilho) / MOTOR: AVISO ⚠ Summon: Esper Vali |
| 1 | Summon: Valefor | MOTOR: Summon: Valefor resolveu: ⚠ o jogo ainda não faz: Sonic Wings — Each opponent chooses a creature with the greatest mana value among creatures t |
| 1 | Summon: Yojimbo | MOTOR cap 2: Summon: Yojimbo resolveu: ⚠ o jogo ainda não faz: Until your next turn, creatures can't attack you unless their controller pays {2} for e / MOTOR cap 3: Summon: Yojimbo resolveu: ⚠ o jogo ainda não faz: Until your next turn, creatures can't attack you unless their controller pays {2} fo |
| 1 | Sundering Eruption // Volcanic Fissure | MOTOR: Sundering Eruption // Volcanic Fissure resolveu: destruiu Forest · buscou Forest · ⚠ o jogo ainda não faz: Creatures without flying can't block |
| 1 | Sunforger | MOTOR hab 1: AVISO Sunforger: custo ainda não lido pelo jogo: Unattach<CARDNAME/CARDNAME> |
| 1 | Surge to Victory | MOTOR: Surge to Victory resolveu: suas criaturas 1/0 · ⚠ o jogo ainda não faz: Effect (efeito com Triggers) |
| 1 | Tameshi, Reality Architect | MOTOR hab 1: AVISO Tameshi, Reality Architect: custo ainda não lido pelo jogo: Return<1/Land/land> |
| 1 | Tasigur, the Golden Fang | MOTOR hab 1: AVISO Tasigur, the Golden Fang: custo ainda não lido pelo jogo: GU |
| 1 | Tectonic Edge | MOTOR hab 1: AVISO Tectonic Edge: condição de ativação ainda não lida |
| 1 | Tekuthal, Inquiry Dominus | MOTOR hab 1: AVISO Tekuthal, Inquiry Dominus: custo ainda não lido pelo jogo: RemoveAnyCounter<3/Any/Artifact.Other;Creature.Other;Planeswalker.Other/ |
| 1 | Tempt with Bunnies | MOTOR: Tempt with Bunnies resolveu: comprou 1 · criou 1 ficha Rabbit 1/1 · ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) · comprou 0 · nenhuma  |
| 1 | Terastodon | MOTOR: Terastodon resolveu: destruiu Forest · ⚠ o jogo ainda não faz: RepeatEach (ação RepeatEach) |
| 1 | Terror of Towashi | MOTOR: conjurou Terror of Towashi / MOTOR: Terror of Towashi resolveu e entrou no campo |
| 1 | The Black Gate | MOTOR hab 1: The Black Gate resolveu: ⚠ o jogo ainda não faz: Choose a player with the most life or tied for most life. Target creature can't be block |
| 1 | The Chain Veil | MOTOR hab 1: The Chain Veil resolveu: ⚠ o jogo ainda não faz: For each planeswalker you control, you may activate one of its loyalty abilities once th |
| 1 | The Fire Nation Drill | MOTOR hab 1: The Fire Nation Drill resolveu: ⚠ o jogo ainda não faz: Permanents your opponents control lose hexproof and indestructible until end of t |
| 1 | The Last Agni Kai | MOTOR: ⚠ conta do Forge ainda não lida: Excess / MOTOR: The Last Agni Kai resolveu: Grizzly Bears lutou com Craw Wurm (2 x 7) · ⚠ o jogo ainda não faz: Mana (número) · ⚠ o jogo ainda não faz: Effect  |
| 1 | The Rise of Sozin // Fire Lord Sozin | MOTOR cap 2: The Rise of Sozin // Fire Lord Sozin resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard,Hand,Library → Exile com alvo) |
| 1 | The Scarab God | MOTOR hab 1: The Scarab God resolveu: ⚠ o jogo ainda não faz: ChangeZone (Graveyard → Hand) |
| 1 | The Seedcore | MOTOR hab 1: AVISO The Seedcore: condição de ativação ainda não lida |
| 1 | The Soul Stone | MOTOR hab 1: AVISO The Soul Stone: custo ainda não lido pelo jogo: Exile<1/Creature> |
| 1 | There and Back Again | MOTOR cap 3: There and Back Again resolveu: ⚠ o jogo ainda não faz: Create Smaug, a legendary 6/6 red Dragon creature token with flying, haste, and "W |
| 1 | Thespian's Stage | MOTOR hab 1: Thespian's Stage resolveu: ⚠ o jogo ainda não faz: CARDNAME becomes a copy of target land, except it has this ability. (GainThisAbility) |
| 1 | Thieving Skydiver | MOTOR: ⚠ conta do Forge ainda não lida: X / MOTOR: Thieving Skydiver resolveu: pegou o controle de Ornithopter · ⚠ o jogo ainda não faz: Attach (ação Attach) |
| 1 | Throes of Chaos | MOTOR: Throes of Chaos resolveu (⚠ o jogo ainda não faz: Cascade Retrace) / MOTOR: AVISO ⚠ Throes of Chaos: o jogo ainda não faz esse efeito: Cascade Retrace |
| 1 | Timestream Navigator | MOTOR hab 1: AVISO Timestream Navigator: custo ainda não lido pelo jogo: PutCardToLibFromBattlefield<1/-1/CARDNAME> |
| 1 | Tishana's Tidebinder | MOTOR: Tishana's Tidebinder resolveu: ⚠ o jogo ainda não faz: Counter · ⚠ o jogo ainda não faz: Effect (duração AsLongAsInPlay) |
| 1 | Titan's Presence | MOTOR: ⚠ conta do Forge ainda não lida: Revealed$CardPower / MOTOR: Titan's Presence resolveu: ⚠ o jogo ainda não faz: Exile target creature if its power is less than or equal to the revealed card's power. (cond |
| 1 | Topography Tracker | MOTOR: Topography Tracker resolveu: ⚠ o jogo ainda não faz: Token (ficha c_a_map_sac_explore) |
| 1 | Transpose | MOTOR: Transpose resolveu: perdeu 1 de vida · ⚠ o jogo ainda não faz: Token (condição) |
| 1 | Tree of Perdition | MOTOR hab 1: Tree of Perdition resolveu: ⚠ o jogo ainda não faz: Exchange target opponent's life total with CARDNAME's toughness. (ação ExchangeLifeVa |
| 1 | Tree of Redemption | MOTOR hab 1: Tree of Redemption resolveu: ⚠ o jogo ainda não faz: Exchange your life total with CARDNAME's toughness. (ação ExchangeLifeVariant) |
| 1 | Trench Behemoth | MOTOR hab 1: AVISO Trench Behemoth: custo ainda não lido pelo jogo: Return<1/Land> |
| 1 | Tyrite Sanctum | MOTOR hab 2: Tyrite Sanctum resolveu: ⚠ o jogo ainda não faz: Put an indestructible counter on target God. (marcador Indestructible) |
| 1 | Urianger Augurelt | MOTOR hab 2: Urianger Augurelt resolveu: ⚠ o jogo ainda não faz: Until end of turn, you may play cards exiled with CARDNAME. Spells you cast this way  |
| 1 | Urza's Bauble | MOTOR hab 1: Urza's Bauble resolveu: ⚠ o jogo ainda não faz: Look at a card at random in target player's hand. You draw a card at the beginning of the |
| 1 | Vault 11: Voter's Dilemma | MOTOR: ⚠ Vault 11: Voter's Dilemma: trecho sem script, lido pelo texto: For each opponent, you create a 1/1 white Human Soldier creature token. / MOTOR cap 2: Vault 11: Voter's Dilemma resolveu: ⚠ o jogo ainda não faz: Each player secretly votes for up to one creature, then those votes are revea / M |
| 1 | Verix Bladewing | MOTOR: Verix Bladewing resolveu: ⚠ o jogo ainda não faz: Token (ficha karox_bladewing) |
| 1 | Vines of Vastwood | MOTOR: ⚠ Vines of Vastwood: trecho sem script, lido pelo texto: Kicker {G} Target creature can't be the target of spells or abilities your oppon / MOTOR: Vines of Vastwood resolveu (⚠ o jogo ainda não faz: Kicker {G} Target creature can't be the target of spells or abilities your opponents contro /  |
| 1 | Vorpal Sword | MOTOR hab 1: Vorpal Sword resolveu: ⚠ o jogo ainda não faz: Until end of turn, CARDNAME gains "Whenever equipped creature deals combat damage to a pla |
| 1 | Wakestone Gargoyle | MOTOR hab 1: Wakestone Gargoyle resolveu: ⚠ o jogo ainda não faz: Creatures you control with defender can attack this turn as though they didn't have  |
| 1 | Walking Bulwark | MOTOR hab 1: Walking Bulwark resolveu: Walking Bulwark ganhou ímpeto neste turno · ⚠ o jogo ainda não faz: Effect (estática CanAttackDefender) |
| 1 | Warren Soultrader | MOTOR hab 1: ⚠ Warren Soultrader: trecho sem script, lido pelo texto: Add one mana of any color.") / MOTOR hab 1: Warren Soultrader resolveu (⚠ o jogo ainda não faz: Add one mana of any color.")) / MOTOR hab 1: AVISO ⚠ Warren Soultrader: o jogo ainda não faz esse efeito: Add one mana of any color.") |
| 1 | Wear Down | MOTOR: ⚠ Wear Down: trecho sem script, lido pelo texto: Destroy target artifact or enchantment. |
| 1 | Weathered Wayfarer | MOTOR hab 1: AVISO Weathered Wayfarer: condição de ativação ainda não lida |
| 1 | Welcome the Dead | MOTOR: ⚠ conta do Forge ainda não lida: Count$ThisTurnEntered_Graveyard_from_Hand_Card.YouOwn / MOTOR: ⚠ conta do Forge ainda não lida: Count$ThisTurnEntered_Graveyard_from_Library_Card.YouOwn / MOTOR: Welcome the Dead resolveu: perdeu 2 de vida · ⚠ o jogo ainda não faz: Token (número) |
| 1 | Windfall | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$HighestValidGraveyard,Library,Exile Card.IsRemembered+YouOwn |
| 1 | Witchstalker Frenzy | MOTOR: ⚠ conta do Forge ainda não lida: PlayerCountPlayers$AttackersDeclared |
| 1 | Worldsoul's Rage | MOTOR: Worldsoul's Rage resolveu: 30 de dano em Grizzly Bears · ⚠ o jogo ainda não faz: Put up to X land cards from your hand and/or graveyard onto th |
| 1 | Yes Man, Personal Securitron | MOTOR hab 1: Yes Man, Personal Securitron resolveu: pegou o controle de ? · ⚠ o jogo ainda não faz: ImmediateTrigger (condição) |
| 1 | Yuffie, Materia Hunter | MOTOR: Yuffie, Materia Hunter resolveu: pegou o controle de Sol Ring · ⚠ o jogo ainda não faz: Attach (ação Attach) |
| 1 | Zimone's Hypothesis | MOTOR: ⚠ filtro do Forge ainda não lido: powerOdd |
