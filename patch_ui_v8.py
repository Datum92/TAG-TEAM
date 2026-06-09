import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_logic = """    const gainedFocus = newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('專注'));
    if (gainedFocus) {
      playFocusGainedVisualEffect({ board: wrap });
    }
    // ------------------------------------"""

replacement_logic = """    const prevFocusTokenAttr = wrap.getAttribute('data-prev-focustoken');
    const prevFocusToken = prevFocusTokenAttr === 'true';
    const currentFocusToken = !!fighter.hasConcentrationToken;
    const gainedFocus = (currentFocusToken && !prevFocusToken) || newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('收回了專注標記'));
    if (gainedFocus) {
      playFocusGainedVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-focustoken', currentFocusToken);
    // ------------------------------------"""

if target_logic in content:
    content = content.replace(target_logic, replacement_logic)
    print("Replaced Focus logic successfully")
else:
    print("Could not find target_logic")

target_draw_effect = """  function playActionAuraVisualEffect({ board }) {"""

replacement_draw_effect = """  function playDeckDrawVisualEffect(side) {
    const deckEl = document.getElementById(`${side}-fight-deck-clickable`);
    if (!deckEl) return;
    
    // Animate deck container
    deckEl.classList.remove('deck-bounce');
    void deckEl.offsetWidth;
    deckEl.classList.add('deck-bounce');

    // Create ghost card flying up
    const rect = deckEl.getBoundingClientRect();
    if (rect.width === 0) return;
    const ghost = document.createElement('div');
    ghost.className = 'deck-draw-ghost';
    ghost.innerHTML = `<img src="${GAME_DATA.CARD_BACKS.fight}" style="width: 100%; height: 100%; border-radius: 4px;">`;
    ghost.style.left = rect.left + 'px';
    ghost.style.top = rect.top + 'px';
    ghost.style.width = rect.width + 'px';
    ghost.style.height = rect.height + 'px';
    document.body.appendChild(ghost);
    setTimeout(() => { if (ghost.parentNode) ghost.parentNode.removeChild(ghost); }, 600);
  }

  function playActionAuraVisualEffect({ board }) {"""

if target_draw_effect in content:
    content = content.replace(target_draw_effect, replacement_draw_effect)
    print("Replaced Draw effect function successfully")
else:
    print("Could not find target_draw_effect")

target_update = """    if (window._prevPlayerDeckLen !== undefined && state.player.fightDeck.length < window._prevPlayerDeckLen) {
      const deckEl = document.querySelector('.player-deck .card-placeholder img') || document.querySelector('.player-deck');
      if (deckEl) {
        deckEl.classList.remove('deck-bounce');
        void deckEl.offsetWidth;
        deckEl.classList.add('deck-bounce');
      }
    }
    window._prevPlayerDeckLen = state.player.fightDeck.length;

    if (window._prevCpuDeckLen !== undefined && state.cpu.fightDeck.length < window._prevCpuDeckLen) {
      const deckEl = document.querySelector('.cpu-deck .card-placeholder img') || document.querySelector('.cpu-deck');
      if (deckEl) {
        deckEl.classList.remove('deck-bounce');
        void deckEl.offsetWidth;
        deckEl.classList.add('deck-bounce');
      }
    }
    window._prevCpuDeckLen = state.cpu.fightDeck.length;"""

replacement_update = """    if (window._prevPlayerDeckLen !== undefined && state.player.fightDeck.length < window._prevPlayerDeckLen) {
      playDeckDrawVisualEffect('player');
    }
    window._prevPlayerDeckLen = state.player.fightDeck.length;

    if (window._prevCpuDeckLen !== undefined && state.cpu.fightDeck.length < window._prevCpuDeckLen) {
      playDeckDrawVisualEffect('cpu');
    }
    window._prevCpuDeckLen = state.cpu.fightDeck.length;"""

if target_update in content:
    content = content.replace(target_update, replacement_update)
    print("Replaced update logic successfully")
else:
    print("Could not find target_update")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved js/gameUI.js")
