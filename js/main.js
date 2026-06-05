'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — MAIN APPLICATION  (v2 — 手動翻牌模式)
// ═══════════════════════════════════════════════════════════════════

const App = (() => {

  let difficulty = 'NORMAL';
  let playerFighters = [];
  let cpuFighters = [];

  // 手動翻牌狀態
  let waitingForPlayerDraw = false; // 等玩家點擊翻牌
  let turnReady = false;            // 玩家已翻牌，等待結算
  let waitingForBuildPhase = false; // 等待進入構築階段

  /* ── 初始化 ────────────────────────────────────────────────── */
  function init() {
    setupListeners();
    GameUI.renderMenu();
  }

  /* ── 事件監聽 ───────────────────────────────────────────────── */
  function setupListeners() {
    // 難度
    document.querySelectorAll('.btn-difficulty').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.btn-difficulty').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        difficulty = btn.dataset.difficulty;
      });
    });

    // 主選單
    document.getElementById('btn-start-game')?.addEventListener('click', () => GameUI.renderCharSelect());
    document.getElementById('btn-start-random')?.addEventListener('click', () => {
      const all = GAME_DATA.shuffle(Object.keys(GAME_DATA.FIGHTERS));
      playerFighters = [all[0], all[1]];
      cpuFighters = [all[2], all[3]];
      goToDeckOrder();
    });
    document.getElementById('btn-recommended')?.addEventListener('click', () => {
      playerFighters = [...GAME_DATA.RECOMMENDED_SETUP.player];
      cpuFighters = [...GAME_DATA.RECOMMENDED_SETUP.cpu];
      goToDeckOrder();
    });

    // 全域點擊代理
    document.addEventListener('click', e => {
      const id = e.target.id;
      if (id === 'btn-confirm-chars') confirmCharSelect();
      if (id === 'btn-swap-order') GameUI.swapDeckOrder();
      if (id === 'btn-confirm-deck-order') confirmDeckOrder();
      if (e.target.closest('#btn-resolve-turn')) {
        if (waitingForBuildPhase) {
          waitingForBuildPhase = false;
          startBuildPhase();
        } else {
          try { resolveTurn(); } catch(e) { alert("Error: " + e.message + "\n" + e.stack); }
        }
      }
      if (id === 'btn-confirm-build') GameUI.confirmBuild();
      if (id === 'btn-restart') restartGame();
    });
  }

  /* ── 選角 ───────────────────────────────────────────────────── */
  function confirmCharSelect() {
    const sel = GameUI.getSelectedFighters();
    if (sel.length < 4) { GameUI.showToast('請選滿 4 名鬥士！', 'warn'); return; }
    playerFighters = [sel[0], sel[1]];
    cpuFighters = [sel[2], sel[3]];
    goToDeckOrder();
  }

  /* ── 牌序 ───────────────────────────────────────────────────── */
  function goToDeckOrder() {
    const startCards = playerFighters.map(id => GAME_DATA.FIGHTERS[id].startingCard);
    GameUI.renderDeckOrder(playerFighters, startCards);
  }

  function confirmDeckOrder() {
    startGame(GameUI.getDeckOrder());
  }

  /* ── 開始遊戲 ───────────────────────────────────────────────── */
  let pendingDeckOrder = null;
  function startGame(deckOrder) {
    pendingDeckOrder = deckOrder;
    if (playerFighters.includes('FEY')) {
      document.getElementById('modal-fey-select').classList.remove('hidden');
    } else {
      executeStartGame(-1); // -1 means no player FEY or handled by default
    }
  }

  window.confirmFeySelect = function(charIndex) {
    document.getElementById('modal-fey-select').classList.add('hidden');
    executeStartGame(charIndex);
  };

  function executeStartGame(feyCharIndex) {
    try {
      const state = GameEngine.initGame(playerFighters, cpuFighters, difficulty, feyCharIndex);
      GameEngine.setPlayerDeckOrder(pendingDeckOrder);
      GameUI.renderGameScreen();
      refreshDeckDisplay();
      GameUI.showToast('戰鬥開始！請翻牌', 'info');
      enterWaitForDraw();
    } catch(e) {
      alert('Error in startGame: ' + e.message + '\n' + e.stack);
      console.error(e);
    }
  }

  /* ── 等待玩家翻牌 ────────────────────────────────────────────── */
  function enterWaitForDraw() {
    const state = GameEngine.getState();
    if (!state || state.phase !== 'FIGHT') return;

    const p = state.player;
    if (p.deckIndex >= p.fightDeck.length) {
      // 玩家牌庫已空
      prepareBuildPhaseTransition();
      return;
    }

    waitingForPlayerDraw = true;
    turnReady = false;

    // 更新翻牌按鈕狀態
    const resolveBtn = document.getElementById('btn-resolve-turn');
    if (resolveBtn) {
      resolveBtn.disabled = true;
      resolveBtn.textContent = '等待翻牌…';
    }

    // 更新牌庫顯示（可點擊）
    refreshDeckDisplay(true);

    // 顯示提示
    const hint = document.getElementById('battle-hint');
    if (hint) hint.textContent = '👆 點擊你的牌庫翻牌，開始這一輪！';
  }

  /* ── 玩家點擊牌庫（翻牌觸發） ────────────────────────────────── */
  function onPlayerDraw() {
    if (!waitingForPlayerDraw) return;
    waitingForPlayerDraw = false;
    turnReady = true;

    const state = GameEngine.getState();
    const p = state.player;
    const c = state.cpu;

    // 預覽本輪將出的牌（不推進 deckIndex，只顯示）
    const playerCardId = p.fightDeck[p.deckIndex];
    const cpuCardId = c.fightDeck[c.deckIndex];

    // 顯示雙方翻出的牌（帶翻轉動畫）
    GameUI.showTurnCards(playerCardId, cpuCardId);
    
    // 更新畫面狀態，確保翻轉等特殊UI標籤被套用或移除
    GameUI.updateGameScreen();

    // 啟用結算按鈕
    const resolveBtn = document.getElementById('btn-resolve-turn');
    if (resolveBtn) {
      resolveBtn.disabled = false;
      resolveBtn.textContent = '⚔️ 發動戰鬥！';
    }

    // 更新牌庫視覺
    refreshDeckDisplay(false);

    const hint = document.getElementById('battle-hint');
    if (hint) hint.textContent = '✅ 牌已翻開！點擊「發動戰鬥！」結算效果。';
  }

  /* ── 結算本輪 ───────────────────────────────────────────────── */
  function resolveTurn() {
    if (!turnReady) return;
    turnReady = false;

    const result = GameEngine.resolveTurn();
    GameUI.updateGameScreen();
    GameUI.updateBattleLog(GameEngine.getState().battleLog);
    refreshDeckDisplay(false);

    const resolveBtn = document.getElementById('btn-resolve-turn');
    if (resolveBtn) { resolveBtn.disabled = true; resolveBtn.textContent = '等待翻牌…'; }

    if (result.feyRespawn) {
      if (result.feyRespawn === 'CPU') {
        const available = GameEngine.getAvailableFeyCharacters('CPU');
        if (available.length > 0) {
          GameEngine.respawnFeyCharacter('CPU', available[0].index);
          GameUI.updateGameScreen();
          GameUI.updateBattleLog(GameEngine.getState().battleLog);
        }
        if (result.done) {
          setTimeout(() => prepareBuildPhaseTransition(), 1000);
        } else {
          setTimeout(() => enterWaitForDraw(), 800);
        }
      } else {
        GameUI.showFeyRespawnModal('PLAYER', () => {
          GameUI.updateGameScreen();
          GameUI.updateBattleLog(GameEngine.getState().battleLog);
          if (result.done) {
            setTimeout(() => prepareBuildPhaseTransition(), 1000);
          } else {
            setTimeout(() => enterWaitForDraw(), 800);
          }
        });
      }
      return;
    }

    if (result.done) {
      if (result.ko && result.result) {
        const r = result.result;
        setTimeout(() => {
          const state = GameEngine.getState();
          GameEngine.setGameOver(r.winner, r.reason);
          GameUI.renderResult(r.winner, r.reason, state.player.fighters, state.cpu.fighters);
        }, 1200);
      } else {
        setTimeout(() => prepareBuildPhaseTransition(), 1000);
      }
    } else {
      // 繼續下一輪
      setTimeout(() => enterWaitForDraw(), 800);
    }
  }

  /* ── 戰鬥階段結束 ────────────────────────────────────────────── */
  function prepareBuildPhaseTransition() {
    GameEngine.endFightPhase();
    GameUI.updateGameScreen();
    
    waitingForBuildPhase = true;
    const resolveBtn = document.getElementById('btn-resolve-turn');
    if (resolveBtn) {
      resolveBtn.disabled = false;
      resolveBtn.textContent = '🛠️ 進入構築階段';
    }
    
    const hint = document.getElementById('battle-hint');
    if (hint) hint.textContent = '回合戰鬥結束！點擊上方按鈕進入構築階段。';
    GameUI.showToast('戰鬥結束！準備進入構築階段', 'info');
  }

  /* ── 構築階段 ───────────────────────────────────────────────── */
  function startBuildPhase() {
    const state = GameEngine.getState();
    if (!state) return;
    if (state.winner === 'DRAW') {
      GameUI.renderResult('DRAW', '構築牌庫耗盡（平局）', state.player.fighters, state.cpu.fighters);
      return;
    }

    // CPU 自動構築
    const cpuDrawn = GameEngine.drawBuildCards('CPU');
    if (cpuDrawn.length > 0) {
      const cpuDecision = AIEngine.decideBuildPhase(cpuDrawn, state.cpu, state.player, difficulty);
      GameEngine.insertCardIntoFightDeck('CPU', cpuDecision.chosenCard, cpuDecision.insertPos, cpuDecision.returnCards);
    }

    // 玩家構築
    const playerDrawn = GameEngine.drawBuildCards('PLAYER');
    if (playerDrawn.length < 3) {
      afterBuildPhase();
      return;
    }

    GameUI.renderBuildPhase(playerDrawn, state.player.fightDeck, (decision) => {
      GameEngine.insertCardIntoFightDeck('PLAYER', decision.chosenCard, decision.insertPos, decision.returnCards);
      afterBuildPhase();
    });
  }

  function afterBuildPhase() {
    GameEngine.startFightPhase();
    GameUI.renderGameScreen();
    refreshDeckDisplay();
    const state = GameEngine.getState();
    GameUI.showToast(`第 ${state.round} 回合開始！點擊你的牌庫翻牌`, 'info');
    GameUI.hideTurnCards();
    enterWaitForDraw();
  }

  /* ── 更新牌庫視覺 ────────────────────────────────────────────── */
  function refreshDeckDisplay(isClickable = false) {
    const state = GameEngine.getState();
    if (!state) return;
    const pDeck = state.player.fightDeck.slice(state.player.deckIndex);
    const cDeck = state.cpu.fightDeck.slice(state.cpu.deckIndex);
    GameUI.showFightDeckState(
      pDeck, cDeck,
      isClickable ? onPlayerDraw : null
    );
  }

  /* ── 重新開始 ─────────────────────────────────────────────────── */
  function restartGame() {
    waitingForPlayerDraw = false;
    turnReady = false;
    waitingForBuildPhase = false;
    playerFighters = [];
    cpuFighters = [];
    GameUI.renderMenu();
  }

  return { init };
})();

document.addEventListener('DOMContentLoaded', () => App.init());
