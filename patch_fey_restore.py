import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "  return {"

replacement = """  function getAvailableFeyCharacters(side) {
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
    fey.maxHp = fey.hp; // Update maxHp to the new spirit's max
    
    fey.feySpirits = (fey.feySpirits || 0) + 1;
    if (fey.feySpirits > 4) fey.feySpirits = 4;
    
    fey.isKO = false; // Add this to prevent KO stuck
    
    log(`🧚 ${fey.shortName} 的精靈型態轉換為 ${names[index]}！精魂數量增加至 ${fey.feySpirits}/4`, 'special');
    
    const partner = sideState.fighters.find(f => f.id !== 'FEY');
    applyFeyPowerBonus(fey, partner, '精靈型態轉換');
  }

  return {"""

content = content.replace(target, replacement)

api_target = """    getState,
    checkKO,
  };"""
api_replacement = """    getState,
    checkKO,
    getAvailableFeyCharacters,
    respawnFeyCharacter,
  };"""
content = content.replace(api_target, api_replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Restored fey functions to gameEngine.js")
