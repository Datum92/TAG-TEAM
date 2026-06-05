import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if "5.5 取消對手卡牌" in line:
        skip = True
    
    if skip and "pHasAttack = false;" in line:
        # also skip the next log line and the closing brace
        pass
    
    if skip and "打出黑公雞/纏繞！玩家的卡牌被取消" in line:
        pass

    if not skip:
        new_lines.append(line)

    if skip and "}" in line and "pHasAttack = false;" not in line and "打出黑公雞/纏繞" not in line and "清除玩家效果" not in line and "cEffectsActive.length = 0" not in line and "pEffectsActive.length = 0" not in line and "cHasAttack = false" not in line and "pCardCancelled" not in line and "cCardCancelled" not in line:
         # wait, this logic is too brittle. Let's just use exact lines.
         pass

# Better approach: find start and end indices
start_idx = -1
end_idx = -1
for i, line in enumerate(lines):
    if "5.5 取消對手卡牌" in line:
        start_idx = i
    if start_idx != -1 and i > start_idx and "打出黑公雞/纏繞！玩家的卡牌被取消" in line:
        end_idx = i + 1 # include the closing brace line
        break

if start_idx != -1 and end_idx != -1:
    del lines[start_idx:end_idx+1] # delete up to the closing brace
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("Deleted Step 5.5")
else:
    print("Could not find step 5.5 block")
