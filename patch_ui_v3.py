import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_effects = """  function playFighterBoardHealVisualEffect({ fighterBoardElement, healText }) {
    fighterBoardElement.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-heal', 'fighter-board-heal-glow');
    
    const floatEl = document.createElement('div');
    floatEl.className = 'heal-number-float';
    floatEl.textContent = healText;
    fighterBoardElement.appendChild(floatEl);
    
    setTimeout(() => {
      if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl);
    }, 1000);
  }

  function playFighterBoardBlockVisualEffect({ fighterBoardElement, shieldIcon }) {
    fighterBoardElement.classList.remove('fighter-board-block', 'fighter-board-block-pulse');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-block', 'fighter-board-block-pulse');
    
    const floatEl = document.createElement('div');
    floatEl.className = 'block-shield-icon-float';
    floatEl.innerHTML = shieldIcon;
    fighterBoardElement.appendChild(floatEl);
    
    setTimeout(() => {
      if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl);
    }, 1000);
  }

  function playFighterBoardDamageVisualEffect({ fighterBoardElement, damageText }) {
    fighterBoardElement.classList.remove('fighter-board-hit', 'fighter-board-damage-flash');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-hit', 'fighter-board-damage-flash');
    
    const floatEl = document.createElement('div');
    floatEl.className = 'damage-number-float';
    floatEl.textContent = damageText;
    fighterBoardElement.appendChild(floatEl);
    
    setTimeout(() => {
      if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl);
    }, 1000);
  }"""

replacement_effects = """  function playHealVisualEffect({ board, text }) {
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

if target_effects in content:
    content = content.replace(target_effects, replacement_effects)
    print("Replaced effects successfully")
else:
    print("Could not find target_effects")

target_visualLogic = """    // --- 視覺效果：HP變化與格擋 ---
    const prevHpAttr = wrap.getAttribute('data-prev-hp');
    const prevHp = prevHpAttr !== null ? parseInt(prevHpAttr, 10) : fighter.maxHp;
    
    const newLogs = window._newLogsThisUpdate || [];
    const didBlock = newLogs.some(l => l.type === 'block' && l.msg.includes(fighter.shortName));

    if (fighter.hp > prevHp) {
      const healAmt = fighter.hp - prevHp;
      playFighterBoardHealVisualEffect({
        fighterBoardElement: wrap,
        healText: `+${healAmt}`
      });
    } else if (didBlock) {
      playFighterBoardBlockVisualEffect({
        fighterBoardElement: wrap,
        shieldIcon: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="block-shield-svg"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>`
      });
    } else if (fighter.hp < prevHp) {
      const damage = prevHp - fighter.hp;
      playFighterBoardDamageVisualEffect({
        fighterBoardElement: wrap,
        damageText: `-${damage}`
      });
    }
    wrap.setAttribute('data-prev-hp', fighter.hp);
    // ------------------------------------"""

replacement_visualLogic = """    // --- 視覺效果：HP變化與格擋 ---
    const prevHpAttr = wrap.getAttribute('data-prev-hp');
    const prevHp = prevHpAttr !== null ? parseInt(prevHpAttr, 10) : fighter.maxHp;
    
    const newLogs = window._newLogsThisUpdate || [];
    const didBlock = newLogs.some(l => l.type === 'block' && l.msg.includes(fighter.shortName));
    const wasDirectDamage = newLogs.some(l => l.type === 'direct' && l.msg.includes(fighter.shortName));

    if (fighter.hp > prevHp) {
      const healAmt = fighter.hp - prevHp;
      playHealVisualEffect({
        board: wrap,
        text: `+${healAmt}`
      });
    } else if (didBlock) {
      playFighterBoardBlockVisualEffect({
        fighterBoardElement: wrap,
        shieldIcon: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="block-shield-svg"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>`
      });
    } else if (fighter.hp < prevHp) {
      const damage = prevHp - fighter.hp;
      if (wasDirectDamage) {
        playDirectDamageVisualEffect({ board: wrap, text: `-${damage}` });
      } else {
        playAttackDamageVisualEffect({ board: wrap, text: `-${damage}` });
      }
    }
    wrap.setAttribute('data-prev-hp', fighter.hp);

    // --- 視覺效果：力量變化 ---
    const prevPowerAttr = wrap.getAttribute('data-prev-power');
    const prevPower = prevPowerAttr !== null ? parseInt(prevPowerAttr, 10) : fighter.power;
    if (fighter.power !== prevPower) {
      const diff = fighter.power - prevPower;
      playStrengthChangeVisualEffect({
        board: wrap,
        text: diff > 0 ? `+${diff}` : `${diff}`,
        isUp: diff > 0
      });
    }
    wrap.setAttribute('data-prev-power', fighter.power);
    // ------------------------------------"""

if target_visualLogic in content:
    content = content.replace(target_visualLogic, replacement_visualLogic)
    print("Replaced visual logic successfully")
else:
    print("Could not find target_visualLogic")


with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved js/gameUI.js")
