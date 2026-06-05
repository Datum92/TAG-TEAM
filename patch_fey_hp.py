import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix Fey Folk HP based on feyCharIndex
replacement = """
    function createFighterState(id, isPlayer) {
      const def = GAME_DATA.FIGHTERS[id];
      const feyActiveCharacter = def.id === 'FEY' ? (isPlayer && feyCharIndex >= 0 ? feyCharIndex : Math.floor(Math.random() * 3)) : null;
      let initialHp = def.maxHp;
      if (def.id === 'FEY') {
        initialHp = [3, 4, 5][feyActiveCharacter];
      }
      
      return {
        id: def.id,
        shortName: def.name,
        hp: initialHp,
        maxHp: initialHp,
        power: def.basePower,
        isKO: false,
        // 特殊角色數值
        divineVoicePosition: 0,  // Joan
        rageLevel: 0,            // Bödvar
        isTransformed: false,    // Bödvar
        ships: 0,                // Ching Shih
        concentrationAvailable: def.id === 'WONG' ? def.startingConcentrationTokens : 0,
        hasConcentrationToken: false, // 記號是否放置在專注上
        spiritTranceActive: false,    // 是否在降神狀態
        aflameTokens: 0,              // Shango 燃燒標記數量（受害者）
        remainingAflameTokens: def.id === 'SHANGO' ? 5 : null, // Shango 自己剩餘可下的標記
        isIncinerated: false,         // Shango 焚身
        immortalUsed: false,          // Maman Brijit 是否已觸發（這只是防呆）
        schemeTokens: def.id === 'MILADY' ? (() => {
          // 11 個計謀標記（陣營不影響池子）
          const pool = [
            { type: 'SCHEME_UNLEASH_AND_ATTACK' },           // 1. 發動計謀並攻擊
            { type: 'SCHEME_POISON' },                        // 2. 毒藥
            { type: 'SCHEME_ATTACK_BOTH' },                   // 3. 雙殺
            { type: 'SCHEME_HEAL_PARTNER_6' },                // 4. 治療夥伴6HP
            { type: 'SCHEME_ALL_TAKE_1_DIRECT' },             // 5. 所有人受1直接傷害
            { type: 'SCHEME_GAIN_2_POWER' },                  // 6. 得2力量
            { type: 'SCHEME_PARTNER_GAIN_2_POWER' },          // 7. 夥伴得2力量
            { type: 'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1' },   // 8. 得1力量夥伴得1
            { type: 'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1' },   // 9. 得1力量夥伴得1
            { type: 'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER' },  // 10. 發動計謀夥伴得1
            { type: 'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER' }   // 11. 發動計謀夥伴得1
          ];
          return GAME_DATA.shuffle(pool);
        })() : [],
        unleashedSchemes: [], // 已發動的計謀
        // 妖精族
        feyActiveCharacter: feyActiveCharacter, // 0: Redcap(3hp), 1: Leshi(4hp), 2: Green Man(5hp)
        feyHpTracks: def.id === 'FEY' ? [3, 4, 5] : null,"""

# We need to replace the section starting at `function createFighterState(id, isPlayer) {`
# up to `feyHpTracks: def.id === 'FEY' ? [3, 4, 5] : null,`

# Use regex to find and replace
pattern = re.compile(r"function createFighterState\(id, isPlayer\) \{.*?feyHpTracks: def\.id === 'FEY' \? \[3, 4, 5\] : null,", re.DOTALL)
content = pattern.sub(replacement.strip(), content)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
