'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — GAME DATA
// 所有靜態遊戲資料：鬥士定義、卡牌定義、輔助函式
// ═══════════════════════════════════════════════════════════════════

const GAME_DATA = (() => {

  // ── 鬥士定義 ──────────────────────────────────────────────────────
  const FIGHTERS = {
    FEY: {
      id: 'FEY', name: '妖精族', fullName: '妖精族，森林之民', subtitle: 'The People of the Forest',
      maxHp: 5, basePower: 0, startingCard: 'FEY-01', specialType: 'SPIRITS',
      portraitPath: '鬥士角色卡/鬥士角色卡_The Fey Folk.png', boardPath: '鬥士版/鬥士版_The Fey Folk.png', color: '#2ecc71', accentColor: '#27ae60',
    },
    GOLEM: {
      id: 'GOLEM', name: '魔像', fullName: '魔像，巨像守護者', subtitle: 'The Colossal Protector',
      maxHp: 25, basePower: 1, startingCard: 'GOL-01', specialType: 'GOLEM_PRESENCE',
      portraitPath: '鬥士角色卡/鬥士角色卡_The Golem.png', boardPath: '鬥士版/鬥士版_The Golem.png', color: '#7f8c8d', accentColor: '#95a5a6',
      healthTrackIcons: [
        { hp: 20, type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        { hp: 15, type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        { hp: 10, type: 'GAIN_POWER', target: 'SELF', amount: 1 },
      ],
    },
    WILD: {
      id: 'WILD', name: '荒野幫', fullName: '荒野幫，亡命之徒', subtitle: 'The Band of Outlaws',
      maxHp: 5, basePower: 1, startingCard: 'WIL-01', specialType: 'SHERIFF',
      portraitPath: '鬥士角色卡/鬥士角色卡_The Wild Bunch.png', boardPath: '鬥士版/鬥士板_The Wild Bunch.png', color: '#e67e22', accentColor: '#d35400',
      stopSpaces: [1, 2, 3, 4, 5],
    },
    MEPHISTO: {
      id: 'MEPHISTO', name: '梅菲斯托', fullName: '梅菲斯托，黑暗代理人', subtitle: 'The Agent of Darkness',
      maxHp: 13, basePower: 1, startingCard: 'MEP-01', specialType: 'SERPENT',
      portraitPath: '鬥士角色卡/鬥士角色卡_Mephisto.png', boardPath: '鬥士版/鬥士版_Mephisto.png', color: '#9b59b6', accentColor: '#8e44ad',
      healthTrackIcons: [
        { hp: 8, type: 'FLIP_SERPENT' },
      ],
    },

    JOAN: {
      id: 'JOAN',
      name: '貞德',
      fullName: '貞德，神聖之盾',
      subtitle: 'The Divine Shield',
      maxHp: 18,
      basePower: 1,
      startingCard: 'JOAN-01',
      specialType: 'DIVINE_VOICE',
      portraitPath: '鬥士角色卡/鬥士角色卡_JOAN.png',
      boardPath: '鬥士版/鬥士版_JOAN.png',
      color: '#c8a96e',
      accentColor: '#f0d080',
      // Divine Voice track: 4 positions, clockwise
      // 0=Halo(start), 1=Right(Joan+1pwr), 2=Bottom(neutral), 3=Left(partner+1pwr)
      divineVoiceTrack: [
        { label: '光環', effect: null },
        { label: '右上', effect: 'SELF_POWER_1' },
        { label: '底部', effect: null },
        { label: '左下', effect: 'PARTNER_POWER_1' },
      ],
    },
    BODVAR: {
      id: 'BODVAR',
      name: 'Bödvar',
      fullName: 'Bödvar，狂熊戰士',
      subtitle: 'The Bearserker',
      maxHp: 11,
      basePower: 3,
      startingCard: 'BODVAR-01',
      specialType: 'RAGE',
      portraitPath: '鬥士角色卡/鬥士角色卡_BODVAR.png',
      boardPath: '鬥士版/鬥士版_BODVAR_正面.png',
      boardPathBear: '鬥士版/鬥士版_BODVAR_反面.png',
      color: '#8b4513',
      accentColor: '#e05a00',
      // Rage track: 7 levels
      rageMax: 7,
      rageTransformAt: 7, // transform when reaching level 7
      bearMaxHp: 15,
      healthTrackIcons: [
        { hp: 6, type: 'GAIN_POWER', target: 'SELF', amount: 1, form: 'HUMAN' },
      ],
    },
    CHING: {
      id: 'CHING',
      name: '鄭一嫂',
      fullName: '鄭一嫂，海盜女王',
      subtitle: 'The Pirate Queen',
      maxHp: 14,
      basePower: 2,
      startingCard: 'CHING-01',
      specialType: 'FLEET',
      portraitPath: '鬥士角色卡/鬥士角色卡_CHING.png',
      boardPath: '鬥士版/鬥士版_CHING.png',
      color: '#1a6b8a',
      accentColor: '#00c8e0',
      fleetMax: 20,
    },
    WONG: {
      id: 'WONG',
      name: '黃飛鴻',
      fullName: '黃飛鴻，老宗師',
      subtitle: 'The Old Master',
      maxHp: 17,
      basePower: 2,
      startingCard: 'WONG-01',
      specialType: 'CONCENTRATION',
      portraitPath: '鬥士角色卡/鬥士角色卡_WONG.png',
      boardPath: '鬥士版/鬥士版_WONG.png',
      color: '#6b3fa0',
      accentColor: '#b070ff',
      startingConcentrationTokens: 2,
    },
    MORDRED: {
      id: 'MORDRED',
      name: '莫德雷德',
      fullName: '莫德雷德，黑騎士',
      subtitle: 'The Black Knight',
      maxHp: 19,
      basePower: 0,
      startingCard: 'MOR-01',
      specialType: 'NONE',
      portraitPath: '鬥士角色卡/鬥士角色卡_Mordred.png',
      boardPath: '鬥士版/鬥士板_Mordred.png',
      color: '#2a2a3a',
      accentColor: '#9b59b6',
    },
    SHANGO: {
      id: 'SHANGO',
      name: '尚戈',
      fullName: '尚戈，火雷守護者',
      subtitle: 'The Keeper of Fire and Thunder',
      maxHp: 15,
      basePower: 0,
      startingCard: 'SHA-01',
      specialType: 'AFLAME',
      portraitPath: '鬥士角色卡/鬥士角色卡_Shango.png',
      boardPath: '鬥士版/鬥士板_Shango.png',
      color: '#c0392b',
      accentColor: '#ff6b35',
      aflameMax: 5, // 5個著火標記即焚滅
    },
    MAMAN: {
      id: 'MAMAN',
      name: '瑪曼',
      fullName: '瑪曼・布莉吉特，不死女巫',
      subtitle: 'The Immortal Sorceress',
      maxHp: 16,
      basePower: 1,
      startingCard: 'MAM-01',
      specialType: 'IMMORTAL',
      portraitPath: '鬥士角色卡/鬥士角色卡_Maman.png',
      boardPath: '鬥士版/鬥士板_Maman.png',
      color: '#6c3483',
      accentColor: '#a569bd',
      immortalReviveHp: 4, // 復活後回到的HP
    },
    MILADY: {
      id: 'MILADY',
      name: '米萊狄',
      fullName: '米萊狄，陰謀匕首',
      subtitle: 'The Cloak and Dagger',
      maxHp: 16,
      basePower: 1,
      startingCard: 'MIL-01',
      specialType: 'SCHEME',
      portraitPath: '鬥士角色卡/鬥士角色卡_Milady.png',
      boardPath: '鬥士版/鬥士板_Milady.png',
      color: '#1a5276',
      accentColor: '#3498db',
      schemeTokenTotal: 11, // 總計謀標記數
      stopSpaces: [1], // HP 1 是停止格
      healthTrackIcons: [
        { hp: 12, type: 'UNLEASH_SCHEME' },
        { hp: 8, type: 'UNLEASH_SCHEME' },
        { hp: 2, type: 'UNLEASH_SCHEME' },
      ],
    },
  };

  // ── 卡牌定義 ──────────────────────────────────────────────────────
  // 效果類型說明：
  //   GAIN_POWER        : 獲得力量 { target: 'SELF'|'PARTNER', amount }
  //   LOSE_POWER        : 失去力量 { target: 'SELF', amount }
  //   ATTACK            : 攻擊 { target: 'OPP_ACTIVE'|'OPP_PARTNER'|'OPP_BOTH' }
  //   PARTNER_ATTACK    : 夥伴攻擊 { target: 'OPP_ACTIVE' }
  //   BLOCK             : 格擋對手所有攻擊
  //   HEAL              : 治癒 { target: 'SELF'|'PARTNER'|'BOTH', amount: number|'SELF_POWER' }
  //   DIRECT_DAMAGE     : 直接傷害 { target, amount: number|'OPP_HP_MINUS_ONE' }
  //   DIVINE_VOICE      : 神諭軌跡移動 { amount: 1 }
  //   RAGE              : 憤怒軌跡增加 { amount: 1 }
  //   SHIPS             : 艦隊增加 { amount }
  //   RESET_SHIPS       : 艦隊歸零
  //   CONCENTRATION_ACTION : 專注標記行動
  //   TRANSFER_POWER    : 轉移力量給夥伴 { amount }
  //   EQUALIZE_POWER_WITH_PARTNER : 力量等同夥伴
  //   CANCEL_OPP_CARD   : 移除對手卡牌
  //   REMOVE_SELF_CARD  : 移除自己這張卡
  //   SPIRIT_TRANCE     : 精魂入定（+4力量，被攻擊+2直接傷害）
  //   IF_FORM           : 條件：形態 { form:'HUMAN'|'BEAR', effects:[] }
  //   IF_SHIPS_RANGE    : 條件：艦隊範圍 { min, max, effects:[] }
  //   IF_SHIPS_EXACT    : 條件：精確艦隊數 { amount, effects:[] }
  //   ON_ATTACK_SUCCESS : 攻擊成功後觸發 { effects:[] }
  //   ON_BLOCK_SUCCESS  : 格擋成功後觸發 { effects:[] }

  const CARDS = {

    // ─── FEY 妖精族 ────────────────────────────────────────────────
    'FEY-01': { id: 'FEY-01', name: '傳奇終將逝去', owner: 'FEY', isStarting: true, imagePath: 'assets/The Fey Folk_01.png', description: '若本回合開始時妖精族全員都是精魂，妖精族被擊倒。', effects: [{ type: 'CHECK_FEY_LOSS' }] },
    'FEY-02': { id: 'FEY-02', name: '纏繞', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_02.png', description: '取消對手的卡牌。', effects: [{ type: 'CANCEL_OPP_CARD' }] },
    'FEY-03': { id: 'FEY-03', name: '纏繞', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_02.png', description: '取消對手的卡牌。', effects: [{ type: 'CANCEL_OPP_CARD' }] },
    'FEY-04': { id: 'FEY-04', name: '召喚：紅帽', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_03.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴攻擊。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'REDCAP_FLIPPED' }] }] },
    'FEY-05': { id: 'FEY-05', name: '妖精環', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_04.png', description: '你的夥伴每有 1 個精魂就治療 2 HP。', effects: [{ type: 'HEAL_PARTNER_BY_SPIRITS', multiplier: 2 }] },
    'FEY-06': { id: 'FEY-06', name: '妖精環', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_04.png', description: '你的夥伴每有 1 個精魂就治療 2 HP。', effects: [{ type: 'HEAL_PARTNER_BY_SPIRITS', multiplier: 2 }] },
    'FEY-07': { id: 'FEY-07', name: '召喚：列希', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_05.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各獲得 1 力量。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'LESHI_FLIPPED' }] }] },
    'FEY-08': { id: 'FEY-08', name: '精魂風暴', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_6.png', description: '攻擊。此攻擊的力量每有 1 個精魂便增加 1。', effects: [{ type: 'ATTACK_WITH_SPIRIT_BONUS' }] },
    'FEY-09': { id: 'FEY-09', name: '精魂風暴', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_6.png', description: '攻擊。此攻擊的力量每有 1 個精魂便增加 1。', effects: [{ type: 'ATTACK_WITH_SPIRIT_BONUS' }] },
    'FEY-10': { id: 'FEY-10', name: '召喚：綠人', owner: 'FEY', isStarting: false, imagePath: 'assets/The Fey Folk_07.png', description: '格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各治療 3 HP。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'FEY_SUMMON', flipTo: 'GREEN_MAN_FLIPPED' }] }] },
    
    // ─── GOLEM 魔像 ────────────────────────────────────────────────
    'GOL-01': { id: 'GOL-01', name: '保護無辜者', owner: 'GOLEM', isStarting: true, imagePath: 'assets/The Golem_01.png', description: '將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。', effects: [{ type: 'GOLEM_PROTECT_OR_ATTACK' }] },
    'GOL-02': { id: 'GOL-02', name: '保護無辜者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_02.png', description: '將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。', effects: [{ type: 'GOLEM_PROTECT_OR_ATTACK' }] },
    'GOL-03': { id: 'GOL-03', name: '再活化', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_3.png', description: '在你的下一個回合，將該次翻出的卡牌效果套用兩次。', effects: [{ type: 'GOLEM_REANIMATION' }] },
    'GOL-04': { id: 'GOL-04', name: '治癒傷者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_04.png', description: '你的夥伴治療 1 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 3 }, effects: [{ type: 'HEAL', target: 'PARTNER', amount: 1 }] },
    'GOL-05': { id: 'GOL-05', name: '治癒傷者', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_04.png', description: '你的夥伴治療 1 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 3 }, effects: [{ type: 'HEAL', target: 'PARTNER', amount: 1 }] },
    'GOL-06': { id: 'GOL-06', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_05.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-07': { id: 'GOL-07', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_05.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-08': { id: 'GOL-08', name: '黏土之拳', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_05.png', description: '攻擊。', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
    'GOL-09': { id: 'GOL-09', name: '自我犧牲', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_06.png', description: '轉移 1 力量給你的夥伴。', effects: [{ type: 'TRANSFER_POWER', amount: 1 }] },
    'GOL-10': { id: 'GOL-10', name: '自我犧牲', owner: 'GOLEM', isStarting: false, imagePath: 'assets/The Golem_06.png', description: '轉移 1 力量給你的夥伴。', effects: [{ type: 'TRANSFER_POWER', amount: 1 }] },
    
    // ─── WILD 荒野幫 ────────────────────────────────────────────────
    'WIL-01': { id: 'WIL-01', name: '腐敗執法者', owner: 'WILD', isStarting: true, imagePath: 'assets/The Wild Bunch_01.png', description: '若你有警長標記，將其交給對手並攻擊。若對手有該標記，對手獲得 1 力量；你收回該標記並獲得 1 力量。', effects: [{ type: 'WILD_CORRUPTED_LAWMAN' }] },
    'WIL-02': { id: 'WIL-02', name: '軍械庫鑰匙', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_02.png', description: '持有警長標記的鬥士獲得 2 力量。然後，將該標記交給你的對手。', effects: [{ type: 'WILD_ARMORY_KEYS' }] },
    'WIL-03': { id: 'WIL-03', name: '賄賂', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_03.png', description: '格擋你的對手的攻擊。成功：拿取警長標記。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'TAKE_SHERIFF_TOKEN' }] }] },
    'WIL-04': { id: 'WIL-04', name: '賄賂', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_03.png', description: '格擋你的對手的攻擊。成功：拿取警長標記。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'TAKE_SHERIFF_TOKEN' }] }] },
    'WIL-05': { id: 'WIL-05', name: '我們不是來聊天的', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_04.png', description: '攻擊你的對手的夥伴。', effects: [{ type: 'ATTACK', target: 'OPP_PARTNER' }] },
    'WIL-06': { id: 'WIL-06', name: '我們不是來聊天的', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_04.png', description: '攻擊你的對手的夥伴。', effects: [{ type: 'ATTACK', target: 'OPP_PARTNER' }] },
    'WIL-07': { id: 'WIL-07', name: '警長的私人加特林機槍', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_05.png', description: '若你有警長標記，攻擊兩名對手。成功：受到 1 點直接傷害。', effects: [{ type: 'WILD_GATLING_GUN' }] },
    'WIL-08': { id: 'WIL-08', name: '亡命醫師', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_06.png', description: '你的夥伴治療 3 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 1 }, effects: [{ type: 'HEAL', target: 'PARTNER', amount: 3 }] },
    'WIL-09': { id: 'WIL-09', name: '亡命醫師', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_06.png', description: '你的夥伴治療 3 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 1 }, effects: [{ type: 'HEAL', target: 'PARTNER', amount: 3 }] },
    'WIL-10': { id: 'WIL-10', name: '回到藏身處', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_07.png', description: '你和你的夥伴各治療 1 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 1 }, effects: [{ type: 'HEAL', target: 'BOTH', amount: 1 }] },
    
    // ─── MEPHISTO 梅菲斯托 ───────────────────────────────────────────
    'MEP-01': { id: 'MEP-01', name: '雙蛇', owner: 'MEPHISTO', isStarting: true, imagePath: 'assets/Mephisto_01.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-02': { id: 'MEP-02', name: '雙蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_02.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-03': { id: 'MEP-03', name: '雙蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_02.png', description: '若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。', effects: [{ type: 'MEP_TWIN_SERPENTS' }] },
    'MEP-04': { id: 'MEP-04', name: '拖你下地獄', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_03.png', description: '若你的隊伍本回合將落敗，你立即贏得這場對戰。', effects: [{ type: 'MEP_DRAG_TO_HELL' }] },
    'MEP-05': { id: 'MEP-05', name: '受詛者之怒', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_04.png', description: '若你的對手打出起始卡，對其造成 4 點直接傷害。', effects: [{ type: 'MEP_FURY_OF_DAMNED' }] },
    'MEP-06': { id: 'MEP-06', name: '靈魂虹吸', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_05.png', description: '格擋你的對手的攻擊。成功：治療等同攻擊你的對手們所擁有力量總量的 HP。', effects: [{ type: 'BLOCK' }, { type: 'ON_BLOCK_SUCCESS', effects: [{ type: 'MEP_SOUL_SIPHON' }] }] },
    'MEP-07': { id: 'MEP-07', name: '虛空之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_06.png', description: '若白蛇可見，治療 3 HP。若黑蛇可見，治療 1 HP。', effects: [{ type: 'MEP_SERPENT_OF_VOID' }] },
    'MEP-08': { id: 'MEP-08', name: '虛空之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_06.png', description: '若白蛇可見，治療 3 HP。若黑蛇可見，治療 1 HP。', effects: [{ type: 'MEP_SERPENT_OF_VOID' }] },
    'MEP-09': { id: 'MEP-09', name: '深淵之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_07.png', description: '若黑蛇可見，攻擊。若白蛇可見，受到 1 點直接傷害。', effects: [{ type: 'MEP_SERPENT_OF_PIT' }] },
    'MEP-10': { id: 'MEP-10', name: '深淵之蛇', owner: 'MEPHISTO', isStarting: false, imagePath: 'assets/Mephisto_07.png', description: '若黑蛇可見，攻擊。若白蛇可見，受到 1 點直接傷害。', effects: [{ type: 'MEP_SERPENT_OF_PIT' }] },

    // ─── JOAN 貞德 ───────────────────────────────────────────────────
    'JOAN-01': {
      id: 'JOAN-01', name: '天主為先', owner: 'JOAN', isStarting: true,
      imagePath: 'assets/JOAN-01.png',
      description: '獲得 1 神諭。',
      effects: [
        { type: 'DIVINE_VOICE', amount: 1 },
      ],
    },
    'JOAN-02': {
      id: 'JOAN-02', name: '聖米迦勒之劍', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-02.png',
      description: '攻擊。成功：治療等同於你力量的 HP。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'HEAL', target: 'SELF', amount: 'SELF_POWER' },
        ]},
      ],
    },
    'JOAN-03': {
      id: 'JOAN-03', name: '聖米迦勒之劍', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-03.png',
      description: '攻擊。成功：治療等同於你力量的 HP。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'HEAL', target: 'SELF', amount: 'SELF_POWER' },
        ]},
      ],
    },
    'JOAN-04': {
      id: 'JOAN-04', name: '正義之手', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-04.png',
      description: '攻擊。獲得 1 神諭。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'DIVINE_VOICE', amount: 1 },
      ],
    },
    'JOAN-05': {
      id: 'JOAN-05', name: '正義之手', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-05.png',
      description: '攻擊。獲得 1 神諭。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'DIVINE_VOICE', amount: 1 },
      ],
    },
    'JOAN-06': {
      id: 'JOAN-06', name: '神聖願景', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-06.png',
      description: '你與你的夥伴治療 2 HP。',
      effects: [
        { type: 'HEAL', target: 'BOTH', amount: 2 },
      ],
    },
    'JOAN-07': {
      id: 'JOAN-07', name: '神聖願景', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-07.png',
      description: '你與你的夥伴治療 2 HP。',
      effects: [
        { type: 'HEAL', target: 'BOTH', amount: 2 },
      ],
    },
    'JOAN-08': {
      id: 'JOAN-08', name: '神聖之盾', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-08.png',
      description: '格擋對手的攻擊。 成功：獲得 1 神諭。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'DIVINE_VOICE', amount: 1 },
        ]},
      ],
    },
    'JOAN-09': {
      id: 'JOAN-09', name: '神聖之盾', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-09.png',
      description: '格擋對手的攻擊。 成功：獲得 1 神諭。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'DIVINE_VOICE', amount: 1 },
        ]},
      ],
    },
    'JOAN-10': {
      id: 'JOAN-10', name: '神聖之盾', owner: 'JOAN', isStarting: false,
      imagePath: 'assets/JOAN-10.png',
      description: '格擋對手的攻擊。 成功：獲得 1 神諭。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'DIVINE_VOICE', amount: 1 },
        ]},
      ],
    },

    // ─── BODVAR 狂熊戰士 ─────────────────────────────────────────────
    'BODVAR-01': {
      id: 'BODVAR-01', name: '激怒', owner: 'BODVAR', isStarting: true,
      imagePath: 'assets/BODVAR-01.png',
      description: '若為博德瓦爾：獲得 1 怒氣。 若為狂戰熊：攻擊。',
      effects: [
        { type: 'IF_FORM', form: 'HUMAN', effects: [{ type: 'RAGE', amount: 1 }] },
        { type: 'IF_FORM', form: 'BEAR', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
      ],
    },
    'BODVAR-02': {
      id: 'BODVAR-02', name: '精魂入定', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-02.png',
      description: '若你被攻擊，你受到 2 點額外的直接傷害。',
      effects: [
        { type: 'SPIRIT_TRANCE' },
      ],
    },
    'BODVAR-03': {
      id: 'BODVAR-03', name: '血脈相連', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-03.png',
      description: '若為博德瓦爾：你的夥伴治療 2 HP。 若為狂戰熊：攻擊。',
      effects: [
        { type: 'IF_FORM', form: 'HUMAN', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 2 }] },
        { type: 'IF_FORM', form: 'BEAR', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
      ],
    },
    'BODVAR-04': {
      id: 'BODVAR-04', name: '血脈相連', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-04.png',
      description: '若為博德瓦爾：你的夥伴治療 2 HP。 若為狂戰熊：攻擊。',
      effects: [
        { type: 'IF_FORM', form: 'HUMAN', effects: [{ type: 'HEAL', target: 'PARTNER', amount: 2 }] },
        { type: 'IF_FORM', form: 'BEAR', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
      ],
    },
    'BODVAR-05': {
      id: 'BODVAR-05', name: '狂暴！', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-05.png',
      description: '若為博德瓦爾：攻擊。 若為狂戰熊：攻擊兩名對手。',
      effects: [
        { type: 'IF_FORM', form: 'HUMAN', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
        { type: 'IF_FORM', form: 'BEAR', effects: [{ type: 'ATTACK', target: 'OPP_BOTH' }] },
      ],
    },
    'BODVAR-06': {
      id: 'BODVAR-06', name: '狂暴！', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-06.png',
      description: '若為博德瓦爾：攻擊。 若為狂戰熊：攻擊兩名對手。',
      effects: [
        { type: 'IF_FORM', form: 'HUMAN', effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
        { type: 'IF_FORM', form: 'BEAR', effects: [{ type: 'ATTACK', target: 'OPP_BOTH' }] },
      ],
    },
    'BODVAR-07': {
      id: 'BODVAR-07', name: '變身盧恩', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-07.png',
      description: '格擋對手的攻擊。 成功：獲得 1 怒氣。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'RAGE', amount: 1 },
        ]},
      ],
    },
    'BODVAR-08': {
      id: 'BODVAR-08', name: '變身盧恩', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-08.png',
      description: '格擋對手的攻擊。 成功：獲得 1 怒氣。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'RAGE', amount: 1 },
        ]},
      ],
    },
    'BODVAR-09': {
      id: 'BODVAR-09', name: '力量盧恩', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-09.png',
      description: '格擋對手的攻擊。 成功：獲得 1 力量。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        ]},
      ],
    },
    'BODVAR-10': {
      id: 'BODVAR-10', name: '力量盧恩', owner: 'BODVAR', isStarting: false,
      imagePath: 'assets/BODVAR-10.png',
      description: '格擋對手的攻擊。 成功：獲得 1 力量。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        ]},
      ],
    },

    // ─── CHING 鄭一嫂 ────────────────────────────────────────────────
    'CHING-01': {
      id: 'CHING-01', name: '海上恐怖', owner: 'CHING', isStarting: true,
      imagePath: 'assets/CHING-01.png',
      description: '依目前船艦數執行級距效果。若你有 0 到 7 船艦：攻擊｜若你有 8 到 15 船艦：治療 2 HP｜ 若你有 20 船艦：對兩名對手造成剩餘 HP 減 1 的直接傷害，回到 0 船艦。然後獲得 1 船艦。',
      effects: [
        { type: 'IF_SHIPS_RANGE', min: 0, max: 7, effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
        { type: 'IF_SHIPS_RANGE', min: 8, max: 15, effects: [{ type: 'HEAL', target: 'SELF', amount: 2 }] },
        { type: 'IF_SHIPS_EXACT', amount: 20, effects: [
          { type: 'DIRECT_DAMAGE', target: 'OPP_BOTH', amount: 'OPP_HP_MINUS_ONE' },
          { type: 'RESET_SHIPS' },
        ]},
        { type: 'SHIPS', amount: 1 },
      ],
    },
    'CHING-02': {
      id: 'CHING-02', name: '火藥酒', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-02.png',
      description: '治療 3 HP。若你有 8 到 15 船艦，你的夥伴也治療 3 HP。',
      effects: [
        { type: 'HEAL', target: 'SELF', amount: 3 },
        { type: 'IF_SHIPS_RANGE', min: 8, max: 15, effects: [
          { type: 'HEAL', target: 'PARTNER', amount: 3 }
        ]},
      ],
    },
    'CHING-03': {
      id: 'CHING-03', name: '劫掠小隊', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-03.png',
      description: '若你有 0 到 7 船艦，你的夥伴獲得 1 力量。',
      effects: [
        { type: 'IF_SHIPS_RANGE', min: 0, max: 7, effects: [
          { type: 'GAIN_POWER', target: 'PARTNER', amount: 1 }
        ]},
      ],
    },
    'CHING-04': {
      id: 'CHING-04', name: '激昂防禦', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-04.png',
      description: '格擋對手的攻擊。 成功：獲得 1 力量。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 }
        ]},
      ],
    },
    'CHING-05': {
      id: 'CHING-05', name: '紅旗幫的復仇', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-05.png',
      description: '攻擊。若你有 8 到 15 船艦，你的夥伴也攻擊。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'IF_SHIPS_RANGE', min: 8, max: 15, effects: [
          { type: 'PARTNER_ATTACK', target: 'OPP_ACTIVE' }
        ]},
      ],
    },
    'CHING-06': {
      id: 'CHING-06', name: '加入船隊！', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-06.png',
      description: '獲得 2 船艦。',
      effects: [
        { type: 'SHIPS', amount: 2 },
      ],
    },
    'CHING-07': {
      id: 'CHING-07', name: '秘密港口', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-07.png',
      description: '格擋對手的攻擊。 成功：獲得 3 船艦',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'SHIPS', amount: 3 }
        ]},
      ],
    },
    'CHING-08': {
      id: 'CHING-08', name: '秘密港口', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-08.png',
      description: '格擋對手的攻擊。 成功：獲得 3 船艦',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'SHIPS', amount: 3 }
        ]},
      ],
    },
    'CHING-09': {
      id: 'CHING-09', name: '智取', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-09.png',
      description: '攻擊。 獲得 1 船艦。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'SHIPS', amount: 1 },
      ],
    },
    'CHING-10': {
      id: 'CHING-10', name: '智取', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-10.png',
      description: '攻擊。 獲得 1 船艦。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'SHIPS', amount: 1 },
      ],
    },

    // ─── WONG 黃飛鴻 ─────────────────────────────────────────────────
    'WONG-01': {
      id: 'WONG-01', name: '……摔得越重', owner: 'WONG', isStarting: true,
      imagePath: 'assets/WONG-01.png',
      description: '放置 1 個專注標記於對手鬥士。若對手已經有專注標記：以對手力量攻擊，然後收回標記。',
      effects: [
        { type: 'CONCENTRATION_ACTION' },
      ],
    },
    'WONG-02': {
      id: 'WONG-02', name: '……摔得越重', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-02.png',
      description: '放置 1 個專注標記於對手鬥士。若對手已經有專注標記：以對手力量攻擊，然後收回標記。',
      effects: [
        { type: 'CONCENTRATION_ACTION' },
      ],
    },
    'WONG-03': {
      id: 'WONG-03', name: '聚氣', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-03.png',
      description: '獲得 1 力量。你的夥伴治療 2 HP。',
      effects: [
        { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        { type: 'HEAL', target: 'PARTNER', amount: 2 },
      ],
    },
    'WONG-04': {
      id: 'WONG-04', name: '寸勁橋', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-04.png',
      description: '將自己的 2 個力量轉移給你的夥伴。',
      effects: [
        { type: 'TRANSFER_POWER', amount: 2 },
      ],
    },
    'WONG-05': {
      id: 'WONG-05', name: '截脈點穴', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-05.png',
      description: '在對手卡牌結算後將其移出遊戲，然後將此卡移出遊戲。',
      effects: [
        { type: 'REMOVE_OPP_CARD' },
        { type: 'REMOVE_SELF_CARD' },
      ],
    },
    'WONG-06': {
      id: 'WONG-06', name: '截脈點穴', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-06.png',
      description: '在對手卡牌結算後將其移出遊戲，然後將此卡移出遊戲。',
      effects: [
        { type: 'REMOVE_OPP_CARD' },
        { type: 'REMOVE_SELF_CARD' },
      ],
    },
    'WONG-07': {
      id: 'WONG-07', name: '虎拳', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-07.png',
      description: '攻擊。 成功：將自己的 1 個力量轉移給你的夥伴。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'TRANSFER_POWER', amount: 1 },
        ]},
      ],
    },
    'WONG-08': {
      id: 'WONG-08', name: '虎拳', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-08.png',
      description: '攻擊。 成功：將自己的 1 個力量轉移給你的夥伴。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'TRANSFER_POWER', amount: 1 },
        ]},
      ],
    },
    'WONG-09': {
      id: 'WONG-09', name: '勁之平衡', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-09.png',
      description: '格擋對手攻擊。 成功：使你的力量等同於你夥伴的。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'EQUALIZE_POWER_WITH_PARTNER' },
        ]},
      ],
    },
    'WONG-10': {
      id: 'WONG-10', name: '勁之平衡', owner: 'WONG', isStarting: false,
      imagePath: 'assets/WONG-10.png',
      description: '格擋對手攻擊。 成功：使你的力量等同於你夥伴的（若夥伴力量較多則不變）。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'EQUALIZE_POWER_WITH_PARTNER_ONLY_IF_LOWER' },
        ]},
      ],
    },

    // ─── MORDRED 莫德雷德，黑騎士 ────────────────────────────────────
    'MOR-01': {
      id: 'MOR-01', name: '黑暗力量', owner: 'MORDRED', isStarting: true,
      imagePath: 'assets/Mordred_01.png',
      description: '若你打出此卡時擁有至少 8 力量，攻擊。獲得 1 力量。',
      effects: [
        { type: 'IF_POWER_GTE', amount: 8, effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
        { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
      ],
    },
    'MOR-02': {
      id: 'MOR-02', name: '處決', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_02.png',
      description: '在你的對手卡牌結算後，若該鬥士剩餘 4 HP 或更少，對其造成等同其剩餘 HP 的直接傷害。',
      effects: [
        { type: 'EXECUTION' }, // 處決：對手結算後，若對手HP<=4，直接傷害等同剩餘HP
      ],
    },
    'MOR-03': {
      id: 'MOR-03', name: '暗影斗篷', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_03.png',
      description: '格擋你的對手的攻擊。成功：治療 3 HP。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'HEAL', target: 'SELF', amount: 3 },
        ]},
      ],
    },
    'MOR-04': {
      id: 'MOR-04', name: '暗影斗篷', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_03.png',
      description: '格擋你的對手的攻擊。成功：治療 3 HP。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'HEAL', target: 'SELF', amount: 3 },
        ]},
      ],
    },
    'MOR-05': {
      id: 'MOR-05', name: '暗影斗篷', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_03.png',
      description: '格擋你的對手的攻擊。成功：治療 3 HP。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'HEAL', target: 'SELF', amount: 3 },
        ]},
      ],
    },
    'MOR-06': {
      id: 'MOR-06', name: '惡毒反擊', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_04.png',
      description: '格擋你的對手的攻擊。成功：攻擊。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'ATTACK', target: 'OPP_ACTIVE' },
        ]},
      ],
    },
    'MOR-07': {
      id: 'MOR-07', name: '惡毒反擊', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_04.png',
      description: '格擋你的對手的攻擊。成功：攻擊。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'ATTACK', target: 'OPP_ACTIVE' },
        ]},
      ],
    },
    'MOR-08': {
      id: 'MOR-08', name: '暗藏匕首', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_05.png',
      description: '若你的兩名對手都沒有攻擊：攻擊。',
      effects: [
        { type: 'CONDITIONAL_ATTACK', condition: 'OPP_NO_ATTACK', target: 'OPP_ACTIVE' },
      ],
    },
    'MOR-09': {
      id: 'MOR-09', name: '暗藏匕首', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_05.png',
      description: '若你的兩名對手都沒有攻擊：攻擊。',
      effects: [
        { type: 'CONDITIONAL_ATTACK', condition: 'OPP_NO_ATTACK', target: 'OPP_ACTIVE' },
      ],
    },
    'MOR-10': {
      id: 'MOR-10', name: '暗藏匕首', owner: 'MORDRED', isStarting: false,
      imagePath: 'assets/Mordred_05.png',
      description: '若你的兩名對手都沒有攻擊：攻擊。',
      effects: [
        { type: 'CONDITIONAL_ATTACK', condition: 'OPP_NO_ATTACK', target: 'OPP_ACTIVE' },
      ],
    },

    // ─── SHANGO 尚戈，火雷守護者 ──────────────────────────────────────
    'SHA-01': {
      id: 'SHA-01', name: '燃燒！', owner: 'SHANGO', isStarting: true,
      imagePath: 'assets/Shango_01.png',
      description: '燃燒！行動：在另一位玩家的主動鬥士板上放置 1 個燃燒！標記；若該鬥士原本沒有燃燒！標記，收回其夥伴板上的所有燃燒！標記。此行動不造成傷害，且不是攻擊。',
      effects: [
        { type: 'AFLAME', target: 'OPP_ACTIVE' },
      ],
    },
    'SHA-02': {
      id: 'SHA-02', name: '雷石', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_02.png',
      description: '你的夥伴轉移 1 力量給你。',
      effects: [
        { type: 'TRANSFER_POWER_FROM_PARTNER', amount: 1 }, // 夥伴→自己
      ],
    },
    'SHA-03': {
      id: 'SHA-03', name: '灼燒止血', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_03.png',
      description: '你的夥伴治療 3 HP。',
      effects: [
        { type: 'HEAL', target: 'PARTNER', amount: 3 },
      ],
    },
    'SHA-04': {
      id: 'SHA-04', name: '雷霆一擊', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_04.png',
      description: '攻擊所有其他鬥士，套用火焰威能效果。(對方損失生命值=自己當下力量值+對方身上的燃燒標記數量)',
      effects: [
        { type: 'FLAMEPOWER_ATTACK', target: 'ALL_OTHER' },
      ],
    },
    'SHA-05': {
      id: 'SHA-05', name: '雷擊', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_04.png',
      description: '攻擊所有其他鬥士，使用火焰威能效果。(對方損失生命值=自己當下力量值+對方身上的燃燒標記數量)',
      effects: [
        { type: 'FLAMEPOWER_ATTACK', target: 'ALL_OTHER' },
      ],
    },
    'SHA-06': {
      id: 'SHA-06', name: '火焰之牆', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_05.png',
      description: '格擋你的對手的攻擊。成功：你和你的夥伴各獲得 1 力量。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
          { type: 'GAIN_POWER', target: 'PARTNER', amount: 1 },
        ]},
      ],
    },
    'SHA-07': {
      id: 'SHA-07', name: '火焰之牆', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_05.png',
      description: '格擋你的對手的攻擊。成功：你和你的夥伴各獲得 1 力量。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
          { type: 'GAIN_POWER', target: 'PARTNER', amount: 1 },
        ]},
      ],
    },
    'SHA-08': {
      id: 'SHA-08', name: '火焰吐息', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_06.png',
      description: '使用火焰威能效果攻擊，成功：在主動鬥士板上放置 1 個燃燒標記。',
      effects: [
        { type: 'FLAMEPOWER_ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'AFLAME', target: 'OPP_ACTIVE' },
        ]},
      ],
    },
    'SHA-09': {
      id: 'SHA-09', name: '火焰吐息', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_06.png',
      description: '使用火焰威能效果攻擊，成功：在主動鬥士板上放置 1 個燃燒標記。',
      effects: [
        { type: 'FLAMEPOWER_ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'AFLAME', target: 'OPP_ACTIVE' },
        ]},
      ],
    },
    'SHA-10': {
      id: 'SHA-10', name: '火焰吐息', owner: 'SHANGO', isStarting: false,
      imagePath: 'assets/Shango_06.png',
      description: '使用火焰威能效果攻擊，成功：在主動鬥士板上放置 1 個燃燒標記。',
      effects: [
        { type: 'FLAMEPOWER_ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_ATTACK_SUCCESS', effects: [
          { type: 'AFLAME', target: 'OPP_ACTIVE' },
        ]},
      ],
    },

    // ─── MAMAN 瑪曼・布莉吉特，不死女巫 ──────────────────────────────
    'MAM-01': {
      id: 'MAM-01', name: '辣椒朗姆酒', owner: 'MAMAN', isStarting: true,
      imagePath: 'assets/Maman_01.png',
      description: '受到 1 點直接傷害。攻擊。',
      effects: [
        { type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 },
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
      ],
    },
    'MAM-02': {
      id: 'MAM-02', name: '辣椒朗姆酒', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_02.png',
      description: '受到 1 點直接傷害。攻擊。',
      effects: [
        { type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 },
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
      ],
    },
    'MAM-03': {
      id: 'MAM-03', name: '永恆青春', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_03.png',
      description: '若你的其中一名對手（或兩名對手）治療，取消該治療；瑪曼・布莉吉特治療等同該總量的 HP，並獲得 2 力量。',
      effects: [
        { type: 'ETERNAL_YOUTH' }, // 特殊：取消對手治療，自身治療+2力量
      ],
    },
    'MAM-04': {
      id: 'MAM-04', name: '愛的犧牲', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_04.png',
      description: '你的夥伴受到 1 點直接傷害；治療 4 HP。',
      effects: [
        { type: 'DIRECT_DAMAGE', target: 'PARTNER', amount: 1 },
        { type: 'HEAL', target: 'SELF', amount: 4 },
      ],
    },
    'MAM-05': {
      id: 'MAM-05', name: '你是我的', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_05.png',
      description: '格擋你的對手的攻擊。成功：所有以你和/或你的夥伴為目標的攻擊，改以你的對手的夥伴為目標。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'REDIRECT_ATTACK_TO_OPP_PARTNER' },
        ]},
      ],
    },
    'MAM-06': {
      id: 'MAM-06', name: '你是我的', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_05.png',
      description: '格擋你的對手的攻擊。成功：所有以你和/或你的夥伴為目標的攻擊，改以你的對手的夥伴為目標。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'REDIRECT_ATTACK_TO_OPP_PARTNER' },
        ]},
      ],
    },
    'MAM-07': {
      id: 'MAM-07', name: '黑公雞', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_06.png',
      description: '取消你的對手的卡牌。',
      effects: [
        { type: 'CANCEL_OPP_CARD' },
      ],
    },
    'MAM-08': {
      id: 'MAM-08', name: '黑公雞', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_06.png',
      description: '取消你的對手的卡牌。',
      effects: [
        { type: 'CANCEL_OPP_CARD' },
      ],
    },
    'MAM-09': {
      id: 'MAM-09', name: '飛躍死門', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_07.png',
      description: '你的夥伴受到 1 點直接傷害；獲得 1 力量。',
      effects: [
        { type: 'DIRECT_DAMAGE', target: 'PARTNER', amount: 1 },
        { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
      ],
    },
    'MAM-10': {
      id: 'MAM-10', name: '飛躍死門', owner: 'MAMAN', isStarting: false,
      imagePath: 'assets/Maman_07.png',
      description: '你的夥伴受到 1 點直接傷害；獲得 1 力量。',
      effects: [
        { type: 'DIRECT_DAMAGE', target: 'PARTNER', amount: 1 },
        { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
      ],
    },

    // ─── MILADY 米萊狄，陰謀匕首 ──────────────────────────────────────
    'MIL-01': {
      id: 'MIL-01', name: '盛裝殺機', owner: 'MILADY', isStarting: true,
      imagePath: 'assets/Milady_01.png',
      description: '埋下計謀。',
      effects: [
        { type: 'PLANT_SCHEME' },
      ],
    },
    'MIL-02': {
      id: 'MIL-02', name: '我把朋友留在身邊……', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_02.png',
      description: '你的夥伴治療等同你力量的 HP。',
      effects: [
        { type: 'HEAL', target: 'PARTNER', amount: 'SELF_POWER' },
      ],
    },
    'MIL-03': {
      id: 'MIL-03', name: '殺不死你的，讓我更強', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_03.png',
      description: '攻擊。若此攻擊被格擋：獲得 1 力量。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_BLOCKED', effects: [
          { type: 'GAIN_POWER', target: 'SELF', amount: 1 },
        ]},
      ],
    },
    'MIL-04': {
      id: 'MIL-04', name: '帶著微笑刺上一刀', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_04.png',
      description: '攻擊。若你受到攻擊，發動計謀。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'ON_SELF_ATTACKED', effects: [
          { type: 'UNLEASH_SCHEME' },
        ]},
      ],
    },
    'MIL-05': {
      id: 'MIL-05', name: '舔舐傷口', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_05.png',
      description: '治療 2 HP。然後，若你有 16 HP：埋下計謀。',
      effects: [
        { type: 'HEAL', target: 'SELF', amount: 2 },
        { type: 'IF_HP_EXACT', amount: 16, effects: [
          { type: 'PLANT_SCHEME' },
        ]},
      ],
    },
    'MIL-06': {
      id: 'MIL-06', name: '舔舐傷口', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_05.png',
      description: '治療 2 HP。然後，若你有 16 HP：埋下計謀。',
      effects: [
        { type: 'HEAL', target: 'SELF', amount: 2 },
        { type: 'IF_HP_EXACT', amount: 16, effects: [
          { type: 'PLANT_SCHEME' },
        ]},
      ],
    },
    'MIL-07': {
      id: 'MIL-07', name: '太好預測了', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_06.png',
      description: '格擋你的對手的攻擊。成功：發動計謀。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'UNLEASH_SCHEME' },
        ]},
      ],
    },
    'MIL-08': {
      id: 'MIL-08', name: '太好預測了', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_06.png',
      description: '格擋你的對手的攻擊。成功：發動計謀。',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'UNLEASH_SCHEME' },
        ]},
      ],
    },
    'MIL-09': {
      id: 'MIL-09', name: '將軍', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_07.png',
      description: '發動計謀。',
      effects: [
        { type: 'UNLEASH_SCHEME' },
      ],
    },
    'MIL-10': {
      id: 'MIL-10', name: '將軍', owner: 'MILADY', isStarting: false,
      imagePath: 'assets/Milady_07.png',
      description: '發動計謀。',
      effects: [
        { type: 'UNLEASH_SCHEME' },
      ],
    },
  };

  // ── 牌背路徑 ─────────────────────────────────────────────────────
  const CARD_BACKS = {
    fight: 'assets/牌背_鬥士能力牌.png',
    character: '鬥士角色卡/鬥士角色卡牌背.png',
    board: '鬥士版/牌背_鬥士版.png',
  };

  // ── 說明書推薦初始陣容 ───────────────────────────────────────────
  const RECOMMENDED_SETUP = {
    player: ['JOAN', 'CHING'],
    cpu: ['BODVAR', 'WONG'],
  };

  // ── 輔助函式 ──────────────────────────────────────────────────────

  /** 取得該鬥士的非起始牌（用於構築牌庫） */
  function getNonStartingCards(fighterId) {
    return Object.values(CARDS)
      .filter(c => c.owner === fighterId && !c.isStarting)
      .map(c => c.id);
  }

  /** Fisher-Yates 洗牌 */
  function shuffle(arr) {
    const a = [...arr];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  /** 建立一位玩家的初始構築牌庫（兩位鬥士各9張，共18張，洗勻） */
  function buildBuildDeck(fighter1Id, fighter2Id) {
    const cards = [
      ...getNonStartingCards(fighter1Id),
      ...getNonStartingCards(fighter2Id),
    ];
    return shuffle(cards);
  }

  /** 判斷卡牌是否有 BLOCK 效果 */
  function cardHasBlock(cardId) {
    const card = CARDS[cardId];
    if (!card) return false;
    return card.effects.some(e => e.type === 'BLOCK');
  }

  /** 判斷卡牌是否有 ATTACK 效果（任意類型） */
  function cardHasAttack(cardId, fighterState) {
    const card = CARDS[cardId];
    if (!card) return false;
    function checkEffects(effects) {
      for (const e of effects) {
        if (e.type === 'ATTACK' || e.type === 'PARTNER_ATTACK') return true;
        if (e.type === 'IF_FORM') {
          const isBear = fighterState && fighterState.isTransformed;
          if ((e.form === 'BEAR' && isBear) || (e.form === 'HUMAN' && !isBear)) {
            if (checkEffects(e.effects)) return true;
          }
        }
        if (e.type === 'IF_SHIPS_RANGE' && e.effects) {
          const ships = fighterState ? (fighterState.ships || 0) : 0;
          if (ships >= e.min && ships <= e.max && checkEffects(e.effects)) return true;
        }
        if (e.type === 'IF_SHIPS_EXACT' && e.effects) {
          const ships = fighterState ? (fighterState.ships || 0) : 0;
          if (ships === e.amount && checkEffects(e.effects)) return true;
        }
        if (e.type === 'CONCENTRATION_ACTION') return true; // may attack
      }
      return false;
    }
    return checkEffects(card.effects);
  }

  return {
    FIGHTERS,
    CARDS,
    CARD_BACKS,
    RECOMMENDED_SETUP,
    getNonStartingCards,
    shuffle,
    buildBuildDeck,
    cardHasBlock,
    cardHasAttack,
  };
})();
