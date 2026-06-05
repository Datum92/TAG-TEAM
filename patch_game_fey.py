import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add FLIP_SERPENT to applyCustomTokens
pattern1 = re.compile(r"""        if \(e\.type === 'GOLEM_PROTECT'\) \{
          active\.hasGolemPresence = false;
          if \(partner\) partner\.hasGolemPresence = true;
          log\(`🛡️ \$\{active\.shortName\} 將魔像守護標記交給了 \$\{partner \? partner\.shortName : '夥伴'\}！`, 'special'\);
        \}""")

new_logic1 = """        if (e.type === 'GOLEM_PROTECT') {
          active.hasGolemPresence = false;
          if (partner) partner.hasGolemPresence = true;
          log(`🛡️ ${active.shortName} 將魔像守護標記交給了 ${partner ? partner.shortName : '夥伴'}！`, 'special');
        }
        if (e.type === 'FLIP_SERPENT') {
          active.serpentVisible = active.serpentVisible === 'BLACK' ? 'WHITE' : 'BLACK';
          log(`🐍 ${active.shortName} 翻轉雙蛇標記，現在顯示為：${active.serpentVisible === 'BLACK' ? '黑蛇' : '白蛇'}`, 'special');
        }"""
content = pattern1.sub(new_logic1, content)

# 2. Add GameEngine.respawnFeyCharacter function at the end of gameEngine.js
new_func = """
  function respawnFeyCharacter(side, charIndex) {
    const s = side === 'PLAYER' ? state.player : state.cpu;
    const fey = s.fighters.find(f => f.id === 'FEY');
    if (fey) {
      // Sync old HP
      fey.feyHpTracks[fey.feyActiveCharacter] = 0; // It was KO'd
      fey.feyActiveCharacter = charIndex;
      fey.hp = fey.feyHpTracks[charIndex];
      fey.isKO = false;
      const names = ['Redcap', 'Leshi', 'Green Man'];
      log(`🧚 ${side === 'PLAYER' ? '玩家' : 'CPU'} 妖精族上場新角色：${names[charIndex]}！`, 'special');
    }
  }

  return {
    initGame,
    getState,
    resolveTurn,
    endFightPhase,
    setGameOver,
    setPlayerDeckOrder,
    respawnFeyCharacter
  };
})();"""

content = re.sub(r"""  return \{
    initGame,
    getState,
    resolveTurn,
    endFightPhase,
    setGameOver,
    setPlayerDeckOrder
  \};
\}\)\(\);""", new_func, content)

# 3. Add getAvailableFeyCharacters to help UI
new_func2 = """
  function getAvailableFeyCharacters(side) {
    const s = side === 'PLAYER' ? state.player : state.cpu;
    if (!s) return [];
    const fey = s.fighters.find(f => f.id === 'FEY');
    if (!fey) return [];
    fey.feyHpTracks[fey.feyActiveCharacter] = fey.hp; // sync
    let available = [];
    if (fey.feyHpTracks[0] > 0) available.push({ index: 0, name: 'Redcap', hp: fey.feyHpTracks[0] });
    if (fey.feyHpTracks[1] > 0) available.push({ index: 1, name: 'Leshi', hp: fey.feyHpTracks[1] });
    if (fey.feyHpTracks[2] > 0) available.push({ index: 2, name: 'Green Man', hp: fey.feyHpTracks[2] });
    return available;
  }

  return {
    initGame,
    getState,
    resolveTurn,
    endFightPhase,
    setGameOver,
    setPlayerDeckOrder,
    respawnFeyCharacter,"""

content = re.sub(r"""  return \{
    initGame,
    getState,
    resolveTurn,
    endFightPhase,
    setGameOver,
    setPlayerDeckOrder,
    respawnFeyCharacter,""", new_func2, content)

# Export the function
content = content.replace("respawnFeyCharacter", "respawnFeyCharacter,\n    getAvailableFeyCharacters")

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("gameEngine.js updated for mid-game Fey Folk")
