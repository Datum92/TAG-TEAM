import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

pattern1 = re.compile(r"const oppActive = prefix === 'p' \? state\.cpu\.active : state\.player\.active;")
content = pattern1.sub("const oppActive = prefix === 'p' ? cActive : pActive;", content)

pattern2 = re.compile(r"const oppPartner = prefix === 'p' \? state\.cpu\.partner : state\.player\.partner;")
content = pattern2.sub("const oppPartner = prefix === 'p' ? cPartner : pPartner;", content)

pattern3 = re.compile(r"const fighters = \[state\.player\.active, state\.player\.partner, state\.cpu\.active, state\.cpu\.partner\];")
content = pattern3.sub("const fighters = [pActive, pPartner, cActive, cPartner];", content)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("gameEngine.js updated successfully for applyBlockBonus with regex.")
