import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# For WILD_CORRUPTED_LAWMAN, WILD_ARMORY_KEYS, GOLEM_PROTECT_OR_ATTACK
# We should do this right at the beginning of `resolveTurn` before `flattenEffects` is called, or add them to `flattenEffects` but they require state mutation.
# It's better to add them as special logic in `resolveTurn` right after applying attacks but before resolving damages.
# Actually, they can just be evaluated in a loop over `pEffectsActive` and `cEffectsActive`.
# I will add a new phase "Special Character Mechanics" after `applyDirectDamage`

special_mechanics = """
    // ── 特殊鬥士機制 (Fey, Golem, Wild, Mephisto) ──
    for (const prefix of ['p', 'c']) {
      const activeEffects = prefix === 'p' ? pEffectsActive : cEffectsActive;
      const activeFighter = prefix === 'p' ? pActive : cActive;
      const oppActive = prefix === 'p' ? cActive : pActive;
      const oppPartner = prefix === 'p' ? cPartner : pPartner;
      const dmgObj = dmg;
      const healObj = heal;

      for (const e of activeEffects) {
        if (e.type === 'CHECK_FEY_LOSS') {
          if (activeFighter.feySpirits >= 3) {
            log(`🧚 ${activeFighter.shortName} 全員變成精魂，傳奇終將逝去！`, 'special');
            // handled in checkKO or endFightPhase, but we can set a flag
            activeFighter.feyAllLegendsPassTriggered = true;
          }
        }
        else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
          const partner = prefix === 'p' ? pPartner : cPartner;
          if (partner.hasGolemPresence) {
            log(`🗿 ${partner.shortName} 已有魔像守護標記，改為攻擊！`, 'attack');
            // We need to trigger an attack immediately. 
            // It's safer to just push it to the effects and let it be processed? No, we are past the attack phase.
            // Let's directly apply damage.
            dmgObj[`${prefix === 'p' ? 'c' : 'p'}Active`] += activeFighter.power;
          } else {
            activeFighter.hasGolemPresence = false;
            partner.hasGolemPresence = true;
            dmgObj[`${prefix}Active`] += 3;
            log(`🗿 ${activeFighter.shortName} 將魔像守護標記交給 ${partner.shortName}，並受到 3 點直接傷害！`, 'direct');
          }
        }
        else if (e.type === 'GOLEM_REANIMATION') {
          activeFighter.golemReanimationActive = true;
          log(`🗿 ${activeFighter.shortName} 準備在下回合雙重啟動卡牌！`, 'special');
        }
        else if (e.type === 'WILD_CORRUPTED_LAWMAN') {
          if (activeFighter.hasSheriffToken) {
            activeFighter.hasSheriffToken = false;
            oppActive.hasSheriffToken = true;
            dmgObj[`${prefix === 'p' ? 'c' : 'p'}Active`] += activeFighter.power;
            log(`🤠 ${activeFighter.shortName} 將警長標記交給對手並攻擊！`, 'special');
          } else if (oppActive.hasSheriffToken || oppPartner.hasSheriffToken) {
            oppActive.hasSheriffToken = false;
            oppPartner.hasSheriffToken = false;
            activeFighter.hasSheriffToken = true;
            oppActive.power += 1;
            activeFighter.power += 1;
            log(`🤠 ${activeFighter.shortName} 從對手處收回警長標記！雙方各獲得 1 力量！`, 'special');
          }
        }
        else if (e.type === 'WILD_ARMORY_KEYS') {
          const fighters = [pActive, pPartner, cActive, cPartner];
          let tokenHolder = fighters.find(f => f.hasSheriffToken);
          if (tokenHolder) {
            tokenHolder.power += 2;
            log(`🤠 持有警長標記的 ${tokenHolder.shortName} 獲得 2 力量！`, 'special');
            tokenHolder.hasSheriffToken = false;
            oppActive.hasSheriffToken = true;
            log(`🤠 將警長標記交給對手 ${oppActive.shortName}！`, 'special');
          }
        }
        else if (e.type === 'MEP_FURY_OF_DAMNED') {
          const oppCard = prefix === 'p' ? cCard : pCard;
          if (oppCard && oppCard.isStarting) {
            dmgObj[`${prefix === 'p' ? 'c' : 'p'}Active`] += 4;
            log(`😈 ${activeFighter.shortName} 降下詛咒之怒！造成 4 點直接傷害！`, 'direct');
          }
        }
        else if (e.type === 'FLIP_SERPENT') {
          activeFighter.serpentVisible = activeFighter.serpentVisible === 'BLACK' ? 'WHITE' : 'BLACK';
          log(`😈 ${activeFighter.shortName} 的蛇標記翻轉為 ${activeFighter.serpentVisible === 'BLACK' ? '黑蛇' : '白蛇'}！`, 'special');
        }
      }
    }
"""

