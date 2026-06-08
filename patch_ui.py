import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_renderHp = """  function renderHpTrackUI(container, fighter) {
    container.innerHTML = '';
    const maxHp = fighter.maxHp;
    // 依序渲染 HP 格子，從 MaxHP 排到 1，最後加上 KO
    for (let hp = maxHp; hp >= 0; hp--) {
      const cell = document.createElement('div');
      cell.className = 'hp-cell';
      if (hp === 0) cell.classList.add(fighter.id === 'FEY' ? 'spirit-cell' : 'ko-cell');
      if (hp === fighter.hp) cell.classList.add('current');
      if (hp > 0 && hp <= fighter.hp) cell.classList.add('filled');
      cell.textContent = hp > 0 ? hp : (fighter.id === 'FEY' ? '魂' : 'KO');
      container.appendChild(cell);
    }
  }"""

replacement_renderHp = """  function renderHpTrackUI(container, fighter) {
    const maxHp = fighter.maxHp;
    if (container.children.length === maxHp + 1) {
      for (let hp = maxHp; hp >= 0; hp--) {
        const cell = container.children[maxHp - hp];
        cell.className = 'hp-cell';
        if (hp === 0) cell.classList.add(fighter.id === 'FEY' ? 'spirit-cell' : 'ko-cell');
        if (hp === fighter.hp) cell.classList.add('current');
        if (hp > 0 && hp <= fighter.hp) cell.classList.add('filled');
        cell.textContent = hp > 0 ? hp : (fighter.id === 'FEY' ? '魂' : 'KO');
      }
      return;
    }
    container.innerHTML = '';
    // 依序渲染 HP 格子，從 MaxHP 排到 1，最後加上 KO
    for (let hp = maxHp; hp >= 0; hp--) {
      const cell = document.createElement('div');
      cell.className = 'hp-cell';
      if (hp === 0) cell.classList.add(fighter.id === 'FEY' ? 'spirit-cell' : 'ko-cell');
      if (hp === fighter.hp) cell.classList.add('current');
      if (hp > 0 && hp <= fighter.hp) cell.classList.add('filled');
      cell.textContent = hp > 0 ? hp : (fighter.id === 'FEY' ? '魂' : 'KO');
      container.appendChild(cell);
    }
  }"""

if target_renderHp in content:
    content = content.replace(target_renderHp, replacement_renderHp)
    print("Replaced renderHpTrackUI")
else:
    print("Failed to replace renderHpTrackUI")

target_renderFighter = """  function renderFighterBoardUI(wrapperId, fighter, sideState, side, idx) {"""

replacement_visual_effect = """  function playFighterBoardDamageVisualEffect({ fighterBoardElement, damageText }) {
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
  }

  function renderFighterBoardUI(wrapperId, fighter, sideState, side, idx) {"""

if target_renderFighter in content:
    content = content.replace(target_renderFighter, replacement_visual_effect)
    print("Added playFighterBoardDamageVisualEffect")
else:
    print("Failed to add playFighterBoardDamageVisualEffect")


target_defCheck = """    const def = GAME_DATA.FIGHTERS[fighter.id];
    if (!def) return;"""

replacement_defCheck = """    const def = GAME_DATA.FIGHTERS[fighter.id];
    if (!def) return;

    // --- 視覺效果：HP下降時觸發受擊動畫 ---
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

if target_defCheck in content:
    content = content.replace(target_defCheck, replacement_defCheck)
    print("Added visual effect trigger")
else:
    print("Failed to add visual effect trigger")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated js/gameUI.js")
