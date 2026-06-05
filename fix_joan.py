import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = re.compile(
    r"        if \(e\.type === 'DIVINE_VOICE'\) \{\n"
    r"          // 已在後面的神諭階段處理？不對，ON_BLOCK_SUCCESS 的神諭需要這裡處理！\n"
    r"          const sideState = prefix === 'p' \? state\.player : state\.cpu;\n"
    r"          const joan = sideState\.fighters\.find\(f => f\.id === 'JOAN'\);\n"
    r"          if \(joan\) \{\n"
    r"            joan\.divineVoicePosition = \(joan\.divineVoicePosition \+ 1\) % 4;\n"
    r"            if \(joan\.divineVoicePosition === 1\) joan\.power \+= 1;\n"
    r"            else if \(joan\.divineVoicePosition === 3\) \{\n"
    r"              const jp = sideState\.fighters\.find\(f => f\.id !== 'JOAN'\);\n"
    r"              if \(jp\) jp\.power \+= 1;\n"
    r"            \}\n"
    r"            log\(`🌟\$\{joan\.shortName\} 格擋成功！神諭移動至位置 \$\{joan\.divineVoicePosition\}`\, 'block'\);\n"
    r"          \}\n"
    r"        \}", re.MULTILINE
)

new_code = """        if (e.type === 'DIVINE_VOICE') {
          // ON_BLOCK_SUCCESS 的神諭需要這裡處理！
          const sideState = prefix === 'p' ? state.player : state.cpu;
          const joan = sideState.fighters.find(f => f.id === 'JOAN');
          if (joan) {
            for (let i = 0; i < (e.amount || 1); i++) {
              const prev = joan.divineVoicePosition;
              joan.divineVoicePosition = (joan.divineVoicePosition + 1) % 4;
              log(`🌟 ${joan.shortName} 格擋成功！神諭軌跡：從位置 ${prev} 移至 ${joan.divineVoicePosition}`, 'block');
              if (joan.divineVoicePosition === 1) {
                joan.power += 1;
                log(`🌟 停在右上角空間！貞德獲得 1 力量（現 ${joan.power}）`, 'block');
              } else if (joan.divineVoicePosition === 3) {
                const jp = sideState.fighters.find(f => f.id !== 'JOAN');
                if (jp) {
                  jp.power += 1;
                  log(`🌟 停在左下角空間！夥伴 ${jp.shortName} 獲得 1 力量（現 ${jp.power}）`, 'block');
                }
              }
            }
          }
        }"""

new_content = pattern.sub(new_code, content)
with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated gameEngine.js")

with open('js/gameUI.js', 'r', encoding='utf-8') as f:
    ui_content = f.read()

ui_pattern = re.compile(
    r"\s*<div class=\"special-hint\">\$\{\['光環', '右上 \(\+力量\)', '底部', '左下 \(夥伴\+力量\)'\]\[fighter\.divineVoicePosition\]\}</div>`;",
    re.MULTILINE
)

ui_new = """            <div class="special-hint">${['目前在光環空間', '停在右上角：貞德獲得 1 力量', '目前在底部空間', '停在左下角：夥伴獲得 1 力量'][fighter.divineVoicePosition]}</div>`;"""

ui_content = ui_pattern.sub(ui_new, ui_content)

with open('js/gameUI.js', 'w', encoding='utf-8') as f:
    f.write(ui_content)

print("Updated gameUI.js")
