import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """      } else if (e.type === 'IF_HP_EXACT') {
        // 米拉的HP=N (延遲到傷害結算時處理)
        flat.push(e);
      } else if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {"""

replacement = """      } else if (e.type === 'IF_HP_EXACT') {
        // 米拉的HP=N (延遲到傷害結算時處理)
        flat.push(e);
      } else if (e.type === 'MEP_TWIN_SERPENTS') {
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
      } else if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {"""

if target in content:
    content = content.replace(target, replacement)
    
    # Do we also need MEP_DRAG_TO_HELL, MEP_FURY_OF_DAMNED, MEP_SOUL_SIPHON?
    target2 = """      } else if (e.type === 'REDCAP_BLOODLUST') {"""
    replacement2 = """      } else if (e.type === 'MEP_DRAG_TO_HELL') {
        log(`☠️ ${activeFighter.shortName} 施展下地獄！若本回合落敗，對手將一同陪葬！`, 'special');
        activeFighter.mepDragToHell = true;
      } else if (e.type === 'MEP_FURY_OF_DAMNED') {
        const amt = 4;
        flat.push({ type: 'DIRECT_DAMAGE', target: 'OPP_ACTIVE', amount: amt });
        log(`🔥 亡者怒吼！${activeFighter.shortName} 造成 ${amt} 點直接傷害！`, 'attack');
      } else if (e.type === 'MEP_SOUL_SIPHON') {
        // Soul Siphon handled in damage processing or checkKO
      } else if (e.type === 'REDCAP_BLOODLUST') {"""
    
    if target2 in content:
        content = content.replace(target2, replacement2)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Mephisto effects restored successfully!")
else:
    print("Could not find target to patch Mephisto.")
