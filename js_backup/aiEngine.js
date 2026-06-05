'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — AI ENGINE
// 電腦對手決策系統（3 難度等級）
// ═══════════════════════════════════════════════════════════════════

const AIEngine = (() => {

  // ── 工具函式 ─────────────────────────────────────────────────────

  function randomInt(min, max) {
    return Math.floor(Math.random() * (max - min + 1)) + min;
  }

  function shuffle(arr) {
    return GAME_DATA.shuffle(arr);
  }

  // ── 評分函式 ──────────────────────────────────────────────────────

  /**
   * 評估一張卡牌的「攻擊潛力」分數
   * 分數越高 = 這張牌放在前面越有利
   */
  function scoreCard(cardId, cpuState, playerState) {
    const card = GAME_DATA.CARDS[cardId];
    if (!card) return 0;

    let score = 0;
    const cpuFighter = cpuState.fighters.find(f => f.id === card.owner);
    if (!cpuFighter) return 0;

    function evalEffects(effects) {
      for (const e of effects) {
        switch (e.type) {
          case 'ATTACK':
            score += cpuFighter.power * 2; // 攻擊價值正比於力量
            break;
          case 'PARTNER_ATTACK':
            score += (cpuState.fighters.find(f => f.id !== card.owner)?.power || 0) * 1.5;
            break;
          case 'GAIN_POWER':
            score += e.amount * 1.5;
            break;
          case 'BLOCK':
            // 格擋對手有攻擊時才有價值
            const playerPower = playerState.fighters.reduce((sum, f) => sum + f.power, 0);
            score += playerPower * 1.2;
            break;
          case 'HEAL':
            const amt = e.amount === 'SELF_POWER' ? cpuFighter.power : e.amount;
            score += amt * 0.8;
            break;
          case 'DIRECT_DAMAGE':
            score += 5;
            break;
          case 'RAGE':
            score += cpuFighter.rageLevel >= 4 ? 8 : 2;
            break;
          case 'DIVINE_VOICE':
            score += 2;
            break;
          case 'SHIPS':
            const ships = cpuFighter.ships || 0;
            score += ships >= 15 ? 10 : 2;
            break;
          case 'CONCENTRATION_ACTION':
            score += cpuFighter.hasConcentrationToken ? 0 : 3;
            break;
          case 'IF_FORM':
            if ((e.form === 'BEAR' && cpuFighter.isTransformed) ||
                (e.form === 'HUMAN' && !cpuFighter.isTransformed)) {
              evalEffects(e.effects);
            }
            break;
          case 'IF_SHIPS_RANGE':
            const s = cpuFighter.ships || 0;
            if (s >= e.min && s <= e.max) evalEffects(e.effects);
            break;
          case 'IF_SHIPS_EXACT':
            if ((cpuFighter.ships || 0) === e.amount) { score += 15; } // 20 船！
            break;
          case 'SPIRIT_TRANCE':
            score += 4 * 1.5; // +4 power value
            // 但若對手會攻擊，風險高
            const oppHasAttack = playerState.fighters.some(f => f.power > 2);
            if (oppHasAttack) score -= 3;
            break;
          case 'CANCEL_OPP_CARD':
            score += 6;
            break;
        }
      }
    }

    evalEffects(card.effects);
    return score;
  }

  /**
   * 評估插入位置的優先度
   * 回傳對整個牌庫的「插入位置評分陣列」
   */
  function scoreInsertPositions(deck, newCardId, cpuState, playerState) {
    const positions = [];
    for (let i = 0; i <= deck.length; i++) {
      let posScore = 0;
      const newCard = GAME_DATA.CARDS[newCardId];
      if (!newCard) { positions.push(0); continue; }
      const newFighter = cpuState.fighters.find(f => f.id === newCard.owner);
      if (!newFighter) { positions.push(0); continue; }

      // 插在前面：快速發揮效果
      const urgency = newFighter.hp < 5 ? 5 : 0; // HP低時早點出力量/格擋牌
      const hasAttack = newCard.effects.some(e => e.type === 'ATTACK' || e.type === 'PARTNER_ATTACK');
      const hasBlock = newCard.effects.some(e => e.type === 'BLOCK');
      const hasPower = newCard.effects.some(e => e.type === 'GAIN_POWER');

      if (i === 0) {
        // 插最前面：攻擊牌優先，或緊急防守
        if (hasAttack) posScore += 4;
        if (urgency > 0 && hasPower) posScore += urgency;
      } else if (i === deck.length) {
        // 插最後面：構築牌庫擴張（先讓當前策略繼續）
        if (hasBlock || hasPower) posScore += 2;
      } else {
        // 中間位置：根據前後牌的搭配評分
        posScore += 1;
        if (hasAttack) posScore += i <= deck.length / 2 ? 3 : 1;
      }

      positions.push(posScore + Math.random() * 0.5); // 加一點隨機性
    }
    return positions;
  }

  // ── 決定 CPU 起始牌序 ─────────────────────────────────────────────

  /**
   * 決定 CPU 的起始牌序（選哪張先打）
   * @returns {string[]} 重新排序的 fightDeck
   */
  function decideDeckOrder(cpuState, playerState, difficulty) {
    const deck = [...cpuState.fightDeck];
    if (deck.length < 2) return deck;

    if (difficulty === 'EASY') {
      // 簡單：隨機決定
      return Math.random() > 0.5 ? deck : [deck[1], deck[0]];
    }

    if (difficulty === 'NORMAL' || difficulty === 'HARD') {
      // 評分：哪張牌放第一比較好
      const score0 = scoreCard(deck[0], cpuState, playerState);
      const score1 = scoreCard(deck[1], cpuState, playerState);
      if (score0 >= score1) return deck;
      return [deck[1], deck[0]];
    }

    return deck;
  }

  // ── 構築階段決策 ─────────────────────────────────────────────────

  /**
   * CPU 在構築階段的決策
   * @param {string[]} drawnCards - 抽到的 3 張牌
   * @param {object} cpuState - CPU 狀態
   * @param {object} playerState - 玩家狀態
   * @param {string} difficulty - 難度
   * @returns {{ chosenCard, insertPos, returnCards }}
   */
  function decideBuildPhase(drawnCards, cpuState, playerState, difficulty) {
    if (difficulty === 'EASY') {
      return decideEasy(drawnCards, cpuState);
    } else if (difficulty === 'NORMAL') {
      return decideNormal(drawnCards, cpuState, playerState);
    } else {
      return decideHard(drawnCards, cpuState, playerState);
    }
  }

  // ─── 簡單難度：完全隨機 ──────────────────────────────────────────
  function decideEasy(drawnCards, cpuState) {
    const shuffled = shuffle([...drawnCards]);
    const chosenCard = shuffled[0];
    const returnCards = [shuffled[1], shuffled[2]]; // 隨機順序放回
    const insertPos = randomInt(0, cpuState.fightDeck.length);
    return { chosenCard, insertPos, returnCards };
  }

  // ─── 普通難度：基礎評分 ──────────────────────────────────────────
  function decideNormal(drawnCards, cpuState, playerState) {
    // 1. 選最高分的卡
    let bestCard = drawnCards[0];
    let bestScore = scoreCard(drawnCards[0], cpuState, playerState);
    for (let i = 1; i < drawnCards.length; i++) {
      const s = scoreCard(drawnCards[i], cpuState, playerState);
      if (s > bestScore) { bestScore = s; bestCard = drawnCards[i]; }
    }

    // 2. 決定插入位置（前半段優先插攻擊牌）
    const deck = cpuState.fightDeck;
    const posScores = scoreInsertPositions(deck, bestCard, cpuState, playerState);
    let bestPos = 0;
    let bestPosScore = posScores[0];
    for (let i = 1; i < posScores.length; i++) {
      if (posScores[i] > bestPosScore) { bestPosScore = posScores[i]; bestPos = i; }
    }

    // 3. 剩餘 2 張按評分順序放回（評分高的放底部，讓它更快出現）
    const remaining = drawnCards.filter(c => c !== bestCard);
    const r0 = scoreCard(remaining[0], cpuState, playerState);
    const r1 = scoreCard(remaining[1], cpuState, playerState);
    const returnCards = r0 > r1 ? [remaining[1], remaining[0]] : remaining;

    return { chosenCard: bestCard, insertPos: bestPos, returnCards };
  }

  // ─── 困難難度：深度策略 ──────────────────────────────────────────
  function decideHard(drawnCards, cpuState, playerState) {
    // 分析整體情勢
    const cpuHpTotal = cpuState.fighters.reduce((s, f) => s + f.hp, 0);
    const playerHpTotal = playerState.fighters.reduce((s, f) => s + f.hp, 0);
    const cpuPowerTotal = cpuState.fighters.reduce((s, f) => s + f.power, 0);
    const playerPowerTotal = playerState.fighters.reduce((s, f) => s + f.power, 0);

    // HP 劣勢時優先選防守/治癒牌
    const cpuNeedsDefense = cpuHpTotal < playerHpTotal * 0.6;
    // 力量優勢時加強攻擊
    const cpuHasPowerLead = cpuPowerTotal > playerPowerTotal * 1.3;

    // 計算每張牌的「情境分數」
    const cardScores = drawnCards.map(cardId => {
      const card = GAME_DATA.CARDS[cardId];
      let score = scoreCard(cardId, cpuState, playerState);

      // 情境修正
      if (cpuNeedsDefense) {
        if (card.effects.some(e => e.type === 'BLOCK' || e.type === 'HEAL')) score *= 1.8;
        if (card.effects.some(e => e.type === 'ATTACK')) score *= 0.7;
      }
      if (cpuHasPowerLead) {
        if (card.effects.some(e => e.type === 'ATTACK')) score *= 1.5;
      }

      // 特殊牌加權
      const hasRage = card.effects.some(e => e.type === 'RAGE' || (e.type === 'ON_BLOCK_SUCCESS' && e.effects?.some(ef => ef.type === 'RAGE')));
      const bodvar = cpuState.fighters.find(f => f.id === 'BODVAR');
      if (hasRage && bodvar && bodvar.rageLevel >= 3) score *= 1.5; // 快變身了！

      const chingShih = cpuState.fighters.find(f => f.id === 'CHING');
      if (chingShih) {
        const hasShips = card.effects.some(e => e.type === 'SHIPS' || (e.type === 'ON_BLOCK_SUCCESS' && e.effects?.some(ef => ef.type === 'SHIPS')));
        if (hasShips && chingShih.ships >= 15) score *= 1.8; // 快 20 船了！
      }

      return { cardId, score };
    });

    cardScores.sort((a, b) => b.score - a.score);
    const chosenCard = cardScores[0].cardId;

    // 決定插入位置（困難模式：分析整個牌庫，找最優位置）
    const deck = cpuState.fightDeck;
    const chosenCardData = GAME_DATA.CARDS[chosenCard];
    const hasAttack = chosenCardData.effects.some(e => e.type === 'ATTACK' || e.type === 'IF_FORM');
    const hasPowerBoost = chosenCardData.effects.some(e => e.type === 'GAIN_POWER' || e.type === 'SPIRIT_TRANCE');
    const hasBlock = chosenCardData.effects.some(e => e.type === 'BLOCK');

    let insertPos;
    if (hasAttack && !hasPowerBoost) {
      // 純攻擊牌：插在力量累積的後面（中段）
      insertPos = Math.max(0, Math.floor(deck.length / 2));
    } else if (hasPowerBoost && hasAttack) {
      // 力量+攻擊牌：插最前面，及早發揮
      insertPos = 0;
    } else if (hasPowerBoost) {
      // 純力量牌：插最前面，讓後續攻擊更強
      insertPos = 0;
    } else if (hasBlock) {
      // 格擋牌：插在最需要的位置（目前放中間）
      insertPos = Math.ceil(deck.length / 2);
    } else {
      insertPos = Math.floor(deck.length / 2);
    }

    // 剩餘 2 張放回：評分高的放最後（下一回合更快出現）
    const remaining = drawnCards.filter(c => c !== chosenCard);
    const r0 = scoreCard(remaining[0], cpuState, playerState);
    const r1 = scoreCard(remaining[1], cpuState, playerState);
    // 評分低的先放（放在底部更靠後）→ 評分高的放底部最後面（最快被抽到）
    const returnCards = r0 <= r1 ? [remaining[0], remaining[1]] : [remaining[1], remaining[0]];

    return { chosenCard, insertPos, returnCards };
  }

  // ── 公開 API ──────────────────────────────────────────────────────
  return {
    decideDeckOrder,
    decideBuildPhase,
  };
})();
