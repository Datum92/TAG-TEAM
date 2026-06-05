import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """      } else if (e.type === 'WILD_GATLING_GUN') {"""

replacement = """      } else if (e.type === 'WILD_ARMORY_KEYS') {
        const pPartner = sideState.fighters.find(f => f.id !== activeFighter.id);
        const myFighters = [activeFighter];
        if (pPartner) myFighters.push(pPartner);
        
        let sheriffFighter = myFighters.find(f => f.hasSheriffToken);
        if (sheriffFighter) {
          sheriffFighter.power += 2;
          log(`🤠 ${sheriffFighter.shortName} 擁有警長標記！獲得 2 力量（現 ${sheriffFighter.power}），並將標記交給對手！`, 'special');
          sheriffFighter.hasSheriffToken = false;
          oppActive.hasSheriffToken = true;
        } else if (oppActive.hasSheriffToken) {
          oppActive.power += 2;
          log(`🤠 對手 ${oppActive.shortName} 擁有警長標記！獲得 2 力量（現 ${oppActive.power}），並將標記交給我們！`, 'special');
          oppActive.hasSheriffToken = false;
          activeFighter.hasSheriffToken = true;
        } else {
          // Check opponent partner just in case
          const oppSide = sideState === state.player ? state.cpu : state.player;
          const oppPartner = oppSide.fighters.find(f => f.id !== oppActive.id);
          if (oppPartner && oppPartner.hasSheriffToken) {
            oppPartner.power += 2;
            log(`🤠 對手 ${oppPartner.shortName} 擁有警長標記！獲得 2 力量（現 ${oppPartner.power}），並將標記交給我們！`, 'special');
            oppPartner.hasSheriffToken = false;
            activeFighter.hasSheriffToken = true;
          }
        }
      } else if (e.type === 'WILD_GATLING_GUN') {"""

if target in content:
    content = content.replace(target, replacement)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added WILD_ARMORY_KEYS successfully")
else:
    print("Could not find WILD_GATLING_GUN target")
