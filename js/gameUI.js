'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — UI MANAGER  (v3 — 獨立標記 UI + 底圖)
// ═══════════════════════════════════════════════════════════════════

const GameUI = (() => {

  /* ── 畫面切換 ────────────────────────────────────────────────── */
  function showScreen(id) {
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    const el = document.getElementById(id);
    if (el) { el.classList.add('active'); el.scrollTop = 0; }
  }

  /* ── 主選單 ──────────────────────────────────────────────────── */
  function renderMenu() { showScreen('screen-menu'); }

  /* ── 選角畫面 ────────────────────────────────────────────────── */
  let selectedFighters = [];
  function renderCharSelect() {
    selectedFighters = [];
    showScreen('screen-char-select');
    const grid = document.getElementById('char-select-grid');
    grid.innerHTML = '';
    Object.values(GAME_DATA.FIGHTERS).forEach(f => {
      const card = document.createElement('div');
      card.className = 'char-card';
      card.dataset.id = f.id;
      card.innerHTML = `
        <div class="char-card-inner">
          <img src="${f.portraitPath}" alt="${f.fullName}" onerror="this.src='assets/牌背_鬥士能力牌.png'">
          <div class="char-card-info">
            <h3>${f.name}</h3>
            <span class="subtitle">${f.subtitle}</span>
            <div class="char-stats">
              <span>❤️ ${f.maxHp} HP</span>
              <span>⚡ ${f.basePower} 力量</span>
            </div>
          </div>
          <div class="char-select-badge hidden">✓</div>
          <div class="char-recommend-badge hidden">推薦</div>
        </div>`;
      card.addEventListener('click', () => toggleCharSelect(f.id));
      grid.appendChild(card);
    });
    GAME_DATA.RECOMMENDED_SETUP.player.forEach(id => {
      const el = grid.querySelector(`[data-id="${id}"] .char-recommend-badge`);
      if (el) el.classList.remove('hidden');
    });
    updateCharSelectUI();
  }

  function toggleCharSelect(fighterId) {
    if (selectedFighters.includes(fighterId)) {
      selectedFighters = selectedFighters.filter(id => id !== fighterId);
    } else if (selectedFighters.length < 4) {
      selectedFighters.push(fighterId);
    }
    updateCharSelectUI();
  }

  function updateCharSelectUI() {
    document.querySelectorAll('.char-card').forEach(card => {
      const id = card.dataset.id;
      const badge = card.querySelector('.char-select-badge');
      const idx = selectedFighters.indexOf(id);
      if (idx >= 0) {
        card.classList.add('selected');
        const badgeTexts = ['P1', 'P2', 'C1', 'C2'];
        badge.textContent = badgeTexts[idx];
        badge.classList.remove('hidden');
      } else {
        card.classList.remove('selected');
        badge.classList.add('hidden');
      }
    });
    const btn = document.getElementById('btn-confirm-chars');
    if (btn) btn.disabled = selectedFighters.length < 4;
    const hint = document.getElementById('char-select-hint');
    if (hint) {
      const msgs = [
        '請選擇我方的第 1 名鬥士',
        '請選擇我方的第 2 名鬥士',
        '玩家已選定，請選擇電腦對手的第 1 名鬥士',
        '請選擇電腦對手的第 2 名鬥士',
        '雙方陣容已選定！（點擊確認）'
      ];
      hint.textContent = msgs[selectedFighters.length];
    }
  }

  function getSelectedFighters() { return [...selectedFighters]; }

  /* ── 起始牌序 ────────────────────────────────────────────────── */
  let chosenDeckOrder = [0, 1];
  function renderDeckOrder(playerFighters, startingCards) {
    showScreen('screen-deck-order');
    chosenDeckOrder = [0, 1];
    const container = document.getElementById('deck-order-cards');
    container.innerHTML = '';
    startingCards.forEach((cardId, i) => {
      const card = GAME_DATA.CARDS[cardId];
      const fighter = GAME_DATA.FIGHTERS[playerFighters[i]];
      const el = document.createElement('div');
      el.className = 'starting-card-slot' + (i === 0 ? ' card-first' : '');
      el.dataset.index = i;
      el.innerHTML = `
        <div class="slot-order-badge">${i === 0 ? '第 1 出' : '第 2 出'}</div>
        <div class="starting-card-img">
          <img src="${card.imagePath}" alt="${card.name}" onerror="this.src='assets/牌背_鬥士能力牌.png'">
        </div>
        <div class="starting-card-info">
          <span class="card-owner">${fighter.name}</span>
          <span class="card-name">${card.name}</span>
          <p class="card-desc">${card.description}</p>
        </div>`;
      container.appendChild(el);
    });
  }

  function swapDeckOrder() {
    chosenDeckOrder = [chosenDeckOrder[1], chosenDeckOrder[0]];
    const slots = document.querySelectorAll('.starting-card-slot');
    if (slots.length === 2) {
      const [b0, b1] = [slots[0].querySelector('.slot-order-badge'), slots[1].querySelector('.slot-order-badge')];
      if (chosenDeckOrder[0] === 0) {
        b0.textContent = '第 1 出'; b1.textContent = '第 2 出';
        slots[0].classList.add('card-first'); slots[0].classList.remove('card-second');
        slots[1].classList.add('card-second'); slots[1].classList.remove('card-first');
      } else {
        b0.textContent = '第 2 出'; b1.textContent = '第 1 出';
        slots[0].classList.add('card-second'); slots[0].classList.remove('card-first');
        slots[1].classList.add('card-first'); slots[1].classList.remove('card-second');
      }
    }
  }

  function getDeckOrder() { return [...chosenDeckOrder]; }

  /* ══════════════════════════════════════════════════════════════
     主遊戲畫面
     ══════════════════════════════════════════════════════════════ */
  function renderGameScreen() {
    showScreen('screen-game');
    updateGameScreen();
  }

  function updateGameScreen() {
    const state = GameEngine.getState();
    if (!state) return;
    
    // Extract new logs for visual effects
    const lastLogLen = window._lastLogLen || 0;
    const currentLogLen = state.battleLog ? state.battleLog.length : 0;
    window._newLogsThisUpdate = state.battleLog ? state.battleLog.slice(lastLogLen) : [];
    window._lastLogLen = currentLogLen;

    if (window._prevPlayerDeckLen !== undefined && state.player.fightDeck.length < window._prevPlayerDeckLen) {
      playDeckDrawVisualEffect('player');
    }
    window._prevPlayerDeckLen = state.player.fightDeck.length;

    if (window._prevCpuDeckLen !== undefined && state.cpu.fightDeck.length < window._prevCpuDeckLen) {
      playDeckDrawVisualEffect('cpu');
    }
    window._prevCpuDeckLen = state.cpu.fightDeck.length;

    renderTeamArea('cpu', state.cpu);
    renderTeamArea('player', state.player);
    updateRoundInfo(state);
    updateBattleLog(state.battleLog);

    // Update Flipped Cards UI
    const pFey = state.player.fighters.find(f => f.id === 'FEY');
    if (pFey && pFey.feyCardsFlipped && lastDisplayedPlayerCardId && pFey.feyCardsFlipped.includes(lastDisplayedPlayerCardId)) {
      document.getElementById('player-current-card')?.classList.add('rotated-180');
    } else {
      document.getElementById('player-current-card')?.classList.remove('rotated-180');
    }

    const cFey = state.cpu.fighters.find(f => f.id === 'FEY');
    if (cFey && cFey.feyCardsFlipped && lastDisplayedCpuCardId && cFey.feyCardsFlipped.includes(lastDisplayedCpuCardId)) {
      document.getElementById('cpu-current-card')?.classList.add('rotated-180');
    } else {
      document.getElementById('cpu-current-card')?.classList.remove('rotated-180');
    }

    // 顯示翻開的計謀
    if (state.unleashedSchemes) {
      function renderSchemes(prefix, containerSelector) {
        const container = document.querySelector(containerSelector);
        if (!container) return;
        let schemeBox = container.querySelector('.unleashed-schemes-box');
        if (!schemeBox) {
          schemeBox = document.createElement('div');
          schemeBox.className = 'unleashed-schemes-box';
          container.appendChild(schemeBox);
        }
        const schemes = state.unleashedSchemes[prefix] || [];
        if (schemes.length === 0) {
          schemeBox.innerHTML = '';
          return;
        }
        const icons = {
          'SCHEME_UNLEASH_AND_ATTACK': '⚔️',
          'SCHEME_POISON': '🧪',
          'SCHEME_ATTACK_BOTH': '💥',
          'SCHEME_HEAL_PARTNER_6': '💚',
          'SCHEME_ALL_TAKE_1_DIRECT': '🩸',
          'SCHEME_GAIN_2_POWER': '💪',
          'SCHEME_PARTNER_GAIN_2_POWER': '💪',
          'SCHEME_GAIN_1_POWER_PARTNER_GAIN_1': '💪',
          'SCHEME_UNLEASH_PARTNER_GAIN_1_POWER': '🃏',
        };
        schemeBox.innerHTML = schemes.map(s => `<span class="unleashed-scheme-icon" title="${s.type}">${icons[s.type] || '🃏'}</span>`).join('');
      }
      renderSchemes('p', '.player-action');
      renderSchemes('c', '.cpu-action');
    }
  }

  /* ── 鬥士版資訊渲染（底圖 + 左側顯性 UI） ──────────────────── */
  function renderTeamArea(side, sideState) {
    sideState.fighters.forEach((fighter, idx) => {
      renderFighterBoardUI(`${side}-board-wrap-${idx}`, fighter, sideState, side, idx);
    });
    const deckInfo = document.getElementById(`${side}-deck-info`);
    if (deckInfo) {
      deckInfo.textContent = `戰鬥牌庫：${sideState.fightDeck.length} 張 ｜ 構築牌庫：${sideState.buildDeck.length} 張`;
    }
  }

  function applyScatter(el) {
    const offsetX = Math.floor(Math.random() * 40 - 20);
    const offsetY = Math.floor(Math.random() * 40 - 20);
    el.style.marginLeft = `${offsetX}px`;
    el.style.marginTop = `${offsetY}px`;
  }

  function playHealVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');
    void board.offsetWidth;
    board.classList.add('fighter-board-heal', 'fighter-board-heal-glow');
    const el = document.createElement('div');
    el.className = 'heal-number-float positive-value-float-up';
    el.innerHTML = `
      <div class="heal-particle-container">
        <span class="heal-particle-plus-small hp-p1">🟩</span>
        <span class="heal-particle-plus-small hp-p2">🟩</span>
        <span class="heal-plus-icon">🟩</span> ${text} <span class="heal-plus-icon">🟩</span>
        <span class="heal-particle-plus-small hp-p3">🟩</span>
        <span class="heal-particle-plus-small hp-p4">🟩</span>
      </div>
    `;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playFighterBoardBlockVisualEffect({ fighterBoardElement, shieldIcon }) {
    fighterBoardElement.classList.remove('fighter-board-block', 'fighter-board-block-pulse');
    void fighterBoardElement.offsetWidth;
    fighterBoardElement.classList.add('fighter-board-block', 'fighter-board-block-pulse');
    const floatEl = document.createElement('div');
    floatEl.className = 'block-shield-icon-float shield-pop-extended';
    floatEl.innerHTML = shieldIcon;
    fighterBoardElement.appendChild(floatEl);
    setTimeout(() => { if (floatEl.parentNode) floatEl.parentNode.removeChild(floatEl); }, 2000);
  }

  function playAttackDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-damage-flash');
    const el = document.createElement('div');
    el.className = 'attack-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="attack-damage-icon"><path fill="currentColor" d="M4.6 20.3L3.1 18.8 11.6 4.3 14 5l-9.4 15.3zM9.4 21.6l-1.5-1.5L16.4 5.6l2.4.7-9.4 15.3zM14.3 22.9l-1.5-1.5L21.2 6.9l2.4.7-9.3 15.3z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playDirectDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-direct-flash');
    const el = document.createElement('div');
    el.className = 'direct-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="direct-damage-icon"><path fill="currentColor" d="M12 21.5c-3.04 0-5.5-2.46-5.5-5.5 0-2.44 2.26-6.19 5.09-10.23.18-.26.43-.26.62 0 2.83 4.04 5.09 7.79 5.09 10.23 0 3.04-2.46 5.5-5.5 5.5zm0-13.62C9.8 11.23 8 14.28 8 16c0 2.21 1.79 4 4 4s4-1.79 4-4c0-1.72-1.8-4.77-4-8.12z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playRageVisualEffect({ board, level }) {
    const el = document.createElement('div');
    el.className = 'rage-float positive-value-float-up';
    el.innerHTML = `💢 怒氣 ${level}/7`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
    board.classList.remove('fighter-board-rage-pulse');
    void board.offsetWidth;
    board.classList.add('fighter-board-rage-pulse');
  }

  function playSheriffVisualEffect({ board }) {
    const el = document.createElement('div');
    el.className = 'sheriff-float positive-value-float-up';
    el.innerHTML = `⭐ 警長`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
    board.classList.remove('fighter-board-sheriff-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-sheriff-flash');
  }

  function playShipsVisualEffect({ board, count }) {
    const el = document.createElement('div');
    el.className = 'ships-float positive-value-float-up';
    el.innerHTML = `⛵ 艦隊 ${count}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playDivineVisualEffect({ board, pos }) {
    const el = document.createElement('div');
    el.className = 'divine-float positive-value-float-up';
    el.innerHTML = `✝️ 神諭`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
    board.classList.remove('fighter-board-divine-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-divine-flash');
  }

  function playGolemProtectVisualEffect({ board }) {
    const el = document.createElement('div');
    el.className = 'golem-protect-float positive-value-float-up';
    el.innerHTML = `🪨 護衛`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
    board.classList.remove('fighter-board-golem-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-golem-flash');
  }

  function playAflameVisualEffect({ board }) {
    const el = document.createElement('div');
    el.className = 'aflame-burst-float positive-value-float-up';
    el.innerHTML = `🔥`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playKOVisualEffect({ board }) {
    board.classList.remove('ko-grayscale-flash');
    void board.offsetWidth;
    board.classList.add('ko-grayscale-flash');
    const el = document.createElement('div');
    el.className = 'ko-stamp-effect';
    el.innerHTML = `KO`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playImmuneVisualEffect({ board }) {
    board.classList.remove('fighter-board-immune-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-immune-flash');
    const el = document.createElement('div');
    el.className = 'immune-float positive-value-float-up';
    el.innerHTML = `🛡️ 免疫`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playExecutionVisualEffect({ board }) {
    board.classList.remove('fighter-board-execution-darken');
    void board.offsetWidth;
    board.classList.add('fighter-board-execution-darken');
    const el = document.createElement('div');
    el.className = 'execution-slash-effect';
    el.innerHTML = `<svg viewBox="0 0 100 100"><line x1="10" y1="10" x2="90" y2="90" stroke="red" stroke-width="12" stroke-linecap="round"/><line x1="90" y1="10" x2="10" y2="90" stroke="red" stroke-width="12" stroke-linecap="round"/></svg>`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playDeckDrawVisualEffect(side) {
    const deckEl = document.getElementById(`${side}-fight-deck-clickable`);
    if (!deckEl) return;
    
    // Animate deck container
    deckEl.classList.remove('deck-bounce');
    void deckEl.offsetWidth;
    deckEl.classList.add('deck-bounce');

    // Create ghost card flying up
    const rect = deckEl.getBoundingClientRect();
    if (rect.width === 0) return;
    const ghost = document.createElement('div');
    ghost.className = 'deck-draw-ghost';
    ghost.innerHTML = `<img src="${GAME_DATA.CARD_BACKS.fight}" style="width: 100%; height: 100%; border-radius: 4px;">`;
    ghost.style.left = rect.left + 'px';
    ghost.style.top = rect.top + 'px';
    ghost.style.width = rect.width + 'px';
    ghost.style.height = rect.height + 'px';
    document.body.appendChild(ghost);
    setTimeout(() => { if (ghost.parentNode) ghost.parentNode.removeChild(ghost); }, 600);
  }

  function playActionAuraVisualEffect({ board }) {
    board.classList.remove('fighter-board-action-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-action-aura');
  }

  function playPoisonDamageVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-hit', 'fighter-board-damage-flash', 'fighter-board-direct-flash', 'fighter-board-poison-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-hit', 'fighter-board-poison-flash');
    const el = document.createElement('div');
    el.className = 'poison-damage-float negative-value-float-down';
    el.innerHTML = `<svg viewBox="0 0 24 24" class="poison-damage-icon"><path fill="currentColor" d="M12 2C8.69 2 6 4.69 6 8c0 3 2.08 5.54 4.88 6.47-.07.41-.12.83-.12 1.28v1.5c0 1.5 1.15 2.75 2.65 2.75s2.59-1.25 2.59-2.75v-1.5c0-.45-.05-.87-.12-1.28C18.68 13.54 21 11 21 8c0-3.31-2.69-6-6-6zm-1 9H9v-2h2v2zm4 0h-2v-2h2v2z"/></svg> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playFocusGainedVisualEffect({ board }) {
    board.classList.remove('fighter-board-focus-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-focus-aura');
    const el = document.createElement('div');
    el.className = 'focus-float positive-value-float-up';
    el.innerHTML = `✨ 專注`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playTransformVisualEffect({ board }) {
    board.classList.remove('fighter-board-transform-flash');
    void board.offsetWidth;
    board.classList.add('fighter-board-transform-flash');
    const el = document.createElement('div');
    el.className = 'transform-float positive-value-float-up';
    el.innerHTML = `✨ 型態切換`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function playStrengthChangeVisualEffect({ board, text, isUp }) {
    const el = document.createElement('div');
    const directionClass = isUp ? 'positive-value-float-up' : 'negative-value-float-down';
    el.className = `strength-change-float ${isUp ? 'strength-up' : 'strength-down'} ${directionClass}`;
    el.innerHTML = `<span class="strength-icon">💪</span> ${text}`;
    board.appendChild(el);
    setTimeout(() => { if (el.parentNode) el.parentNode.removeChild(el); }, 2000);
  }

  function renderFighterBoardUI(wrapperId, fighter, sideState, side, idx) {
    const wrap = document.getElementById(wrapperId);
    if (!wrap) return;
    const def = GAME_DATA.FIGHTERS[fighter.id];
    if (!def) return;

    // --- 視覺效果：HP變化與格擋 ---
    const prevHpAttr = wrap.getAttribute('data-prev-hp');
    const prevHp = prevHpAttr !== null ? parseInt(prevHpAttr, 10) : fighter.maxHp;
    
    const newLogs = window._newLogsThisUpdate || [];
    const didBlock = newLogs.some(l => l.type === 'block' && l.msg.includes('格擋') && l.msg.includes(fighter.shortName));
    const wasDirectDamage = newLogs.some(l => l.type === 'direct' && l.msg.includes(fighter.shortName));

    if (fighter.hp > prevHp) {
      const healAmt = fighter.hp - prevHp;
      playHealVisualEffect({
        board: wrap,
        text: `+${healAmt}`
      });
    } else if (didBlock) {
      playFighterBoardBlockVisualEffect({
        fighterBoardElement: wrap,
        shieldIcon: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="block-shield-svg"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>`
      });
    } else if (fighter.hp < prevHp) {
      const damage = prevHp - fighter.hp;
      if (wasDirectDamage) {
        const isPoison = newLogs.some(l => l.type === 'direct' && l.msg.includes(fighter.shortName) && l.msg.includes('毒藥'));
        if (isPoison) {
          playPoisonDamageVisualEffect({ board: wrap, text: `-${damage}` });
        } else {
          playDirectDamageVisualEffect({ board: wrap, text: `-${damage}` });
        }
      } else {
        playAttackDamageVisualEffect({ board: wrap, text: `-${damage}` });
      }
    }
    wrap.setAttribute('data-prev-hp', fighter.hp);

    // --- 視覺效果：力量變化 ---
    const prevPowerAttr = wrap.getAttribute('data-prev-power');
    const prevPower = prevPowerAttr !== null ? parseInt(prevPowerAttr, 10) : fighter.power;
    if (fighter.power !== prevPower) {
      const diff = fighter.power - prevPower;
      playStrengthChangeVisualEffect({
        board: wrap,
        text: diff > 0 ? `+${diff}` : `${diff}`,
        isUp: diff > 0
      });
    }
    wrap.setAttribute('data-prev-power', fighter.power);

    // --- 5 New Visual Effects ---
    const prevAflameAttr = wrap.getAttribute('data-prev-aflame');
    const prevAflame = prevAflameAttr !== null ? parseInt(prevAflameAttr, 10) : (fighter.aflameTokens || 0);
    if ((fighter.aflameTokens || 0) > prevAflame) {
      playAflameVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-aflame', fighter.aflameTokens || 0);

    const prevKOAttr = wrap.getAttribute('data-prev-ko');
    const prevKO = prevKOAttr === 'true';
    if (fighter.isKO && !prevKO) {
      playKOVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-ko', fighter.isKO);

    const wasImmune = newLogs.some(l => l.msg.includes(fighter.shortName) && (l.msg.includes('免疫') || l.msg.includes('無視')));
    if (wasImmune) {
      playImmuneVisualEffect({ board: wrap });
    }

    const wasExecuted = newLogs.some(l => l.type === 'direct' && l.msg.includes('處決') && l.msg.includes(fighter.shortName));
    if (wasExecuted) {
      playExecutionVisualEffect({ board: wrap });
    }

    const acted = newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('打出：'));
    if (acted) {
      playActionAuraVisualEffect({ board: wrap });
    }

    const prevFormAttr = wrap.getAttribute('data-prev-form');
    const currForm = JSON.stringify({t: fighter.isTransformed, s: fighter.serpentVisible});
    if (prevFormAttr !== null && prevFormAttr !== currForm) {
      playTransformVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-form', currForm);

    const prevFocusTokenAttr = wrap.getAttribute('data-prev-focustoken');
    const prevFocusToken = prevFocusTokenAttr === 'true';
    const currentFocusToken = !!fighter.hasConcentrationToken;
    const gainedFocus = (currentFocusToken && !prevFocusToken) || newLogs.some(l => l.msg.includes(fighter.shortName) && l.msg.includes('收回了專注標記'));
    if (gainedFocus) {
      playFocusGainedVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-focustoken', currentFocusToken);
    // ------------------------------------

    // --- Specific Character Effects ---
    const prevRageAttr = wrap.getAttribute('data-prev-rage');
    const prevRage = prevRageAttr !== null ? parseInt(prevRageAttr, 10) : (fighter.rageLevel || 0);
    if ((fighter.rageLevel || 0) > prevRage) {
      playRageVisualEffect({ board: wrap, level: fighter.rageLevel });
    }
    wrap.setAttribute('data-prev-rage', fighter.rageLevel || 0);

    const prevSheriffAttr = wrap.getAttribute('data-prev-sheriff');
    const prevSheriff = prevSheriffAttr === 'true';
    const currentSheriff = !!fighter.hasSheriffToken;
    if (currentSheriff && !prevSheriff) {
      playSheriffVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-sheriff', currentSheriff);

    const prevShipsAttr = wrap.getAttribute('data-prev-ships');
    const prevShips = prevShipsAttr !== null ? parseInt(prevShipsAttr, 10) : (fighter.ships || 0);
    if ((fighter.ships || 0) > prevShips) {
      const diff = (fighter.ships || 0) - prevShips;
      playShipsVisualEffect({ board: wrap, count: `+${diff}` });
    }
    wrap.setAttribute('data-prev-ships', fighter.ships || 0);

    const prevDivineAttr = wrap.getAttribute('data-prev-divine');
    const prevDivine = prevDivineAttr !== null ? parseInt(prevDivineAttr, 10) : (fighter.divineVoicePosition || 0);
    if ((fighter.divineVoicePosition || 0) !== prevDivine) {
      playDivineVisualEffect({ board: wrap, pos: fighter.divineVoicePosition });
    }
    wrap.setAttribute('data-prev-divine', fighter.divineVoicePosition || 0);

    const prevGolemAttr = wrap.getAttribute('data-prev-golem');
    const prevGolem = prevGolemAttr === 'true';
    const currentGolem = !!fighter.golemProtectToken;
    if (currentGolem && !prevGolem) {
      playGolemProtectVisualEffect({ board: wrap });
    }
    wrap.setAttribute('data-prev-golem', currentGolem);
    // ----------------------------------

    wrap.classList.toggle('ko', fighter.isKO);
    wrap.classList.toggle('transformed', fighter.isTransformed || false);

    // 鬥士底圖
    const img = wrap.querySelector('.board-img');
    if (img) {
      img.src = (fighter.id === 'BODVAR' && fighter.isTransformed) ? def.boardPathBear : def.boardPath;
      img.alt = def.fullName;
    }

    // 鬥士名稱
    const nameEl = wrap.querySelector('.board-fighter-name');
    if (nameEl) {
      let displayName = def.name;
      if (fighter.id === 'BODVAR' && fighter.isTransformed) displayName = '狂戰士熊 🐻';
      nameEl.textContent = displayName;
      nameEl.style.color = def.accentColor;
    }

    // 力量
    const pwrBadge = wrap.querySelector('.power-badge');
    if (pwrBadge) pwrBadge.textContent = '⚡ ' + fighter.power;

    // 被放置專注標記
    const concToken = wrap.querySelector('.conc-token-badge');
    if (concToken) {
      concToken.style.display = fighter.hasConcentrationToken ? 'inline-block' : 'none';
    }

    
    // 燃燒標記顯示（每個鬥士都可能有）
    let aflameEl = wrap.querySelector('.aflame-badge');
    if (!aflameEl) {
      aflameEl = document.createElement('div');
      aflameEl.className = 'aflame-badge';
      wrap.querySelector('.board-info-bar').appendChild(aflameEl);
    }
    const aflameCount = fighter.aflameTokens || 0;
    if (aflameCount > 0) {
      aflameEl.innerHTML = `🔥 燃燒 <span class="aflame-count ${aflameCount >= 4 ? 'danger' : aflameCount >= 3 ? 'warning' : ''}">x${aflameCount}</span>`;
      aflameEl.style.display = 'flex';
    } else {
      aflameEl.style.display = 'none';
    }

    // 警長標記
    let sheriffEl = wrap.querySelector('.sheriff-badge');
    if (!sheriffEl) {
      sheriffEl = document.createElement('div');
      sheriffEl.className = 'sheriff-badge token-badge';
      sheriffEl.style.color = '#f1c40f';
      wrap.querySelector('.board-info-bar').appendChild(sheriffEl);
    }
    if (fighter.hasSheriffToken) {
      sheriffEl.innerHTML = `🤠 警長`;
      sheriffEl.style.display = 'flex';
    } else {
      sheriffEl.style.display = 'none';
    }

    // 魔像守護標記
    let golemEl = wrap.querySelector('.golem-badge');
    if (!golemEl) {
      golemEl = document.createElement('div');
      golemEl.className = 'golem-badge token-badge';
      golemEl.style.color = '#7f8c8d';
      wrap.querySelector('.board-info-bar').appendChild(golemEl);
    }
    if (fighter.golemProtectToken) {
      golemEl.innerHTML = `🗿 魔像守護`;
      golemEl.style.display = 'flex';
    } else {
      golemEl.style.display = 'none';
    }


    // HP 軌跡
    const hpContainer = wrap.querySelector('.hp-track-ui');
    if (hpContainer) renderHpTrackUI(hpContainer, fighter);

    // 特殊軌跡
    const specialContainer = wrap.querySelector('.special-track-wrap');
    if (specialContainer) renderSpecialTrackUI(specialContainer, fighter, sideState, side);
  }

  function renderHpTrackUI(container, fighter) {
    const maxHp = fighter.maxHp;
    if (container.children.length === maxHp + 1) {
      for (let hp = maxHp; hp >= 0; hp--) {
        const cell = container.children[maxHp - hp];
        cell.className = 'hp-cell';
        if (hp === 0) cell.classList.add(fighter.id === 'FEY' ? 'spirit-cell' : 'ko-cell');
        if (hp === fighter.hp) cell.classList.add('current');
        if (hp > 0 && hp <= fighter.hp) cell.classList.add('filled');
        cell.textContent = hp > 0 ? hp : (fighter.id === 'FEY' ? '魂' : 'KO');
      }
      return;
    }
    container.innerHTML = '';
    // 依序渲染 HP 格子，從 MaxHP 排到 1，最後加上 KO
    for (let hp = maxHp; hp >= 0; hp--) {
      const cell = document.createElement('div');
      cell.className = 'hp-cell';
      if (hp === 0) cell.classList.add(fighter.id === 'FEY' ? 'spirit-cell' : 'ko-cell');
      if (hp === fighter.hp) cell.classList.add('current');
      if (hp > 0 && hp <= fighter.hp) cell.classList.add('filled');
      cell.textContent = hp > 0 ? hp : (fighter.id === 'FEY' ? '魂' : 'KO');
      container.appendChild(cell);
    }
  }

  function renderSpecialTrackUI(container, fighter, sideState, side) {
    container.innerHTML = '';
    const def = GAME_DATA.FIGHTERS[fighter.id];

    switch (def.specialType) {
      case 'DIVINE_VOICE':
        container.innerHTML = `
          <div class="special-label">神諭軌跡</div>
          <div class="divine-voice-track">
            ${['光環', '右上+1⚡', '底部', '夥伴+1⚡'].map((label, i) => `
              <div class="dv-position ${fighter.divineVoicePosition === i ? 'active' : ''}" title="${label}">
                ${i === 0 ? '☀️' : i === 1 ? '⚡' : i === 2 ? '○' : '🌙'}
              </div>`).join('')}
          </div>            <div class="special-hint">${['目前在光環空間', '停在右上角：貞德獲得 1 力量', '目前在底部空間', '停在左下角：夥伴獲得 1 力量'][fighter.divineVoicePosition]}</div>`;
        break;

      case 'SPIRITS':
        const chars = ['Redcap', 'Leshi', 'Green Man'];
        container.innerHTML = `
          <div class="special-label">精靈狀態</div>
          <div style="font-size: 0.9em; margin-bottom: 5px;">當前: <b>${chars[fighter.feyActiveCharacter]}</b></div>
          <div class="divine-voice-track">
            ${[0, 1, 2, 3].map((s) => `
              <div class="dv-position ${fighter.feySpirits >= s + 1 ? 'active' : ''}" style="color: #2ecc71;">
                🧚
              </div>`).join('')}
          </div>
          <div class="special-hint">精魂數量: ${fighter.feySpirits}/4</div>`;
        break;
      case 'SERPENT':
        container.innerHTML = `
          <div class="special-label">雙蛇標記</div>
          <div style="font-size: 1.5em; text-align: center; margin: 5px 0;">
             ${fighter.serpentVisible === 'BLACK' ? '🐍 <b>黑蛇</b>' : '🐍 <b>白蛇</b>'}
          </div>
          <div class="special-hint">${fighter.serpentVisible === 'BLACK' ? '黑蛇可見：攻擊傾向' : '白蛇可見：輔助傾向'}</div>`;
        break;
      case 'GOLEM_PRESENCE':
      case 'SHERIFF':
        // Not needed as a track, they just have tokens which we show as badges
        break;


      case 'RAGE':
        const rageLabel = fighter.isTransformed ? '狂戰士熊 🐻' : `怒氣 ${fighter.rageLevel}/7`;
        container.innerHTML = `
          <div class="special-label">${fighter.isTransformed ? '狂戰士熊模式' : '憤怒軌跡'}</div>
          <div class="rage-track">
            ${[1, 2, 3, 4, 5, 6, 7].map(i => `
              <div class="rage-cell ${fighter.rageLevel >= i ? 'filled' : ''} ${i === 7 ? 'transform-cell' : ''}">
                ${i === 7 ? '🐻' : i}
              </div>`).join('')}
          </div>
          <div class="special-hint">${rageLabel}</div>`;
        break;

      case 'FLEET':
        const ships = fighter.ships || 0;
        const range = ships >= 20 ? '☠️ 20船！致命一擊準備！' :
                      ships >= 8 ? `⛵ ${ships}/20（8-15 特效啟用）` :
                      `⛵ ${ships}/20（0-7 攻擊模式）`;
        container.innerHTML = `
          <div class="special-label">艦隊軌跡</div>
          <div class="fleet-display">
            <div class="fleet-bar-wrap">
              <div class="fleet-bar" style="height:${Math.min(ships/20*100, 100)}%"></div>
              <div class="fleet-zones">
                <span class="zone-07">0-7</span>
                <span class="zone-815">8-15</span>
                <span class="zone-20">20</span>
              </div>
            </div>
            <div class="fleet-count">${ships}</div>
          </div>
          <div class="special-hint">${range}</div>`;
        break;

      case 'CONCENTRATION':
        const available = fighter.concentrationAvailable || 0;
        container.innerHTML = `
          <div class="special-label">專注標記</div>
          <div class="concentration-tokens-display">
            ${[0, 1].map(i => `
              <div class="conc-token-slot ${i < available ? 'available' : 'used'}">
                ${i < available ? '🥋' : '○'}
              </div>`).join('')}
          </div>
          <div class="special-hint">可用：${available}/2</div>`;
        break;

      case 'AFLAME': {
        // 尚戈：顯示剩餘可放燃燒標記
        const remaining = fighter.remainingAflameTokens !== undefined ? fighter.remainingAflameTokens : 5;
        container.innerHTML = `
          <div class="special-label">🔥 燃燒標記庫</div>
          <div class="aflame-token-pool">
            ${[1,2,3,4,5].map(i => `
              <div class="aflame-token-dot ${i <= remaining ? 'active' : 'used'}">
                ${i <= remaining ? '🔥' : '○'}
              </div>`).join('')}
          </div>
          <div class="special-hint">剩餘：${remaining}/5 個標記</div>`;
        break;
      }

      case 'SCHEME': {
        // 米萊狄：顯示計謀標記狀態
        const poolLeft = (fighter.schemeTokens || []).length;
        const planted = (fighter.plantedSchemes || []).length;
        const schemeIcons = [];
        for (let i = 0; i < planted; i++) schemeIcons.push('<span class="scheme-token planted">🃏</span>');
        for (let i = 0; i < poolLeft; i++) schemeIcons.push('<span class="scheme-token pool">⬛</span>');
        container.innerHTML = `
          <div class="special-label">🃏 計謀標記</div>
          <div class="scheme-display">
            <div class="scheme-row">
              <span class="scheme-stat">🃏 已埋下 <strong>${planted}</strong></span>
              <span class="scheme-stat">⬛ 牡堆剩餘 <strong>${poolLeft}</strong></span>
            </div>
            <div class="scheme-tokens-visual">${schemeIcons.join('')}</div>
          </div>
          <div class="special-hint">觸發 HP：12、8、2 格</div>`;
        break;
      }
    }
  }

  function updateRoundInfo(state) {
    const roundEl = document.getElementById('round-info');
    if (roundEl) {
      roundEl.textContent = `第 ${state.round} 回合 ｜ ${state.phase === 'FIGHT' ? '⚔️ 戰鬥中' : '🔨 構築中'}`;
    }
  }

  /* ── 戰鬥日誌 ────────────────────────────────────────────────── */
  function updateBattleLog(log) {
    const logEl = document.getElementById('battle-log');
    if (!logEl) return;
    const recent = log.slice(-40);
    logEl.innerHTML = recent.map(entry => {
      const cls = {
        system: 'log-system', player: 'log-player', cpu: 'log-cpu',
        attack: 'log-attack', 'cpu-attack': 'log-cpu-attack', blocked: 'log-blocked',
        block: 'log-block', heal: 'log-heal', damage: 'log-damage',
        ko: 'log-ko', special: 'log-special', direct: 'log-direct', round: 'log-round',
      }[entry.type] || '';
    return `<div class="log-entry ${cls}">${entry.msg}</div>`;
    }).join('');
    logEl.scrollTop = logEl.scrollHeight;
  }

  let lastDisplayedPlayerCardId = null;
  let lastDisplayedCpuCardId = null;

  /* ── 戰鬥階段顯示 ────────────────────────────────────────────── */
  function showTurnCards(playerCardId, cpuCardId) {
    lastDisplayedPlayerCardId = playerCardId;
    lastDisplayedCpuCardId = cpuCardId;
    setCardDisplay('player-current-card', playerCardId, true);
    setCardDisplay('cpu-current-card', cpuCardId, true);

    const actionBanner = document.getElementById('action-banner');
    if (actionBanner) {
      const pCard = GAME_DATA.CARDS[playerCardId];
      const cCard = GAME_DATA.CARDS[cpuCardId];
      actionBanner.innerHTML = `
        <div class="action-row player-action">
          <span class="fighter-tag" style="color:${GAME_DATA.FIGHTERS[pCard?.owner]?.accentColor}">${GAME_DATA.FIGHTERS[pCard?.owner]?.name}</span>
          <span class="card-action">「${pCard?.name}」</span>
        </div>
        <div class="action-vs">⚔️</div>
        <div class="action-row cpu-action">
          <span class="fighter-tag" style="color:${GAME_DATA.FIGHTERS[cCard?.owner]?.accentColor}">${GAME_DATA.FIGHTERS[cCard?.owner]?.name}</span>
          <span class="card-action">「${cCard?.name}」</span>
        </div>`;
      actionBanner.classList.add('visible');
    }
  }

  function setCardDisplay(elementId, cardId, revealed) {
    const el = document.getElementById(elementId);
    if (!el) return;
    const card = GAME_DATA.CARDS[cardId];
    if (!card) return;
    el.innerHTML = `
      <div class="card-flip ${revealed ? 'flipped' : ''}">
        <div class="card-face card-back">
          <img src="${GAME_DATA.CARD_BACKS.fight}" alt="牌背">
        </div>
        <div class="card-face card-front">
          <img src="${card.imagePath}" alt="${card.name}" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
          <div class="card-text-fallback" style="display:none">
            <span class="card-owner-name" style="color:${GAME_DATA.FIGHTERS[card.owner]?.accentColor}">${GAME_DATA.FIGHTERS[card.owner]?.name}</span>
            <span class="card-name-display">${card.name}</span>
            <p class="card-desc-display">${card.description}</p>
          </div>
        </div>
      </div>`;
    if (revealed) {
      setTimeout(() => el.querySelector('.card-flip')?.classList.add('flipped'), 60);
    }
  }

  /* 顯示牌背排庫（可點擊翻牌） */
  function renderFightDeckClickable(side, deck, onDrawCallback) {
    const deckEl = document.getElementById(`${side}-fight-deck-clickable`);
    if (!deckEl) return;

    if (deck.length === 0) {
      deckEl.innerHTML = '<div class="deck-empty">牌庫已空</div>';
      deckEl.onclick = null;
      return;
    }

    deckEl.innerHTML = `
      <div class="clickable-deck-stack">
        ${deck.slice(0, Math.min(3, deck.length)).map((_, i) =>
          `<div class="deck-stack-card" style="transform:translate(${i*2}px,${-i*2}px)">
            <img src="${GAME_DATA.CARD_BACKS.fight}" alt="牌背">
          </div>`
        ).join('')}
        <div class="deck-count-badge">${deck.length}</div>
      </div>
      <div class="deck-click-hint">${side === 'player' ? '點擊翻牌' : 'CPU 牌庫'}</div>`;

    if (side === 'player' && onDrawCallback) {
      deckEl.style.cursor = 'pointer';
      deckEl.onclick = () => onDrawCallback();
    } else {
      deckEl.style.cursor = 'default';
      deckEl.onclick = null;
    }
  }

  function showFightDeckState(playerDeck, cpuDeck, onPlayerDraw) {
    renderFightDeckClickable('player', playerDeck, onPlayerDraw);
    renderFightDeckClickable('cpu', cpuDeck, null);
  }

  function hideTurnCards() {
    ['player-current-card', 'cpu-current-card'].forEach(id => {
      document.getElementById(id)?.classList.remove('rotated-180');
      const el = document.getElementById(id);
      if (el) el.innerHTML = '<div class="card-placeholder"><img src="' + GAME_DATA.CARD_BACKS.fight + '" alt="牌背"></div>';
    });
    const banner = document.getElementById('action-banner');
    if (banner) { banner.classList.remove('visible'); banner.innerHTML = ''; }
  }

  /* ── 構築階段 ────────────────────────────────────────────────── */
  let buildPhaseData = {
    drawnCards: [], selectedCard: null,
    insertPos: 0, returnOrder: [], fightDeck: [], onConfirm: null,
  };

  function escapeHtml(value) {
    return String(value ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function renderBuildStatusPanels() {
    const state = GameEngine.getState();
    renderBuildTeamStatus('build-player-status', state?.player, '玩家');
    renderBuildTeamStatus('build-cpu-status', state?.cpu, '電腦');
  }

  function renderBuildTeamStatus(containerId, sideState, label) {
    const container = document.getElementById(containerId);
    if (!container) return;
    if (!sideState || !sideState.fighters) {
      container.innerHTML = '';
      return;
    }

    container.innerHTML = `
      <div class="build-status-label">${label}</div>
      <div class="build-status-cards">
        ${sideState.fighters.map(fighter => renderBuildFighterStatusCard(fighter)).join('')}
      </div>`;
  }

  function renderBuildFighterStatusCard(fighter) {
    const def = GAME_DATA.FIGHTERS[fighter.id] || {};
    const hpLabel = fighter.id === 'FEY' && fighter.hp <= 0
      ? '精魂'
      : `${Math.max(0, fighter.hp)}/${fighter.maxHp}`;
    const chips = getBuildStatusChips(fighter);
    const chipHtml = chips.length
      ? chips.map(chip => `<span class="build-status-chip ${chip.type || ''}">${escapeHtml(chip.label)}</span>`).join('')
      : '<span class="build-status-empty">無標記</span>';

    return `
      <div class="build-status-card ${fighter.isKO || fighter.isIncinerated ? 'danger' : ''}">
        <div class="build-status-card-head">
          <span class="build-status-name" style="color:${def.accentColor || 'var(--gold)'}">${escapeHtml(def.name || fighter.shortName || fighter.id)}</span>
        </div>
        <div class="build-status-stats">
          <span>HP <b>${escapeHtml(hpLabel)}</b></span>
          <span>力量 <b>${fighter.power}</b></span>
        </div>
        <div class="build-status-chips">${chipHtml}</div>
      </div>`;
  }

  function getBuildStatusChips(fighter) {
    const chips = [];
    const add = (label, type = '') => chips.push({ label, type });

    if (fighter.isIncinerated) add('焚滅', 'danger');
    if (fighter.isKO && fighter.id !== 'FEY') add('KO', 'danger');
    if (fighter.id === 'FEY' && fighter.hp <= 0) add('精魂狀態', 'spirit');
    if (fighter.hasSheriffToken) add('警長標記', 'sheriff');
    if (fighter.golemProtectToken) add('魔像守護', 'guard');
    if ((fighter.aflameTokens || 0) > 0) add(`燃燒 x${fighter.aflameTokens}`, fighter.aflameTokens >= 4 ? 'danger' : 'fire');
    if (fighter.hasConcentrationToken) add('專注標記', 'focus');
    if (fighter.spiritTranceActive) add('靈體恍惚', 'curse');
    if (fighter.golemReanimationActive) add('再活化待發', 'guard');

    if (fighter.id === 'FEY') {
      const names = ['Redcap', 'Leshi', 'Green Man'];
      add(`當前 ${names[fighter.feyActiveCharacter] || '未知'}`, 'fey');
      add(`精魂 ${fighter.feySpirits || 0}/4`, 'fey');
      if (fighter.feyNeedsCharacterChoice) add('待選角色', 'warning');
    }

    if (fighter.id === 'MEPHISTO' && fighter.serpentVisible) {
      add(fighter.serpentVisible === 'BLACK' ? '黑蛇' : '白蛇', 'serpent');
    }

    if (fighter.id === 'JOAN') {
      const divineLabels = ['光環', '右上', '底部', '左下'];
      add(`神諭 ${fighter.divineVoicePosition}: ${divineLabels[fighter.divineVoicePosition] || '未知'}`, 'divine');
    }

    if (fighter.id === 'BODVAR') {
      if (fighter.isTransformed) {
        add('熊型態', 'rage');
      } else {
        add(`怒氣 ${fighter.rageLevel || 0}/7`, 'rage');
      }
    }

    if (fighter.id === 'CHING') add(`船艦 ${fighter.ships || 0}/20`, 'fleet');
    if (fighter.id === 'WONG' && (fighter.concentrationAvailable || 0) > 0) add(`可用專注 x${fighter.concentrationAvailable}`, 'focus');
    if (fighter.id === 'MILADY' && (fighter.plantedSchemes || []).length > 0) add(`已埋計謀 x${fighter.plantedSchemes.length}`, 'scheme');

    return chips;
  }

  function renderBuildPhase(drawnCards, currentFightDeck, onConfirm) {
    showScreen('screen-build');
    buildPhaseData.drawnCards = [...drawnCards];
    buildPhaseData.selectedCard = null;
    buildPhaseData.insertPos = currentFightDeck.length;
    buildPhaseData.returnOrder = [];
    buildPhaseData.fightDeck = [...currentFightDeck];
    buildPhaseData.onConfirm = onConfirm;
    renderBuildStatusPanels();
    renderDrawnCards();
    renderDeckInsertUI();
    updateBuildConfirmBtn();
  }

  function renderDrawnCards() {
    const container = document.getElementById('drawn-cards-container');
    if (!container) return;
    container.innerHTML = '';
    buildPhaseData.drawnCards.forEach(cardId => {
      const card = GAME_DATA.CARDS[cardId];
      const fighter = GAME_DATA.FIGHTERS[card?.owner];
      const isSelected = buildPhaseData.selectedCard === cardId;
      const el = document.createElement('div');
      el.className = 'build-card' + (isSelected ? ' selected' : '');
      el.dataset.cardId = cardId;
      el.innerHTML = `
        <div class="build-card-img">
          <img src="${card.imagePath}" alt="${card.name}" onerror="this.src='assets/牌背_鬥士能力牌.png'">
        </div>
        <div class="build-card-overlay">
          <span class="build-fighter-label" style="color:${fighter?.accentColor}">${fighter?.name}</span>
          <span class="build-card-name">${card.name}</span>
          <p class="build-card-desc">${card.description}</p>
          <button class="btn-select-build-card ${isSelected ? 'selected-btn' : ''}" data-id="${cardId}">
            ${isSelected ? '✅ 已選擇' : '選擇此牌'}
          </button>
        </div>`;
      container.appendChild(el);
    });
    container.querySelectorAll('.btn-select-build-card').forEach(btn => {
      btn.addEventListener('click', () => selectBuildCard(btn.dataset.id));
    });
  }

  function selectBuildCard(cardId) {
    buildPhaseData.selectedCard = cardId;
    buildPhaseData.returnOrder = buildPhaseData.drawnCards.filter(c => c !== cardId);
    renderDrawnCards();
    renderReturnOrder();
    renderDeckInsertUI();
    updateBuildConfirmBtn();
  }

  function renderReturnOrder() {
    const container = document.getElementById('return-order-container');
    if (!container) return;
    if (!buildPhaseData.selectedCard || buildPhaseData.returnOrder.length === 0) {
      container.innerHTML = '<p class="hint-text">先選擇一張牌</p>';
      return;
    }
    container.innerHTML = `
      <p class="hint-text">決定剩餘 2 張放回構築牌庫底部的順序（左=先放/在下）：</p>
      <div class="return-order-cards">
        ${buildPhaseData.returnOrder.map((cardId, i) => {
          const card = GAME_DATA.CARDS[cardId];
          return `<div class="return-card" data-idx="${i}">
            <span class="return-pos">${i === 0 ? '先放（底部）' : '後放（最底）'}</span>
            <img src="${card.imagePath}" alt="${card.name}" onerror="this.src='assets/牌背_鬥士能力牌.png'">
            <span>${card.name}</span>
          </div>`;
        }).join('')}
      </div>
      <button id="btn-swap-return" class="btn-secondary btn-sm">🔄 交換順序</button>`;
    document.getElementById('btn-swap-return')?.addEventListener('click', () => {
      buildPhaseData.returnOrder = [buildPhaseData.returnOrder[1], buildPhaseData.returnOrder[0]];
      renderReturnOrder();
    });
  }

  function renderDeckInsertUI() {
    const container = document.getElementById('deck-insert-container');
    if (!container) return;
    const deck = buildPhaseData.fightDeck;
    const selected = buildPhaseData.selectedCard;

    container.innerHTML = `
      <p class="hint-text">點擊「▼ 插入」選擇位置（原有順序不變）：</p>
      <div class="deck-sequence">
        ${renderInsertSlot(0)}
        ${deck.map((cardId, i) => `
          ${renderDeckCardMiniItem(cardId, i)}
          ${renderInsertSlot(i + 1)}
        `).join('')}
      </div>
      ${selected ? `<p class="selected-hint">▶ 插入位置：${buildPhaseData.insertPos}（${buildPhaseData.insertPos === 0 ? '最前' : buildPhaseData.insertPos === deck.length ? '最後' : `第 ${buildPhaseData.insertPos+1} 張前`}）</p>` : ''}`;

    container.querySelectorAll('.insert-slot').forEach(slot => {
      slot.addEventListener('click', () => {
        buildPhaseData.insertPos = parseInt(slot.dataset.pos);
        renderDeckInsertUI();
        updateBuildConfirmBtn();
      });
    });
  }

  function renderInsertSlot(pos) {
    const isActive = buildPhaseData.insertPos === pos && buildPhaseData.selectedCard;
    const sel = buildPhaseData.selectedCard;
    return `<div class="insert-slot ${isActive ? 'active-slot' : ''}" data-pos="${pos}">
      ${sel ? `<div class="insert-arrow-label">▼ 插入</div>` : ''}
      ${isActive && sel ? `<div class="insert-preview-mini">
        <img src="${GAME_DATA.CARDS[sel]?.imagePath}" alt="" onerror="this.style.display='none'">
        <span>${GAME_DATA.CARDS[sel]?.name}</span>
      </div>` : ''}
    </div>`;
  }

  function renderDeckCardMiniItem(cardId, index) {
      const card = GAME_DATA.CARDS[cardId];
      const fighter = GAME_DATA.FIGHTERS[card?.owner];
      
      const state = GameEngine.getState();
      let isFlipped = false;
      if (state && state.player) {
        const pFey = state.player.fighters.find(f => f.id === 'FEY');
        if (pFey && pFey.feyCardsFlipped && pFey.feyCardsFlipped.includes(cardId)) {
          isFlipped = true;
        }
      }

      return `<div class="deck-insert-card-item">
        <div class="deck-insert-num">${index + 1}</div>
        <div class="deck-insert-img ${isFlipped ? 'rotated-180' : ''}" style="border-color:${fighter?.color || '#444'}">
        <img src="${card?.imagePath}" alt="${card?.name}" onerror="this.src='assets/牌背_鬥士能力牌.png'">
      </div>
      <div class="deck-insert-info">
        <span style="color:${fighter?.accentColor}">${fighter?.name}</span>
        <span class="card-title-lg">${card?.name}</span>
        <p class="card-desc-mini">${card?.description}</p>
      </div>
    </div>`;
  }

  function updateBuildConfirmBtn() {
    const btn = document.getElementById('btn-confirm-build');
    if (btn) btn.disabled = !buildPhaseData.selectedCard;
  }

  function confirmBuild() {
    if (!buildPhaseData.selectedCard) return;
    if (buildPhaseData.onConfirm) {
      buildPhaseData.onConfirm({
        chosenCard: buildPhaseData.selectedCard,
        insertPos: buildPhaseData.insertPos,
        returnCards: buildPhaseData.returnOrder.length > 0
          ? buildPhaseData.returnOrder
          : buildPhaseData.drawnCards.filter(c => c !== buildPhaseData.selectedCard),
      });
    }
  }

  /* ── 結算畫面 ────────────────────────────────────────────────── */
  function renderResult(winner, reason, playerFighters, cpuFighters) {
    showScreen('screen-result');
    const titleEl = document.getElementById('result-title');
    const reasonEl = document.getElementById('result-reason');
    const emojiEl = document.getElementById('result-emoji');
    if (winner === 'PLAYER') {
      titleEl.textContent = '🏆 玩家獲勝！'; titleEl.className = 'result-title win'; emojiEl.textContent = '🎉';
    } else if (winner === 'CPU') {
      titleEl.textContent = '💀 電腦獲勝！'; titleEl.className = 'result-title lose'; emojiEl.textContent = '😭';
    } else {
      titleEl.textContent = '🤝 平局！'; titleEl.className = 'result-title draw'; emojiEl.textContent = '⚖️';
    }
    reasonEl.textContent = reason;
    const statusEl = document.getElementById('result-fighter-status');
    if (statusEl) {
      const renderFs = (fighters, label) => `
        <div class="result-team"><h4>${label}</h4>
          ${fighters.map(f => `<div class="result-fighter ${f.isKO ? 'ko' : ''}">
            <span>${f.shortName}</span>
            <span class="res-hp">❤️ ${f.hp}/${f.maxHp}</span>
            <span class="res-power">⚡ ${f.power}</span>
            ${f.isKO ? '<span class="ko-tag">KO</span>' : ''}
          </div>`).join('')}
        </div>`;
      statusEl.innerHTML = renderFs(playerFighters, '玩家隊伍') + renderFs(cpuFighters, '電腦隊伍');
    }
  }

  /* ── Toast / Loading ─────────────────────────────────────────── */
  function showToast(msg, type = 'info') {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = msg;
    toast.className = `toast toast-${type} visible`;
    setTimeout(() => toast.classList.remove('visible'), 3000);
  }
  function showLoading(msg = '處理中…') {
    const el = document.getElementById('loading-overlay');
    if (el) { el.querySelector('.loading-text').textContent = msg; el.classList.add('visible'); }
  }
  function hideLoading() {
    const el = document.getElementById('loading-overlay');
    if (el) el.classList.remove('visible');
  }

  /* ── 公開 API ──────────────────────────────────────────────────── */

  function showFeyRespawnModal(side, callback) {
    const overlay = document.createElement('div');
    overlay.className = 'modal-overlay visible';
    overlay.style.zIndex = '9999';

    const modal = document.createElement('div');
    modal.className = 'modal-content';
    modal.innerHTML = `<h2>妖精族倒下！請選擇替補角色</h2>
                       <div id="fey-respawn-options" style="display:flex; justify-content:center; gap:20px; margin:20px 0;"></div>`;
    
    const optionsContainer = modal.querySelector('#fey-respawn-options');
    const available = GameEngine.getAvailableFeyCharacters(side);
    
    available.forEach(char => {
      const btn = document.createElement('button');
      btn.className = 'btn';
      btn.textContent = `${char.name} (HP: ${char.hp})`;
      btn.onclick = () => {
        GameEngine.respawnFeyCharacter(side, char.index);
        document.body.removeChild(overlay);
        if(callback) callback();
      };
      optionsContainer.appendChild(btn);
    });

    overlay.appendChild(modal);
    document.body.appendChild(overlay);
  }

  return {
    showFeyRespawnModal,
    showScreen, renderMenu, renderCharSelect, getSelectedFighters,
    renderDeckOrder, swapDeckOrder, getDeckOrder,
    renderGameScreen, updateGameScreen,
    showTurnCards, hideTurnCards, showFightDeckState,
    updateBattleLog, renderBuildPhase, confirmBuild, renderResult,
    showToast, showLoading, hideLoading,
  };
})();
