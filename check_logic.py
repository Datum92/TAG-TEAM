import json
import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    engine_code = f.read()

# Verify if the logic for joan.power += 1 exists
if "joan.power = Math.max(0, joan.power + 1);" in engine_code:
    print("Logic for +1 power exists!")
else:
    print("Logic for +1 power is MISSING!")

if "joanPartner.power = Math.max(0, joanPartner.power + 1);" in engine_code:
    print("Logic for partner +1 power exists!")
else:
    print("Logic for partner +1 power is MISSING!")
