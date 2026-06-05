import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target = """    // 16. 處決 (EXECUTION) - 處理完畢後才檢查剩餘HP"""

replacement = """    // 15.5 Mephisto 蛇標記翻面 (FLIP_SERPENT)
    for (const e of pEffectsActive.filter(ef => ef.type === 'FLIP_SERPENT')) {
      pActive.serpentVisible = pActive.serpentVisible === 'WHITE' ? 'BLACK' : 'WHITE';
      log(`🐍 ${pActive.shortName} 的蛇標記翻面了！現在可見的是：${pActive.serpentVisible === 'WHITE' ? '白蛇 (輔助)' : '黑蛇 (攻擊)'}`, 'special');
    }
    for (const e of cEffectsActive.filter(ef => ef.type === 'FLIP_SERPENT')) {
      cActive.serpentVisible = cActive.serpentVisible === 'WHITE' ? 'BLACK' : 'WHITE';
      log(`🐍 CPU ${cActive.shortName} 的蛇標記翻面了！現在可見的是：${cActive.serpentVisible === 'WHITE' ? '白蛇 (輔助)' : '黑蛇 (攻擊)'}`, 'special');
    }

    // 16. 處決 (EXECUTION) - 處理完畢後才檢查剩餘HP"""

if target in content:
    content = content.replace(target, replacement)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("FLIP_SERPENT logic added successfully!")
else:
    print("Target not found for FLIP_SERPENT.")
