import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # We will update the logic for WILD_ARMORY_KEYS_RESOLVE in applyCustomTokens
    old_logic = """        if (e.type === 'WILD_ARMORY_KEYS_RESOLVE') {
          let tokenHolder = null;
          if (active.hasSheriffToken) tokenHolder = active;
          else if (partner && partner.hasSheriffToken) tokenHolder = partner;
          else if (oppActive.hasSheriffToken) tokenHolder = oppActive;
          else if (oppPartner && oppPartner.hasSheriffToken) tokenHolder = oppPartner;
          
          if (tokenHolder) {
            tokenHolder.power += 2;
            log(`💪 ${tokenHolder.shortName} 帶有警長標記，獲得 2 力量（現 ${tokenHolder.power}）`, 'special');
            // Give token to opponent active
            tokenHolder.hasSheriffToken = false;
            oppActive.hasSheriffToken = true;
            log(`🤠 警長標記被移交給了 ${oppActive.shortName}！`, 'special');
          }
        }"""
        
    new_logic = """        if (e.type === 'WILD_ARMORY_KEYS_RESOLVE') {
          let tokenHolder = null;
          if (active.hasSheriffToken) tokenHolder = active;
          else if (partner && partner.hasSheriffToken) tokenHolder = partner;
          else if (oppActive.hasSheriffToken) tokenHolder = oppActive;
          else if (oppPartner && oppPartner.hasSheriffToken) tokenHolder = oppPartner;
          
          if (tokenHolder) {
            tokenHolder.power += 2;
            log(`💪 ${tokenHolder.shortName} 帶有警長標記，獲得 2 力量（現 ${tokenHolder.power}）`, 'special');
            // Give token to opponent active ONLY if we currently hold it
            if (tokenHolder === active || tokenHolder === partner) {
              tokenHolder.hasSheriffToken = false;
              oppActive.hasSheriffToken = true;
              log(`🤠 警長標記被移交給了 ${oppActive.shortName}！`, 'special');
            } else {
              log(`🤠 警長標記已經在對手身上，維持不變。`, 'special');
            }
          }
        }"""

    content = content.replace(old_logic, new_logic)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js for WILD_ARMORY_KEYS_RESOLVE")

patch_game_engine()
