import re

def patch_style():
    with open('css/style.css', 'r', encoding='utf-8') as f:
        content = f.read()
    if '.rotated-180' not in content:
        content += "\n.rotated-180 .card-flip {\n  transform: rotate(180deg);\n  transition: transform 0.4s ease;\n}\n"
        with open('css/style.css', 'w', encoding='utf-8') as f:
            f.write(content)

def patch_game_ui():
    with open('js/gameUI.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # hideTurnCards
    content = content.replace("['player-current-card', 'cpu-current-card'].forEach(id => {", "['player-current-card', 'cpu-current-card'].forEach(id => {\n      document.getElementById(id)?.classList.remove('rotated-180');")

    # updateGameScreen
    update_str = """  function updateGameScreen() {
    const state = GameEngine.getState();
    if (!state) return;
    renderTeamArea('cpu', state.cpu);
    renderTeamArea('player', state.player);
    updateRoundInfo(state);
    updateBattleLog(state.battleLog);

    // Update Flipped Cards UI
    const pFey = state.player.fighters.find(f => f.id === 'FEY');
    if (pFey && pFey.feyCardsFlipped && state.player.fightDeck.length > 0) {
      if (pFey.feyCardsFlipped.includes(state.player.fightDeck[state.turn])) {
        document.getElementById('player-current-card')?.classList.add('rotated-180');
      }
    }
    const cFey = state.cpu.fighters.find(f => f.id === 'FEY');
    if (cFey && cFey.feyCardsFlipped && state.cpu.fightDeck.length > 0) {
      if (cFey.feyCardsFlipped.includes(state.cpu.fightDeck[state.turn])) {
        document.getElementById('cpu-current-card')?.classList.add('rotated-180');
      }
    }"""
    
    content = content.replace("""  function updateGameScreen() {
    const state = GameEngine.getState();
    if (!state) return;
    renderTeamArea('cpu', state.cpu);
    renderTeamArea('player', state.player);
    updateRoundInfo(state);
    updateBattleLog(state.battleLog);""", update_str)
    
    with open('js/gameUI.js', 'w', encoding='utf-8') as f:
        f.write(content)

def patch_game_engine():
    with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to return the token if they immune the attack
    # We previously put: log(`🛡️ ${myOppActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
    # We will replace that with returning the token!
    new_active_golem = """log(`🛡️ ${myOppActive.shortName} 受魔像守護保護，免疫攻擊！並將標記交還給夥伴。`, 'special');
                myOppActive.hasGolemPresence = false;
                myOppPartner.hasGolemPresence = true;"""
    new_partner_golem = """log(`🛡️ ${myOppPartner.shortName} 受魔像守護保護，免疫攻擊！並將標記交還給夥伴。`, 'special');
                myOppPartner.hasGolemPresence = false;
                myOppActive.hasGolemPresence = true;"""
                
    content = content.replace("log(`🛡️ ${myOppActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", new_active_golem)
    content = content.replace("log(`🛡️ ${myOppPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", new_partner_golem)
    
    # Note: I also need to replace the cActive and pActive logs which I put in the INITIAL attack logic around line 230:
    content = content.replace("log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", 
                              "log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cActive.hasGolemPresence=false; cPartner.hasGolemPresence=true;")
    content = content.replace("log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", 
                              "log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cPartner.hasGolemPresence=false; cActive.hasGolemPresence=true;")
    content = content.replace("log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", 
                              "log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pActive.hasGolemPresence=false; pPartner.hasGolemPresence=true;")
    content = content.replace("log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');", 
                              "log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pPartner.hasGolemPresence=false; pActive.hasGolemPresence=true;")
    
    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(content)

patch_style()
patch_game_ui()
patch_game_engine()
print("All final fixes applied.")
