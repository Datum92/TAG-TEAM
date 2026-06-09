import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_logic = """  function playHealVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');"""

replacement_logic = """  function applyScatter(el) {
    const offsetX = Math.floor(Math.random() * 40 - 20);
    const offsetY = Math.floor(Math.random() * 40 - 20);
    el.style.marginLeft = `${offsetX}px`;
    el.style.marginTop = `${offsetY}px`;
  }

  function playHealVisualEffect({ board, text }) {
    board.classList.remove('fighter-board-heal', 'fighter-board-heal-glow');"""

if target_logic in content:
    content = content.replace(target_logic, replacement_logic)
    print("Replaced scatter helper successfully")
else:
    print("Could not find target_logic")

# Add applyScatter to existing functions
for func_name in ['playHealVisualEffect', 'playAttackDamageVisualEffect', 'playDirectDamageVisualEffect', 'playPoisonDamageVisualEffect', 'playStrengthChangeVisualEffect']:
    target = f"board.appendChild(el);"
    if target in content.split(f"function {func_name}")[1].split("}")[0]:
        content = content.replace(
            f"function {func_name}" + content.split(f"function {func_name}")[1].split(target)[0] + target,
            f"function {func_name}" + content.split(f"function {func_name}")[1].split(target)[0] + f"applyScatter(el);\n    {target}"
        )

# Add 5 new effects
target_new_effects = """  function playAflameVisualEffect({ board }) {"""
replacement_new_effects = """  function playRageVisualEffect({ board, level }) {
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
    el.innerHTML = `✝️ 神諭 ${pos}`;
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

  function playAflameVisualEffect({ board }) {"""

if target_new_effects in content:
    content = content.replace(target_new_effects, replacement_new_effects)
    print("Replaced new effects successfully")
else:
    print("Could not find target_new_effects")

# Hook into renderFighterBoardUI
target_hooks = """    wrap.classList.toggle('ko', fighter.isKO);"""
replacement_hooks = """    // --- Specific Character Effects ---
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
      playShipsVisualEffect({ board: wrap, count: fighter.ships });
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

    wrap.classList.toggle('ko', fighter.isKO);"""

if target_hooks in content:
    content = content.replace(target_hooks, replacement_hooks)
    print("Replaced hooks successfully")
else:
    print("Could not find target_hooks")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved js/gameUI.js")
