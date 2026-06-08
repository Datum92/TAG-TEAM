import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update `updateGameScreen` to track new logs
target_updateGameScreen = """  function updateGameScreen() {
    const state = GameEngine.getState();
    if (!state) return;
    renderTeamArea('cpu', state.cpu);"""

replacement_updateGameScreen = """  function updateGameScreen() {
    const state = GameEngine.getState();
    if (!state) return;
    
    // Extract new logs for visual effects
    const lastLogLen = window._lastLogLen || 0;
    const currentLogLen = state.battleLog ? state.battleLog.length : 0;
    window._newLogsThisUpdate = state.battleLog ? state.battleLog.slice(lastLogLen) : [];
    window._lastLogLen = currentLogLen;

    renderTeamArea('cpu', state.cpu);"""

content = content.replace(target_updateGameScreen, replacement_updateGameScreen)

# 2. Add visual effect functions before `playFighterBoardDamageVisualEffect`
target_damageFunc = """  function playFighterBoardDamageVisualEffect({ fighterBoardElement, damageText }) {"""

replacement_effectFuncs = """  function playFighterBoardHealVisualEffect({ fighterBoardElement, healText }) {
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

  function playFighterBoardDamageVisualEffect({ fighterBoardElement, damageText }) {"""

content = content.replace(target_damageFunc, replacement_effectFuncs)

# 3. Update visual logic in renderFighterBoardUI
target_visualLogic = """    // --- 視覺效果：HP下降時觸發受擊動畫 ---
    const prevHpAttr = wrap.getAttribute('data-prev-hp');
    const prevHp = prevHpAttr !== null ? parseInt(prevHpAttr, 10) : fighter.maxHp;
    if (fighter.hp < prevHp) {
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

content = content.replace(target_visualLogic, replacement_visualLogic)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated gameUI.js successfully")
