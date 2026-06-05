import sys

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

idx = content.rfind("const GameEngine = (function() {")

if idx != -1:
    print(f"Found 'const GameEngine' at index {idx}")
    
    # Grab from idx to the end of the file, up to 100,000 bytes
    extracted = content[idx:idx + 100000]
    
    # Find where it actually ends!
    end_idx = extracted.find("})();")
    if end_idx != -1:
        extracted = extracted[:end_idx + 5]
        with open('js/gameEngine_recovered.js', 'w', encoding='utf-8') as f:
            f.write(extracted)
        print(f"Recovered {len(extracted)} bytes!")
    else:
        print("Could not find })(); after const GameEngine")
else:
    print("Could not find 'const GameEngine' ANYWHERE!")
