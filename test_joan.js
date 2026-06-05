const fs = require('fs');

const gameData = fs.readFileSync('js/gameData.js', 'utf8');
const gameEngine = fs.readFileSync('js/gameEngine.js', 'utf8');

const script = `
  const GAME_DATA = (function() {
    let exports = {};
    ${gameData.replace('const GAME_DATA =', 'return')}
  })();
  
  const GameEngine = (function() {
    let exports = {};
    ${gameEngine.replace('window.GameEngine = {', 'return {')}
  })();
  
  const state = GameEngine.createInitialState('JOAN', 'BODVAR', 'CHING', 'WONG');
  console.log('Initial Joan power:', state.player.fighters[0].power);
  console.log('Initial Joan dv:', state.player.fighters[0].divineVoicePosition);
  
  // Player plays JOAN-01
  GameEngine.playCards('JOAN-01', 'CHING-06');
  
  console.log('After Turn Joan power:', state.player.fighters[0].power);
  console.log('After Turn Joan dv:', state.player.fighters[0].divineVoicePosition);
`;

fs.writeFileSync('test_joan.js', script);
console.log('Test script written.');
