import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_effects = """  function playActionAuraVisualEffect({ board }) {
    board.classList.remove('fighter-board-action-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-action-aura');
  }"""

replacement_effects = """  function playActionAuraVisualEffect({ board }) {
    board.classList.remove('fighter-board-action-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-action-aura');
  }

  function playPoisonDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash', 'fighter-board-poison-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-poison-flash');
    const el = document.createElement('div');
    el.className = 'poison-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="poison-damage-icon"><path fill="currentColor" d="M12 2C8.69 2 6 4.69 6 8c0 3 2.08 5.54 4.88 6.47-.07.41-.12.83-.12 1.28v1.5c0 1.5 1.15 2.75 2.65 2.75s2.59-1.25 2.59-2.75v-1.5c0-.45-.05-.87-.12-1.28C18.68 13.54 21 11 21 8c0-3.31-2.69-6-6-6zm-1 9H9v-2h2v2zm4 0h-2v-2h2v2z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playFocusGainedVisualEffect({ board }) {
    board.classList.remove('fighter-board-focus-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-focus-aura');
    const el = document.createElement('div');
    el.className = 'focus-float positive-value-float-up';
    el.innerHTML = `✨ 專注`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playTransformVisualEffect({ board }) {
    board.classList.remove('fighter-board-transform-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-transform-flash');
    const el = document.createElement('div');
    el.className = 'transform-float positive-value-float-up';
    el.innerHTML = `✨ 型態切換`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }"""

if target_effects in content:
    content = content.replace(target_effects, replacement_effects)
    print("Replaced effects successfully")
else:
    print("Could not find target_effects")

target_visualLogic = """    } else if (fighter.hp < prevHp) {
      const damage = prevHp - fighter.hp;
      if (wasDirectDamage) {
        playDirectDamageVisualEffect({ board: wrap, text: `-${damage}` });
      } else {
        playAttackDamageVisualEffect({ board: wrap, text: `-${damage}` });
      }
    }"""

replacement_visualLogic = """    } else if (fighter.hp < prevHp) {
      const damage = prevHp - fighter.hp;
      if (wasDirectDamage) {
        const isPoison = newLogs.some(l => l.type === 'direct' && l.msg.includes(fighter.shortName) && l.msg.includes('毒藥'));
        if (isPoison) {
          playPoisonDamageVisualEffect({ board: wrap, text: `-${damage}` });
        } else {
          playDirectDamageVisualEffect({ board: wrap, text: `-${damage}` });
        }
      } else {
        playAttackDamageVisualEffect({ board: wrap, text: `-${damage}` });
      }
    }"""

if target_visualLogic in content:
    content = content.replace(target_visualLogic, replacement_visualLogic)
    print("Replaced visualLogic successfully")
else:
    print("Could not find target_visualLogic")

target_logic_2 = """    const acted = newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('打出：'));
    if (acted) {
      playActionAuraVisualEffect({ board: wrap });
    }
    // ------------------------------------"""

replacement_logic_2 = """    const acted = newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('打出：'));
    if (acted) {
      playActionAuraVisualEffect({ board: wrap });
    }

    const prevFormAttr = wrap.getAttribute('data-prev-form');
    const currForm = JSON.stringify({t: fighter.isTransformed, s: fighter.serpentVisible});
    if (prevFormAttr !== null && prevFormAttr !== currForm) {
      playTransformVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-form', currForm);

    const gainedFocus = newLogs.some(l => l.msg.includes(fighter.shortName) && (l.msg.includes('收回了專注標記') || l.msg.includes('發動專注')));
    if (gainedFocus) {
      playFocusGainedVisualEffect({ board: wrap });
    }
    // ------------------------------------"""

if target_logic_2 in content:
    content = content.replace(target_logic_2, replacement_logic_2)
    print("Replaced logic_2 successfully")
else:
    print("Could not find target_logic_2")

target_update = """    window._lastLogLen = currentLogLen;

    renderTeamArea('cpu', state.cpu);"""

replacement_update = """    window._lastLogLen = currentLogLen;

    if (window._prevPlayerDeckLen !== undefined && state.player.fightDeck.length < window._prevPlayerDeckLen) {
      const deckEl = document.querySelector('.player-deck');
      if (deckEl) {
        deckEl.classList.remove('deck-bounce');
        void deckEl.offsetWidth;
        deckEl.classList.add('deck-bounce');
      }
    }
    window._prevPlayerDeckLen = state.player.fightDeck.length;

    if (window._prevCpuDeckLen !== undefined && state.cpu.fightDeck.length < window._prevCpuDeckLen) {
      const deckEl = document.querySelector('.cpu-deck');
      if (deckEl) {
        deckEl.classList.remove('deck-bounce');
        void deckEl.offsetWidth;
        deckEl.classList.add('deck-bounce');
      }
    }
    window._prevCpuDeckLen = state.cpu.fightDeck.length;

    renderTeamArea('cpu', state.cpu);"""

if target_update in content:
    content = content.replace(target_update, replacement_update)
    print("Replaced update successfully")
else:
    print("Could not find target_update")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved js/gameUI.js")
