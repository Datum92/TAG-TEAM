import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # We need to intercept Fey KO in checkKO
    old_check_ko = """  function checkKO() {
    // 預先處理 Shango 焚燒狀態
    const allFighters = [...state.player.fighters, ...state.cpu.fighters];
    for (const f of allFighters) {
      if ((f.aflameTokens || 0) >= 5 && !f.isIncinerated) {
        f.isIncinerated = true;
        f.hp = 0;
        log(`🔥 ${f.shortName} 累積 5 焚燒標記，立刻焚化！直接輸掉此場戰鬥！`, 'special');
      }
    }

    state.player.fighters.forEach(f => f.isKO = f.hp <= 0);
    state.cpu.fighters.forEach(f => f.isKO = f.hp <= 0);"""

    new_check_ko = """  function checkKO() {
    let feyRespawnAction = null;
    const processFey = (sideState, sideStr) => {
      const fey = sideState.fighters.find(f => f.id === 'FEY');
      if (fey && fey.hp <= 0 && !fey.isIncinerated) {
        fey.feyHpTracks[fey.feyActiveCharacter] = 0;
        const available = fey.feyHpTracks.filter(hp => hp > 0).length;
        if (available > 0) {
           fey.hp = 1; // Prevent immediate game over
           if (feyRespawnAction === null) feyRespawnAction = sideStr;
           else if (feyRespawnAction !== sideStr) feyRespawnAction = 'BOTH';
        }
      }
    };
    processFey(state.player, 'PLAYER');
    processFey(state.cpu, 'CPU');

    if (feyRespawnAction) {
       return { done: false, feyRespawn: feyRespawnAction };
    }

    // 預先處理 Shango 焚燒狀態
    const allFighters = [...state.player.fighters, ...state.cpu.fighters];
    for (const f of allFighters) {
      if ((f.aflameTokens || 0) >= 5 && !f.isIncinerated) {
        f.isIncinerated = true;
        f.hp = 0;
        log(`🔥 ${f.shortName} 累積 5 焚燒標記，立刻焚化！直接輸掉此場戰鬥！`, 'special');
      }
    }

    state.player.fighters.forEach(f => f.isKO = f.hp <= 0);
    state.cpu.fighters.forEach(f => f.isKO = f.hp <= 0);"""

    content = content.replace(old_check_ko, new_check_ko)

    # Now for Reanimation
    # Remove the old reanimation handling in doResolveTurn
    old_reanimation = """    // Golem Reanimation (duplicate card)
    if (pActive.golemReanimationActive) {
      console.log(`[GOLEM] 觸發再活化！${pCard.name} 將發動兩次！`);
      pActive.golemReanimationActive = false;
      pCard = JSON.parse(JSON.stringify(pCard)); // deep copy
      pCard.effects = [...pCard.effects, ...pCard.effects];
    }
    if (cActive.golemReanimationActive) {
      console.log(`[GOLEM] 觸發再活化！${cCard.name} 將發動兩次！`);
      cActive.golemReanimationActive = false;
      cCard = JSON.parse(JSON.stringify(cCard));
      cCard.effects = [...cCard.effects, ...cCard.effects];
    }"""
    
    new_reanimation = """    // Setup Reanimation tracking
    const pWasReanimated = pActive.golemReanimationActive;
    if (pWasReanimated) {
      log(`⚡ ${pActive.shortName} 的再活化即將發動！`);
      pActive.golemReanimationActive = false;
    }
    const cWasReanimated = cActive.golemReanimationActive;
    if (cWasReanimated) {
      log(`⚡ CPU ${cActive.shortName} 的再活化即將發動！`);
      cActive.golemReanimationActive = false;
    }"""
    
    content = content.replace(old_reanimation, new_reanimation)

    # At the end of doResolveTurn, before checkKO()
    old_end_turn = """    // 16. 處決 (EXECUTION)
    applyExecution(dmg.pActive, pActive);
    applyExecution(dmg.pPartner, pPartner);
    applyExecution(dmg.cActive, cActive);
    applyExecution(dmg.cPartner, cPartner);

    applyFinalHpChanges(dmg, heal);

    if (!pCard.isStarting) state.player.deckIndex++;
    if (!cCard.isStarting) {
      if (cActive.id === 'FEY' && cActive.feyCardsFlipped && cActive.feyCardsFlipped.includes(cCardId)) {
        // don't advance, wait do they? 
        // actually yes, fey flipped cards are discarded after use
        state.cpu.deckIndex++;
      } else {
        state.cpu.deckIndex++;
      }
    }

    return checkKO();
  }"""
  
    new_end_turn = """    // 16. 處決 (EXECUTION)
    applyExecution(dmg.pActive, pActive);
    applyExecution(dmg.pPartner, pPartner);
    applyExecution(dmg.cActive, cActive);
    applyExecution(dmg.cPartner, cPartner);

    applyFinalHpChanges(dmg, heal);

    if (!isReanimationPhase) {
      if (!pCard.isStarting) state.player.deckIndex++;
      if (!cCard.isStarting) {
        state.cpu.deckIndex++;
      }
    }
  }

  function doResolveTurn() {
    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];

    let pCard = GAME_DATA.CARDS[pCardId];
    let cCard = GAME_DATA.CARDS[cCardId];

    const pActive = state.player.fighters.find(f => f.id === pCard.owner) || state.player.fighters[0];
    const cActive = state.cpu.fighters.find(f => f.id === cCard.owner) || state.cpu.fighters[0];

    const pWasReanimated = pActive.golemReanimationActive;
    if (pWasReanimated) pActive.golemReanimationActive = false;
    const cWasReanimated = cActive.golemReanimationActive;
    if (cWasReanimated) cActive.golemReanimationActive = false;

    // First Phase
    doResolveTurnCore(pCard, cCard, false);

    // Second Phase
    if (pWasReanimated || cWasReanimated) {
      log(`\\n⚡ 魔像 再活化第二階段發動！`, 'system');
      let pCard2 = pWasReanimated ? pCard : { owner: pCard.owner, effects: [] };
      let cCard2 = cWasReanimated ? cCard : { owner: cCard.owner, effects: [] };
      doResolveTurnCore(pCard2, cCard2, true);
    }

    return checkKO();
  }"""

    # We need to change `function doResolveTurn()` to `function doResolveTurnCore(pCard, cCard, isReanimationPhase)`
    old_func_def = """  function doResolveTurn() {
    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];

    let pCard = GAME_DATA.CARDS[pCardId];
    let cCard = GAME_DATA.CARDS[cCardId];

    const pActive = state.player.fighters.find(f => f.id === pCard.owner) || state.player.fighters[0];
    const cActive = state.cpu.fighters.find(f => f.id === cCard.owner) || state.cpu.fighters[0];

    // Setup Reanimation tracking
    const pWasReanimated = pActive.golemReanimationActive;
    if (pWasReanimated) {
      log(`⚡ ${pActive.shortName} 的再活化即將發動！`);
      pActive.golemReanimationActive = false;
    }
    const cWasReanimated = cActive.golemReanimationActive;
    if (cWasReanimated) {
      log(`⚡ CPU ${cActive.shortName} 的再活化即將發動！`);
      cActive.golemReanimationActive = false;
    }"""
    
    new_func_def = """  function doResolveTurnCore(pCard, cCard, isReanimationPhase) {
    const pActive = state.player.fighters.find(f => f.id === pCard.owner) || state.player.fighters[0];
    const cActive = state.cpu.fighters.find(f => f.id === cCard.owner) || state.cpu.fighters[0];
    const pCardId = pCard.id;
    const cCardId = cCard.id;"""
    
    content = content.replace(old_end_turn, new_end_turn)
    content = content.replace(old_func_def, new_func_def)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js with Fey respawn and Reanimation refactor")

patch_game_engine()
