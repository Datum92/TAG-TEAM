import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """  function insertCardIntoFightDeck(side, cardId, insertPos, returnCards) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const deck = sideState.fightDeck;
    sideState.fightDeck = [
      ...deck.slice(0, insertPos),
      cardId,
      ...deck.slice(insertPos)
    ];
    sideState.buildDeck.push(...returnCards);
    log(`⬇️ ${side === 'PLAYER' ? '玩家' : '電腦'} 將卡牌插入位置 ${insertPos}`, 'system');
  }"""

replacement = """  function insertCardIntoFightDeck(side, cardId, insertPos, returnCards) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const deck = sideState.fightDeck;
    sideState.fightDeck = [
      ...deck.slice(0, insertPos),
      cardId,
      ...deck.slice(insertPos)
    ];
    sideState.buildDeck.push(...returnCards);
    log(`⬇️ ${side === 'PLAYER' ? '玩家' : '電腦'} 將卡牌插入位置 ${insertPos}`, 'system');

    const card = GAME_DATA.CARDS[cardId];
    if (card && card.immediateReward) {
      log(`⚡ 觸發即時獎勵！`, 'special');
      const active = sideState.fighters.find(f => f.id === card.owner) || sideState.fighters[0];
      const partner = sideState.fighters.find(f => f.id !== card.owner) || sideState.fighters[1];
      if (card.immediateReward.type === 'HEAL') {
        const amount = card.immediateReward.amount;
        const target = card.immediateReward.target === 'SELF' ? active : partner;
        if (target && !target.isKO) {
          const oldHp = target.hp;
          target.hp = Math.min(target.maxHp, target.hp + amount);
          log(`💚 即時獎勵：${target.shortName} 恢復了 ${amount} HP (現有 ${target.hp})`, 'special');
          if (target.id === 'FEY' && target.hp === target.maxHp && oldHp < target.maxHp) {
              applyFeyPowerBonus(target, sideState.fighters.find(f => f.id !== 'FEY'), '妖精族恢復至起始生命格');
          }
        }
      }
    }
  }"""

# Since I don't know the exact indentation or emoji encoding in the python read, I will use regex
import re
new_content = re.sub(r'function insertCardIntoFightDeck\(side, cardId, insertPos, returnCards\) \{.*?\}\n', replacement + '\n', content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Patched insertCardIntoFightDeck using Regex.")
