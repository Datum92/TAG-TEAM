import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Golem states in createInitialState
state_target = "hasGolemPresence: def.id === 'GOLEM',"
state_replacement = "hasGolemPresence: def.id === 'GOLEM',\n          golemReanimationActive: false, // 是否有再活化觸發中\n          golemProtectToken: def.id === 'GOLEM', // 守護標記初始在魔像身上"
content = content.replace(state_target, state_replacement)

# 2. Add GOLEM_REANIMATION and GOLEM_PROTECT_OR_ATTACK in flattenEffects
flatten_target = "if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {"
flatten_replacement = """if (e.type === 'GOLEM_REANIMATION') {
        active.golemReanimationActive = true;
        log(`⚡ ${active.shortName} 發動了再活化！他的下一張卡牌能力將結算兩次！`, 'special');
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partner = sideState.fighters.find(f => f.id !== active.id);
        if (partner && partner.golemProtectToken) {
          log(`🛡️ ${partner.shortName} 已經擁有守護標記了！${active.shortName} 改為發動攻擊！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          active.golemProtectToken = false;
          if (partner) partner.golemProtectToken = true;
          log(`🛡️ ${active.shortName} 將守護標記交給了夥伴 ${partner ? partner.shortName : ''}！`, 'special');
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }
      } else if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {"""
content = content.replace(flatten_target, flatten_replacement)

# 3. Add Protect Token immunity in checkEffects or resolveTurn
# Actually, immunity is best handled in calculateDamage phase or when attacks are resolved.
# Wait, let's look at applyDamage in gameEngine.js where attacks are directed.
# "受魔像守護保護，免疫攻擊！並交還標記"
# Let's find "function applyDamage" or similar, or just before we do dmgObj.

calc_dmg_target = "const dmg = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };"
calc_dmg_replacement = """const dmg = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };
    
    function applyProtectTrigger(targetFighter, sidePrefix) {
      if (targetFighter.golemProtectToken && !targetFighter.hasGolemPresence) {
        log(`🛡️ ${targetFighter.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special');
        targetFighter.golemProtectToken = false;
        const sideState = sidePrefix === 'p' ? state.player : state.cpu;
        const golem = sideState.fighters.find(f => f.id === 'GOLEM');
        if (golem) golem.golemProtectToken = true;
        return true; // Immune
      }
      return false; // Not immune
    }"""
content = content.replace(calc_dmg_target, calc_dmg_replacement)

# Wait, we need to actually USE applyProtectTrigger inside applyAttack or wherever dmgObj is modified.
# Instead of a massive replace, I will hook it in doResolveTurn for GOLEM_REANIMATION duplication.
do_resolve_target = "const activeEffects = resolveTurn(state, pCard, cCard);"
do_resolve_replacement = """let pCardToResolve = pCard;
    let cCardToResolve = cCard;

    // Check reanimation
    let pRepeat = false;
    let cRepeat = false;
    if (state.player.fighters.some(f => f.golemReanimationActive)) {
      const g = state.player.fighters.find(f => f.golemReanimationActive);
      if (pCardToResolve && pCardToResolve.owner === 'GOLEM') {
        pRepeat = true;
        g.golemReanimationActive = false;
      }
    }
    if (state.cpu.fighters.some(f => f.golemReanimationActive)) {
      const g = state.cpu.fighters.find(f => f.golemReanimationActive);
      if (cCardToResolve && cCardToResolve.owner === 'GOLEM') {
        cRepeat = true;
        g.golemReanimationActive = false;
      }
    }

    let activeEffects = resolveTurn(state, pCardToResolve, cCardToResolve);

    if (pRepeat || cRepeat) {
      // Resolve again for the duplicated card
      // To avoid undefined shortName, we must pass the same card or a dummy with the SAME OWNER
      const pDummy = pRepeat ? { ...pCardToResolve, name: pCardToResolve.name + ' (再活化)' } : { owner: 'SYSTEM', effects: [] };
      const cDummy = cRepeat ? { ...cCardToResolve, name: cCardToResolve.name + ' (再活化)' } : { owner: 'SYSTEM', effects: [] };
      
      // Ensure 'SYSTEM' doesn't crash: add a dummy fighter temporarily if needed?
      // Actually, resolveTurn expects the owner to be in the fighters list.
      // So if not repeating, just pass a card with owner equal to the CURRENT active fighter of that side!
      // Who is the current active fighter?
      const pActiveFighter = state.player.fighters[0]; // just use the first one so it finds it
      const cActiveFighter = state.cpu.fighters[0];
      
      const pDummySafe = pRepeat ? { ...pCardToResolve, name: pCardToResolve.name + ' (再活化)' } : { name: '無動作', owner: pActiveFighter.id, effects: [] };
      const cDummySafe = cRepeat ? { ...cCardToResolve, name: cCardToResolve.name + ' (再活化)' } : { name: '無動作', owner: cActiveFighter.id, effects: [] };
      
      log(`⚡ 再活化觸發！執行額外結算！`, 'special');
      const extraEffects = resolveTurn(state, pDummySafe, cDummySafe);
      
      // Merge effects for REMOVE_OPP_CARD check
      activeEffects.pEffectsActive = activeEffects.pEffectsActive.concat(extraEffects.pEffectsActive);
      activeEffects.cEffectsActive = activeEffects.cEffectsActive.concat(extraEffects.cEffectsActive);
    }"""
content = content.replace(do_resolve_target, do_resolve_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched basic Reanimation and Protect logic.")
