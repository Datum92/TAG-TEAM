import os

filepath = 'js/gameUI.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "if (fighter.hasGolemPresence) {"
replacement = "if (fighter.golemProtectToken) {"
content = content.replace(target, replacement)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched Golem Protect UI in gameUI.js.")
