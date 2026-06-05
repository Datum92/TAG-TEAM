import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """    function renderDeckCardMiniItem(cardId, index) {
      const card = GAME_DATA.CARDS[cardId];
      const fighter = GAME_DATA.FIGHTERS[card?.owner];
      return `<div class="deck-insert-card-item">
        <div class="deck-insert-num">${index + 1}</div>
        <div class="deck-insert-img" style="border-color:${fighter?.color || '#444'}">"""

replacement = """    function renderDeckCardMiniItem(cardId, index) {
      const card = GAME_DATA.CARDS[cardId];
      const fighter = GAME_DATA.FIGHTERS[card?.owner];
      
      const state = GameEngine.getState();
      let isFlipped = false;
      if (state && state.player) {
        const pFey = state.player.fighters.find(f => f.id === 'FEY');
        if (pFey && pFey.feyCardsFlipped && pFey.feyCardsFlipped.includes(cardId)) {
          isFlipped = true;
        }
      }

      return `<div class="deck-insert-card-item">
        <div class="deck-insert-num">${index + 1}</div>
        <div class="deck-insert-img ${isFlipped ? 'rotated-180' : ''}" style="border-color:${fighter?.color || '#444'}">"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched gameUI.js successfully.")
