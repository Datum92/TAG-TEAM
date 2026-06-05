import re

with open('js/gameUI.js', 'r', encoding='utf-8') as f:
    content = f.read()

new_ui_func = """
  function showFeyRespawnModal(side, callback) {
    const overlay = document.createElement('div');
    overlay.className = 'modal-overlay visible';
    overlay.style.zIndex = '9999';

    const modal = document.createElement('div');
    modal.className = 'modal-content';
    modal.innerHTML = `<h2>妖精族倒下！請選擇替補角色</h2>
                       <div id="fey-respawn-options" style="display:flex; justify-content:center; gap:20px; margin:20px 0;"></div>`;
    
    const optionsContainer = modal.querySelector('#fey-respawn-options');
    const available = GameEngine.getAvailableFeyCharacters(side);
    
    available.forEach(char => {
      const btn = document.createElement('button');
      btn.className = 'btn';
      btn.textContent = `${char.name} (HP: ${char.hp})`;
      btn.onclick = () => {
        GameEngine.respawnFeyCharacter(side, char.index);
        document.body.removeChild(overlay);
        if(callback) callback();
      };
      optionsContainer.appendChild(btn);
    });

    overlay.appendChild(modal);
    document.body.appendChild(overlay);
  }
"""

if 'showFeyRespawnModal' not in content:
    content = content.replace('  return {\n    showScreen,', new_ui_func + '\n  return {\n    showFeyRespawnModal,\n    showScreen,')
    with open('js/gameUI.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Injected showFeyRespawnModal into gameUI.js')
else:
    print('showFeyRespawnModal already exists')
