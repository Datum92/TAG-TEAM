import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the flattenEffects call
    target = "    const pEffectsActive = flattenEffects(pCard.effects, pActive, p);"
    
    if target not in content:
        print("Target not found exactly. Using regex.")
        # fallback regex
        content = re.sub(r'(\s*const pEffectsActive = flattenEffects\(pCard\.effects, pActive, p\);)',
                         r'''\n    // 2.5 Cancel check BEFORE flattening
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
\1''', content)
    else:
        new_text = """    // 2.5 Cancel check BEFORE flattening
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

""" + target
        content = content.replace(target, new_text)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js with missing cancel logic")

patch_game_engine()
