import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# find where window.GameEngine = { ... } ends.
# It ends with:
#   };
# })();
# Or something similar. Let's just find the first "window.GameEngine ="
match = re.search(r'window\.GameEngine = \{.*?\n  \};\n', content, re.DOTALL)
if match:
    valid_content = content[:match.end()]
    with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
        f.write(valid_content)
    print(f"Truncated to {len(valid_content)} bytes")
else:
    print("Could not find window.GameEngine")
