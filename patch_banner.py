import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We want to extract the action-banner div and move it after the card-slots-row closing div.
# But we need to make sure we don't mess up the nesting.
# Let's find the exact block.

banner_block = """        <!-- 行動說明 -->
        <div id="action-banner" class="action-banner">
          <div class="battle-hint-text" id="battle-hint">點擊你的牌庫翻牌開始戰鬥</div>
        </div>"""

if banner_block in content:
    # Remove it from its current location
    content = content.replace(banner_block + "\n\n", "")
    content = content.replace(banner_block + "\n", "")
    content = content.replace(banner_block, "")
    
    # Insert it after the card-slots-row closing div
    # The structure is:
    #         <div class="card-slot-wrap"> ... </div>
    #       </div>
    # 
    #       <!-- 玩家牌庫（可點擊翻牌） -->
    
    target = """      </div>

      <!-- 玩家牌庫（可點擊翻牌） -->"""
    
    replacement = f"""      </div>

{banner_block}

      <!-- 玩家牌庫（可點擊翻牌） -->"""
    
    content = content.replace(target, replacement)
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Action banner moved successfully.")
else:
    print("Could not find the exact banner block. Using regex.")
    
    # Fallback to regex
    pattern = re.compile(r"(\s*<!-- 行動說明 -->\s*<div id=\"action-banner\".*?</div>\s*</div>)", re.DOTALL)
    match = pattern.search(content)
    if match:
        block = match.group(1)
        content = content.replace(block, "")
        
        target = "</div>\n\n      <!-- 玩家牌庫（可點擊翻牌） -->"
        if target in content:
            content = content.replace(target, f"</div>\n{block}\n\n      <!-- 玩家牌庫（可點擊翻牌） -->")
        else:
             print("Could not find target to insert")
        
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print("Action banner moved successfully via regex.")
    else:
        print("Could not find block via regex.")

