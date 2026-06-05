import re

with open('js/main.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the resolveTurn function body
old_logic = """  function resolveTurn() {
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
  }"""

new_logic = """  function resolveTurn() {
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

content = content.replace(old_logic, new_logic)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("main.js updated with global try catch.")
