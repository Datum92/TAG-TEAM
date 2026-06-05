
const fs = require('fs');
eval(fs.readFileSync('js/gameData.js', 'utf8'));
eval(fs.readFileSync('js/gameEngine.js', 'utf8'));

GameEngine.startGame('WONG', 'CHING', 'CHING', 'WONG');
const state = GameEngine.getState();
state.cpu.fighters[0].hasConcentrationToken = true;

// Mock addLogEntry
global.window = {
  addLogEntry: (msg, type) => console.log('[' + type + '] ' + msg)
};

// Play WONG-01 vs CHING-03 (which has no block)
state.player.fightDeck = ['WONG-01'];
state.cpu.fightDeck = ['CHING-03'];

GameEngine.playTurn('WONG-01', 'CHING-03');
console.log('CPU HP:', state.cpu.fighters[0].hp);

