import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """          if (e.type === 'MEP_SOUL_SIPHON') {
            const oppActive = prefix === 'p' ? state.cpu.active : state.player.active;
            if (oppActive.power > 0) {
              const healAmount = oppActive.power;
              active.hp = Math.min(active.maxHp, active.hp + healAmount);
              log(`💀 靈魂虹吸！${active.shortName} 吸收了對手攻擊力，治療 ${healAmount} HP！`, 'heal');
            }
          }"""

replacement = """          if (e.type === 'MEP_SOUL_SIPHON') {
            const oppActive = prefix === 'p' ? cActive : pActive;
            if (oppActive && oppActive.power > 0) {
              const healAmount = oppActive.power;
              active.hp = Math.min(active.maxHp, active.hp + healAmount);
              log(`💀 靈魂虹吸！${active.shortName} 吸收了對手攻擊力，治療 ${healAmount} HP！`, 'heal');
            }
          }"""

if target in content:
    content = content.replace(target, replacement)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed MEP_SOUL_SIPHON")
else:
    print("Could not find MEP_SOUL_SIPHON target")
