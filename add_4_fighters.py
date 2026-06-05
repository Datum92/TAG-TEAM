import re
import os

with open('js/gameData.js', 'r', encoding='utf-8') as f:
    content = f.read()

new_fighters = """
    FEY: {
      id: 'FEY', name: '妖精族', fullName: '妖精族，森林之民', subtitle: 'The People of the Forest',
      maxHp: 5, basePower: 0, startingCard: 'FEY-01', specialType: 'SPIRITS',
      portraitPath: 'assets/FEY.png', boardPath: 'assets/FEY_Board.png', color: '#2ecc71', accentColor: '#27ae60',
    },
    GOLEM: {
      id: 'GOLEM', name: '魔像', fullName: '魔像，巨像守護者', subtitle: 'The Colossal Protector',
      maxHp: 25, basePower: 1, startingCard: 'GOL-01', specialType: 'GOLEM_PRESENCE',
      portraitPath: 'assets/GOL.png', boardPath: 'assets/GOL_Board.png', color: '#7f8c8d', accentColor: '#95a5a6',
    },
    WILD: {
      id: 'WILD', name: '荒野幫', fullName: '荒野幫，亡命之徒', subtitle: 'The Band of Outlaws',
      maxHp: 5, basePower: 1, startingCard: 'WIL-01', specialType: 'SHERIFF',
      portraitPath: 'assets/WIL.png', boardPath: 'assets/WIL_Board.png', color: '#e67e22', accentColor: '#d35400',
    },
    MEPHISTO: {
      id: 'MEPHISTO', name: '梅菲斯托', fullName: '梅菲斯托，黑暗代理人', subtitle: 'The Agent of Darkness',
      maxHp: 13, basePower: 1, startingCard: 'MEP-01', specialType: 'SERPENT',
      portraitPath: 'assets/MEP.png', boardPath: 'assets/MEP_Board.png', color: '#9b59b6', accentColor: '#8e44ad',
    },
"""

