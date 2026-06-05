const GameEngine = (function() {
  let state = null;

  // ── 輔助日誌系統 ──
  function log(message, type = 'normal') {
    if (state && state.battleLog) {
      state.battleLog.push({ msg: message, type });
    }
    if (window.addLogEntry) {
      window.addLogEntry(message, type);
    } else {
      console.log(`[${type.toUpperCase()}] ${message}`);
    }
  }

  // ── 創建初始狀態 ──
  function createInitialState(pId1, pId2, cId1, cId2) {
    function createFighterState(id) {
      const def = GAME_DATA.FIGHTERS[id];
      return {
        id: def.id,
        shortName: def.name,
        hp: def.maxHp,
        maxHp: def.maxHp,
        power: def.basePower,
        isKO: false,
        // 特殊角色數值
        divineVoicePosition: 0,  // Joan
        rageLevel: 0,            // Bödvar
        isTransformed: false,    // Bödvar
        ships: 0,                // Ching Shih
        concentrationAvailable: def.id === 'WONG' ? def.startingConcentrationTokens : 0,
        hasConcentrationToken: false, // 標記是否被放置了專注指示物
        spiritTranceActive: false,    // 是否受到靈體恍惚影響
        aflameTokens: 0,              // Shango 着火！標記數量（攻擊對手身上）
        remainingAflameTokens: def.id === 'SHANGO' ? 5 : null, // Shango 自己剩餘可放燃燒標記數
        isIncinerated: false,         // Shango 焚滅狀態
        serpentVisible: def.id === 'MEPHISTO' ? (Math.random() < 0.5 ? 'BLACK' : 'WHITE') : null,
        mepDragToHell: false,
        immortalUsed: false,          // Maman Brijit 不死是否已觸發（只記錄過，不限次數）
        schemeTokens: def.id === 'MILADY' ? (() => {
          // 11 個計謀標記（依官方規則書第9頁）
          const pool = [
            { type: 'SCHEME_UNLEASH_AND_ATTACK' },           // 1. 發動計謀並攻擊
            { type: 'SCHEME_POISON' },                        // 2. 毒藥
            { type: 'SCHEME_ATTACK_BOTH' },                   // 3. 攻擊兩名對手
            { type: 'SCHEME_HEAL_PARTNER_6' },                // 4. 夥伴治癒6HP
            { type: 'SCHEME_ALL_TAKE_1_DIRECT' },             // 5. 所有鬥士受1點直接傷害
            { type: 'SCHEME_GAIN_2_POWER' },                  // 6. 獲得2力量
            { type: 'SCHEME_PARTNER_GAIN_2_POWER' },          // 7. 夥伴2力量
            { type: 'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1' },   // 8. 你和夥伴各+1力量
            { type: 'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER' },  // 9. 發動計謀+夥伴+1力量
            { type: 'SCHEME_ATTACK_BOTH' },                   // 10. 攻擊兩名對手（重複一個以湊出11張）
            { type: 'SCHEME_GAIN_2_POWER' },                  // 11. 獲得2力量（重複）
          ];
          return GAME_DATA.shuffle([...pool]);
        })() : [],
        plantedSchemes: [],           // Milady 已埋下的計謀（待發動）
        prevHp: def.maxHp,            // 上一回合 HP（用於計算 HP 軌跡触發）
        redirectAttack: false,        // Maman Brijit 你是我的：重定向攻擊目標
        // 魔像專屬
        hasGolemPresence: def.id === 'GOLEM',
        golemReanimationActive: false, // 是否有再活化觸發中
        golemProtectToken: def.id === 'GOLEM', // 守護標記初始在魔像身上
        // 荒野幫專屬
        hasSheriffToken: def.id === 'WILD', // 荒野幫開局擁有警長標記
        // 妖精族專屬
        hasFeyPresence: def.id === 'FEY',
        feyActiveCharacter: 0, // 0:Redcap, 1:Leshi, 2:Green Man
        feyHpTracks: [3, 4, 5],
        feySpirits: 1,
      };
    }

    return {
      player: {
        deckIndex: 0,
        fighters: [createFighterState(pId1), createFighterState(pId2)]
      },
      cpu: {
        deckIndex: 0,
        fighters: [createFighterState(cId1), createFighterState(cId2)]
      }
    };
  }

  // ── 輔助：攤平與條件評估 ──
  // 注意：為解決鄭一嫂艦隊累加問題，SHIPS 將在這裡按順序立即結算，
  // 這樣後續的 IF_SHIPS_RANGE 才能讀取到正確的船艦數量。
  function flattenEffects(effects, activeFighter, sideState, oppActive) {
    const flat = [];
    for (const e of effects) {
      if (e.type === 'WILD_CORRUPTED_LAWMAN') {
        // oppActive is passed in directly
        if (activeFighter.hasSheriffToken) {
          log(`🤠 ${activeFighter.shortName} 將警長標記交給對手並發動攻擊！`, 'special');
          activeFighter.hasSheriffToken = false;
          oppActive.hasSheriffToken = true;
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (oppActive.hasSheriffToken) {
          log(`🤠 對手擁有警長標記！對手獲得 1 力量，${activeFighter.shortName} 收回標記並獲得 1 力量！`, 'special');
          oppActive.power += 1;
          activeFighter.power += 1;
          oppActive.hasSheriffToken = false;
          activeFighter.hasSheriffToken = true;
        }
      } else if (e.type === 'TAKE_SHERIFF_TOKEN') {
        // oppActive is passed in directly
        if (oppActive.hasSheriffToken) {
           log(`🤠 ${activeFighter.shortName} 從對手身上奪回了警長標記！`, 'special');
           oppActive.hasSheriffToken = false;
           activeFighter.hasSheriffToken = true;
        }
      } else if (e.type === 'WILD_ARMORY_KEYS') {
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
      } else if (e.type === 'WILD_GATLING_GUN') {
        const targetSide = sideState === state.player ? state.cpu : state.player;
        targetSide.fighters.forEach(f => {
          if (!f.isKO) {
            log(`🔫 加特林機槍掃射！${f.shortName} 受到 1 點直接傷害！`, 'special');
            f.hp = Math.max(0, f.hp - 1);
          }
        });
      } else if (e.type === 'GOLEM_REANIMATION') {
        activeFighter.golemReanimationActive = true;
        log(`⚡ ${activeFighter.shortName} 發動了再活化！他的下一張卡牌能力將結算兩次！`, 'special');
      } else if (e.type === 'GOLEM_PROTECT_OR_ATTACK') {
        const partner = sideState.fighters.find(f => f.id !== activeFighter.id);
        if (partner && partner.golemProtectToken) {
          log(`🛡️ ${partner.shortName} 已經擁有守護標記了！${activeFighter.shortName} 改為發動攻擊！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else {
          activeFighter.golemProtectToken = false;
          if (partner) partner.golemProtectToken = true;
          log(`🛡️ ${activeFighter.shortName} 將守護標記交給了夥伴 ${partner ? partner.shortName : ''}！`, 'special');
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 3 });
        }
      } else if (e.type === 'IF_FORM') {
        const isBear = activeFighter.isTransformed;
        if ((e.form === 'BEAR' && isBear) || (e.form === 'HUMAN' && !isBear)) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState, oppActive));
        }
      } else if (e.type === 'SHIPS') {
        if (activeFighter.id === 'CHING') {
          activeFighter.ships = Math.min(20, (activeFighter.ships || 0) + e.amount);
          log(`⛵ ${activeFighter.shortName} 獲得 ${e.amount} 船艦（現 ${activeFighter.ships}）`, 'special');
        }
        flat.push(e); // 保留以便 UI 或其他地方可能需要檢查
      } else if (e.type === 'RESET_SHIPS') {
        if (activeFighter.id === 'CHING') {
          activeFighter.ships = 0;
          log(`⛵ ${activeFighter.shortName} 的艦隊重置為 0`, 'special');
        }
        flat.push(e);
      } else if (e.type === 'IF_SHIPS_RANGE') {
        const ships = activeFighter.ships || 0;
        if (ships >= e.min && ships <= e.max) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState, oppActive));
        }
      } else if (e.type === 'IF_SHIPS_EXACT') {
        const ships = activeFighter.ships || 0;
        if (ships === e.amount) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState, oppActive));
        }
      } else if (e.type === 'IF_POWER_GTE') {
        // 莫德雷德：若力量>=N
        if (activeFighter.power >= e.amount) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState, oppActive));
        }
      } else if (e.type === 'MEP_TWIN_SERPENTS') {
        if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'GAIN_POWER', target: 'SELF', amount: 1 });
        }
        flat.push({ type: 'FLIP_SERPENT' });
      } else if (e.type === 'MEP_SERPENT_OF_VOID') {
        if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'HEAL', target: 'SELF', amount: 3 });
        } else if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'HEAL', target: 'SELF', amount: 1 });
        }
      } else if (e.type === 'MEP_SERPENT_OF_PIT') {
        if (activeFighter.serpentVisible === 'BLACK') {
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE' });
        } else if (activeFighter.serpentVisible === 'WHITE') {
          flat.push({ type: 'DIRECT_DAMAGE', target: 'SELF', amount: 1 });
        }
      } else if (e.type === 'MEP_DRAG_TO_HELL') {
        log(`☠️ ${activeFighter.shortName} 施展下地獄！若本回合落敗，對手將一同陪葬！`, 'special');
        activeFighter.mepDragToHell = true;
      } else if (e.type === 'MEP_FURY_OF_DAMNED') {
        const amt = 4;
        flat.push({ type: 'DIRECT_DAMAGE', target: 'OPP_ACTIVE', amount: amt });
        log(`🔥 亡者怒吼！${activeFighter.shortName} 造成 ${amt} 點直接傷害！`, 'attack');
      } else if (e.type === 'MEP_SOUL_SIPHON') {
        // Handled elsewhere
      } else if (e.type === 'IF_HP_EXACT') {
        // 米萊狄：若HP=N (延遲至傷害結算後處理)
        flat.push(e);
      } else {
        flat.push(e);
      }
    }
    return flat;
  }

  // ── 輔助：判定是否含有攻擊 ──
  function checkEffects(effects) {
    for (const e of effects) {
      if (e.type === 'ATTACK' || e.type === 'PARTNER_ATTACK') return true;
      if (e.type === 'FLAMEPOWER_ATTACK') return true;
      if (e.type === 'CONDITIONAL_ATTACK') return true;
      if (e.type === 'IF_FORM' && e.effects && checkEffects(e.effects)) return true;
      if ((e.type === 'IF_SHIPS_RANGE' || e.type === 'IF_SHIPS_EXACT') && e.effects && checkEffects(e.effects)) return true;
      if (e.type === 'IF_POWER_GTE' && e.effects && checkEffects(e.effects)) return true;
    }
    return false;
  }

  // ── 核心：結算回合 ──
  function resolveTurn(state, pCard, cCard) {
    if (!state.unleashedSchemes) state.unleashedSchemes = { p: [], c: [] };
    state.unleashedSchemes.p = [];
    state.unleashedSchemes.c = [];
    const p = state.player;
    const c = state.cpu;
    let dmg = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };
    let heal = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };

    // 1. 確認出牌目標
    const pActiveIndex = p.fighters.findIndex(f => f.id === pCard.owner);
    const pPartnerIndex = pActiveIndex === 0 ? 1 : 0;
    const pActive = p.fighters[pActiveIndex];
    const pPartner = p.fighters[pPartnerIndex];

    const cActiveIndex = c.fighters.findIndex(f => f.id === cCard.owner);
    const cPartnerIndex = cActiveIndex === 0 ? 1 : 0;
    const cActive = c.fighters[cActiveIndex];
    const cPartner = c.fighters[cPartnerIndex];

    log(`▶ 玩家 ${pActive.shortName} 打出：[${pCard.name}]`, 'normal');
    log(`▶ 對手 ${cActive.shortName} 打出：[${cCard.name}]`, 'normal');

    // 2. 特殊效果：REMOVE_OPP_CARD（先結算對手所有效果，然後將此卡與對手卡牌移出遊戲）
    // 這裡我們標記狀態，但在實際戰鬥邏輯中，REMOVE_OPP_CARD 的影響是
    // 此卡的效果會在最後才結算移除，但不影響當前的戰鬥結算（對方效果照常結算）。


    // 2.5 提前處理 CANCEL_OPP_CARD，避免在攤平時(如荒野幫傳遞標記)執行了被取消的效果
    const pHasCancel = pCard.effects && pCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    const cHasCancel = cCard.effects && cCard.effects.some(e => e.type === 'CANCEL_OPP_CARD');
    if (pHasCancel && cCard.effects && cCard.effects.length > 0) {
      log(`🃏 ${pActive.shortName} 打出黑公雞/纏繞！CPU的卡牌被取消！`, 'special');
      cCard = { ...cCard, effects: [] };
    }
    if (cHasCancel && pCard.effects && pCard.effects.length > 0) {
      log(`🃏 CPU ${cActive.shortName} 打出黑公雞/纏繞！玩家的卡牌被取消！`, 'special');
      pCard = { ...pCard, effects: [] };
    }
    // 3. 攤平卡牌效果 (此時 SHIPS 數量會被正確累加)
    const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);
    const cEffectsActive = flattenEffects(cCard.effects, cActive, c, pActive);

    function processConcentration(active, oppActive, effects) {
      const idx = effects.findIndex(e => e.type === 'CONCENTRATION_ACTION');
      if (idx !== -1) {
        if (oppActive.hasConcentrationToken) {
          log(`🎯 DEBUG: ${active.shortName} 對 ${oppActive.shortName} 發動專注攻擊，對手力量為 ${oppActive.power}`, 'system');
          effects.splice(idx, 1, 
            { type: 'ATTACK', powerOverride: oppActive.power, target: 'OPP_ACTIVE' },
            { type: 'RETRIEVE_CONCENTRATION' }
          );
        }
      }
    }
    processConcentration(pActive, cActive, pEffectsActive);
    processConcentration(cActive, pActive, cEffectsActive);

    // 4. 解析基本動作
    let pHasAttack = checkEffects(pEffectsActive);
    let cHasAttack = checkEffects(cEffectsActive);
    let pHasBlock = pEffectsActive.some(e => e.type === 'BLOCK');
    let cHasBlock = cEffectsActive.some(e => e.type === 'BLOCK');

    let pBlockSuccess = false;
    let cBlockSuccess = false;

    // 5. 判斷格擋
    if (pHasBlock && cHasAttack) {
      pBlockSuccess = true;
      log(`🛡️ ${pActive.shortName} 成功格擋了攻擊！`, 'block');
    }
    if (cHasBlock && pHasAttack) {
      cBlockSuccess = true;
      log(`🛡️ 對手 ${cActive.shortName} 成功格擋了攻擊！`, 'block');
    }


    // 5.2 預先處理 重定向攻擊 (REDIRECT_ATTACK_TO_OPP_PARTNER)
    pActive.redirectAttack = false; pPartner.redirectAttack = false;
    cActive.redirectAttack = false; cPartner.redirectAttack = false;
    
    if (pBlockSuccess) {
      for (const e of pEffectsActive.filter(ef => ef.type === 'ON_BLOCK_SUCCESS')) {
        if (e.effects && e.effects.some(ef => ef.type === 'REDIRECT_ATTACK_TO_OPP_PARTNER')) {
          cActive.redirectAttack = true;
          log(`💃 ${pActive.shortName} 你是我的！對手攻擊重定向至其夥伴！`, 'special');
        }
      }
    }
    if (cBlockSuccess) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ON_BLOCK_SUCCESS')) {
        if (e.effects && e.effects.some(ef => ef.type === 'REDIRECT_ATTACK_TO_OPP_PARTNER')) {
          pActive.redirectAttack = true;
          log(`💃 CPU ${cActive.shortName} 你是我的！玩家攻擊重定向至其夥伴！`, 'special');
        }
      }
    }

    // 5.5 記錄觸發的條件攻擊 (僅用於日誌提示)
    for (const e of pEffectsActive.filter(ef => ef.type === 'CONDITIONAL_ATTACK')) {
      if (e.condition === 'OPP_NO_ATTACK' && !cHasAttack) {
        log(`⚔️ ${pActive.shortName} 的暗藏匕首觸發！（對手未發動攻擊）`, 'special');
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'CONDITIONAL_ATTACK')) {
      if (e.condition === 'OPP_NO_ATTACK' && !pHasAttack) {
        log(`⚔️ CPU ${cActive.shortName} 的暗藏匕首觸發！（玩家未發動攻擊）`, 'special');
      }
    }

    // 6. 計算攻擊傷害 (如果沒被格擋，或是被重定向)
    if (pHasAttack && (!cBlockSuccess || pActive.redirectAttack)) {
      log(`🎯 DEBUG: 準備計算 ${pActive.shortName} 傷害`, 'system');
      for (const e of pEffectsActive.filter(ef => ef.type === 'ATTACK' || ef.type === 'PARTNER_ATTACK')) {
        let amt = e.type === 'ATTACK' ? (e.powerOverride !== undefined ? e.powerOverride : pActive.power) : pPartner.power;

        if (pActive.redirectAttack) {
          dmg.pPartner += amt;
          log(`⚔️ ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊被重定向至夥伴！造成 ${amt} 傷害`, 'attack');
        } else {
          let tgtActive = e.target === 'OPP_ACTIVE';
          let tgtPartner = e.target === 'OPP_PARTNER';

          if (tgtActive) {
            dmg.cActive += amt;
            log(`⚔️ ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊！造成 ${amt} 傷害`, 'attack');
          } else if (tgtPartner || e.target === 'OPP_PARTNER') {
            dmg.cPartner += amt;
            log(`⚔️ ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊夥伴！造成 ${amt} 傷害`, 'attack');
          } else if (e.target === 'OPP_BOTH') {
            dmg.cActive += amt;
            dmg.cPartner += amt;
            log(`⚔️ ${pActive.shortName} 攻擊所有對手！各造成 ${amt} 傷害`, 'attack');
          } else if (e.target === 'ALL_OTHER') {
            dmg.cActive += amt;
            dmg.cPartner += amt;
            dmg.pPartner += amt;
            log(`⚔️ ${pActive.shortName} 攻擊所有其他鬥士！各造成 ${amt} 傷害`, 'attack');
          }
        }
      }
      // 6a. 火焰威能攻擊 (FLAMEPOWER_ATTACK)
      for (const e of pEffectsActive.filter(ef => ef.type === 'FLAMEPOWER_ATTACK')) {
        if (pActive.redirectAttack) {
          const flamePowerP = pActive.power + (pPartner.aflameTokens || 0); // Attacker's power + Attacker's partner's aflame
          dmg.pPartner += flamePowerP;
          log(`🔥 ${pActive.shortName} 火焰威能攻擊重定向至夥伴！(力量${pActive.power}+燃燒${pPartner.aflameTokens||0}=${flamePowerP} 傷害)`, 'attack');
        } else {
          if (e.target === 'OPP_ACTIVE' || e.target === 'OPP_BOTH' || e.target === 'ALL_OTHER') {
            const flamePower = pActive.power + (cActive.aflameTokens || 0);
            dmg.cActive += flamePower;
            log(`🔥 ${pActive.shortName} 火焰威能攻擊 ${cActive.shortName}！(力量${pActive.power}+燃燒${cActive.aflameTokens||0}=${flamePower} 傷害)`, 'attack');
          }
          if (e.target === 'OPP_PARTNER' || e.target === 'OPP_BOTH' || e.target === 'ALL_OTHER') {
            const flamePowerP = pActive.power + (cPartner.aflameTokens || 0);
            dmg.cPartner += flamePowerP;
            log(`🔥 ${pActive.shortName} 火焰威能攻擊 ${cPartner.shortName}！(力量${pActive.power}+燃燒${cPartner.aflameTokens||0}=${flamePowerP} 傷害)`, 'attack');
          }
          if (e.target === 'ALL_OTHER') {
            const flamePowerOwnP = pActive.power + (pPartner.aflameTokens || 0);
            dmg.pPartner += flamePowerOwnP;
            log(`🔥 ${pActive.shortName} 火焰威能攻擊自己的夥伴 ${pPartner.shortName}！(力量${pActive.power}+燃燒${pPartner.aflameTokens||0}=${flamePowerOwnP} 傷害)`, 'attack');
          }
        }
      }
      // 6b. 條件攻擊 (CONDITIONAL_ATTACK - 玩家)
      for (const e of pEffectsActive.filter(ef => ef.type === 'CONDITIONAL_ATTACK')) {
        if (e.condition === 'OPP_NO_ATTACK' && !cHasAttack) {
          const amt = pActive.power;
          if (pActive.redirectAttack) {
             dmg.pPartner += amt;
             log(`⚔️ ${pActive.shortName} 條件攻擊重定向！造成 ${amt} 傷害`, 'attack');
          } else {
             dmg.cActive += amt;
             log(`⚔️ ${pActive.shortName} 條件攻擊！造成 ${amt} 傷害`, 'attack');
          }
        }
      }
    }
    if (cHasAttack && (!pBlockSuccess || cActive.redirectAttack)) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ATTACK' || ef.type === 'PARTNER_ATTACK')) {
        let amt = e.type === 'ATTACK' ? (e.powerOverride !== undefined ? e.powerOverride : cActive.power) : cPartner.power;

        if (cActive.redirectAttack) {
          dmg.cPartner += amt;
          log(`⚔️ CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊被重定向至夥伴！造成 ${amt} 傷害`, 'attack');
        } else {
          let tgtActive = e.target === 'OPP_ACTIVE';
          let tgtPartner = e.target === 'OPP_PARTNER';

          if (tgtActive) {
            dmg.pActive += amt;
            log(`⚔️ CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊！造成 ${amt} 傷害`, 'attack');
          } else if (tgtPartner || e.target === 'OPP_PARTNER') {
            dmg.pPartner += amt;
            log(`⚔️ CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊夥伴！造成 ${amt} 傷害`, 'attack');
          } else if (e.target === 'OPP_BOTH') {
            dmg.pActive += amt;
            dmg.pPartner += amt;
            log(`⚔️ CPU ${cActive.shortName} 攻擊所有玩家！各造成 ${amt} 傷害`, 'attack');
          } else if (e.target === 'ALL_OTHER') {
            dmg.pActive += amt;
            dmg.pPartner += amt;
            dmg.cPartner += amt;
            log(`⚔️ CPU ${cActive.shortName} 攻擊所有其他鬥士！各造成 ${amt} 傷害`, 'attack');
          }
        }
      }
      // 6a. 火焰威能攻擊 (CPU)
      for (const e of cEffectsActive.filter(ef => ef.type === 'FLAMEPOWER_ATTACK')) {
        if (cActive.redirectAttack) {
          const flamePowerP = cActive.power + (cPartner.aflameTokens || 0); // Attacker's power + Attacker's partner's aflame
          dmg.cPartner += flamePowerP;
          log(`🔥 CPU ${cActive.shortName} 火焰威能攻擊重定向至夥伴！(力量${cActive.power}+燃燒${cPartner.aflameTokens||0}=${flamePowerP} 傷害)`, 'attack');
        } else {
          if (e.target === 'OPP_ACTIVE' || e.target === 'OPP_BOTH' || e.target === 'ALL_OTHER') {
            const flamePower = cActive.power + (pActive.aflameTokens || 0);
            dmg.pActive += flamePower;
            log(`🔥 CPU ${cActive.shortName} 火焰威能攻擊 ${pActive.shortName}！(力量${cActive.power}+燃燒${pActive.aflameTokens||0}=${flamePower} 傷害)`, 'attack');
          }
          if (e.target === 'OPP_PARTNER' || e.target === 'OPP_BOTH' || e.target === 'ALL_OTHER') {
            const flamePowerP = cActive.power + (pPartner.aflameTokens || 0);
            dmg.pPartner += flamePowerP;
            log(`🔥 CPU ${cActive.shortName} 火焰威能攻擊 ${pPartner.shortName}！(力量${cActive.power}+燃燒${pPartner.aflameTokens||0}=${flamePowerP} 傷害)`, 'attack');
          }
          if (e.target === 'ALL_OTHER') {
            const flamePowerOwnP = cActive.power + (cPartner.aflameTokens || 0);
            dmg.cPartner += flamePowerOwnP;
            log(`🔥 CPU ${cActive.shortName} 火焰威能攻擊自己的夥伴 ${cPartner.shortName}！(力量${cActive.power}+燃燒${cPartner.aflameTokens||0}=${flamePowerOwnP} 傷害)`, 'attack');
          }
        }
      }
      // 6b. 條件攻擊 (CPU)
      for (const e of cEffectsActive.filter(ef => ef.type === 'CONDITIONAL_ATTACK')) {
        if (e.condition === 'OPP_NO_ATTACK' && !pHasAttack) {
          const amt = cActive.power;
          if (cActive.redirectAttack) {
             dmg.cPartner += amt;
             log(`⚔️ CPU ${cActive.shortName} 條件攻擊重定向！造成 ${amt} 傷害`, 'attack');
          } else {
             dmg.pActive += amt;
             log(`⚔️ CPU ${cActive.shortName} 條件攻擊！造成 ${amt} 傷害`, 'attack');
          }
        }
      }
    }

    // 6.5 靈體恍惚被攻擊懲罰 (不可格擋)
    if (pHasAttack && cActive.spiritTranceActive) {
      const attacksOnActive = pEffectsActive.some(ef => (ef.type === 'ATTACK' || ef.type === 'PARTNER_ATTACK') && ef.target === 'OPP_ACTIVE');
      if (attacksOnActive) {
        dmg.cActive += 2;
        log(`💥 CPU ${cActive.shortName} 因為靈體恍惚狀態，受到攻擊產生 2 點額外直接傷害！`, 'direct');
      }
    }
    if (cHasAttack && pActive.spiritTranceActive) {
      const attacksOnActive = cEffectsActive.some(ef => (ef.type === 'ATTACK' || ef.type === 'PARTNER_ATTACK') && ef.target === 'OPP_ACTIVE');
      if (attacksOnActive) {
        dmg.pActive += 2;
        log(`💥 ${pActive.shortName} 因為靈體恍惚狀態，受到攻擊產生 2 點額外直接傷害！`, 'direct');
      }
    }

    // 7. 直接傷害 (不可格擋)
    function applyDirectDamage(effects, actorName, oppActive, oppPartner, selfFighter, selfPartner, dmgObj, isPlayer) {
      for (const e of effects.filter(ef => ef.type === 'DIRECT_DAMAGE')) {
        let amt = e.amount;
        if (e.target === 'SELF') {
          // 自身直接傷害 (Maman Brijit 辣椒朗姆酒)
          if (isPlayer) { dmgObj.pActive += amt; } else { dmgObj.cActive += amt; }
          log(`💥 ${selfFighter.shortName} 受到 ${amt} 點自身直接傷害`, 'direct');
        } else if (e.target === 'PARTNER') {
          // 夥伴直接傷害 (Maman 愛的犧牲/靈魂擁抱)
          if (isPlayer) { dmgObj.pPartner += amt; } else { dmgObj.cPartner += amt; }
          log(`💥 ${selfPartner.shortName} 受到 ${amt} 點直接傷害（來自 ${actorName}）`, 'direct');
        } else {
          if (e.target === 'OPP_ACTIVE' || e.target === 'OPP_BOTH') {
            let amtActive = e.amount === 'OPP_HP_MINUS_ONE' ? Math.max(0, oppActive.hp - 1) : amt;
            if (isPlayer) { dmgObj.cActive += amtActive; } else { dmgObj.pActive += amtActive; }
            log(`💥 ${actorName} 對 ${oppActive.shortName} 造成 ${amtActive} 直接傷害`, 'direct');
            if (e.amount === 'OPP_HP_MINUS_ONE') oppActive.ignoreOtherHpLossAndHeal = true;
          }
          if (e.target === 'OPP_PARTNER' || e.target === 'OPP_BOTH') {
            let amtPartner = e.amount === 'OPP_HP_MINUS_ONE' ? Math.max(0, oppPartner.hp - 1) : amt;
            if (isPlayer) { dmgObj.cPartner += amtPartner; } else { dmgObj.pPartner += amtPartner; }
            log(`💥 ${actorName} 對 ${oppPartner.shortName} 造成 ${amtPartner} 直接傷害`, 'direct');
            if (e.amount === 'OPP_HP_MINUS_ONE') oppPartner.ignoreOtherHpLossAndHeal = true;
          }
        }
      }
    }
    applyDirectDamage(pEffectsActive, pActive.shortName, cActive, cPartner, pActive, pPartner, dmg, true);
    applyDirectDamage(cEffectsActive, cActive.shortName, pActive, pPartner, cActive, cPartner, dmg, false);

    // 8. 專注行動 (黃飛鴻)
    for (const e of pEffectsActive.filter(ef => ef.type === 'RETRIEVE_CONCENTRATION')) {
      cActive.hasConcentrationToken = false;
      pActive.concentrationAvailable++;
      log(`🎯 ${pActive.shortName} 收回了專注標記！(剩餘: ${pActive.concentrationAvailable})`, 'special');
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'RETRIEVE_CONCENTRATION')) {
      pActive.hasConcentrationToken = false;
      cActive.concentrationAvailable++;
      log(`🎯 CPU ${cActive.shortName} 收回了專注標記！(剩餘: ${cActive.concentrationAvailable})`, 'special');
    }

    for (const e of pEffectsActive.filter(ef => ef.type === 'CONCENTRATION_ACTION')) {
      if (pActive.concentrationAvailable > 0) {
        pActive.concentrationAvailable--;
        cActive.hasConcentrationToken = true;
        log(`🎯 ${pActive.shortName} 使用了專注！對手被標記 (剩餘: ${pActive.concentrationAvailable})`, 'special');
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'CONCENTRATION_ACTION')) {
      if (cActive.concentrationAvailable > 0) {
        cActive.concentrationAvailable--;
        pActive.hasConcentrationToken = true;
        log(`🎯 CPU ${cActive.shortName} 使用了專注！對手被標記`, 'special');
      }
    }

    // 9. 靈體恍惚狀態 (Bödvar)
    pActive.spiritTranceActive = false; pPartner.spiritTranceActive = false;
    cActive.spiritTranceActive = false; cPartner.spiritTranceActive = false;
    for (const e of pEffectsActive.filter(ef => ef.type === 'SPIRIT_TRANCE')) {
      pActive.spiritTranceActive = true;
      pActive.power = Math.max(0, pActive.power + 2);
      log(`🐻 ${pActive.shortName} 進入靈體恍惚！力量+2`, 'special');
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'SPIRIT_TRANCE')) {
      cActive.spiritTranceActive = true;
      cActive.power = Math.max(0, cActive.power + 2);
      log(`🐻 CPU ${cActive.shortName} 進入靈體恍惚！力量+2`, 'special');
    }

    // 10. 治癒效果
    applyHealEffects(pEffectsActive, pActive, pPartner, heal, 'p');
    applyHealEffects(cEffectsActive, cActive, cPartner, heal, 'c');

    // 10b. 一般力量效果
    function applyPowerEffects(effects, active, partner) {
      for (const e of effects) {
        if (e.type === 'GAIN_POWER') {
          const tgt = e.target === 'PARTNER' ? partner : active;
          tgt.power = Math.max(0, tgt.power + e.amount);
          log(`💪 ${tgt.shortName} 獲得 ${e.amount} 力量（現 ${tgt.power}）`, 'special');
        }
        if (e.type === 'LOSE_POWER') {
          const tgt = e.target === 'PARTNER' ? partner : active;
          tgt.power = Math.max(0, tgt.power - e.amount);
          log(`💪 ${tgt.shortName} 失去 ${e.amount} 力量（現 ${tgt.power}）`, 'special');
        }
                if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
          const amt = (active.feySpirits || 0) * (e.multiplier || 1);
          log(`🧚${active.shortName} 消耗妖精湯治療夥伴 ${amt} HP！`, 'special');
          flat.push({ type: 'HEAL', target: 'PARTNER', amount: amt });
        }
        if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
          const bonus = (active.feySpirits || 0);
          log(`🌪️精魂風暴！精魂使攻擊力增加 ${bonus} 點！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: active.power + bonus });
        }
        if (e.type === 'TRANSFER_POWER') {
          const transferAmt = Math.min(active.power, e.amount);
          if (transferAmt > 0) {
            active.power -= transferAmt;
            partner.power += transferAmt;
            log(`🔄 ${active.shortName} 將 ${transferAmt} 力量轉移給 ${partner.shortName}（${active.shortName}: ${active.power}, ${partner.shortName}: ${partner.power}）`, 'special');
          }
        }
        if (e.type === 'TRANSFER_POWER_FROM_PARTNER') {
          // 尚戈雷石：夥伴轉移力量給自己
          const transferAmt = Math.min(partner.power, e.amount);
          if (transferAmt > 0) {
            partner.power -= transferAmt;
            active.power += transferAmt;
            log(`⚡ ${partner.shortName} 轉移 ${transferAmt} 力量給 ${active.shortName}（${active.shortName}: ${active.power}）`, 'special');
          }
        }
        if (e.type === 'EQUALIZE_POWER_WITH_PARTNER') {
          active.power = partner.power;
          log(`🔄 ${active.shortName} 力量與夥伴同步（現 ${active.power}）`, 'special');
        }
      }
    }
    applyPowerEffects(pEffectsActive, pActive, pPartner);
    applyPowerEffects(cEffectsActive, cActive, cPartner);

    // 10c2. 被格擋獎勵 (ON_BLOCKED - 米萊狄)
    if (pHasAttack && cBlockSuccess) {
      for (const e of pEffectsActive.filter(ef => ef.type === 'ON_BLOCKED')) {
        applyBlockBonus(e.effects, pActive, pPartner, heal, dmg, 'p');
        log(`🎭 ${pActive.shortName} 攻擊被格擋，觸發獎勵！`, 'special');
      }
    }
    if (cHasAttack && pBlockSuccess) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ON_BLOCKED')) {
        applyBlockBonus(e.effects, cActive, cPartner, heal, dmg, 'c');
        log(`🎭 CPU ${cActive.shortName} 攻擊被格擋，觸發獎勵！`, 'special');
      }
    }

    // 11. 格擋成功獎勵 (ON_BLOCK_SUCCESS)
    if (pBlockSuccess) {
      for (const e of pEffectsActive.filter(ef => ef.type === 'ON_BLOCK_SUCCESS')) {
        applyBlockBonus(e.effects, pActive, pPartner, heal, dmg, 'p');
      }
    }
    if (cBlockSuccess) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ON_BLOCK_SUCCESS')) {
        applyBlockBonus(e.effects, cActive, cPartner, heal, dmg, 'c');
      }
    }

    // 10c3. 受到攻擊時觸發 (ON_SELF_ATTACKED - 米萊狄帶著微笑刺上一刀)
    if (cHasAttack && !pBlockSuccess) {
      for (const e of pEffectsActive.filter(ef => ef.type === 'ON_SELF_ATTACKED')) {
        log(`🎭 ${pActive.shortName} 受到攻擊，觸發計謀！`, 'special');
        applyScheme(pActive, pPartner, cActive, cPartner, dmg, heal, 'p');
      }
    }
    if (pHasAttack && !cBlockSuccess) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ON_SELF_ATTACKED')) {
        log(`🎭 CPU ${cActive.shortName} 受到攻擊，觸發計謀！`, 'special');
        applyScheme(cActive, cPartner, pActive, pPartner, dmg, heal, 'c');
      }
    }

    // 10c. 攻擊成功獎勵 (ON_ATTACK_SUCCESS)
    if (pHasAttack && !cBlockSuccess) {
      for (const e of pEffectsActive.filter(ef => ef.type === 'ON_ATTACK_SUCCESS')) {
        applyBlockBonus(e.effects, pActive, pPartner, heal, dmg, 'p');
      }
    }
    if (cHasAttack && !pBlockSuccess) {
      for (const e of cEffectsActive.filter(ef => ef.type === 'ON_ATTACK_SUCCESS')) {
        applyBlockBonus(e.effects, cActive, cPartner, heal, dmg, 'c');
      }
    }

    // 12. 神諭軌跡一般推進（DIVINE_VOICE）
    for (const e of pEffectsActive.filter(ef => ef.type === 'DIVINE_VOICE')) {
      const joan = p.fighters.find(f => f.id === 'JOAN');
      if (joan) {
        for (let i = 0; i < (e.amount || 1); i++) {
          const prev = joan.divineVoicePosition;
          joan.divineVoicePosition = (joan.divineVoicePosition + 1) % 4;
          log(`🌟 ${joan.shortName} 神諭軌跡：從位置 ${prev} 移至 ${joan.divineVoicePosition}`, 'special');
          if (joan.divineVoicePosition === 1) {
            joan.power += 1;
            log(`🌟 停在右上角空間！貞德獲得 1 力量（現 ${joan.power}）`, 'special');
          } else if (joan.divineVoicePosition === 3) {
            const jp = p.fighters.find(f => f.id !== 'JOAN');
            if (jp) {
              jp.power += 1;
              log(`🌟 停在左下角空間！夥伴 ${jp.shortName} 獲得 1 力量（現 ${jp.power}）`, 'special');
            }
          }
        }
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'DIVINE_VOICE')) {
      const joan = c.fighters.find(f => f.id === 'JOAN');
      if (joan) {
        for (let i = 0; i < (e.amount || 1); i++) {
          const prev = joan.divineVoicePosition;
          joan.divineVoicePosition = (joan.divineVoicePosition + 1) % 4;
          log(`🌟 CPU ${joan.shortName} 神諭軌跡：從位置 ${prev} 移至 ${joan.divineVoicePosition}`, 'special');
          if (joan.divineVoicePosition === 1) {
            joan.power += 1;
            log(`🌟 停在右上角空間！貞德獲得 1 力量（現 ${joan.power}）`, 'special');
          } else if (joan.divineVoicePosition === 3) {
            const jp = c.fighters.find(f => f.id !== 'JOAN');
            if (jp) {
              jp.power += 1;
              log(`🌟 停在左下角空間！夥伴 ${jp.shortName} 獲得 1 力量（現 ${jp.power}）`, 'special');
            }
          }
        }
      }
    }

    // 13. 狂怒值一般推進（RAGE）
    for (const e of pEffectsActive.filter(ef => ef.type === 'RAGE')) {
      const bodvar = p.fighters.find(f => f.id === 'BODVAR');
      if (bodvar && !bodvar.isTransformed) {
        bodvar.rageLevel = Math.min(7, bodvar.rageLevel + (e.amount || 1));
        log(`💢 ${bodvar.shortName} 怒氣上升至 ${bodvar.rageLevel}/7`, 'special');
        if (bodvar.rageLevel >= 7) triggerBodvarTransform(bodvar, 'player');
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'RAGE')) {
      const bodvar = c.fighters.find(f => f.id === 'BODVAR');
      if (bodvar && !bodvar.isTransformed) {
        bodvar.rageLevel = Math.min(7, bodvar.rageLevel + (e.amount || 1));
        log(`💢 CPU ${bodvar.shortName} 怒氣上升至 ${bodvar.rageLevel}/7`, 'special');
        if (bodvar.rageLevel >= 7) triggerBodvarTransform(bodvar, 'cpu');
      }
    }

    // 13b. 燃燒！行動 (AFLAME - 尚戈)
    function applyAflame(effects, active, oppActive, oppPartner) {
      for (const e of effects.filter(ef => ef.type === 'AFLAME')) {
        // 消耗尚戈燃燒標記
        if (active.id === 'SHANGO') {
          if ((active.remainingAflameTokens || 0) <= 0) {
            log(`🔥 ${active.shortName} 燃燒標記已用盡！`, 'special');
            continue;
          }
          active.remainingAflameTokens--;
        }
        const target = e.target === 'OPP_ACTIVE' ? oppActive : oppPartner;
        const hadNoToken = (target.aflameTokens || 0) === 0;
        target.aflameTokens = (target.aflameTokens || 0) + 1;
        log(`🔥 ${active.shortName} 燃燒！行動：${target.shortName} 獲得 1 個燃燒標記（現 ${target.aflameTokens}）${active.remainingAflameTokens !== null ? `（尚戈剩餘 ${active.remainingAflameTokens} 個標記）` : ''}`, 'special');
        // 若目標原本沒有燃燒標記，收回其夥伴的所有燃燒標記
        if (hadNoToken) {
          const otherTarget = target === oppActive ? oppPartner : oppActive;
          if ((otherTarget.aflameTokens || 0) > 0) {
            log(`🔥 ${target.shortName} 原本沒有燃燒標記，收回 ${otherTarget.shortName} 的 ${otherTarget.aflameTokens} 個燃燒標記`, 'special');
            active.remainingAflameTokens += otherTarget.aflameTokens;
            otherTarget.aflameTokens = 0;
          }
        }
      }
    }
    applyAflame(pEffectsActive, pActive, cActive, cPartner);
    applyAflame(cEffectsActive, cActive, pActive, pPartner);

    // 13c. 埋下計謀 / 發動計謀 (PLANT_SCHEME / UNLEASH_SCHEME - 米萊狄)
    function handleMiladySchemes(effects, milady, partner, oppActive, oppPartner, dmgObj, healObj, prefix) {
      for (const e of effects) {
        if (e.type === 'PLANT_SCHEME') {
          if (milady.id === 'MILADY' && milady.schemeTokens && milady.schemeTokens.length > 0) {
            const token = milady.schemeTokens.shift();
            milady.plantedSchemes.push(token);
            log(`🃏 ${milady.shortName} 埋下計謀！（已埋下 ${milady.plantedSchemes.length} 個，剩餘牌堆 ${milady.schemeTokens.length}）`, 'special');
          } else if (milady.id === 'MILADY') {
            log(`🃏 ${milady.shortName} 計謀牌堆已空！`, 'special');
          }
        }
        if (e.type === 'UNLEASH_SCHEME') {
          if (milady.id === 'MILADY') {
            applyScheme(milady, partner, oppActive, oppPartner, dmgObj, healObj, prefix);
          }
        }
      }
    }
    // 找到各自的 Milady 狀態
    const pMilady = p.fighters.find(f => f.id === 'MILADY');
    const cMilady = c.fighters.find(f => f.id === 'MILADY');
    if (pMilady) {
      const pMiladyPartner = p.fighters.find(f => f.id !== 'MILADY');
      handleMiladySchemes(pEffectsActive, pMilady, pMiladyPartner || pPartner, cActive, cPartner, dmg, heal, 'p');
    }
    if (cMilady) {
      const cMiladyPartner = c.fighters.find(f => f.id !== 'MILADY');
      handleMiladySchemes(cEffectsActive, cMilady, cMiladyPartner || cPartner, pActive, pPartner, dmg, heal, 'c');
    }

    // 13d. 莫德雷德 處決 (EXECUTION)
    for (const e of pEffectsActive.filter(ef => ef.type === 'EXECUTION')) {
      if (cActive.hp <= 4 && cActive.hp > 0) {
        const execDmg = cActive.hp;
        dmg.cActive += execDmg;
        log(`⚔️ ${pActive.shortName} 處決！${cActive.shortName} 剩餘 ${cActive.hp} HP，造成 ${execDmg} 直接傷害！`, 'direct');
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'EXECUTION')) {
      if (pActive.hp <= 4 && pActive.hp > 0) {
        const execDmg = pActive.hp;
        dmg.pActive += execDmg;
        log(`⚔️ CPU ${cActive.shortName} 處決！${pActive.shortName} 剩餘 ${pActive.hp} HP，造成 ${execDmg} 直接傷害！`, 'direct');
      }
    }

    // 13e. 瑪曼 永恆青春 (ETERNAL_YOUTH)
    for (const e of pEffectsActive.filter(ef => ef.type === 'ETERNAL_YOUTH')) {
      const cHealTotal = heal.cActive + heal.cPartner;
      if (cHealTotal > 0) {
        heal.cActive = 0;
        heal.cPartner = 0;
        heal.pActive += cHealTotal;
        pActive.power = Math.max(0, pActive.power + 2);
        log(`✨ ${pActive.shortName} 永恆青春！取消對手 ${cHealTotal} HP 治療，自身恢復並獲得 2 力量（現 ${pActive.power}）`, 'special');
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'ETERNAL_YOUTH')) {
      const pHealTotal = heal.pActive + heal.pPartner;
      if (pHealTotal > 0) {
        heal.pActive = 0;
        heal.pPartner = 0;
        heal.cActive += pHealTotal;
        cActive.power = Math.max(0, cActive.power + 2);
        log(`✨ CPU ${cActive.shortName} 永恆青春！取消玩家 ${pHealTotal} HP 治療，自身恢復並獲得 2 力量（現 ${cActive.power}）`, 'special');
      }
    }

    // 14. 結算與終止檢查
    // 記錄米萊狄的前一回合 HP
    const miladyFighters = [...p.fighters, ...c.fighters].filter(f => f.id === 'MILADY');
    miladyFighters.forEach(f => { f.prevHp = f.hp; });

    applyFinalHpChanges(pActive, dmg.pActive, heal.pActive);
    applyFinalHpChanges(pPartner, dmg.pPartner, heal.pPartner);
    applyFinalHpChanges(cActive, dmg.cActive, heal.cActive);
    applyFinalHpChanges(cPartner, dmg.cPartner, heal.cPartner);

    // 14b. 米萊狄 HP 軌跡触發式發動計謀（依鬥士板圖第 12、14《8 位置）
    // HP 軌跡圖示位置：12HP格、8HP格、2HP格
    const MILADY_SCHEME_TRIGGERS = [12, 8, 2];
    for (const milady of miladyFighters) {
      if (milady.hp <= 0) continue; // 已KO不觸發
      const prevHp = milady.prevHp;
      const currHp = milady.hp;
      const isPlayer = p.fighters.includes(milady);
      const miladyPartner = isPlayer
        ? p.fighters.find(f => f.id !== 'MILADY')
        : c.fighters.find(f => f.id !== 'MILADY');
      const miladyOppActive = isPlayer ? cActive : pActive;
      const miladyOppPartner = isPlayer ? cPartner : pPartner;
      const prefix = isPlayer ? 'p' : 'c';

      for (const trigger of MILADY_SCHEME_TRIGGERS) {
        if (milady.hp <= 0) break; // 若在前面的計謀(mini-phase)中被KO，不再觸發後續計謀

        // 標記從 trigger 之上經過或落到 trigger
        if (prevHp > trigger && currHp <= trigger) {
          log(`🃏 ${milady.shortName} HP 過經 ${trigger} 格，觸發軌跡圖示：發動計謀！`, 'special');
          // 用臨時的傷害/治療物件，在 mini-phase 結算
          const miniDmg = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };
          const miniHeal = { pActive: 0, pPartner: 0, cActive: 0, cPartner: 0 };
          applyScheme(milady, miladyPartner, miladyOppActive, miladyOppPartner, miniDmg, miniHeal, prefix);
          // 套用 mini-phase 結果
          applyFinalHpChanges(pActive, miniDmg.pActive, miniHeal.pActive);
          applyFinalHpChanges(pPartner, miniDmg.pPartner, miniHeal.pPartner);
          applyFinalHpChanges(cActive, miniDmg.cActive, miniHeal.cActive);
          applyFinalHpChanges(cPartner, miniDmg.cPartner, miniHeal.cPartner);
        }
      }
    }

    // 15. 結算延後條件效果 (IF_HP_EXACT 等)
    // 這些效果會在所有傷害與治療結算完畢後，檢查最終的 HP
    function processLateConditions(effectsList, activeFighter, prefix) {
      for (const e of effectsList) {
        if (e.type === 'IF_HP_EXACT') {
          if (activeFighter.hp === e.amount) {
            log(`✨ ${activeFighter.shortName} HP 剛好為 ${e.amount}！觸發條件效果！`, 'special');
            // 將子效果展平並執行 (目前主要是 PLANT_SCHEME)
            const sideState = prefix === 'p' ? state.player : state.cpu;
            const oppActiveFighter = prefix === 'p' ? cActive : pActive;
            const subEffects = flattenEffects(e.effects, activeFighter, sideState, oppActiveFighter);
            for (const subE of subEffects) {
              if (subE.type === 'PLANT_SCHEME' && activeFighter.id === 'MILADY') {
                if (!activeFighter.plantedSchemes) activeFighter.plantedSchemes = [];
                if (activeFighter.schemeTokens && activeFighter.schemeTokens.length > 0) {
                  const token = activeFighter.schemeTokens.shift();
                  activeFighter.plantedSchemes.push(token);
                  log(`🃏 ${activeFighter.shortName} 埋下計謀！（已埋下 ${activeFighter.plantedSchemes.length} 個，剩餘牌堆 ${activeFighter.schemeTokens.length}）`, 'special');
                }
              }
            }
          }
        }
      }
    }
    processLateConditions(pEffectsActive, pActive, 'p');
    processLateConditions(cEffectsActive, cActive, 'c');

    // 15.5 Mephisto 蛇標記翻面 (FLIP_SERPENT)
    for (const e of pEffectsActive.filter(ef => ef.type === 'FLIP_SERPENT')) {
      pActive.serpentVisible = pActive.serpentVisible === 'WHITE' ? 'BLACK' : 'WHITE';
      log(`🐍 ${pActive.shortName} 的蛇標記翻面了！現在可見的是：${pActive.serpentVisible === 'WHITE' ? '白蛇 (輔助)' : '黑蛇 (攻擊)'}`, 'special');
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'FLIP_SERPENT')) {
      cActive.serpentVisible = cActive.serpentVisible === 'WHITE' ? 'BLACK' : 'WHITE';
      log(`🐍 CPU ${cActive.shortName} 的蛇標記翻面了！現在可見的是：${cActive.serpentVisible === 'WHITE' ? '白蛇 (輔助)' : '黑蛇 (攻擊)'}`, 'special');
    }

    // 16. 處決 (EXECUTION)
    for (const e of pEffectsActive.filter(ef => ef.type === 'EXECUTION')) {
      if (cActive.hp <= 4 && cActive.hp > 0) {
        const execDmg = cActive.hp;
        log(`💀 ${pActive.shortName} 發動處刑！${cActive.shortName} 回合結束時僅剩 ${cActive.hp} HP，受到 ${execDmg} 處刑傷害！`, 'direct');
        applyFinalHpChanges(cActive, execDmg, 0);
      }
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'EXECUTION')) {
      if (pActive.hp <= 4 && pActive.hp > 0) {
        const execDmg = pActive.hp;
        log(`💀 CPU ${cActive.shortName} 發動處刑！${pActive.shortName} 回合結束時僅剩 ${pActive.hp} HP，受到 ${execDmg} 處刑傷害！`, 'direct');
        applyFinalHpChanges(pActive, execDmg, 0);
      }
    }

    [pActive, pPartner, cActive, cPartner].forEach(f => {
      f.ignoreAllDamageAndHeal = false;
      f.loggedInvincible = false;
    });

    return { pEffectsActive, cEffectsActive };

    // ── 內部輔助函數 ──
    function applyHealEffects(effectsList, active, partner, healObj, prefix) {
      for (const e of effectsList.filter(ef => ef.type === 'HEAL')) {
        let amt = e.amount;
        if (amt === 'SELF_POWER') amt = active.power;
        
        if (e.target === 'SELF') {
          healObj[`${prefix}Active`] += amt;
          log(`💚 ${active.shortName} 準備恢復 ${amt} HP`, 'heal');
        } else if (e.target === 'PARTNER') {
          healObj[`${prefix}Partner`] += amt;
          log(`💚 ${partner.shortName} 準備恢復 ${amt} HP`, 'heal');
        } else if (e.target === 'BOTH') {
          healObj[`${prefix}Active`] += amt;
          healObj[`${prefix}Partner`] += amt;
          log(`💚 ${active.shortName} 與夥伴 各恢復 ${amt} HP`, 'heal');
        }
      }
    }

    function applyBlockBonus(effects, active, partner, healObj, dmgObj, prefix) {
      for (const e of effects) {
        if (e.type === 'MEP_SOUL_SIPHON') {
          const oppActive = prefix === 'p' ? cActive : pActive;
          if (oppActive && oppActive.power > 0) {
            const healAmount = oppActive.power;
            active.hp = Math.min(active.maxHp, active.hp + healAmount);
            log(`🐍 靈魂虹吸！${active.shortName} 吸收了對手攻擊，治癒 ${healAmount} HP！`, 'heal');
          }
        }
        if (e.type === 'DIVINE_VOICE') {
          const sideState = prefix === 'p' ? state.player : state.cpu;
          const joan = sideState.fighters.find(f => f.id === 'JOAN');
          if (joan) {
            for (let i = 0; i < (e.amount || 1); i++) {
              const prev = joan.divineVoicePosition;
              joan.divineVoicePosition = (joan.divineVoicePosition + 1) % 4;
              log(`🌟 ${joan.shortName} 格擋成功！神諭軌跡：從位置 ${prev} 移至 ${joan.divineVoicePosition}`, 'block');
              if (joan.divineVoicePosition === 1) {
                joan.power += 1;
                log(`🌟 停在右上角空間！貞德獲得 1 力量（現 ${joan.power}）`, 'block');
              } else if (joan.divineVoicePosition === 3) {
                const jp = sideState.fighters.find(f => f.id !== 'JOAN');
                if (jp) {
                  jp.power += 1;
                  log(`🌟 停在左下角空間！夥伴 ${jp.shortName} 獲得 1 力量（現 ${jp.power}）`, 'block');
                }
              }
            }
          }
        }
        if (e.type === 'RAGE') {
          const sideState = prefix === 'p' ? state.player : state.cpu;
          const bodvar = sideState.fighters.find(f => f.id === 'BODVAR');
          if (bodvar && !bodvar.isTransformed) {
            bodvar.rageLevel = Math.min(7, bodvar.rageLevel + (e.amount || 1));
            log(`💢 ${bodvar.shortName} 格擋成功！怒氣上升至 ${bodvar.rageLevel}/7`, 'block');
            if (bodvar.rageLevel >= 7) triggerBodvarTransform(bodvar, prefix === 'p' ? 'player' : 'cpu');
          }
        }
        if (e.type === 'SHIPS') {
          const sideState = prefix === 'p' ? state.player : state.cpu;
          const ching = sideState.fighters.find(f => f.id === 'CHING');
          if (ching) {
            ching.ships = Math.min(20, ching.ships + e.amount);
            log(`⛵ ${ching.shortName} 格擋成功！艦隊 +${e.amount}（現 ${ching.ships}）`, 'block');
          }
        }
        if (e.type === 'GAIN_POWER') {
          const target = e.target === 'PARTNER' ? partner : active;
          target.power = Math.max(0, target.power + e.amount);
          log(`💪 ${target.shortName} 格擋成功！獲得 ${e.amount} 力量（現 ${target.power}）`, 'block');
        }
        if (e.type === 'EQUALIZE_POWER_WITH_PARTNER') {
          active.power = partner.power;
          log(`💪 ${active.shortName} 格擋成功！力量與夥伴同步（現 ${active.power}）`, 'block');
        }
        if (e.type === 'EQUALIZE_POWER_WITH_PARTNER_ONLY_IF_LOWER') {
          if (partner.power > active.power) {
            active.power = partner.power;
            log(`💪 ${active.shortName} 格擋成功！力量提升至夥伴等級（現 ${active.power}）`, 'block');
          }
        }
                if (e.type === 'HEAL_PARTNER_BY_SPIRITS') {
          const amt = (active.feySpirits || 0) * (e.multiplier || 1);
          log(`🧚${active.shortName} 消耗妖精湯治療夥伴 ${amt} HP！`, 'special');
          flat.push({ type: 'HEAL', target: 'PARTNER', amount: amt });
        }
        if (e.type === 'ATTACK_WITH_SPIRIT_BONUS') {
          const bonus = (active.feySpirits || 0);
          log(`🌪️精魂風暴！精魂使攻擊力增加 ${bonus} 點！`, 'special');
          flat.push({ type: 'ATTACK', target: 'OPP_ACTIVE', powerOverride: active.power + bonus });
        }
        if (e.type === 'TRANSFER_POWER') {
          if (active.power > 0) {
            const transferAmt = Math.min(active.power, e.amount);
            active.power -= transferAmt;
            partner.power += transferAmt;
            log(`🔄 ${active.shortName} 將 ${transferAmt} 力量轉移給 ${partner.shortName}`, 'block');
          }
        }
        if (e.type === 'HEAL') {
          let amt = e.amount;
          if (amt === 'SELF_POWER') amt = active.power;
          if (e.target === 'SELF') {
            healObj[`${prefix}Active`] += amt;
            log(`💚 ${active.shortName} 成功！準備恢復 ${amt} HP`, 'block');
          } else if (e.target === 'PARTNER') {
            healObj[`${prefix}Partner`] += amt;
            log(`💚 ${partner.shortName} 恢復 ${amt} HP`, 'block');
          }
        }
        if (e.type === 'AFLAME') {
          // 在 ON_ATTACK_SUCCESS 裡觸發燃燒標記
          const sideState = prefix === 'p' ? state.player : state.cpu;
          const shango = sideState.fighters.find(f => f.id === 'SHANGO');
          const oppSide = prefix === 'p' ? state.cpu : state.player;
          const oppFighters = oppSide.fighters;
          // 由於在 applyBlockBonus 裡不知道哪個是 active/partner，改用 pActive/cActive
          const myOppActive = prefix === 'p' ? cActive : pActive;
          const myOppPartner = prefix === 'p' ? cPartner : pPartner;
          const target = e.target === 'OPP_ACTIVE' ? myOppActive : myOppPartner;
          if (active.id === 'SHANGO') {
            if ((active.remainingAflameTokens || 0) <= 0) {
              log(`🔥 ${active.shortName} 燃燒標記已用盡！`, 'special');
            } else {
              active.remainingAflameTokens--;
              const hadNoToken = (target.aflameTokens || 0) === 0;
              target.aflameTokens = (target.aflameTokens || 0) + 1;
              log(`🔥 ${active.shortName} 攻擊成功！燃燒：${target.shortName} 獲得 1 個燃燒標記（現 ${target.aflameTokens}）（尚戈剩餘 ${active.remainingAflameTokens} 個標記）`, 'special');
              if (hadNoToken) {
                const otherTarget = target === myOppActive ? myOppPartner : myOppActive;
                if ((otherTarget.aflameTokens || 0) > 0) {
                  log(`🔥 ${target.shortName} 原本沒有燃燒標記，收回 ${otherTarget.shortName} 的 ${otherTarget.aflameTokens} 個燃燒標記`, 'special');
                  active.remainingAflameTokens += otherTarget.aflameTokens;
                  otherTarget.aflameTokens = 0;
                }
              }
            }
          }
        }
        if (e.type === 'UNLEASH_SCHEME') {
          if (active.id === 'MILADY') {
            const oppActive = prefix === 'p' ? cActive : pActive;
            const oppPartner = prefix === 'p' ? cPartner : pPartner;
            applyScheme(active, partner, oppActive, oppPartner, dmg, healObj, prefix);
          }
        }
        if (e.type === 'ATTACK' || e.type === 'PARTNER_ATTACK') {
          let amt = e.type === 'ATTACK' ? (e.powerOverride !== undefined ? e.powerOverride : active.power) : partner.power;
          const myOppActive = prefix === 'p' ? cActive : pActive;
          const myOppPartner = prefix === 'p' ? cPartner : pPartner;
          const oppPrefix = prefix === 'p' ? 'c' : 'p';
          let tgtActive = e.target === 'OPP_ACTIVE';
          let tgtPartner = e.target === 'OPP_PARTNER';
          
          if (tgtActive) {
            dmgObj[`${oppPrefix}Active`] += amt;
            log(`⚔️ ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 觸發額外攻擊！對 ${myOppActive.shortName} 造成 ${amt} 傷害`, 'attack');
          } else if (tgtPartner || e.target === 'OPP_PARTNER') {
            dmgObj[`${oppPrefix}Partner`] += amt;
            log(`⚔️ ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 觸發額外攻擊！對 ${myOppPartner.shortName} 造成 ${amt} 傷害`, 'attack');
          } else if (e.target === 'OPP_BOTH') {
            dmgObj[`${oppPrefix}Active`] += amt;
            dmgObj[`${oppPrefix}Partner`] += amt;
            log(`⚔️ ${active.shortName} 觸發額外攻擊！對雙方各造成 ${amt} 傷害`, 'attack');
          }
        }
      }
    }

    function applyFinalHpChanges(fighter, damage, healing) {
      // 瑪曼不死：她HP<=0時不直接跳過，而是檢查是否過KO格複活
      if (fighter.hp <= 0 && fighter.id !== 'MAMAN') return;

      const oldHpForTriggers = fighter.hp;
      if (damage > 0 && fighter.golemProtectToken && !fighter.hasGolemPresence) {
          log(`🛡️ ${fighter.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special');
          fighter.golemProtectToken = false;
          damage = 0;
          // Return token to Golem
          const sideState = state.player.fighters.includes(fighter) ? state.player : state.cpu;
          const golem = sideState.fighters.find(f => f.id === 'GOLEM');
          if (golem) golem.golemProtectToken = true;
      }
      
      if (fighter.ignoreAllDamageAndHeal) {
        damage = 0;
        healing = 0;
        if (!fighter.loggedInvincible) {
          log(`🛡️ ${fighter.shortName} 變身狂熊型態，無敵狀態發動！當回合無視所有 HP 損失與治療！`, 'special');
          fighter.loggedInvincible = true;
        }
      }

      if (fighter.ignoreOtherHpLossAndHeal) {
        damage = Math.max(0, fighter.hp - 1);
        healing = 0;
        fighter.ignoreOtherHpLossAndHeal = false;
        log(`☠️ ${fighter.shortName} 的其他 HP 損失與治療皆被忽略！`, 'special');
      }

      if (damage > 0) {
        const oldHp = fighter.hp;
        let newHp = Math.max(0, oldHp - damage);

        // 停止格機制
        if (fighter.stopSpaces && fighter.stopSpaces.length > 0) {
          const sortedStops = [...fighter.stopSpaces].sort((a,b)=>b-a);
          for (const stopHp of sortedStops) {
            // 如果原本大於停止格，且傷害會導致小於或等於停止格，則停在停止格
            if (oldHp > stopHp && newHp <= stopHp) {
              newHp = stopHp;
              log(`🛑 ${fighter.shortName} 抵達停止格！生命值停留在 ${stopHp}`, 'special');
              break;
            }
          }
        }

        const actualDamage = oldHp - newHp;
        fighter.hp = newHp;
        log(`🩸 ${fighter.shortName} 失去 ${actualDamage} HP (剩餘 ${fighter.hp})`, 'normal');
      }

      // 瑪曼布莉吉特 不死機制
      if (fighter.id === 'MAMAN' && fighter.hp <= 0) {
        // 標記越過 KO 格到達 +1 力量格，觸發復活
        log(`✨ ${fighter.shortName} 不死的女巫！標記越過 KO 格，觸發復活！`, 'special');
        fighter.power += 1;
        fighter.hp = 4; // 復活後 HP 回到 4 HP 格
        log(`✨ ${fighter.shortName} 復活！HP 回到 4，力量 +1（現 ${fighter.power}）`, 'special');
      }
      
      if (fighter.hp > 0 && healing > 0) {
        fighter.hp = Math.min(fighter.maxHp, fighter.hp + healing);
        log(`💖 ${fighter.shortName} 恢復 ${healing} HP (現有 ${fighter.hp})`, 'heal');
      }

      if (fighter.id === 'GOLEM') {
        const checkPoints = [20, 15, 10];
        for (let cp of checkPoints) {
          if (oldHpForTriggers > cp && fighter.hp <= cp) {
            fighter.power += 1;
            log(`⚙️ [備註: 觸發格] 魔像的生命值到達或經過了 ${cp}！觸發效果：力量+1 (現有 ${fighter.power})`, 'special');
          }
        }
      }
      
      if (fighter.id === 'FEY' && fighter.hp === fighter.maxHp && oldHpForTriggers < fighter.maxHp) {
        const sideState = state.player.fighters.includes(fighter) ? state.player : state.cpu;
        const partner = sideState.fighters.find(f => f.id !== 'FEY');
        applyFeyPowerBonus(fighter, partner, '妖精族恢復至起始生命格');
      }

      if (fighter.hp <= 0) {
        log(`💀 ${fighter.shortName} 已經倒下！`, 'normal');
      }
    }

    function triggerBodvarTransform(bodvar, side) {
      bodvar.isTransformed = true;
      bodvar.power += 3;
      log(`🔥 Bödvar 怒氣爆發！獲得 3 力量（現 ${bodvar.power}）`, 'special');
      const transformHp = Math.min(15, bodvar.power);
      bodvar.hp = transformHp;
      bodvar.maxHp = 15;
      bodvar.ignoreAllDamageAndHeal = true;
      log(`🔥 Bödvar 變身為狂戰士熊！血量重置為 ${bodvar.hp} (依據當前力量)，當回合無視 HP 損失與治療！`, 'special');
    }

    // ── 計謀系統 (Milady) ──
    function applyScheme(milady, partner, oppActive, oppPartner, dmgObj, healObj, prefix) {
      if (!milady.plantedSchemes || milady.plantedSchemes.length === 0) {
        log(`🃏 ${milady.shortName} 沒有已埋下的計謀可以發動！`, 'special');
        return;
      }
      const idx = Math.floor(Math.random() * milady.plantedSchemes.length);
      const scheme = milady.plantedSchemes.splice(idx, 1)[0];
      const schemeNames = {
        'SCHEME_UNLEASH_AND_ATTACK': '發動計謀並攻擊',
        'SCHEME_POISON': '毒藥',
        'SCHEME_ATTACK_BOTH': '攻擊兩名對手',
        'SCHEME_HEAL_PARTNER_6': '夥伴恢復 6 HP',
        'SCHEME_ALL_TAKE_1_DIRECT': '所有鬥士受 1 點直接傷害',
        'SCHEME_GAIN_2_POWER': '獲得 2 力量',
        'SCHEME_PARTNER_GAIN_2_POWER': '夥伴獲得 2 力量',
        'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1': '你和夥伴各 +1 力量',
        'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER': '發動計謀 + 夥伴 +1 力量',
      };
      
      if (!state.unleashedSchemes) state.unleashedSchemes = { p: [], c: [] };
      state.unleashedSchemes[prefix].push(scheme);

      log(`🃏 ${milady.shortName} 發動計謀：【${schemeNames[scheme.type] || scheme.type}】！`, 'special');

      switch (scheme.type) {
        case 'SCHEME_UNLEASH_AND_ATTACK':
          applyScheme(milady, partner, oppActive, oppPartner, dmgObj, healObj, prefix);
          { const amt = milady.power;
            if (prefix === 'p') { dmgObj.cActive += amt; } else { dmgObj.pActive += amt; }
            log(`⚔️ ${milady.shortName} 計謀攻擊！造成 ${amt} 傷害`, 'attack'); }
          break;
        case 'SCHEME_POISON':
          { const poisonDmg = Math.floor(oppActive.hp / 2);
            if (poisonDmg > 0) {
              // 毒藥不可KO：確保對手HP剩至少1
              const actualDmg = Math.min(poisonDmg, oppActive.hp - 1);
              if (actualDmg > 0) {
                if (prefix === 'p') { dmgObj.cActive += actualDmg; } else { dmgObj.pActive += actualDmg; }
                log(`☠️ 計謀毒藥！${oppActive.shortName} 受到 ${actualDmg} 直接傷害（不可KO）`, 'direct');
              }
            } }
          break;
        case 'SCHEME_ATTACK_BOTH':
          { const amt = milady.power;
            if (prefix === 'p') { dmgObj.cActive += amt; dmgObj.cPartner += amt; }
            else { dmgObj.pActive += amt; dmgObj.pPartner += amt; }
            log(`⚔️ ${milady.shortName} 計謀攻擊所有對手！各造成 ${amt} 傷害`, 'attack'); }
          break;
        case 'SCHEME_HEAL_PARTNER_6':
          { healObj[`${prefix}Partner`] += 6;
            log(`💚 計謀：${partner.shortName} 恢復 6 HP`, 'heal'); }
          break;
        case 'SCHEME_ALL_TAKE_1_DIRECT':
          { dmgObj.pActive += 1; dmgObj.pPartner += 1; dmgObj.cActive += 1; dmgObj.cPartner += 1;
            log(`💥 計謀：所有鬥士各受 1 點直接傷害！`, 'direct'); }
          break;
        case 'SCHEME_GAIN_2_POWER':
          { milady.power += 2;
            log(`💪 計謀：${milady.shortName} 獲得 2 力量（現 ${milady.power}）`, 'special'); }
          break;
        case 'SCHEME_PARTNER_GAIN_2_POWER':
          { partner.power += 2;
            log(`💪 計謀：${partner.shortName} 獲得 2 力量（現 ${partner.power}）`, 'special'); }
          break;
        case 'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1':
          { milady.power += 1; partner.power += 1;
            log(`💪 計謀：${milady.shortName} 和 ${partner.shortName} 各 +1 力量`, 'special'); }
          break;
        case 'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER':
          { partner.power += 1;
            log(`💪 計謀：${partner.shortName} +1 力量`, 'special');
            applyScheme(milady, partner, oppActive, oppPartner, dmgObj, healObj, prefix); }
          break;
        default:
          log(`🃏 計謀效果未識別：${scheme.type}`, 'system');
      }
    }
  }


  function initGame(pIds, cIds, difficulty) {
    state = createInitialState(pIds[0], pIds[1], cIds[0], cIds[1]);
    state.difficulty = difficulty;
    state.round = 1;
    state.phase = 'FIGHT';
    state.turn = 0;
    state.winner = null;
    state.winReason = null;
    state.battleLog = [];

    state.player.buildDeck = [
      ...GAME_DATA.getNonStartingCards(pIds[0]),
      ...GAME_DATA.getNonStartingCards(pIds[1])
    ];
    state.cpu.buildDeck = [
      ...GAME_DATA.getNonStartingCards(cIds[0]),
      ...GAME_DATA.getNonStartingCards(cIds[1])
    ];
    
    state.player.buildDeck = GAME_DATA.shuffle(state.player.buildDeck);
    state.cpu.buildDeck = GAME_DATA.shuffle(state.cpu.buildDeck);

    state.player.fightDeck = [
      GAME_DATA.FIGHTERS[pIds[0]].startingCard,
      GAME_DATA.FIGHTERS[pIds[1]].startingCard
    ];
    state.cpu.fightDeck = [
      GAME_DATA.FIGHTERS[cIds[0]].startingCard,
      GAME_DATA.FIGHTERS[cIds[1]].startingCard
    ];
    if (Math.random() > 0.5) state.cpu.fightDeck.reverse();
      
      [state.player, state.cpu].forEach(sideState => {
        const fey = sideState.fighters.find(f => f.id === 'FEY');
        if (fey) {
          const partner = sideState.fighters.find(f => f.id !== 'FEY');
          applyFeyPowerBonus(fey, partner, '遊戲開始！妖精族初始選擇角色');
        }
      });

    return state;
  }

  function setPlayerDeckOrder(order) {
    const current = state.player.fightDeck;
    state.player.fightDeck = [current[order[0]], current[order[1]]];
  }

  function getState() { return state; }

  function endFightPhase() {
    state.phase = 'BUILD';
  }

  function drawBuildCards(side) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const drawn = [];
    for (let i = 0; i < 3; i++) {
      if (sideState.buildDeck.length > 0) {
        drawn.push(sideState.buildDeck.shift());
      }
    }
    return drawn;
  }

    function insertCardIntoFightDeck(side, cardId, insertPos, returnCards) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const deck = sideState.fightDeck;
    sideState.fightDeck = [
      ...deck.slice(0, insertPos),
      cardId,
      ...deck.slice(insertPos)
    ];
    sideState.buildDeck.push(...returnCards);
    log(`⬇️ ${side === 'PLAYER' ? '玩家' : '電腦'} 將卡牌插入位置 ${insertPos}`, 'system');

    const card = GAME_DATA.CARDS[cardId];
    if (card && card.immediateReward) {
      log(`⚡ 觸發即時獎勵！`, 'special');
      const active = sideState.fighters.find(f => f.id === card.owner) || sideState.fighters[0];
      const partner = sideState.fighters.find(f => f.id !== card.owner) || sideState.fighters[1];
      if (card.immediateReward.type === 'HEAL') {
        const amount = card.immediateReward.amount;
        const target = card.immediateReward.target === 'SELF' ? active : partner;
        if (target && !target.isKO) {
          const oldHp = target.hp;
          target.hp = Math.min(target.maxHp, target.hp + amount);
          log(`💚 即時獎勵：${target.shortName} 恢復了 ${amount} HP (現有 ${target.hp})`, 'special');
          if (target.id === 'FEY' && target.hp === target.maxHp && oldHp < target.maxHp) {
              applyFeyPowerBonus(target, sideState.fighters.find(f => f.id !== 'FEY'), '妖精族恢復至起始生命格');
          }
        }
      }
    }
  }

  function startFightPhase() {
    state.phase = 'FIGHT';
    state.turn = 0;
    state.player.deckIndex = 0;
    state.cpu.deckIndex = 0;
    state.round++;
    log(`\n⚔️ 第 ${state.round} 回合戰鬥開始！`, 'system');
  }

  function setGameOver(winner, reason) {
    state.winner = winner;
    state.winReason = reason;
    state.phase = 'GAMEOVER';
    log(`\n🏆 遊戲結束：${reason}`, 'system');
  }

  function checkKO() {
    // 先處理 Shango 焼滅判定
    const allFighters = [...state.player.fighters, ...state.cpu.fighters];
    for (const f of allFighters) {
      if ((f.aflameTokens || 0) >= 5 && !f.isIncinerated) {
        f.isIncinerated = true;
        f.hp = 0;
        log(`🔥 ${f.shortName} 累積 5 個燃燒標記，即刻焼滅！直接輸掘此場戰鬥！`, 'special');
      }
    }

    state.player.fighters.forEach(f => f.isKO = f.hp <= 0);
    state.cpu.fighters.forEach(f => f.isKO = f.hp <= 0);
    
    // Fey Folk Respawn Check
    const pFey = state.player.fighters.find(f => f.id === 'FEY');
    const cFey = state.cpu.fighters.find(f => f.id === 'FEY');

    if (pFey && pFey.hp <= 0 && pFey.feyHpTracks.some(hp => hp > 0)) {
      return { done: state.turn >= state.player.fightDeck.length - 1, ko: false, feyRespawn: 'PLAYER' };
    }
    if (cFey && cFey.hp <= 0 && cFey.feyHpTracks.some(hp => hp > 0)) {
      return { done: state.turn >= state.player.fightDeck.length - 1, ko: false, feyRespawn: 'CPU' };
    }

    const pAnyKO = state.player.fighters.some(f => f.hp <= 0);
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0);

    // 焼滅引起的 KO 優先判定(不算平局)
    const pIncinerated = state.player.fighters.some(f => f.isIncinerated);
    const cIncinerated = state.cpu.fighters.some(f => f.isIncinerated);
    if (pIncinerated && !cIncinerated) return { done: true, ko: true, result: { winner: 'CPU', reason: '玩家鬥士燃燒！' } };
    if (cIncinerated && !pIncinerated) return { done: true, ko: true, result: { winner: 'PLAYER', reason: '電腦鬥士燃燒！' } };
    if (pIncinerated && cIncinerated) return { done: true, ko: true, result: { winner: 'CPU', reason: '雙方燃燒！被焼滅方萬敘' } };

    // 任一鬥士 KO 即結束
    if (pAnyKO && cAnyKO) return { done: true, ko: true, result: { winner: 'DRAW', reason: '雙方鬥士同時倒下' } };
    if (pAnyKO) return { done: true, ko: true, result: { winner: 'CPU', reason: '玩家鬥士倒下' } };
    if (cAnyKO) return { done: true, ko: true, result: { winner: 'PLAYER', reason: '電腦鬥士倒下' } };
    
    if (state.turn >= state.player.fightDeck.length) {
      return { done: true, ko: false };
    }
    return { done: false };
  }

  function doResolveTurn() {
    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];
    let pCard = GAME_DATA.CARDS[pCardId];
    let cCard = GAME_DATA.CARDS[cCardId];

    // call the internal original function
    if (!pCard) pCard = { name: '無動作', owner: state.player.fighters[0].id, effects: [] };
    if (!cCard) cCard = { name: '無動作', owner: state.cpu.fighters[0].id, effects: [] };
    
    let pRepeat = false;
    let cRepeat = false;
    if (state.player.fighters.some(f => f.golemReanimationActive)) {
      const g = state.player.fighters.find(f => f.golemReanimationActive);
      if (pCard.owner === 'GOLEM') {
        pRepeat = true;
        g.golemReanimationActive = false;
      }
    }
    if (state.cpu.fighters.some(f => f.golemReanimationActive)) {
      const g = state.cpu.fighters.find(f => f.golemReanimationActive);
      if (cCard.owner === 'GOLEM') {
        cRepeat = true;
        g.golemReanimationActive = false;
      }
    }

    const activeEffects = resolveTurn(state, pCard, cCard);

    if (pRepeat || cRepeat) {
      const pDummy = pRepeat ? { ...pCard, name: pCard.name + ' (再活化)' } : { name: '無動作', owner: state.player.fighters[0].id, effects: [] };
      const cDummy = cRepeat ? { ...cCard, name: cCard.name + ' (再活化)' } : { name: '無動作', owner: state.cpu.fighters[0].id, effects: [] };
      log(`⚡ 再活化觸發！執行額外結算！`, 'special');
      const extraEffects = resolveTurn(state, pDummy, cDummy);
      activeEffects.pEffectsActive = activeEffects.pEffectsActive.concat(extraEffects.pEffectsActive);
      activeEffects.cEffectsActive = activeEffects.cEffectsActive.concat(extraEffects.cEffectsActive);
    }

    // REMOVE_OPP_CARD processing
    let pRemove = activeEffects.pEffectsActive.some(e => e.type === 'REMOVE_OPP_CARD');
    let cRemove = activeEffects.cEffectsActive.some(e => e.type === 'REMOVE_OPP_CARD');

    let cardsRemoved = false;
    if (pRemove || cRemove) {
        log(`🗑️ 觸發移出遊戲效果：雙方的當前卡牌被移出遊戲`, 'special');
        state.player.fightDeck.splice(state.turn, 1);
        state.cpu.fightDeck.splice(state.turn, 1);
        cardsRemoved = true;
    }

    if (!cardsRemoved) {
        state.turn++;
        state.player.deckIndex++;
        state.cpu.deckIndex++;
    }

    return checkKO();
  }

  // ── 暴露 API ────────────────────────────────────────────────────────
  function applyFeyPowerBonus(fey, partner, reasonString) {
    let target = fey;
    if (partner && partner.power < fey.power) {
      target = partner;
    }
    target.power += 1;
    if (reasonString) {
      log(`🧚 ${reasonString}，自動將 1 點力量分配給力量較低的 ${target.shortName}（現有 ${target.power}）！`, 'special');
    }
  }

  function getAvailableFeyCharacters(side) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const fey = sideState.fighters.find(f => f.id === 'FEY');
    if (!fey) return [];
    
    const names = ['Redcap', 'Leshi', 'Green Man'];
    const available = [];
    for (let i = 0; i < fey.feyHpTracks.length; i++) {
      if (fey.feyHpTracks[i] > 0) {
        available.push({ name: names[i], hp: fey.feyHpTracks[i], index: i });
      }
    }
    return available;
  }

  function respawnFeyCharacter(side, index) {
    const sideState = side === 'PLAYER' ? state.player : state.cpu;
    const fey = sideState.fighters.find(f => f.id === 'FEY');
    if (!fey) return;
    
    const names = ['Redcap', 'Leshi', 'Green Man'];
    fey.feyActiveCharacter = index;
    fey.hp = fey.feyHpTracks[index];
    fey.maxHp = fey.hp;
    
    fey.feySpirits = (fey.feySpirits || 0) + 1;
    if (fey.feySpirits > 4) fey.feySpirits = 4;
    
    fey.isKO = false;
    
    log(`🧚 ${fey.shortName} 的精靈型態轉換為 ${names[index]}！精魂數量增加至 ${fey.feySpirits}/4`, 'special');
    const partner = sideState.fighters.find(f => f.id !== 'FEY');
    applyFeyPowerBonus(fey, partner, '精靈型態轉換');
  }

  return {
    initGame,
    setPlayerDeckOrder,
    resolveTurn: doResolveTurn,
    endFightPhase,
    drawBuildCards,
    insertCardIntoFightDeck,
    startFightPhase,
    setGameOver,
    getState,
    checkKO,
    getAvailableFeyCharacters,
    respawnFeyCharacter,
  };
})();
