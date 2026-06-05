import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We need to replace the entire <div class="battle-col"> block
battle_col_start = content.find('<div class="battle-col">')
battle_col_end = content.find('</div><!-- /.battle-col -->') + len('</div><!-- /.battle-col -->')

if battle_col_start != -1 and battle_col_end != -1:
    new_battle_col = """    <div class="battle-col">

      <!-- 回合與重玩資訊 -->
      <div class="game-header" style="margin-bottom: 1rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--bg-card); justify-content: center;">
        <span id="round-info" class="round-label" style="font-size: 1.1rem;">第 1 回合 ｜ ⚔️ 準備中</span>
        <div style="display:flex; gap:0.5rem; align-items:center; position: absolute; right: 1rem;">
          <button onclick="if(confirm('確定重新開始？'))location.reload()" class="btn-sm-ghost">🔄 重玩</button>
        </div>
      </div>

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

      <!-- 底部區域：電腦牌庫、提示框+按鈕、玩家牌庫 -->
      <div class="bottom-action-row" style="display:flex; justify-content:space-between; align-items:flex-start; width:100%; margin-top: 1rem;">
        
        <!-- CPU 牌庫 -->
        <div class="battle-deck-row" style="flex:1;">
          <div class="deck-side-label cpu-label-sm">電腦牌庫</div>
          <div class="fight-deck-clickable cpu-deck" id="cpu-fight-deck-clickable">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>

        <!-- 行動說明 & 按鈕 -->
        <div style="flex:1.5; margin:0 1rem; display:flex; flex-direction:column; align-items:center; gap:0.8rem; align-self:center;">
          <div id="action-banner" class="action-banner" style="width:100%; text-align:center;">
            <div class="battle-hint-text" id="battle-hint">點擊你的牌庫翻牌開始戰鬥</div>
          </div>
          <!-- 發動戰鬥按鈕 -->
          <button id="btn-resolve-turn" class="btn-resolve" disabled style="width:100%; padding:0.8rem; font-size:1.1rem; border-radius:var(--radius-sm);">⚔️ 發動戰鬥！</button>
        </div>

        <!-- 玩家牌庫 -->
        <div class="battle-deck-row" style="flex:1;">
          <div class="deck-side-label player-label-sm">玩家牌庫（點擊翻牌）</div>
          <div class="fight-deck-clickable player-deck" id="player-fight-deck-clickable">
            <div class="card-placeholder"><img src="assets/牌背_鬥士能力牌.png" alt="牌背"></div>
          </div>
        </div>

      </div>

    </div><!-- /.battle-col -->"""
    
    content = content[:battle_col_start] + new_battle_col + content[battle_col_end:]

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("index.html updated successfully.")
else:
    print("Could not find .battle-col boundaries.")
