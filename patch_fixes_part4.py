import re

def patch_game_data():
    with open('js/gameData.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add powerGainSpaces to GOLEM
    content = content.replace(
        "id: 'GOLEM', name: '魔像', fullName: '魔像，巨大守護者', subtitle: 'The Colossal Protector',\n      maxHp: 25, basePower: 1, startingCard: 'GOL-01', specialType: 'GOLEM_PRESENCE',",
        "id: 'GOLEM', name: '魔像', fullName: '魔像，巨大守護者', subtitle: 'The Colossal Protector',\n      maxHp: 25, basePower: 1, startingCard: 'GOL-01', specialType: 'GOLEM_PRESENCE',\n      powerGainSpaces: [22, 17, 11, 4],"
    )
    with open('js/gameData.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameData.js")

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add powerGainSpaces logic in applyFinalHpChanges
    old_hp_logic = """        if (damage > 0) {
          const oldHp = fighter.hp;
          let newHp = Math.max(0, oldHp - damage);

          // 停止格判定
          if (fighter.stopSpaces && fighter.stopSpaces.length > 0) {"""
          
    new_hp_logic = """        if (damage > 0) {
          const oldHp = fighter.hp;
          let newHp = Math.max(0, oldHp - damage);

          // 停止格判定
          if (fighter.stopSpaces && fighter.stopSpaces.length > 0) {"""
          
    # Actually let's put it after HP is updated
    old_hp_update = """          const actualDamage = oldHp - newHp;
          fighter.hp = newHp;
          log(`🩸 ${fighter.shortName} 失去 ${actualDamage} HP (剩餘 ${fighter.hp})`, 'normal');
        }"""
    
    new_hp_update = """          const actualDamage = oldHp - newHp;
          fighter.hp = newHp;
          log(`🩸 ${fighter.shortName} 失去 ${actualDamage} HP (剩餘 ${fighter.hp})`, 'normal');
          
          if (fighter.powerGainSpaces) {
            for (const space of fighter.powerGainSpaces) {
              if (oldHp > space && newHp <= space) {
                fighter.power += 1;
                log(`⚡ ${fighter.shortName} 的生命值降至 ${space} 或以下，獲得 1 力量！ (現 ${fighter.power})`, 'special');
              }
            }
          }
        }"""
        
    content = content.replace(old_hp_update, new_hp_update)

    # 2. Fix GOLEM_PROTECT_OR_ATTACK inside flattenEffects
    old_protect = """      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partnerFighter = sideState.fighters.find(f => f.id !== activeFighter.id);
        if (partnerFighter && partnerFighter.hasGolemPresence) {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          flat.push({ type: 'GOLEM_PROTECT' });
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }"""
        
    new_protect = """      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partnerFighter = sideState.fighters.find(f => f.id !== activeFighter.id);
        if (partnerFighter && partnerFighter.hasGolemPresence) {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          activeFighter.hasGolemPresence = false;
          if (partnerFighter) partnerFighter.hasGolemPresence = true;
          flat.push({ type: 'GOLEM_PROTECT_LOG' });
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }"""
        
    content = content.replace(old_protect, new_protect)
    
    # 3. Handle GOLEM_PROTECT_LOG in applyCustomTokens
    old_protect_apply = """        if (e.type === 'GOLEM_PROTECT') {
          active.hasGolemPresence = false;
          if (partner) partner.hasGolemPresence = true;
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }"""
        
    new_protect_apply = """        if (e.type === 'GOLEM_PROTECT_LOG') {
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }"""
    
    content = content.replace(old_protect_apply, new_protect_apply)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js")

def patch_game_ui():
    with open('js/gameUI.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace("${[0, 1, 2].map((s) => `", "${[0, 1, 2, 3].map((s) => `")
    
    with open('js/gameUI.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameUI.js")

patch_game_data()
patch_game_engine()
patch_game_ui()
print("All done!")
