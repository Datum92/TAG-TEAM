import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add hasSheriffToken to setupFighter
setup_target = "golemProtectToken: def.id === 'GOLEM', // 守護標記初始在魔像身上"
setup_replacement = """golemProtectToken: def.id === 'GOLEM', // 守護標記初始在魔像身上
        // 荒野幫專屬
        hasSheriffToken: def.id === 'WILD', // 荒野幫開局擁有警長標記"""
content = content.replace(setup_target, setup_replacement)

# 2. Add WILD effects to flattenEffects
flatten_target = "if (e.type === 'GOLEM_REANIMATION') {"
flatten_replacement = """if (e.type === 'WILD_CORRUPTED_LAWMAN') {
        const oppActive = sideState === state.player ? state.cpu.fighters[0] : state.player.fighters[0];
        if (activeFighter.hasSheriffToken) {
          log(`🤠 ${activeFighter.shortName} 將警長標記交給對手並發動攻擊！`, 'special');
          activeFighter.hasSheriffToken = false;
          oppActive.hasSheriffToken = true;
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (oppActive.hasSheriffToken) {
          log(`🤠 對手擁有警長標記！對手獲得 1 力量，${activeFighter.shortName} 收回標記並獲得 1 力量！`, 'special');
          oppActive.power += 1;
          activeFighter.power += 1;
          oppActive.hasSheriffToken = false;
          activeFighter.hasSheriffToken = true;
        }
      } else if (e.type === 'TAKE_SHERIFF_TOKEN') {
        const oppActive = sideState === state.player ? state.cpu.fighters[0] : state.player.fighters[0];
        if (oppActive.hasSheriffToken) {
           log(`🤠 ${activeFighter.shortName} 從對手身上奪回了警長標記！`, 'special');
           oppActive.hasSheriffToken = false;
           activeFighter.hasSheriffToken = true;
        }
      } else if (e.type === 'WILD_GATLING_GUN') {
        const targetSide = sideState === state.player ? state.cpu : state.player;
        targetSide.fighters.forEach(f => {
          if (!f.isKO) {
            log(`🔫 加特林機槍掃射！${f.shortName} 受到 1 點直接傷害！`, 'special');
            f.hp = Math.max(0, f.hp - 1);
          }
        });
      } else if (e.type === 'GOLEM_REANIMATION') {"""
content = content.replace(flatten_target, flatten_replacement)

# 3. Add immediateReward processing in insertCardIntoFightDeck
insert_target = """sideState.buildDeck.push(...returnCards);
      log(`⬇️ ${side === 'PLAYER' ? '玩家' : '電腦'} 將卡牌插入位置 ${insertPos}`, 'system');"""
insert_replacement = """sideState.buildDeck.push(...returnCards);
      log(`⬇️ ${side === 'PLAYER' ? '玩家' : '電腦'} 將卡牌插入位置 ${insertPos}`, 'system');
      
      const card = GAME_DATA.CARDS[cardId];
      if (card.immediateReward) {
        log(`⚡ 觸發即時獎勵！`, 'special');
        // Handle immediate reward
        const active = sideState.fighters[0];
        const partner = sideState.fighters[1];
        if (card.immediateReward.type === 'HEAL') {
          const amount = card.immediateReward.amount;
          const target = card.immediateReward.target === 'SELF' ? active : partner;
          if (target && !target.isKO) {
            target.hp = Math.min(target.maxHp, target.hp + amount);
            log(`💚 即時獎勵：${target.shortName} 恢復了 ${amount} HP (現有 ${target.hp})`, 'special');
            // Trigger FEY logic if it heals to full
            if (target.id === 'FEY' && target.hp === target.maxHp && target.hp - amount < target.maxHp) {
                applyFeyPowerBonus(target, sideState.fighters.find(f => f.id !== 'FEY'), '妖精族恢復至起始生命格');
            }
          }
        }
      }"""
content = content.replace(insert_target, insert_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched Wild Bunch logic and immediateReward.")