content = content.replace("    // 9. 轉移力量 (TRANSFER)", special_mechanics + "\n    // 9. 轉移力量 (TRANSFER)")


# MEPHISTO SOUL SIPHON in block bonus
block_bonus = """      for (const e of effects) {
        if (e.type === 'MEP_SOUL_SIPHON') {
          const oppActive = prefix === 'p' ? state.cpu.active : state.player.active;
          const oppPartner = prefix === 'p' ? state.cpu.partner : state.player.partner;
          let healAmount = 0;
          if (oppActive.id !== 'MAMAN' && oppActive.hp > 0) healAmount += oppActive.power;
          if (oppPartner.id !== 'MAMAN' && oppPartner.hp > 0) healAmount += oppPartner.power;
          healObj[`${prefix}Active`] += healAmount;
          log(`😈 ${active.shortName} 靈魂虹吸！治療 ${healAmount} HP`, 'heal');
        } else if (e.type === 'FEY_SUMMON') {
          active.feyCardsFlipped.push(prefix === 'p' ? state.player.fightDeck[state.turn] : state.cpu.fightDeck[state.turn]);
          log(`🧚 ${active.shortName} 的召喚卡翻面了！`, 'special');
        } else if (e.type === 'TAKE_SHERIFF_TOKEN') {
          const fighters = [state.player.active, state.player.partner, state.cpu.active, state.cpu.partner];
          fighters.forEach(f => f.hasSheriffToken = false);
          active.hasSheriffToken = true;
          log(`🤠 ${active.shortName} 奪取了警長標記！`, 'special');
        } else if (e.type === 'DIVINE_VOICE') {"""
content = content.replace("      for (const e of effects) {\n        if (e.type === 'DIVINE_VOICE') {", block_bonus)

# GOLEM PROTECT logic inside applyFinalHpChanges
golem_protect = """
      if (damage > 0) {
        if (fighter.hasGolemPresence && fighter.id !== 'GOLEM') { // Golem Presence only protects partner from attacks
          fighter.hasGolemPresence = false;
          // Note: This logic might nullify direct damage too if we put it here.
          // The rules say "若其夥伴遭到成功攻擊...不失去任何 HP" -> only protects from ATTACKS.
          // I will put this in the attack damage application instead.
        }
        const oldHp = fighter.hp;
"""
# Wait, actually Golem Presence protects from ATTACK damage. 
# We should intercept it where ATTACK damage is calculated.

golem_protect_attack = """
      if (cBlockSuccess) pDmgAmt = 0;
      if (pDmgAmt > 0 && oppActive.hasGolemPresence && oppActive.id !== 'GOLEM') {
        pDmgAmt = 0;
        oppActive.hasGolemPresence = false;
        log(`🗿 魔像守護標記抵擋了攻擊！${oppActive.shortName} 不失去 HP！`, 'special');
      }
      dmg.cActive += pDmgAmt;
"""
content = content.replace("      if (cBlockSuccess) pDmgAmt = 0;\n      dmg.cActive += pDmgAmt;", golem_protect_attack)

