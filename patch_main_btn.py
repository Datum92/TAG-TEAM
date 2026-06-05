import re

with open('js/main.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the click listener logic for btn-resolve-turn
old_logic = """      if (id === 'btn-resolve-turn') {
        if (waitingForBuildPhase) {
          waitingForBuildPhase = false;
          startBuildPhase();
        } else {
          resolveTurn();
        }
      }"""

new_logic = """      if (e.target.closest('#btn-resolve-turn')) {
        if (waitingForBuildPhase) {
          waitingForBuildPhase = false;
          startBuildPhase();
        } else {
          resolveTurn();
        }
      }"""

content = content.replace(old_logic, new_logic)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("main.js updated.")
