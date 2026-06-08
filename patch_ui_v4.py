import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_effects = """  function playHealVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');
    void board.offsetWidth;
    board.classList.add('fighter-board-heal', 'fighter-board-heal-glow');
    const el = document.createElement('div');
    el.className = 'heal-number-float';
    el.innerHTML = `<span class="heal-plus-icon">➕</span> ${text} <span class="heal-plus-icon">➕</span>`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 1000);
  }

  function playFighterBoardBlockVisualEffect({ fighterBoardElement, shieldIcon }) {
    fighterBoardElement.classList.remove('fighter-board-block', 'fighter-board-block-pulse');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-block', 'fighter-board-block-pulse');
    const floatEl = document.createElement('div');
    floatEl.className = 'block-shield-icon-float';
    floatEl.innerHTML = shieldIcon;
    fighterBoardElement.appendChild(floatEl);
    setTimeout(() => { if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl); }, 1000);
  }

  function playAttackDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-damage-flash');
    const el = document.createElement('div');
    el.className = 'attack-damage-float';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="attack-damage-icon"><path fill="currentColor" d="M4.6 20.3L3.1 18.8 11.6 4.3 14 5l-9.4 15.3zM9.4 21.6l-1.5-1.5L16.4 5.6l2.4.7-9.4 15.3zM14.3 22.9l-1.5-1.5L21.2 6.9l2.4.7-9.3 15.3z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 1000);
  }

  function playDirectDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-direct-flash');
    const el = document.createElement('div');
    el.className = 'direct-damage-float';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="direct-damage-icon"><path fill="currentColor" d="M12 21.5c-3.04 0-5.5-2.46-5.5-5.5 0-2.44 2.26-6.19 5.09-10.23.18-.26.43-.26.62 0 2.83 4.04 5.09 7.79 5.09 10.23 0 3.04-2.46 5.5-5.5 5.5zm0-13.62C9.8 11.23 8 14.28 8 16c0 2.21 1.79 4 4 4s4-1.79 4-4c0-1.72-1.8-4.77-4-8.12z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 1000);
  }

  function playStrengthChangeVisualEffect({ board, text, isUp }) {
    const el = document.createElement('div');
    el.className = `strength-change-float ${isUp ? 'strength-up' : 'strength-down'}`;
    el.innerHTML = `<span class="strength-icon">💪</span> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 1000);
  }"""

replacement_effects = """  function playHealVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');
    void board.offsetWidth;
    board.classList.add('fighter-board-heal', 'fighter-board-heal-glow');
    const el = document.createElement('div');
    el.className = 'heal-number-float positive-value-float-up';
    el.innerHTML = `
      <div class="heal-particle-container">
        <span class="heal-particle-plus-small hp-p1">➕</span>
        <span class="heal-particle-plus-small hp-p2">➕</span>
        <span class="heal-plus-icon">➕</span> ${text} <span class="heal-plus-icon">➕</span>
        <span class="heal-particle-plus-small hp-p3">➕</span>
        <span class="heal-particle-plus-small hp-p4">➕</span>
      </div>
    `;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playFighterBoardBlockVisualEffect({ fighterBoardElement, shieldIcon }) {
    fighterBoardElement.classList.remove('fighter-board-block', 'fighter-board-block-pulse');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-block', 'fighter-board-block-pulse');
    const floatEl = document.createElement('div');
    floatEl.className = 'block-shield-icon-float shield-pop-extended';
    floatEl.innerHTML = shieldIcon;
    fighterBoardElement.appendChild(floatEl);
    setTimeout(() => { if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl); }, 2000);
  }

  function playAttackDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-damage-flash');
    const el = document.createElement('div');
    el.className = 'attack-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="attack-damage-icon"><path fill="currentColor" d="M4.6 20.3L3.1 18.8 11.6 4.3 14 5l-9.4 15.3zM9.4 21.6l-1.5-1.5L16.4 5.6l2.4.7-9.4 15.3zM14.3 22.9l-1.5-1.5L21.2 6.9l2.4.7-9.3 15.3z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playDirectDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-direct-flash');
    const el = document.createElement('div');
    el.className = 'direct-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="direct-damage-icon"><path fill="currentColor" d="M12 21.5c-3.04 0-5.5-2.46-5.5-5.5 0-2.44 2.26-6.19 5.09-10.23.18-.26.43-.26.62 0 2.83 4.04 5.09 7.79 5.09 10.23 0 3.04-2.46 5.5-5.5 5.5zm0-13.62C9.8 11.23 8 14.28 8 16c0 2.21 1.79 4 4 4s4-1.79 4-4c0-1.72-1.8-4.77-4-8.12z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playStrengthChangeVisualEffect({ board, text, isUp }) {
    const el = document.createElement('div');
    const directionClass = isUp ? 'positive-value-float-up' : 'negative-value-float-down';
    el.className = `strength-change-float ${isUp ? 'strength-up' : 'strength-down'} ${directionClass}`;
    el.innerHTML = `<span class="strength-icon">💪</span> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }"""

if target_effects in content:
    content = content.replace(target_effects, replacement_effects)
    print("Replaced effects successfully")
else:
    print("Could not find target_effects")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved js/gameUI.js")
