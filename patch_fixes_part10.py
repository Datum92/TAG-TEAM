import re

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Modify checkKO to exclude FEY from AnyKO checks
    old_p_any_ko = """    const pAnyKO = state.player.fighters.some(f => f.hp <= 0);
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0);"""
    
    new_p_any_ko = """    const pAnyKO = state.player.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0 && f.id !== 'FEY');"""
    
    content = content.replace(old_p_any_ko, new_p_any_ko)

    # 2. Add the start-of-turn KO check inside doResolveTurn()
    # Let's find the start of doResolveTurn()
    old_resolve_start = """  function doResolveTurn() {
    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];"""
    
    new_resolve_start = """  function doResolveTurn() {
    // FEY LOSS CHECK AT THE START OF THE TURN
    const pFey = state.player.fighters.find(f => f.id === 'FEY');
    const cFey = state.cpu.fighters.find(f => f.id === 'FEY');
    const pFeyLost = pFey && pFey.feyHpTracks.every(hp => hp <= 0);
    const cFeyLost = cFey && cFey.feyHpTracks.every(hp => hp <= 0);

    if (pFeyLost || cFeyLost) {
      if (pFeyLost && cFeyLost) return { done: true, ko: true, result: { winner: 'DRAW', reason: '雙方妖精族的精魂耗盡！' } };
      if (pFeyLost) return { done: true, ko: true, result: { winner: 'CPU', reason: '玩家的妖精族精魂耗盡！' } };
      if (cFeyLost) return { done: true, ko: true, result: { winner: 'PLAYER', reason: '電腦的妖精族精魂耗盡！' } };
    }

    const pCardId = state.player.fightDeck[state.turn];
    const cCardId = state.cpu.fightDeck[state.turn];"""
    
    content = content.replace(old_resolve_start, new_resolve_start)

    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched gameEngine.js with start-of-turn Fey KO check")

patch_game_engine()
