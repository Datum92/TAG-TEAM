import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add fields to setupFighter
setup_target = """        redirectAttack: false,        // Maman Brijit 你是我的：重定向攻擊目標
      };
    }"""
setup_replacement = """        redirectAttack: false,        // Maman Brijit 你是我的：重定向攻擊目標
        // 魔像專屬
        hasGolemPresence: def.id === 'GOLEM',
        golemReanimationActive: false, // 是否有再活化觸發中
        golemProtectToken: def.id === 'GOLEM', // 守護標記初始在魔像身上
        // 妖精族專屬
        hasFeyPresence: def.id === 'FEY',
        feyActiveCharacter: 0, // 0:Redcap, 1:Leshi, 2:Green Man
        feyHpTracks: [3, 4, 5],
        feySpirits: 1,
      };
    }"""
content = content.replace(setup_target, setup_replacement)


# 2. Add flattenEffects logic for Golem
flatten_target = "if (e.type === 'IF_FORM') {"
flatten_replacement = """if (e.type === 'GOLEM_REANIMATION') {
        activeFighter.golemReanimationActive = true;
        log(`⚡ ${activeFighter.shortName} 發動了再活化！他的下一張卡牌能力將結算兩次！`, 'special');
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partner = sideState.fighters.find(f => f.id !== activeFighter.id);
        if (partner && partner.golemProtectToken) {
          log(`🛡️ ${partner.shortName} 已經擁有守護標記了！${activeFighter.shortName} 改為發動攻擊！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          activeFighter.golemProtectToken = false;
          if (partner) partner.golemProtectToken = true;
          log(`🛡️ ${activeFighter.shortName} 將守護標記交給了夥伴 ${partner ? partner.shortName : ''}！`, 'special');
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }
      } else if (e.type === 'IF_FORM') {"""
content = content.replace(flatten_target, flatten_replacement)


# 3. Add GOLEM token check and Fey trigger in applyFinalHpChanges
hp_target = "if (fighter.ignoreAllDamageAndHeal) {"
hp_replacement = """const oldHpForTriggers = fighter.hp;
      if (damage > 0 && fighter.golemProtectToken && !fighter.hasGolemPresence) {
          log(`🛡️ ${fighter.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special');
          fighter.golemProtectToken = false;
          damage = 0;
          // Return token to Golem
          const sideState = state.player.fighters.includes(fighter) ? state.player : state.cpu;
          const golem = sideState.fighters.find(f => f.id === 'GOLEM');
          if (golem) golem.golemProtectToken = true;
      }
      
      if (fighter.ignoreAllDamageAndHeal) {"""
content = content.replace(hp_target, hp_replacement)

# Also add the Golem 20, 15, 10 and Fey full HP trigger to the end of applyFinalHpChanges
hp_end_target = """if (fighter.hp <= 0) {
        log(`💀 ${fighter.shortName} 已經倒下！`, 'normal');
      }
    }"""
hp_end_replacement = """if (fighter.id === 'GOLEM') {
        const checkPoints = [20, 15, 10];
        for (let cp of checkPoints) {
          if (oldHpForTriggers > cp && fighter.hp <= cp) {
            fighter.power += 1;
            log(`⚙️ [備註: 觸發格] 魔像的生命值到達或經過了 ${cp}！觸發效果：力量+1 (現有 ${fighter.power})`, 'special');
          }
        }
      }
      
      if (fighter.id === 'FEY' && fighter.hp === fighter.maxHp && oldHpForTriggers < fighter.maxHp) {
        const sideState = state.player.fighters.includes(fighter) ? state.player : state.cpu;
        const partner = sideState.fighters.find(f => f.id !== 'FEY');
        applyFeyPowerBonus(fighter, partner, '妖精族恢復至起始生命格');
      }

      if (fighter.hp <= 0) {
        log(`💀 ${fighter.shortName} 已經倒下！`, 'normal');
      }
    }"""
content = content.replace(hp_end_target, hp_end_replacement)


