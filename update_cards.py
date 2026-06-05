import re

with open('js/gameData.js', 'r', encoding='utf-8') as f:
    content = f.read()

new_cards_block = """  const CARDS = {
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
      description: '獲得 2 力量。 若你被攻擊，你受到 2 點額外的直接傷害。',
      effects: [
        { type: 'GAIN_POWER', target: 'SELF', amount: 2 },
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
      description: '直接獲得 1 船艦。若你有 0 到 7 船艦：攻擊｜若你有 8 到 15 船艦：治療 2 HP｜ 若你有 20 船艦：對兩名對手造成剩餘 HP 減 1 的直接傷害。回到 0 船艦，然後獲得 1 船艦。',
      effects: [
        { type: 'GAIN_SHIPS', amount: 1 },
        { type: 'IF_SHIPS_RANGE', min: 0, max: 7, effects: [{ type: 'ATTACK', target: 'OPP_ACTIVE' }] },
        { type: 'IF_SHIPS_RANGE', min: 8, max: 15, effects: [{ type: 'HEAL', target: 'SELF', amount: 2 }] },
        { type: 'IF_SHIPS_EXACT', amount: 20, effects: [
          { type: 'DIRECT_DAMAGE', target: 'OPP_BOTH', amount: 'OPP_HP_MINUS_ONE' }
        ]},
        { type: 'RESET_SHIPS' },
        { type: 'GAIN_SHIPS', amount: 1 },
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
        { type: 'GAIN_SHIPS', amount: 2 },
      ],
    },
    'CHING-07': {
      id: 'CHING-07', name: '秘密港口', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-07.png',
      description: '格擋對手的攻擊。 成功：獲得 3 船艦',
      effects: [
        { type: 'BLOCK' },
        { type: 'ON_BLOCK_SUCCESS', effects: [
          { type: 'GAIN_SHIPS', amount: 3 }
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
          { type: 'GAIN_SHIPS', amount: 3 }
        ]},
      ],
    },
    'CHING-09': {
      id: 'CHING-09', name: '智取', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-09.png',
      description: '攻擊。 獲得 1 船艦。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'GAIN_SHIPS', amount: 1 },
      ],
    },
    'CHING-10': {
      id: 'CHING-10', name: '智取', owner: 'CHING', isStarting: false,
      imagePath: 'assets/CHING-10.png',
      description: '攻擊。 獲得 1 船艦。',
      effects: [
        { type: 'ATTACK', target: 'OPP_ACTIVE' },
        { type: 'GAIN_SHIPS', amount: 1 },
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
  };"""

pattern = r"  const CARDS = \{.*?\n  };\n"
new_content = re.sub(pattern, new_cards_block + "\n", content, flags=re.DOTALL)

with open('js/gameData.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated gameData.js with new CARDS block")
