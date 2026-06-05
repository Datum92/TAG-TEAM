import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Modify card retrieval to handle Golem Reanimation and Fey Flipped Cards
# Look for: const pCard = GAME_DATA.CARDS[pCardId];
card_retrieval_patch = """
    let pCard = GAME_DATA.CARDS[pCardId];
    let cCard = GAME_DATA.CARDS[cCardId];

    // Golem Reanimation (duplicate card)
    if (state.player.active.golemReanimationActive) {
      console.log(`[GOLEM] 觸發雙重啟動！ ${pCard.name} 將發動兩次！`);
      state.player.active.golemReanimationActive = false;
      pCard = JSON.parse(JSON.stringify(pCard)); // deep copy
      pCard.effects = [...pCard.effects, ...pCard.effects];
    }
    if (state.cpu.active.golemReanimationActive) {
      console.log(`[GOLEM] 觸發雙重啟動！ ${cCard.name} 將發動兩次！`);
      state.cpu.active.golemReanimationActive = false;
      cCard = JSON.parse(JSON.stringify(cCard));
      cCard.effects = [...cCard.effects, ...cCard.effects];
    }

    // Fey Flipped Cards
    if (state.player.active.id === 'FEY' && state.player.active.feyCardsFlipped.includes(pCardId)) {
       pCard = getFeyFlippedCard(pCard);
    }
    if (state.cpu.active.id === 'FEY' && state.cpu.active.feyCardsFlipped.includes(cCardId)) {
       cCard = getFeyFlippedCard(cCard);
    }
"""

content = content.replace("    const pCard = GAME_DATA.CARDS[pCardId];\n    const cCard = GAME_DATA.CARDS[cCardId];", card_retrieval_patch)

# Also need to add getFeyFlippedCard somewhere at the top
fey_helper = """
  function getFeyFlippedCard(card) {
    let flipped = JSON.parse(JSON.stringify(card));
    if (card.id === 'FEY-04') { // Redcap
      flipped.effects = [{ type: 'ATTACK', target: 'OPP_ACTIVE' }, { type: 'PARTNER_ATTACK', target: 'OPP_ACTIVE' }];
    } else if (card.id === 'FEY-07') { // Leshi
      flipped.effects = [{ type: 'GAIN_POWER', target: 'SELF', amount: 1 }, { type: 'GAIN_POWER', target: 'PARTNER', amount: 1 }];
    } else if (card.id === 'FEY-10') { // Green Man
      flipped.effects = [{ type: 'HEAL', target: 'SELF', amount: 3 }, { type: 'HEAL', target: 'PARTNER', amount: 3 }];
    }
    flipped.name += ' (翻面)';
    return flipped;
  }
"""
content = content.replace("  // ── 創建初始狀態 ──", fey_helper + "\n  // ── 創建初始狀態 ──")

# 2. Add flattenEffects logic for WILD and GOLEM and others
flatten_patch = """
      } else if (e.type === 'WILD_GATLING_GUN') {
        if (activeFighter.hasSheriffToken) {
          flat.push({ type: 'ATTACK', target: 'OPP_BOTH' });
          flat.push({ type: 'ON_ATTACK_SUCCESS', effects: [{ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 }]});
        }
      } else if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
        const spirits = activeFighter.feySpirits || 0;
        if (spirits > 0) flat.push({ type: 'HEAL', target: 'PARTNER', amount: spirits * e.multiplier });
      } else if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
        const spirits = activeFighter.feySpirits || 0;
        flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: activeFighter.power + spirits });
"""
content = content.replace("      } else if (e.type === 'IF_HP_EXACT') {", flatten_patch + "\n      } else if (e.type === 'IF_HP_EXACT') {")


with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Engine patched phase 1")
