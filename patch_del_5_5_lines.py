import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# delete lines 284 to 296 (0-indexed, so 284 to 296 inclusive)
del lines[284:297]

with open(filepath, 'w', encoding='utf-8') as f:
    f.writelines(lines)
print("Deleted Step 5.5 by line number")
