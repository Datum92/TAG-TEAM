import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "if (Math.random() > 0.5) state.cpu.fightDeck.reverse();"
replacement = """if (Math.random() > 0.5) state.cpu.fightDeck.reverse();
      
      [state.player, state.cpu].forEach(sideState => {
        const fey = sideState.fighters.find(f => f.id === 'FEY');
        if (fey) {
          const partner = sideState.fighters.find(f => f.id !== 'FEY');
          applyFeyPowerBonus(fey, partner, '遊戲開始！妖精族初始選擇角色');
        }
      });"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched initGame.")
