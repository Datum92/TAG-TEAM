import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target1 = """    // 3. 攤平所有效果 (此時 SHIPS 會被自動累加)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c, pActive);"""

replacement1 = """    // 2.5 Early Cancel check (CANCEL_OPP_CARD)
    let pCancels = pCard.effects && pCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    let cCancels = cCard.effects && cCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    
    let pEffectsToFlatten = pCard.effects || [];
    let cEffectsToFlatten = cCard.effects || [];
    
    if (pCancels && cCard.effects && cCard.effects.length > 0) {
      cEffectsToFlatten = [];
      log(`🃏 玩家 ${pActive.shortName} 打出 [${pCard.name}]！CPU的卡牌被取消！`, 'special');
    }
    if (cCancels && pCard.effects && pCard.effects.length > 0) {
      pEffectsToFlatten = [];
      log(`🃏 CPU ${cActive.shortName} 打出 [${cCard.name}]！玩家的卡牌被取消！`, 'special');
    }

    // 3. 攤平所有效果 (此時 SHIPS 會被自動累加)
    const pEffectsActive = flattenEffects(pEffectsToFlatten, pActive, p, cActive);
    const cEffectsActive = flattenEffects(cEffectsToFlatten, cActive, c, pActive);"""

target2 = """    // 5.5 取消對手卡牌 (CANCEL_OPP_CARD) - 必須在攻擊結算前處理
    let pCardCancelled = pEffectsActive.some(e => e.type === 'CANCEL_OPP_CARD') && cEffectsActive.length > 0;
    let cCardCancelled = cEffectsActive.some(e => e.type === 'CANCEL_OPP_CARD') && pEffectsActive.length > 0;
    if (pCardCancelled) {
      cEffectsActive.length = 0; // 清除CPU效果
      cHasAttack = false;
      log(`🃏 ${pActive.shortName} 打出黑公雞！CPU的卡牌被取消！`, 'special');
    }
    if (cCardCancelled) {
      pEffectsActive.length = 0; // 清除玩家效果
      pHasAttack = false;
      log(`🃏 CPU ${cActive.shortName} 打出黑公雞！玩家的卡牌被取消！`, 'special');
    }"""

replacement2 = ""

content = content.replace(target1, replacement1)
content = content.replace(target2, replacement2)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched CANCEL_OPP_CARD logic to trigger before flattenEffects.")
