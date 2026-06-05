import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

old_logic1 = """          if (e.type === 'MEP_SOUL_SIPHON') {
            const oppActive = prefix === 'p' ? state.cpu.active : state.player.active;
            const oppPartner = prefix === 'p' ? state.cpu.partner : state.player.partner;"""

new_logic1 = """          if (e.type === 'MEP_SOUL_SIPHON') {
            const oppActive = prefix === 'p' ? cActive : pActive;
            const oppPartner = prefix === 'p' ? cPartner : pPartner;"""

old_logic2 = """          } else if (e.type === 'TAKE_SHERIFF_TOKEN') {
            const fighters = [state.player.active, state.player.partner, state.cpu.active, state.cpu.partner];"""

new_logic2 = """          } else if (e.type === 'TAKE_SHERIFF_TOKEN') {
            const fighters = [pActive, pPartner, cActive, cPartner];"""

if old_logic1 in content:
    content = content.replace(old_logic1, new_logic1)
else:
    print("old_logic1 not found")

if old_logic2 in content:
    content = content.replace(old_logic2, new_logic2)
else:
    print("old_logic2 not found")

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("gameEngine.js updated successfully for applyBlockBonus.")
