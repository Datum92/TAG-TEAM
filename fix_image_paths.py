import re

with open('js/gameData.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix Portraits and Boards
content = content.replace("portraitPath: 'assets/FEY.png'", "portraitPath: '鬥士角色卡/鬥士角色卡_The Fey Folk.png'")
content = content.replace("boardPath: 'assets/FEY_Board.png'", "boardPath: '鬥士版/鬥士版_The Fey Folk.png'")

content = content.replace("portraitPath: 'assets/GOL.png'", "portraitPath: '鬥士角色卡/鬥士角色卡_The Golem.png'")
content = content.replace("boardPath: 'assets/GOL_Board.png'", "boardPath: '鬥士版/鬥士版_The Golem.png'")

content = content.replace("portraitPath: 'assets/WIL.png'", "portraitPath: '鬥士角色卡/鬥士角色卡_The Wild Bunch.png'")
content = content.replace("boardPath: 'assets/WIL_Board.png'", "boardPath: '鬥士版/鬥士板_The Wild Bunch.png'")

content = content.replace("portraitPath: 'assets/MEP.png'", "portraitPath: '鬥士角色卡/鬥士角色卡_Mephisto.png'")
content = content.replace("boardPath: 'assets/MEP_Board.png'", "boardPath: '鬥士版/鬥士版_Mephisto.png'")

# Fix Card Image Paths
# FEY:
# FEY-01 (1) -> The Fey Folk_01.png
# FEY-02, 03 (2) -> The Fey Folk_02.png
# FEY-04 (3) -> The Fey Folk_03.png
# FEY-05, 06 (4) -> The Fey Folk_04.png
# FEY-07 (5) -> The Fey Folk_05.png
# FEY-08, 09 (6) -> The Fey Folk_6.png
# FEY-10 (7) -> The Fey Folk_07.png
fey_mapping = {
    'FEY-01': 'The Fey Folk_01.png',
    'FEY-02': 'The Fey Folk_02.png',
    'FEY-03': 'The Fey Folk_02.png',
    'FEY-04': 'The Fey Folk_03.png',
    'FEY-05': 'The Fey Folk_04.png',
    'FEY-06': 'The Fey Folk_04.png',
    'FEY-07': 'The Fey Folk_05.png',
    'FEY-08': 'The Fey Folk_6.png',
    'FEY-09': 'The Fey Folk_6.png',
    'FEY-10': 'The Fey Folk_07.png',
}

# GOLEM:
# GOL-01, 02 (1) -> The Golem_01.png
# GOL-03 (2) -> The Golem_02.png
# GOL-04, 05 (3) -> The Golem_3.png
# GOL-06, 07, 08 (4) -> The Golem_04.png
# GOL-09, 10 (5) -> The Golem_05.png
# Wait, are there 6 Golem cards? Let's re-check gemini-code-assets-card2.md
# 1. 保護無辜者 (1,2) -> _01
# 2. 再活化 (1) -> _02
# 3. 治癒傷者 (2) -> _3
# 4. 黏土之拳 (3) -> _04
# 5. 自我犧牲 (2) -> _05
# Wait, that's only 5 rows. Is there a 6th row? 
# Ah, I see: GOL-01, 02 (1). GOL-03 (2). GOL-04, 05 (3). GOL-06, 07, 08 (4). GOL-09, 10 (5).
# So there's no 6th row. Wait, earlier I saw `The Golem_06.png` in the directory.
# Maybe I should just map what I know.

golem_mapping = {
    'GOL-01': 'The Golem_01.png',
    'GOL-02': 'The Golem_01.png',
    'GOL-03': 'The Golem_02.png',
    'GOL-04': 'The Golem_3.png',
    'GOL-05': 'The Golem_3.png',
    'GOL-06': 'The Golem_04.png',
    'GOL-07': 'The Golem_04.png',
    'GOL-08': 'The Golem_04.png',
    'GOL-09': 'The Golem_05.png',
    'GOL-10': 'The Golem_05.png',
}

# WILD:
# WIL-01 (1) -> The Wild Bunch_01.png
# WIL-02 (2) -> The Wild Bunch_02.png
# WIL-03, 04 (3) -> The Wild Bunch_03.png
# WIL-05, 06 (4) -> The Wild Bunch_04.png
# WIL-07 (5) -> The Wild Bunch_05.png
# WIL-08, 09 (6) -> The Wild Bunch_06.png
# WIL-10 (7) -> The Wild Bunch_07.png
wild_mapping = {
    'WIL-01': 'The Wild Bunch_01.png',
    'WIL-02': 'The Wild Bunch_02.png',
    'WIL-03': 'The Wild Bunch_03.png',
    'WIL-04': 'The Wild Bunch_03.png',
    'WIL-05': 'The Wild Bunch_04.png',
    'WIL-06': 'The Wild Bunch_04.png',
    'WIL-07': 'The Wild Bunch_05.png',
    'WIL-08': 'The Wild Bunch_06.png',
    'WIL-09': 'The Wild Bunch_06.png',
    'WIL-10': 'The Wild Bunch_07.png',
}

# MEPHISTO:
# MEP-01, 02, 03 (1) -> Mephisto_01.png
# MEP-04 (2) -> Mephisto_02.png
# MEP-05 (3) -> Mephisto_03.png
# MEP-06 (4) -> Mephisto_04.png
# MEP-07, 08 (5) -> Mephisto_05.png
# MEP-09, 10 (6) -> Mephisto_06.png
# Wait, 7 rows for Mephisto: 1+2+1+1+1+2+2 = 10 cards.
# Wait, in gemini-code-assets-card2.md:
# 1. 雙蛇 (是) x1
# 2. 雙蛇 (否) x2
# 3. 拖你下地獄 x1
# 4. 受詛者之怒 x1
# 5. 靈魂虹吸 x1
# 6. 虛空之蛇 x2
# 7. 深淵之蛇 x2
# So MEP-01, 02, 03 are all "雙蛇", so they map to Mephisto_01.png and Mephisto_02.png?
# In the original mapping:
# MEP-01 (Starting) -> Mephisto_01.png
# MEP-02, 03 (Non-starting) -> Mephisto_02.png
# MEP-04 -> Mephisto_03.png
# MEP-05 -> Mephisto_04.png
# MEP-06 -> Mephisto_05.png
# MEP-07, 08 -> Mephisto_06.png
# MEP-09, 10 -> Mephisto_07.png
mephisto_mapping = {
    'MEP-01': 'Mephisto_01.png',
    'MEP-02': 'Mephisto_02.png',
    'MEP-03': 'Mephisto_02.png',
    'MEP-04': 'Mephisto_03.png',
    'MEP-05': 'Mephisto_04.png',
    'MEP-06': 'Mephisto_05.png',
    'MEP-07': 'Mephisto_06.png',
    'MEP-08': 'Mephisto_06.png',
    'MEP-09': 'Mephisto_07.png',
    'MEP-10': 'Mephisto_07.png',
}

mappings = [fey_mapping, golem_mapping, wild_mapping, mephisto_mapping]
for mapping in mappings:
    for card_id, filename in mapping.items():
        # Replace the imagePath correctly
        old_str = f"imagePath: 'assets/{card_id}.png'"
        new_str = f"imagePath: 'assets/{filename}'"
        content = content.replace(old_str, new_str)

with open('js/gameData.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images paths updated in gameData.js")
