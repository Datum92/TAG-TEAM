import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

insert_idx = -1
for i, line in enumerate(lines):
    if "const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);" in line:
        insert_idx = i - 1
        break

if insert_idx != -1:
    lines.insert(insert_idx, """
    // 2.5 提前處理 CANCEL_OPP_CARD，避免在攤平時(如荒野幫傳遞標記)執行了被取消的效果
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
""")
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("Inserted Step 2.5 successfully")
else:
    print("Could not find insert index")
