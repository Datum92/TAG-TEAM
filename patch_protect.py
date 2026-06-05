import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Hook inside applyFinalHpChanges
final_hp_target = "if (fighter.ignoreAllDamageAndHeal) {"
final_hp_replacement = """if (damage > 0 && fighter.golemProtectToken && !fighter.hasGolemPresence) {
          log(`🛡️ ${fighter.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special');
          fighter.golemProtectToken = false;
          damage = 0;
          
          // Return token to Golem
          const sideState = state.player.fighters.includes(fighter) ? state.player : state.cpu;
          const golem = sideState.fighters.find(f => f.id === 'GOLEM');
          if (golem) golem.golemProtectToken = true;
      }
      
      if (fighter.ignoreAllDamageAndHeal) {"""

content = content.replace(final_hp_target, final_hp_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched applyFinalHpChanges for Protect Token.")
