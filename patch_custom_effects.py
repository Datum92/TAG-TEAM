import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update flattenEffects
new_flatten_logic = """      } else if (e.type === 'WILD_CORRUPTED_LAWMAN') {
        if (activeFighter.hasSheriffToken) {
          flat.push({ type: 'GIVE_SHERIFF_TOKEN_TO_OPP' });
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          flat.push({ type: 'RETRIEVE_SHERIFF_TOKEN' });
        }
      } else if (e.type === 'WILD_ARMORY_KEYS') {
        if (activeFighter.hasSheriffToken) {
          flat.push({ type: 'GAIN_POWER', target: 'SELF', amount: 2 });
          flat.push({ type: 'GIVE_SHERIFF_TOKEN_TO_OPP' });
        }
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partnerFighter = sideState.fighters.find(f => f.id !== activeFighter.id);
        if (partnerFighter && partnerFighter.hasGolemPresence) {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          flat.push({ type: 'GOLEM_PROTECT' });
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }
      } else if (e.type === 'WILD_GATLING_GUN') {"""

content = content.replace("      } else if (e.type === 'WILD_GATLING_GUN') {", new_flatten_logic)

# 2. Add applyCustomTokens after flattening
apply_custom_tokens = """    const cEffectsActive = flattenEffects(cCard.effects, cActive, c);

    // Apply custom tokens
    function applyCustomTokens(effects, active, partner, oppActive, oppPartner, prefix) {
      for (const e of effects) {
        if (e.type === 'GIVE_SHERIFF_TOKEN_TO_OPP') {
          active.hasSheriffToken = false;
          oppActive.hasSheriffToken = true;
          log(`🤠 ${active.shortName} 將警長標記交給了對手 ${oppActive.shortName}！`, 'special');
        }
        if (e.type === 'RETRIEVE_SHERIFF_TOKEN') {
          if (oppActive.hasSheriffToken || oppPartner.hasSheriffToken) {
            let holder = oppActive.hasSheriffToken ? oppActive : oppPartner;
            holder.hasSheriffToken = false;
            holder.power += 1;
            active.hasSheriffToken = true;
            active.power += 1;
            log(`🤠 ${active.shortName} 從對手 ${holder.shortName} 取回標記，雙方各獲得 1 力量！`, 'special');
          }
        }
        if (e.type === 'GOLEM_PROTECT') {
          active.hasGolemPresence = false;
          if (partner) partner.hasGolemPresence = true;
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }
      }
    }

    applyCustomTokens(pEffectsActive, pActive, pPartner, cActive, cPartner, 'p');
    applyCustomTokens(cEffectsActive, cActive, cPartner, pActive, pPartner, 'c');"""

content = content.replace("    const cEffectsActive = flattenEffects(cCard.effects, cActive, c);", apply_custom_tokens)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("Custom effects patched in gameEngine.js")
