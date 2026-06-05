import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Patch MEP_SOUL_SIPHON in applyBlockBonus
target1 = """    function applyBlockBonus(effects, active, partner, healObj, dmgObj, prefix) {
      for (const e of effects) {"""
replacement1 = """    function applyBlockBonus(effects, active, partner, healObj, dmgObj, prefix) {
      for (const e of effects) {
        if (e.type === 'MEP_SOUL_SIPHON') {
          const oppActive = prefix === 'p' ? state.cpu.active : state.player.active;
          if (oppActive.power > 0) {
            const healAmount = oppActive.power;
            active.hp = Math.min(active.maxHp, active.hp + healAmount);
            log(`🐍 靈魂虹吸！${active.shortName} 吸收了對手攻擊，治癒 ${healAmount} HP！`, 'heal');
          }
        }"""
if target1 in content:
    content = content.replace(target1, replacement1)

# 2. Patch MEP_DRAG_TO_HELL in checkKO
target2 = """  function checkKO() {
    const pAnyKO = state.player.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');"""
replacement2 = """  function checkKO() {
    state.player.fighters.forEach(f => {
      if (f.hp <= 0 && f.id !== 'FEY' && f.mepDragToHell) {
        log(`☠️ 下地獄！${f.shortName} 倒下，將對手一同拖入深淵！`, 'special');
        state.cpu.active.hp = 0;
        f.mepDragToHell = false; // Reset to avoid infinite loop or multiple triggers
      }
    });
    state.cpu.fighters.forEach(f => {
      if (f.hp <= 0 && f.id !== 'FEY' && f.mepDragToHell) {
        log(`☠️ 下地獄！${f.shortName} 倒下，將對手一同拖入深淵！`, 'special');
        state.player.active.hp = 0;
        f.mepDragToHell = false;
      }
    });
    
    const pAnyKO = state.player.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');"""
if target2 in content:
    content = content.replace(target2, replacement2)

# 3. Also clear mepDragToHell at the end of the turn!
target3 = """    // 回合結束清理
    [state.player, state.cpu].forEach(s => {"""
replacement3 = """    // 回合結束清理
    [state.player, state.cpu].forEach(s => {
      s.fighters.forEach(f => f.mepDragToHell = false);"""
if target3 in content:
    content = content.replace(target3, replacement3)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Mephisto edge cases (Soul Siphon, Drag To Hell) restored!")
