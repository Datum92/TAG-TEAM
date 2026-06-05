
with open('js/main.js', 'r', encoding='utf-8') as f:
    content = f.read()

import re
old_start = '''  function startGame(deckOrder) {
    const state = GameEngine.initGame(playerFighters, cpuFighters, difficulty);'''

new_start = '''  function startGame(deckOrder) {
    try {
      const state = GameEngine.initGame(playerFighters, cpuFighters, difficulty);'''

content = content.replace(old_start, new_start)

old_end = '''    GameUI.showToast('戰鬥開始！請抽牌', 'info');
    enterWaitForDraw();
  }'''

new_end = '''    GameUI.showToast('戰鬥開始！請抽牌', 'info');
    enterWaitForDraw();
    } catch(e) {
      alert('Error in startGame: ' + e.message + '\\n' + e.stack);
    }
  }'''

content = content.replace(old_end, new_end)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(content)

