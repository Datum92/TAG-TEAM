import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """      let pRepeat = false;
      let cRepeat = false;
      if (state.player.fighters.some(f => f.golemReanimationActive)) {
        const g = state.player.fighters.find(f => f.golemReanimationActive);
        if (pCard.owner === 'GOLEM') {
          pRepeat = true;
          g.golemReanimationActive = false;
        }
      }
      if (state.cpu.fighters.some(f => f.golemReanimationActive)) {
        const g = state.cpu.fighters.find(f => f.golemReanimationActive);
        if (cCard.owner === 'GOLEM') {
          cRepeat = true;
          g.golemReanimationActive = false;
        }
      }"""

replacement = """      let pRepeat = false;
      let cRepeat = false;
      if (state.player.fighters.some(f => f.golemReanimationActive)) {
        const g = state.player.fighters.find(f => f.golemReanimationActive);
        // 原本有限制 pCard.owner === 'GOLEM'，但根據玩家反饋，應該是「我方的下一張卡」都算
        // 只要有卡牌打出且不是「無動作」
        if (pCard && pCard.name !== '無動作') {
          pRepeat = true;
          g.golemReanimationActive = false;
        }
      }
      if (state.cpu.fighters.some(f => f.golemReanimationActive)) {
        const g = state.cpu.fighters.find(f => f.golemReanimationActive);
        if (cCard && cCard.name !== '無動作') {
          cRepeat = true;
          g.golemReanimationActive = false;
        }
      }"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched Reanimation to trigger on the team's next card, regardless of owner.")
