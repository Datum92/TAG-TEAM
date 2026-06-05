import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """const active = sideState.fighters[0];
          const partner = sideState.fighters[1];"""
replacement = """const active = sideState.fighters.find(f => f.id === card.owner) || sideState.fighters[0];
          const partner = sideState.fighters.find(f => f.id !== card.owner) || sideState.fighters[1];"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched immediateReward target.")
