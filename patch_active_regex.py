import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace doResolveTurn
pattern = re.compile(r'function doResolveTurn\(\) \{.*?const activeEffects = resolveTurn\(state, pCard, cCard\);', re.DOTALL)

new_logic = """function doResolveTurn() {
    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];

    let pCard = GAME_DATA.CARDS[pCardId];
    let cCard = GAME_DATA.CARDS[cCardId];

    const pActive = state.player.fighters.find(f => f.id === pCard.owner) || state.player.fighters[0];
    const cActive = state.cpu.fighters.find(f => f.id === cCard.owner) || state.cpu.fighters[0];

    // Golem Reanimation (duplicate card)
    if (pActive.golemReanimationActive) {
      console.log(`[GOLEM] 觸發雙重啟動！ ${pCard.name} 將發動兩次！`);
      pActive.golemReanimationActive = false;
      pCard = JSON.parse(JSON.stringify(pCard)); // deep copy
      pCard.effects = [...pCard.effects, ...pCard.effects];
    }
    if (cActive.golemReanimationActive) {
      console.log(`[GOLEM] 觸發雙重啟動！ ${cCard.name} 將發動兩次！`);
      cActive.golemReanimationActive = false;
      cCard = JSON.parse(JSON.stringify(cCard));
      cCard.effects = [...cCard.effects, ...cCard.effects];
    }

    // Fey Flipped Cards
    if (pActive.id === 'FEY' && pActive.feyCardsFlipped && pActive.feyCardsFlipped.includes(pCardId)) {
       pCard = getFeyFlippedCard(pCard);
    }
    if (cActive.id === 'FEY' && cActive.feyCardsFlipped && cActive.feyCardsFlipped.includes(cCardId)) {
       cCard = getFeyFlippedCard(cCard);
    }

    // call the internal original function
    const activeEffects = resolveTurn(state, pCard, cCard);"""

content = pattern.sub(new_logic, content)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("gameEngine.js updated successfully with Regex.")
