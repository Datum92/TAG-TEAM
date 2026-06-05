import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove it from processLateConditions
target1 = """        if (e.type === 'MEP_TWIN_SERPENTS') {
          if (activeFighter.serpentVisible === 'BLACK') {
            flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
          } else if (activeFighter.serpentVisible === 'WHITE') {
            flat.push({ type: 'GAIN_POWER', target: 'SELF', amount: 1 });
          }
          flat.push({ type: 'FLIP_SERPENT' });
        } else if (e.type === 'MEP_SERPENT_OF_VOID') {
          if (activeFighter.serpentVisible === 'WHITE') {
            flat.push({ type: 'HEAL', target: 'SELF', amount: 3 });
          } else if (activeFighter.serpentVisible === 'BLACK') {
            flat.push({ type: 'HEAL', target: 'SELF', amount: 1 });
          }
        } else if (e.type === 'MEP_SERPENT_OF_PIT') {
          if (activeFighter.serpentVisible === 'BLACK') {
            flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
          } else if (activeFighter.serpentVisible === 'WHITE') {
            flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 });
          }
        } else if (e.type === 'MEP_DRAG_TO_HELL') {
          log(`☠️ ${activeFighter.shortName} 施展下地獄！若本回合落敗，對手將一同陪葬！`, 'special');
          activeFighter.mepDragToHell = true;
        } else if (e.type === 'MEP_FURY_OF_DAMNED') {
          const amt = 4;
          flat.push({ type: 'DIRECT_DAMAGE', target: 'OPP_ACTIVE', amount: amt });
          log(`🔥 亡者怒吼！${activeFighter.shortName} 造成 ${amt} 點直接傷害！`, 'attack');
        } else if (e.type === 'MEP_SOUL_SIPHON') {
          // Handled elsewhere
        } else if (e.type === 'IF_HP_EXACT') {"""

replacement1 = """        if (e.type === 'IF_HP_EXACT') {"""

if target1 in content:
    content = content.replace(target1, replacement1)
    print("Removed from processLateConditions")

# 2. Add it to flattenEffects
target2 = """      } else if (e.type === 'IF_HP_EXACT') {
        // 米拉的HP=N (延遲到傷害結算時處理)"""

replacement2 = """      } else if (e.type === 'MEP_TWIN_SERPENTS') {
        if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'GAIN_POWER', target: 'SELF', amount: 1 });
        }
        flat.push({ type: 'FLIP_SERPENT' });
      } else if (e.type === 'MEP_SERPENT_OF_VOID') {
        if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'HEAL', target: 'SELF', amount: 3 });
        } else if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'HEAL', target: 'SELF', amount: 1 });
        }
      } else if (e.type === 'MEP_SERPENT_OF_PIT') {
        if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 });
        }
      } else if (e.type === 'MEP_DRAG_TO_HELL') {
        log(`☠️ ${activeFighter.shortName} 施展下地獄！若本回合落敗，對手將一同陪葬！`, 'special');
        activeFighter.mepDragToHell = true;
      } else if (e.type === 'MEP_FURY_OF_DAMNED') {
        const amt = 4;
        flat.push({ type: 'DIRECT_DAMAGE', target: 'OPP_ACTIVE', amount: amt });
        log(`🔥 亡者怒吼！${activeFighter.shortName} 造成 ${amt} 點直接傷害！`, 'attack');
      } else if (e.type === 'MEP_SOUL_SIPHON') {
        // Handled elsewhere
      } else if (e.type === 'IF_HP_EXACT') {
        // 米拉的HP=N (延遲到傷害結算時處理)"""

if target2 in content:
    content = content.replace(target2, replacement2)
    print("Added to flattenEffects")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
