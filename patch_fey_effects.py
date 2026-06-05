import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add flattenEffects logic
flatten_target = """        if (e.type === 'TRANSFER_POWER') {"""
flatten_replacement = """        if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
          const amt = (activeFighter.feySpirits || 0) * (e.multiplier || 1);
          log(`✨ ${activeFighter.shortName} 消耗妖精湯治癒夥伴 ${amt} HP！`, 'special');
          flat.push({ type: 'HEAL', target: 'PARTNER', amount: amt });
        }
        if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
          const bonus = (activeFighter.feySpirits || 0);
          log(`✨ 精靈風暴！精魂使攻擊力增加 ${bonus} 點！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: activeFighter.power + bonus });
        }
        if (e.type === 'TRANSFER_POWER') {"""
content = content.replace(flatten_target, flatten_replacement)

# 2. Add applyBlockBonus logic
block_target = """        for (const e of effects) {
          if (e.type === 'DIVINE_VOICE') {"""
block_replacement = """        for (const e of effects) {
          if (e.type === 'FEY_SUMMON') {
            const sideState = prefix === 'p' ? state.player : state.cpu;
            const fey = sideState.fighters.find(f => f.id === 'FEY');
            if (fey) {
              let newIndex = 0;
              let summonName = '紅帽妖';
              if (e.flipTo === 'LESHI_FLIPPED') { newIndex = 1; summonName = '雷西'; }
              if (e.flipTo === 'GREEN_MAN_FLIPPED') { newIndex = 2; summonName = '綠人'; }
              
              // Only swap if it's different and available
              if (fey.feyActiveCharacter !== newIndex && fey.feyHpTracks[newIndex] > 0) {
                 // Save current HP
                 fey.feyHpTracks[fey.feyActiveCharacter] = fey.hp;
                 fey.feyActiveCharacter = newIndex;
                 fey.hp = fey.feyHpTracks[newIndex];
                 fey.maxHp = fey.hp; // Update maxHp for UI scaling
                 const names = ['Redcap', 'Leshi', 'Green Man'];
                 fey.shortName = names[newIndex];
                 log(`✨ 妖精族防禦召喚！型態轉換為 ${summonName} (現有 HP: ${fey.hp})`, 'special');
              } else {
                 log(`✨ 妖精族防禦召喚！翻開了 ${summonName}！`, 'special');
              }
              
              if (partner) {
                if (e.flipTo === 'REDCAP_FLIPPED') {
                  log(`⚔️ 紅帽妖翻面效果：夥伴 ${partner.shortName} 發動攻擊！(造成 ${partner.power} 傷害)`, 'attack');
                  const oppPrefix = prefix === 'p' ? 'c' : 'p';
                  dmgObj[`${oppPrefix}Active`] += partner.power;
                } else if (e.flipTo === 'LESHI_FLIPPED') {
                  partner.power += 1;
                  log(`💪 雷西翻面效果：夥伴 ${partner.shortName} 獲得 1 力量！(現 ${partner.power})`, 'special');
                } else if (e.flipTo === 'GREEN_MAN_FLIPPED') {
                  healObj[`${prefix}Partner`] += 3;
                  log(`💚 綠人翻面效果：夥伴 ${partner.shortName} 恢復 3 HP！`, 'special');
                }
              }
            }
          }
          if (e.type === 'DIVINE_VOICE') {"""
content = content.replace(block_target, block_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched flattenEffects and applyBlockBonus for Fey Folk.")
