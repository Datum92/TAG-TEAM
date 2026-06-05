import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "let pCardToResolve = pCard;"
replacement = """if (!pCard) pCard = { name: '無動作', owner: state.player.fighters[0].id, effects: [] };
    if (!cCard) cCard = { name: '無動作', owner: state.cpu.fighters[0].id, effects: [] };
    
    let pCardToResolve = pCard;"""

content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Added safeguards for missing cards.")