# 4. Modify doResolveTurn to support duplication
resolve_target = "const activeEffects = resolveTurn(state, pCard, cCard);"
resolve_replacement = """if (!pCard) pCard = { name: '無動作', owner: state.player.fighters[0].id, effects: [] };
    if (!cCard) cCard = { name: '無動作', owner: state.cpu.fighters[0].id, effects: [] };
    
    let pRepeat = false;
    let cRepeat = false;
    if (state.player.fighters.some(f => f.golemReanimationActive)) {
      const g = state.player.fighters.find(f => f.golemReanimationActive);
      if (pCard.owner === 'GOLEM') {
        pRepeat = true;
        g.golemReanimationActive = false;
      }
    }
    if (state.cpu.fighters.some(f => f.golemReanimationActive)) {
      const g = state.cpu.fighters.find(f => f.golemReanimationActive);
      if (cCard.owner === 'GOLEM') {
        cRepeat = true;
        g.golemReanimationActive = false;
      }
    }

    const activeEffects = resolveTurn(state, pCard, cCard);

    if (pRepeat || cRepeat) {
      const pDummy = pRepeat ? { ...pCard, name: pCard.name + ' (再活化)' } : { name: '無動作', owner: state.player.fighters[0].id, effects: [] };
      const cDummy = cRepeat ? { ...cCard, name: cCard.name + ' (再活化)' } : { name: '無動作', owner: state.cpu.fighters[0].id, effects: [] };
      log(`⚡ 再活化觸發！執行額外結算！`, 'special');
      const extraEffects = resolveTurn(state, pDummy, cDummy);
      activeEffects.pEffectsActive = activeEffects.pEffectsActive.concat(extraEffects.pEffectsActive);
      activeEffects.cEffectsActive = activeEffects.cEffectsActive.concat(extraEffects.cEffectsActive);
    }"""
content = content.replace(resolve_target, resolve_replacement)


# 5. Add initGame applyFeyPowerBonus
init_target = """log(`===== 遊戲開始 =====`, 'system');
    return state;
  }"""
init_replacement = """log(`===== 遊戲開始 =====`, 'system');
    
    [state.player, state.cpu].forEach(sideState => {
      const fey = sideState.fighters.find(f => f.id === 'FEY');
      if (fey) {
        const partner = sideState.fighters.find(f => f.id !== 'FEY');
        applyFeyPowerBonus(fey, partner, '遊戲開始！妖精族初始選擇角色');
      }
    });

    return state;
  }"""
content = content.replace(init_target, init_replacement)


# 6. Add fey logic functions and checkKO modification
ko_target = """const pKO = state.player.fighters.every(f => f.hp <= 0);
    const cKO = state.cpu.fighters.every(f => f.hp <= 0);"""
ko_replacement = """const pFeyKO = state.player.fighters.find(f => f.id === 'FEY' && f.hp <= 0);
    if (pFeyKO && pFeyKO.feySpirits < 4) return { feyRespawn: 'PLAYER' };
    
    const cFeyKO = state.cpu.fighters.find(f => f.id === 'FEY' && f.hp <= 0);
    if (cFeyKO && cFeyKO.feySpirits < 4) return { feyRespawn: 'CPU' };

    const pKO = state.player.fighters.every(f => f.hp <= 0);
    const cKO = state.cpu.fighters.every(f => f.hp <= 0);"""
content = content.replace(ko_target, ko_replacement)


# 7. Add utility functions at the end of module (before return API)
api_target = """return {
    initGame,"""
api_replacement = """function applyFeyPowerBonus(fey, partner, reasonString) {
    let target = fey;
    if (partner && partner.power < fey.power) {
      target = partner;
    }
    target.power += 1;
    if (reasonString) {
      log(`🧚 ${reasonString}，自動將 1 點力量分配給力量較低的 ${target.shortName}（現有 ${target.power}）！`, 'special');
    }
  }

  function getAvailableFeyCharacters(side) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const fey = sideState.fighters.find(f => f.id === 'FEY');
    if (!fey) return [];
    
    const names = ['Redcap', 'Leshi', 'Green Man'];
    const available = [];
    for (let i = 0; i < fey.feyHpTracks.length; i++) {
      if (fey.feyHpTracks[i] > 0) {
        available.push({ name: names[i], hp: fey.feyHpTracks[i], index: i });
      }
    }
    return available;
  }

  function respawnFeyCharacter(side, index) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const fey = sideState.fighters.find(f => f.id === 'FEY');
    if (!fey) return;
    
    const names = ['Redcap', 'Leshi', 'Green Man'];
    fey.feyActiveCharacter = index;
    fey.hp = fey.feyHpTracks[index];
    fey.maxHp = fey.hp;
    
    fey.feySpirits = (fey.feySpirits || 0) + 1;
    if (fey.feySpirits > 4) fey.feySpirits = 4;
    
    fey.isKO = false;
    
    log(`🧚 ${fey.shortName} 的精靈型態轉換為 ${names[index]}！精魂數量增加至 ${fey.feySpirits}/4`, 'special');
    const partner = sideState.fighters.find(f => f.id !== 'FEY');
    applyFeyPowerBonus(fey, partner, '精靈型態轉換');
  }

  return {
    initGame,"""
content = content.replace(api_target, api_replacement)

# Also expose them in API
api_export_target = """getState,
    checkKO,
  };
})();"""
api_export_replacement = """getState,
    checkKO,
    getAvailableFeyCharacters,
    respawnFeyCharacter,
  };
})();"""
content = content.replace(api_export_target, api_export_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Master patch applied.")
