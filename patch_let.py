import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("const pCard = GAME_DATA.CARDS[pCardId];", "let pCard = GAME_DATA.CARDS[pCardId];")
content = content.replace("const cCard = GAME_DATA.CARDS[cCardId];", "let cCard = GAME_DATA.CARDS[cCardId];")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Changed const to let for pCard and cCard.")