golem_protect_attack_c = """
      if (pBlockSuccess) cDmgAmt = 0;
      if (cDmgAmt > 0 && pActive.hasGolemPresence && pActive.id !== 'GOLEM') {
        cDmgAmt = 0;
        pActive.hasGolemPresence = false;
        log(`🗿 魔像守護標記抵擋了攻擊！${pActive.shortName} 不失去 HP！`, 'special');
      }
      dmg.pActive += cDmgAmt;
"""
content = content.replace("      if (pBlockSuccess) cDmgAmt = 0;\n      dmg.pActive += cDmgAmt;", golem_protect_attack_c)

# FEY FOLK KO logic and MEPHISTO Instant Win
ko_logic = """
    // FEY FOLK Spirit Check
    [pActive, pPartner, cActive, cPartner].forEach(f => {
      if (f.id === 'FEY' && f.hp <= 0 && f.feySpirits < 3) {
        log(`🧚 ${f.shortName} 的生命值耗盡！化為精魂！`, 'special');
        f.feySpirits += 1;
        f.hp = 0;
        f.isKO = false;
      } else if (f.id === 'FEY' && f.hp <= 0 && f.feySpirits >= 3) {
        // 全員精魂，但不會馬上 KO，只有在回合開始時遇到特定卡才會
        f.isKO = f.feyAllLegendsPassTriggered ? true : false;
      }
    });

    let pAnyKO = p.fighters.some(f => f.hp <= 0 && !(f.id === 'MAMAN') && !(f.id === 'FEY' && !f.feyAllLegendsPassTriggered));
    let cAnyKO = c.fighters.some(f => f.hp <= 0 && !(f.id === 'MAMAN') && !(f.id === 'FEY' && !f.feyAllLegendsPassTriggered));

    // Mephisto Drag To Hell
    const pDragToHell = pEffectsActive.some(e => e.type === 'MEP_DRAG_TO_HELL');
    const cDragToHell = cEffectsActive.some(e => e.type === 'MEP_DRAG_TO_HELL');
    if (pDragToHell && pAnyKO) {
      log(`😈 梅菲斯托發動拖你下地獄！立即贏得勝利！`, 'special');
      return { done: true, ko: true, result: { winner: 'PLAYER', reason: '拖你下地獄' } };
    }
    if (cDragToHell && cAnyKO) {
      log(`😈 梅菲斯托發動拖你下地獄！立即贏得勝利！`, 'special');
      return { done: true, ko: true, result: { winner: 'CPU', reason: '拖你下地獄' } };
    }
"""

content = content.replace("    let pAnyKO = p.fighters.some(f => f.hp <= 0 && f.id !== 'MAMAN');\n    let cAnyKO = c.fighters.some(f => f.hp <= 0 && f.id !== 'MAMAN');", ko_logic)

# END OF ROUND Fey Rotation
end_of_round = """
  function endFightPhase(state) {
    [state.player, state.cpu].forEach(p => {
      p.fighters.forEach(f => {
        if (f.id === 'FEY' && !f.isKO) {
          f.feyActiveCharacter = (f.feyActiveCharacter + 1) % 3;
          f.hp = f.feyHpTracks[f.feyActiveCharacter]; // Reset HP to track starting
          f.maxHp = f.hp;
          log(`🧚 ${f.shortName} 輪替角色，生命值重置為 ${f.hp}`, 'special');
          // Start space effect
          if (f.feyActiveCharacter === 0) f.power += 1;
          else if (f.feyActiveCharacter === 1) { /* partner gets 1 power, handled safely if partner exists */
            const partner = p.fighters.find(pf => pf !== f);
            if(partner && partner.hp > 0) partner.power += 1;
          }
          else if (f.feyActiveCharacter === 2) {
             const partner = p.fighters.find(pf => pf !== f);
             if(partner && partner.hp > 0) partner.power += 1;
          }
        }
      });
    });
"""
content = content.replace("  function endFightPhase(state) {", end_of_round)


with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Engine patched phase 2")
