import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert step 2.5 before step 3
insert_target = """    // 3. 攤平效果陣列 (此處 SHIPS 尚未被加總累計)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c, pActive);"""

insert_replacement = """    // 2.5 提前處理 CANCEL_OPP_CARD，避免在攤平時(如荒野幫傳遞標記)執行了被取消的效果
    const pHasCancel = pCard.effects && pCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    const cHasCancel = cCard.effects && cCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    if (pHasCancel && cCard.effects && cCard.effects.length > 0) {
      log(`🃏 ${pActive.shortName} 打出黑公雞/纏繞！CPU的卡牌被取消！`, 'special');
      cCard = { ...cCard, effects: [] };
    }
    if (cHasCancel && pCard.effects && pCard.effects.length > 0) {
      log(`🃏 CPU ${cActive.shortName} 打出黑公雞/纏繞！玩家的卡牌被取消！`, 'special');
      pCard = { ...pCard, effects: [] };
    }

    // 3. 攤平效果陣列 (此處 SHIPS 尚未被加總累計)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c, pActive);"""

content = content.replace(insert_target, insert_replacement)

# 2. Remove step 5.5
remove_target = """    // 5.5 取消對手卡牌 (CANCEL_OPP_CARD) - 必須在攻擊結算前執行
    let pCardCancelled = pEffectsActive.some(e => e.type === 'CANCEL_OPP_CARD') && cEffectsActive.length > 0;
    let cCardCancelled = cEffectsActive.some(e => e.type === 'CANCEL_OPP_CARD') && pEffectsActive.length > 0;
    if (pCardCancelled) {
      cEffectsActive.length = 0; // 清除CPU效果
      cHasAttack = false;
      log(`🃏 ${pActive.shortName} 打出黑公雞/纏繞！CPU的卡牌被取消！`, 'special');
    }
    if (cCardCancelled) {
      pEffectsActive.length = 0; // 清除玩家效果
      pHasAttack = false;
      log(`🃏 CPU ${cActive.shortName} 打出黑公雞/纏繞！玩家的卡牌被取消！`, 'special');
    }"""

# Use regex to remove because emoji might cause encoding mismatch
content = re.sub(
    r"// 5\.5 取消對手卡牌.*?log\(`🃏 CPU \$\{cActive\.shortName\} 打出黑公雞/纏繞！玩家的卡牌被取消！`, 'special'\);\s*\}",
    "",
    content,
    flags=re.DOTALL
)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Applied CANCEL_OPP_CARD fix")
