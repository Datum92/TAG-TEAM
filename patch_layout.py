import re

# 1. Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the original game-header
header_pattern = re.compile(r"(\s*<!-- 頂部資訊 -->\s*<div class=\"game-header\">.*?</div>\s*</div>)", re.DOTALL)
header_match = header_pattern.search(content)

if not header_match:
    # Try finding without comment
    header_pattern = re.compile(r"(\s*<div class=\"game-header\">.*?</div>\s*</div>)", re.DOTALL)
    header_match = header_pattern.search(content)

header_block = ""
if header_match:
    header_block = header_match.group(1).strip()
    content = content.replace(header_match.group(1), "")
else:
    # Fallback to simple replace
    start = content.find('<div class="game-header">')
    end = content.find('</div>\n  </div>', start)
    if start != -1 and end != -1:
        header_block = content[start:end+14].strip()
        content = content[:start] + content[end+14:]

# We need the pure header block without extra closing divs if we regex captured too much
# Let's cleanly construct the new header manually to be safe.
new_header_block = """      <div class="game-header" style="margin-bottom: 1rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--bg-card);">
        <span id="round-info" class="round-label">第 1 回合 ｜ ⚔️ 準備中</span>
        <div style="display:flex; gap:0.5rem; align-items:center;">
          <button id="btn-resolve-turn" class="btn-resolve" disabled>⚔️ 發動戰鬥！</button>
          <button onclick="if(confirm('確定重新開始？'))location.reload()" class="btn-sm-ghost">🔄 重玩</button>
        </div>
      </div>"""

# Remove old header if present
content = re.sub(r'\s*<!-- 頂部資訊 -->\s*<div class="game-header">.*?</div>\s*</div>\s*', '\n  ', content, flags=re.DOTALL)
content = re.sub(r'\s*<div class="game-header">.*?</div>\s*</div>\s*', '\n  ', content, flags=re.DOTALL)

# Now, let's extract battle-col contents and rewrite them completely.
battle_col_start = content.find('<div class="battle-col">')
battle_col_end = content.find('</div><!-- /.battle-col -->')

if battle_col_start != -1 and battle_col_end != -1:
    new_battle_col = f"""<div class="battle-col">

{new_header_block}

      <!-- CPU 出牌槽 與 玩家出牌槽 -->
      <div class="card-slots-row">
        <div class="card-slot-wrap">
          <div class="slot-label cpu-label-sm">電腦出牌</div>
          <div class="card-slot" id="cpu-current-card">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>

        <div class="card-slot-wrap">
          <div class="slot-label player-label-sm">玩家出牌</div>
          <div class="card-slot" id="player-current-card">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>
      </div>

      <!-- 底部區域：電腦牌庫、提示框、玩家牌庫 -->
      <div class="bottom-action-row" style="display:flex; justify-content:space-between; align-items:flex-start; width:100%; margin-top: 1rem;">
        
        <!-- CPU 牌庫 -->
        <div class="battle-deck-row" style="flex:1; align-items:flex-start;">
          <div class="deck-side-label cpu-label-sm">電腦牌庫</div>
          <div class="fight-deck-clickable cpu-deck" id="cpu-fight-deck-clickable" style="margin: 0 auto;">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>

        <!-- 行動說明 -->
        <div id="action-banner" class="action-banner" style="flex:2; margin:0 1rem; align-self:center;">
          <div class="battle-hint-text" id="battle-hint">點擊你的牌庫翻牌開始戰鬥</div>
        </div>

        <!-- 玩家牌庫 -->
        <div class="battle-deck-row" style="flex:1; align-items:flex-end;">
          <div class="deck-side-label player-label-sm">玩家牌庫（點擊翻牌）</div>
          <div class="fight-deck-clickable player-deck" id="player-fight-deck-clickable" style="margin: 0 auto;">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>

      </div>

    """
    
    content = content[:battle_col_start] + new_battle_col + content[battle_col_end:]

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("index.html updated.")

# 2. Update css/style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Enlarge columns
css_content = css_content.replace('grid-template-columns: 280px 1fr 280px 260px;', 'grid-template-columns: 320px 1fr 320px 260px;')
css_content = css_content.replace('grid-template-columns:220px 1fr 220px 220px;', 'grid-template-columns:260px 1fr 260px 220px;')

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)
print("style.css updated.")
