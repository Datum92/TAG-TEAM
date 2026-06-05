
import re
with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add a debug log for processConcentration
debug_log = '''        if (oppActive.hasConcentrationToken) {
          log(\?? DEBUG: 準備攻擊，對手力量為 \\, 'system');
          effects.splice(idx, 1, '''
content = content.replace('        if (oppActive.hasConcentrationToken) {\n          effects.splice(idx, 1, ', debug_log)

# Add a debug log for cBlockSuccess
block_log = '''    if (cHasBlock && pHasAttack) {
      cBlockSuccess = true;
      log(\?? 對手 \ 成功防禦了！\, 'block');
      log(\?? DEBUG: 攻擊被防禦，傷害無效！\, 'system');
    }'''
content = re.sub(r'    if \(cHasBlock && pHasAttack\) \{\s*cBlockSuccess = true;\s*log\(?? .*? 成功防禦了！, \'block\'\);\s*\}', block_log, content, flags=re.MULTILINE)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print('Injected debug logs')

