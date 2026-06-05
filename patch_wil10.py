import os
import re

filepath = 'js/gameData.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = "    'WIL-10': { id: 'WIL-10', name: '回藏身處', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_07.png', description: '你和你的夥伴各治療 1 HP。', effects: [{ type: 'HEAL', target: 'BOTH', amount: 1 }] },"
replacement = "    'WIL-10': { id: 'WIL-10', name: '回到藏身處', owner: 'WILD', isStarting: false, imagePath: 'assets/The Wild Bunch_07.png', description: '你和你的夥伴各治療 1 HP。', immediateReward: { type: 'HEAL', target: 'SELF', amount: 1 }, effects: [{ type: 'HEAL', target: 'BOTH', amount: 1 }] },"

if target in content:
    content = content.replace(target, replacement)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed WIL-10 immediateReward")
else:
    print("Target WIL-10 not found")
