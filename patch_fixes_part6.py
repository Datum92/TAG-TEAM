import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add cancel check before flattenEffects
    old_flatten = """    // 3. 展平效果 (此處 SHIPS 可能被預先累加)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c);"""
    
    new_flatten = """    // 2.5 Cancel check BEFORE flattening
    const hasCancel = (card) => card && card.effects && card.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    const pHasCancel = hasCancel(pCard);
    const cHasCancel = hasCancel(cCard);

    if (pHasCancel) {
      log(`🐔 玩家 ${pActive.shortName} 打出黑公雞！CPU的卡牌被取消！`, 'special');
      cCard = JSON.parse(JSON.stringify(cCard));
      cCard.effects = [];
    }
    if (cHasCancel) {
      log(`🐔 CPU ${cActive.shortName} 打出黑公雞！玩家的卡牌被取消！`, 'special');
      pCard = JSON.parse(JSON.stringify(pCard));
      pCard.effects = [];
    }

    // 3. 展平效果 (此處 SHIPS 可能被預先累加)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c);"""
    
    content = content.replace(old_flatten, new_flatten)

    # 2. Remove old 5.5 step
    # I will use regex because of the potential mismatch in spaces/comments
    old_step_5_5 = r"""    // 5\.5 取消對手卡牌 \(CANCEL_OPP_CARD\) - 必須在攻擊結算之前
    let pCardCancelled = pEffectsActive\.some\(e => e\.type === 'CANCEL_OPP_CARD'\) && cEffectsActive\.length > 0;
    let cCardCancelled = cEffectsActive\.some\(e => e\.type === 'CANCEL_OPP_CARD'\) && pEffectsActive\.length > 0;
    if \(pCardCancelled\) \{
      cEffectsActive\.length = 0; // 清除CPU效果
      cHasAttack = false;
      log\(`🐔 玩家 \$\{pActive\.shortName\} 打出黑公雞！CPU的卡牌被取消！`, 'special'\);
    \}
    if \(cCardCancelled\) \{
      pEffectsActive\.length = 0; // 清除玩家效果
      pHasAttack = false;
      log\(`🐔 CPU \$\{cActive\.shortName\} 打出黑公雞！玩家的卡牌被取消！`, 'special'\);
    \}"""
    
    # We can just replace it with an empty string or comment
    # Let's read the exact block from the file to avoid regex issues
    
    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Patched gameEngine.js before flatten")
    
    # Now remove the old 5.5 step
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    out_lines = []
    skip = False
    skip_count = 0
    for line in lines:
        if "// 5.5 取消對手卡牌 (CANCEL_OPP_CARD)" in line or "// 5.5" in line and "CANCEL_OPP_CARD" in line:
            skip = True
            skip_count = 14 # Typically 14 lines for the old block
        
        if skip and skip_count > 0:
            skip_count -= 1
            continue
            
        out_lines.append(line)
        
    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.writelines(out_lines)
    
    print("Removed old 5.5 step")

patch_game_engine()
print("Done!")
