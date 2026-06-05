import sys

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    # Read the first 100,000 bytes, which is definitely enough to cover the 35KB original file.
    content = f.read(100000)

# The original file ended with:
#   window.GameEngine = { ... };
# })();
idx = content.find('})();')
while idx != -1:
    # Check if 'window.GameEngine' is before this idx
    win_idx = content.rfind('window.GameEngine', 0, idx)
    if win_idx != -1 and (idx - win_idx) < 1000:
        # found it!
        break
    idx = content.find('})();', idx + 1)

if idx != -1:
    valid_content = content[:idx + 5]
    with open('js/gameEngine_recovered.js', 'w', encoding='utf-8') as f:
        f.write(valid_content)
    print(f"Recovered to gameEngine_recovered.js (size: {len(valid_content)})")
else:
    print("Could not find end of original file in the first 100KB!")
