import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_funcs = """  function playStrengthChangeVisualEffect({ board, text, isUp }) {"""

replacement_funcs = """  function playAflameVisualEffect({ board }) {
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

  function playActionAuraVisualEffect({ board }) {
    board.classList.remove('fighter-board-action-aura');
    void board.offsetWidth;
    board.classList.add('fighter-board-action-aura');
  }

  function playStrengthChangeVisualEffect({ board, text, isUp }) {"""

content = content.replace(target_funcs, replacement_funcs)

target_logic = """    wrap.setAttribute('data-prev-power', fighter.power);
    // ------------------------------------"""

replacement_logic = """    wrap.setAttribute('data-prev-power', fighter.power);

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
    // ------------------------------------"""

content = content.replace(target_logic, replacement_logic)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Replaced JS successfully")
