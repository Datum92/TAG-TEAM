import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "        isIncinerated: false,         // Shango 焚滅狀態"
replacement = """        isIncinerated: false,         // Shango 焚滅狀態
        serpentVisible: def.id === 'MEPHISTO' ? (Math.random() < 0.5 ? 'BLACK' : 'WHITE') : null,
        mepDragToHell: false,"""

if target in content:
    content = content.replace(target, replacement)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added Mephisto init logic.")
else:
    print("Could not find target to add Mephisto init.")
