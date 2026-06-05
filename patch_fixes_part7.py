import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # We will add the handler for GOLEM_REANIMATION in applyCustomTokens
    old_apply_custom = """        if (e.type === 'GOLEM_PROTECT_LOG') {
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }"""
        
    new_apply_custom = """        if (e.type === 'GOLEM_PROTECT_LOG') {
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }
        if (e.type === 'GOLEM_REANIMATION') {
          active.golemReanimationActive = true;
          log(`⚡ ${active.shortName} 發動了再活化！他的下一張卡牌能力將結算兩次！`, 'special');
        }"""

    content = content.replace(old_apply_custom, new_apply_custom)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js to handle GOLEM_REANIMATION")

patch_game_engine()