new_cards = """
    // ─── FEY 妖精族 ────────────────────────────────────────────────
    'FEY-01': { id: 'FEY-01', name: '傳奇終將逝去', owner: 'FEY', isStarting: true, imagePath: 'assets/FEY-01.png', description: '若本回合開始時妖精族全員都是精魂，妖精族被擊倒。', effects: [{ type: 'CHECK_FEY_LOSS' }] },
    'FEY-02': { id: 'FEY-02', name: '糾纏', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-02.png', description: '取消對手的卡牌。', effects: [{ type: 'CANCEL' }] },
    'FEY-03': { id: 'FEY-03', name: '糾纏', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-03.png', description: '取消對手的卡牌。', effects: [{ type: 'CANCEL' }] },
    'FEY-04': { id: 'FEY-04', name: '召喚：紅帽', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-04.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴攻擊。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'REDCAP_FLIPPED' }] }] },
    'FEY-05': { id: 'FEY-05', name: '妖精環', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-05.png', description: '你的夥伴每有 1 個精魂就治療 2 HP。', effects: [{ type: 'HEAL_PARTNER_BY_SPIRITS', multiplier: 2 }] },
    'FEY-06': { id: 'FEY-06', name: '妖精環', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-06.png', description: '你的夥伴每有 1 個精魂就治療 2 HP。', effects: [{ type: 'HEAL_PARTNER_BY_SPIRITS', multiplier: 2 }] },
    'FEY-07': { id: 'FEY-07', name: '召喚：列希', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-07.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各獲得 1 力量。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'LESHI_FLIPPED' }] }] },
    'FEY-08': { id: 'FEY-08', name: '精魂風暴', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-08.png', description: '攻擊。此攻擊的力量每有 1 個精魂便增加 1。', effects: [{ type: 'ATTACK_WITH_SPIRIT_BONUS' }] },
    'FEY-09': { id: 'FEY-09', name: '精魂風暴', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-09.png', description: '攻擊。此攻擊的力量每有 1 個精魂便增加 1。', effects: [{ type: 'ATTACK_WITH_SPIRIT_BONUS' }] },
    'FEY-10': { id: 'FEY-10', name: '召喚：綠人', owner: 'FEY', isStarting: false, imagePath: 'assets/FEY-10.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各治療 3 HP。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'GREEN_MAN_FLIPPED' }] }] },
    
    // ─── GOLEM 魔像 ────────────────────────────────────────────────
    'GOL-01': { id: 'GOL-01', name: '保護無辜者', owner: 'GOLEM', isStarting: true, imagePath: 'assets/GOL-01.png', description: '將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。', effects: [{ type: 'GOLEM_PROTECT_OR_ATTACK' }] },
    'GOL-02': { id: 'GOL-02', name: '保護無辜者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-02.png', description: '將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。', effects: [{ type: 'GOLEM_PROTECT_OR_ATTACK' }] },
    'GOL-03': { id: 'GOL-03', name: '再活化', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-03.png', description: '在你的下一個回合，將該次翻出的卡牌效果套用兩次。', effects: [{ type: 'GOLEM_REANIMATION' }] },
    'GOL-04': { id: 'GOL-04', name: '治癒傷者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-04.png', description: '你的夥伴治療 1 HP。', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 1 }] },
    'GOL-05': { id: 'GOL-05', name: '治癒傷者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-05.png', description: '你的夥伴治療 1 HP。', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 1 }] },
    'GOL-06': { id: 'GOL-06', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-06.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-07': { id: 'GOL-07', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-07.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-08': { id: 'GOL-08', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-08.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-09': { id: 'GOL-09', name: '自我犧牲', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-09.png', description: '轉移 1 力量給你的夥伴。', effects: [{ type: 'TRANSFER_POWER', amount: 1 }] },
    'GOL-10': { id: 'GOL-10', name: '自我犧牲', owner: 'GOLEM', isStarting: false, imagePath: 'assets/GOL-10.png', description: '轉移 1 力量給你的夥伴。', effects: [{ type: 'TRANSFER_POWER', amount: 1 }] },
    
    // ─── WILD 荒野幫 ────────────────────────────────────────────────
    'WIL-01': { id: 'WIL-01', name: '腐敗執法者', owner: 'WILD', isStarting: true, imagePath: 'assets/WIL-01.png', description: '若你有警長標記，將其交給對手並攻擊。若對手有該標記，對手獲得 1 力量；你收回該標記並獲得 1 力量。', effects: [{ type: 'WILD_CORRUPTED_LAWMAN' }] },
    'WIL-02': { id: 'WIL-02', name: '軍械庫鑰匙', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-02.png', description: '持有警長標記的鬥士獲得 2 力量。然後，將該標記交給你的對手。', effects: [{ type: 'WILD_ARMORY_KEYS' }] },
    'WIL-03': { id: 'WIL-03', name: '賄賂', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-03.png', description: '格擋你的對手的攻擊。成功：拿取警長標記。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'TAKE_SHERIFF_TOKEN' }] }] },
    'WIL-04': { id: 'WIL-04', name: '賄賂', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-04.png', description: '格擋你的對手的攻擊。成功：拿取警長標記。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'TAKE_SHERIFF_TOKEN' }] }] },
    'WIL-05': { id: 'WIL-05', name: '我們不是來聊天的', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-05.png', description: '攻擊你的對手的夥伴。', effects: [{ type: 'ATTACK', target: 'OPP_PARTNER' }] },
    'WIL-06': { id: 'WIL-06', name: '我們不是來聊天的', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-06.png', description: '攻擊你的對手的夥伴。', effects: [{ type: 'ATTACK', target: 'OPP_PARTNER' }] },
    'WIL-07': { id: 'WIL-07', name: '警長的私人加特林機槍', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-07.png', description: '若你有警長標記，攻擊兩名對手。成功：受到 1 點直接傷害。', effects: [{ type: 'WILD_GATLING_GUN' }] },
    'WIL-08': { id: 'WIL-08', name: '亡命醫師', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-08.png', description: '你的夥伴治療 3 HP。', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 3 }] },
    'WIL-09': { id: 'WIL-09', name: '亡命醫師', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-09.png', description: '你的夥伴治療 3 HP。', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 3 }] },
    'WIL-10': { id: 'WIL-10', name: '回藏身處', owner: 'WILD', isStarting: false, imagePath: 'assets/WIL-10.png', description: '你和你的夥伴各治療 1 HP。', effects: [{ type: 'HEAL', target: 'BOTH', amount: 1 }] },
    
    // ─── MEPHISTO 梅菲斯托 ───────────────────────────────────────────
    'MEP-01': { id: 'MEP-01', name: '雙蛇', owner: 'MEPHISTO', isStarting: true, imagePath: 'assets/MEP-01.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-02': { id: 'MEP-02', name: '雙蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-02.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-03': { id: 'MEP-03', name: '雙蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-03.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-04': { id: 'MEP-04', name: '拖你下地獄', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-04.png', description: '若你的隊伍本回合將落敗，你立即贏得這場對戰。', effects: [{ type: 'MEP_DRAG_TO_HELL' }] },
    'MEP-05': { id: 'MEP-05', name: '受詛者之怒', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-05.png', description: '若你的對手打出起始卡，對其造成 4 點直接傷害。', effects: [{ type: 'MEP_FURY_OF_DAMNED' }] },
    'MEP-06': { id: 'MEP-06', name: '靈魂虹吸', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-06.png', description: '格擋你的對手的攻擊。成功：治療等同攻擊你的對手們所擁有力量總量的 HP。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'MEP_SOUL_SIPHON' }] }] },
    'MEP-07': { id: 'MEP-07', name: '虛空之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-07.png', description: '若白蛇可見，治療 3 HP。若黑蛇可見，治療 1 HP。', effects: [{ type: 'MEP_SERPENT_OF_VOID' }] },
    'MEP-08': { id: 'MEP-08', name: '虛空之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-08.png', description: '若白蛇可見，治療 3 HP。若黑蛇可見，治療 1 HP。', effects: [{ type: 'MEP_SERPENT_OF_VOID' }] },
    'MEP-09': { id: 'MEP-09', name: '深淵之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-09.png', description: '若黑蛇可見，攻擊。若白蛇可見，受到 1 點直接傷害。', effects: [{ type: 'MEP_SERPENT_OF_PIT' }] },
    'MEP-10': { id: 'MEP-10', name: '深淵之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/MEP-10.png', description: '若黑蛇可見，攻擊。若白蛇可見，受到 1 點直接傷害。', effects: [{ type: 'MEP_SERPENT_OF_PIT' }] },
"""

content = content.replace("  const FIGHTERS = {", "  const FIGHTERS = {" + new_fighters)
content = content.replace("  const CARDS = {", "  const CARDS = {\n" + new_cards)

with open('js/gameData.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated gameData.js!")
