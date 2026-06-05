import re

def patch_game_data():
    with open('js/gameData.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Correct powerGainSpaces to [20, 15, 10]
    content = content.replace("powerGainSpaces: [22, 17, 11, 4],", "powerGainSpaces: [20, 15, 10],")
    
    with open('js/gameData.js', 'w', encoding='utf-8') as f:
        f.write(content)

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update WILD starting condition (+1 power to partner)
    old_init = """    return {
      player: {
        deckIndex: 0,
        fighters: [createFighterState(pId1, true), createFighterState(pId2, true)]
      },
      cpu: {
        deckIndex: 0,
        fighters: [createFighterState(cId1, false), createFighterState(cId2, false)]
      }
    };
  }"""
    
    new_init = """    const st = {
      player: {
        deckIndex: 0,
        fighters: [createFighterState(pId1, true), createFighterState(pId2, true)]
      },
      cpu: {
        deckIndex: 0,
        fighters: [createFighterState(cId1, false), createFighterState(cId2, false)]
      }
    };
    [st.player, st.cpu].forEach(team => {
      const wildIdx = team.fighters.findIndex(f => f.id === 'WILD');
      if (wildIdx >= 0) {
        team.fighters[wildIdx === 0 ? 1 : 0].power += 1;
      }
    });
    return st;
  }"""
  
    content = content.replace(old_init, new_init)

    # 2. Fix WILD_ARMORY_KEYS
    old_armory = """      } else if (e.type === 'WILD_ARMORY_KEYS') {
        if (activeFighter.hasSheriffToken) {
          flat.push({ type: 'GAIN_POWER', target: 'SELF', amount: 2 });
          flat.push({ type: 'GIVE_SHERIFF_TOKEN_TO_OPP' });
        }
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {"""
      
    new_armory = """      } else if (e.type === 'WILD_ARMORY_KEYS') {
        flat.push({ type: 'WILD_ARMORY_KEYS_RESOLVE' });
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {"""
      
    content = content.replace(old_armory, new_armory)

    # Add WILD_ARMORY_KEYS_RESOLVE to applyCustomTokens
    old_apply_custom = """        if (e.type === 'GOLEM_PROTECT_LOG') {
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }"""
        
    new_apply_custom = """        if (e.type === 'GOLEM_PROTECT_LOG') {
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }
        if (e.type === 'WILD_ARMORY_KEYS_RESOLVE') {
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
        
    content = content.replace(old_apply_custom, new_apply_custom)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js")

patch_game_data()
patch_game_engine()
print("All done part 5!")
