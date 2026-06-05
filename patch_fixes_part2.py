import re

def patch_game_data():
    with open('js/gameData.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Change CANCEL to CANCEL_OPP_CARD for FEY-02 and FEY-03
    content = content.replace("type: 'CANCEL'", "type: 'CANCEL_OPP_CARD'")
    
    with open('js/gameData.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("gameData.js patched for CANCEL_OPP_CARD")

def patch_game_ui():
    with open('js/gameUI.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 2. Change /3 to /4 for feySpirits
    content = content.replace("精魂數量: ${fighter.feySpirits}/3", "精魂數量: ${fighter.feySpirits}/4")
    
    # 3. Add rotation class to flipped cards
    # Let's find where the active cards are rendered.
    # It's likely in renderTeamArea or updateGameScreen.
    # In index.html, the cards are rendered inside .card elements.
    # But wait, gameUI.js dynamically updates them? Let's use a regex to add a style or class if it's in feyCardsFlipped.
    # It's safer to read gameUI.js first, but I can add a general function.
    pass

patch_game_data()
patch_game_ui()
