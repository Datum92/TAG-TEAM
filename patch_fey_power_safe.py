import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    if line.strip() == "return {" and "initGame," in "".join(lines):
        # We need to find the specific "return {" that is at the end of the file exposing the API.
        pass
    
    # We will do a more robust approach.

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add applyFeyPowerBonus before the final return statement
# The final return is preceded by "// ── 暴露 API ──────────────────────────────────────────────────"
target_api = "// ── 暴露 API ──────────────────────────────────────────────────"
replacement_api = """  function applyFeyPowerBonus(fey, partner, reasonString) {
    let target = fey;
    if (partner && partner.power < fey.power) {
      target = partner;
    }
    target.power += 1;
    if (reasonString) {
      log(`🧚 ${reasonString}，自動將 1 點力量分配給力量較低的 ${target.shortName}（現有 ${target.power}）！`, 'special');
    }
  }

  // ── 暴露 API ──────────────────────────────────────────────────"""

content = content.replace(target_api, replacement_api)

# 2. Add power bonus at the end of initGame
init_game_target = "if (Math.random() > 0.5) state.cpu.fightDeck.reverse();"
init_game_replacement = """if (Math.random() > 0.5) state.cpu.fightDeck.reverse();
    
    // Apply initial Fey Folk power bonus
    [state.player, state.cpu].forEach(sideState => {
      const fey = sideState.fighters.find(f => f.id === 'FEY');
      if (fey) {
        const partner = sideState.fighters.find(f => f.id !== 'FEY');
        applyFeyPowerBonus(fey, partner, '遊戲開始！妖精族初始選擇角色');
      }
    });"""

content = content.replace(init_game_target, init_game_replacement)

# 3. Add maxHp update, isKO = false, and power bonus in respawnFeyCharacter
respawn_target = """    fey.feySpirits = (fey.feySpirits || 0) + 1;
    if (fey.feySpirits > 4) fey.feySpirits = 4;
    
    log(`🧚 ${fey.shortName} 的精靈型態轉換為 ${names[index]}！精魂數量增加至 ${fey.feySpirits}/4`, 'special');"""

respawn_replacement = """    fey.feySpirits = (fey.feySpirits || 0) + 1;
    if (fey.feySpirits > 4) fey.feySpirits = 4;
    
    fey.isKO = false;
    fey.maxHp = fey.hp;
    
    log(`🧚 ${fey.shortName} 的精靈型態轉換為 ${names[index]}！精魂數量增加至 ${fey.feySpirits}/4`, 'special');
    const partner = sideState.fighters.find(f => f.id !== 'FEY');
    applyFeyPowerBonus(fey, partner, '精靈型態轉換');"""

content = content.replace(respawn_target, respawn_replacement)

# 4. Add logic for healing to maxHp in applyFinalHpChanges
apply_final_hp_target = """if (fighter.hp > 0 && healing > 0) {
        fighter.hp = Math.min(fighter.maxHp, fighter.hp + healing);
        log(`💖 ${fighter.shortName} 恢復 ${healing} HP (現有 ${fighter.hp})`, 'heal');
      }"""

apply_final_hp_replacement = """if (fighter.hp > 0 && healing > 0) {
        fighter.hp = Math.min(fighter.maxHp, fighter.hp + healing);
        log(`💖 ${fighter.shortName} 恢復 ${healing} HP (現有 ${fighter.hp})`, 'heal');
        
        if (fighter.id === 'FEY' && fighter.hp === fighter.maxHp && oldHpForTriggers < fighter.maxHp) {
          const sideState = (state.player.fighters.includes(fighter)) ? state.player : state.cpu;
          const partner = sideState.fighters.find(f => f.id !== 'FEY');
          applyFeyPowerBonus(fighter, partner, '妖精族恢復至起始生命格');
        }
      }"""

content = content.replace(apply_final_hp_target, apply_final_hp_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Safely patched gameEngine.js for Fey power logic.")
