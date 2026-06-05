import os

filepath = 'js/gameEngine.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Change flattenEffects signature
target1 = "function flattenEffects(effects, activeFighter, sideState) {"
replacement1 = "function flattenEffects(effects, activeFighter, sideState, oppActive) {"
content = content.replace(target1, replacement1)

# 2. Fix recursive calls in flattenEffects
content = content.replace("flat.push(...flattenEffects(e.effects, activeFighter, sideState));", "flat.push(...flattenEffects(e.effects, activeFighter, sideState, oppActive));")

# 3. Fix oppActive inside WILD_CORRUPTED_LAWMAN and TAKE_SHERIFF_TOKEN
target_opp_active = "const oppActive = sideState === state.player ? state.cpu.fighters[0] : state.player.fighters[0];"
replacement_opp_active = "// oppActive is passed in directly"
content = content.replace(target_opp_active, replacement_opp_active)

# 4. Fix calls inside resolveTurn
target_resolve1 = "const pEffectsActive = flattenEffects(pCard.effects, pActive, p);"
replacement_resolve1 = "const pEffectsActive = flattenEffects(pCard.effects, pActive, p, cActive);"
content = content.replace(target_resolve1, replacement_resolve1)

target_resolve2 = "const cEffectsActive = flattenEffects(cCard.effects, cActive, c);"
replacement_resolve2 = "const cEffectsActive = flattenEffects(cCard.effects, cActive, c, pActive);"
content = content.replace(target_resolve2, replacement_resolve2)

# 5. Fix call inside IF_HP_EXACT (PLANT_SCHEME) processing
target_sub = "const subEffects = flattenEffects(e.effects, activeFighter, sideState);"
replacement_sub = """const oppActiveFighter = prefix === 'p' ? cActive : pActive;
            const subEffects = flattenEffects(e.effects, activeFighter, sideState, oppActiveFighter);"""
content = content.replace(target_sub, replacement_sub)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patched flattenEffects for oppActive.")
