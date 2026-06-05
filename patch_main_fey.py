import re

with open('js/main.js', 'r', encoding='utf-8') as f:
    content = f.read()

old_logic = """  function resolveTurn() {
    try {
      if (!turnReady) return;
      turnReady = false;

      const result = GameEngine.resolveTurn();
      GameUI.updateGameScreen();
      GameUI.updateBattleLog(GameEngine.getState().battleLog);
      refreshDeckDisplay(false);

      const resolveBtn = document.getElementById('btn-resolve-turn');
      if (resolveBtn) { resolveBtn.disabled = true; resolveBtn.textContent = '等待翻牌'; }

      if (result.done) {
        if (result.ko && result.result) {
          const r = result.result;
          setTimeout(() => {
            const state = GameEngine.getState();
            GameEngine.setGameOver(r.winner, r.reason);
            GameUI.renderResult(r.winner, r.reason, state.player.fighters, state.cpu.fighters);
          }, 1200);
        } else if (result.result) {
          const r = result.result;
          setTimeout(() => {
            const state = GameEngine.getState();
            GameEngine.setGameOver(r.winner, r.reason);
            GameUI.renderResult(r.winner, r.reason, state.player.fighters, state.cpu.fighters);
          }, 1200);
        }
      } else {
        if (result.ko) {
          setTimeout(prepareBuildPhaseTransition, 1200);
        } else {
          waitingForPlayerDraw = true;
        }
      }
    } catch (e) {
      alert("發動戰鬥發生錯誤: " + e.message + "\\n" + e.stack);
      console.error(e);
      // reset to allow clicking again
      turnReady = true; 
    }
  }"""

new_logic = """  window.confirmFeyRespawn = function(charIndex) {
    document.getElementById('modal-fey-respawn').classList.add('hidden');
    GameEngine.respawnFeyCharacter('PLAYER', charIndex);
    GameUI.updateGameScreen();
    // 繼續原本回合結束流程
    if (window._feyResultCached && window._feyResultCached.done) {
      // should not happen normally for feyRespawn
      setTimeout(prepareBuildPhaseTransition, 1000);
    } else {
      setTimeout(() => enterWaitForDraw(), 800);
    }
  };

  function resolveTurn() {
    try {
      if (!turnReady) return;
      turnReady = false;

      const result = GameEngine.resolveTurn();
      GameUI.updateGameScreen();
      GameUI.updateBattleLog(GameEngine.getState().battleLog);
      refreshDeckDisplay(false);

      const resolveBtn = document.getElementById('btn-resolve-turn');
      if (resolveBtn) { resolveBtn.disabled = true; resolveBtn.textContent = '等待翻牌'; }

      if (result.feyRespawn) {
        if (result.feyRespawn === 'CPU' || result.feyRespawn === 'BOTH') {
          const available = GameEngine.getAvailableFeyCharacters('CPU');
          if (available.length > 0) {
            const rand = available[Math.floor(Math.random() * available.length)];
            GameEngine.respawnFeyCharacter('CPU', rand.index);
            GameUI.updateGameScreen();
          }
        }
        if (result.feyRespawn === 'PLAYER' || result.feyRespawn === 'BOTH') {
          const available = GameEngine.getAvailableFeyCharacters('PLAYER');
          if (available.length > 0) {
            window._feyResultCached = result;
            const container = document.getElementById('fey-respawn-options');
            container.innerHTML = '';
            available.forEach(char => {
              const btn = document.createElement('button');
              btn.className = 'btn-secondary';
              btn.textContent = `${char.name} (${char.hp} HP)`;
              btn.onclick = () => window.confirmFeyRespawn(char.index);
              container.appendChild(btn);
            });
            document.getElementById('modal-fey-respawn').classList.remove('hidden');
            return; // 等待玩家選擇
          }
        }
        // 若只有 CPU 需要換人，則換完後繼續
      }

      if (result.done) {
        if (result.ko && result.result) {
          const r = result.result;
          setTimeout(() => {
            const state = GameEngine.getState();
            GameEngine.setGameOver(r.winner, r.reason);
            GameUI.renderResult(r.winner, r.reason, state.player.fighters, state.cpu.fighters);
          }, 1200);
        } else if (result.result) {
          const r = result.result;
          setTimeout(() => {
            const state = GameEngine.getState();
            GameEngine.setGameOver(r.winner, r.reason);
            GameUI.renderResult(r.winner, r.reason, state.player.fighters, state.cpu.fighters);
          }, 1200);
        } else {
          setTimeout(prepareBuildPhaseTransition, 1200);
        }
      } else {
        if (result.ko) {
          setTimeout(prepareBuildPhaseTransition, 1200);
        } else {
          setTimeout(() => enterWaitForDraw(), 800);
        }
      }
    } catch (e) {
      alert("發動戰鬥發生錯誤: " + e.message + "\\n" + e.stack);
      console.error(e);
      turnReady = true; 
    }
  }"""

content = content.replace(old_logic, new_logic)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("main.js updated with Fey Folk mid-game logic.")
