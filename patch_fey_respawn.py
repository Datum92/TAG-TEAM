import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """    const pAnyKO = state.player.fighters.some(f => f.hp <= 0);
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0);"""

replacement = """    // Fey Folk Respawn Check
    const pFey = state.player.fighters.find(f => f.id === 'FEY');
    const cFey = state.cpu.fighters.find(f => f.id === 'FEY');

    if (pFey && pFey.hp <= 0 && pFey.feyHpTracks.some(hp => hp > 0)) {
      return { done: state.turn >= state.player.fightDeck.length - 1, ko: false, feyRespawn: 'PLAYER' };
    }
    if (cFey && cFey.hp <= 0 && cFey.feyHpTracks.some(hp => hp > 0)) {
      return { done: state.turn >= state.player.fightDeck.length - 1, ko: false, feyRespawn: 'CPU' };
    }

    const pAnyKO = state.player.fighters.some(f => f.hp <= 0);
    const cAnyKO = state.cpu.fighters.some(f => f.hp <= 0);"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched feyRespawn logic.")
