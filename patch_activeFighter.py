import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace activeFighter with active in applyPowerEffects
target1 = """        if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
          const amt = (activeFighter.feySpirits || 0) * (e.multiplier || 1);
          log(`🧚${activeFighter.shortName} 消耗妖精湯治療夥伴 ${amt} HP！`, 'special');
          flat.push({ type: 'HEAL', target: 'PARTNER', amount: amt });
        }
        if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
          const bonus = (activeFighter.feySpirits || 0);
          log(`🌪️精魂風暴！精魂使攻擊力增加 ${bonus} 點！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: activeFighter.power + bonus });
        }"""

replacement1 = """        if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
          const amt = (active.feySpirits || 0) * (e.multiplier || 1);
          log(`🧚${active.shortName} 消耗妖精湯治療夥伴 ${amt} HP！`, 'special');
          flat.push({ type: 'HEAL', target: 'PARTNER', amount: amt });
        }
        if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
          const bonus = (active.feySpirits || 0);
          log(`🌪️精魂風暴！精魂使攻擊力增加 ${bonus} 點！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: active.power + bonus });
        }"""

# Using regex because of emojis
content = re.sub(
    r"if \(e\.type === 'HEAL_PARTNER_BY_SPIRITS'\) \{[\s\S]*?powerOverride: activeFighter\.power \+ bonus \}\);?\n\s*\}",
    replacement1,
    content
)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Fixed activeFighter error in applyPowerEffects")
