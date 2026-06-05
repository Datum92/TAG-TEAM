import sys

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    data = f.read(1000)

print(data.encode('cp950', errors='replace').decode('cp950'))
