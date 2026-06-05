import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

modal_html = """
  <!-- Mid-game Fey Select Modal -->
  <div id="modal-fey-respawn" class="modal-overlay hidden">
    <div class="modal-content" style="text-align: center;">
      <h2 style="margin-bottom: 10px;">🧚 妖精族鬥士倒下！</h2>
      <p style="margin-bottom: 20px;">請選擇下一位要上場的角色：</p>
      <div id="fey-respawn-options" style="display:flex; gap:10px; justify-content:center; margin-top:20px;">
        <!-- Buttons injected here -->
      </div>
    </div>
  </div>

  <!-- 遊戲結束模態框 -->"""

content = content.replace("  <!-- 遊戲結束模態框 -->", modal_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("modal-fey-respawn added to index.html")
