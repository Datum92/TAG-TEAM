import os
import re

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = r"const oppActive = prefix === 'p' \? state\.cpu\.active : state\.player\.active;"
replacement = r"const oppActive = prefix === 'p' ? cActive : pActive;\n          if (oppActive && oppActive.power > 0) {"

# We will just replace the exact line
content = re.sub(
    r"const oppActive = prefix === 'p' \? state\.cpu\.active : state\.player\.active;\s*if \(oppActive\.power > 0\) \{",
    replacement,
    content
)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Fixed MEP_SOUL_SIPHON regex")
