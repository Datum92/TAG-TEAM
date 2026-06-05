import os
import json

base_dir = r'C:\Users\user\.gemini\antigravity\brain'

longest_game_engine = ""

for root, dirs, files in os.walk(base_dir):
    for f in files:
        if f == 'transcript.jsonl':
            log_path = os.path.join(root, f)
            try:
                with open(log_path, 'r', encoding='utf-8') as f_log:
                    for line in f_log:
                        if "const GameEngine =" in line:
                            entry = json.loads(line)
                            def search_strings(obj):
                                global longest_game_engine
                                if isinstance(obj, str):
                                    if "const GameEngine = (function() {" in obj:
                                        if len(obj) > len(longest_game_engine):
                                            longest_game_engine = obj
                                elif isinstance(obj, dict):
                                    for v in obj.values():
                                        search_strings(v)
                                elif isinstance(obj, list):
                                    for v in obj:
                                        search_strings(v)
                            search_strings(entry)
            except:
                pass

if longest_game_engine:
    print(f"Found gameEngine.js in logs, length {len(longest_game_engine)}! Writing to disk...")
    with open('js/gameEngine_recovered.js', 'w', encoding='utf-8') as f:
        f.write(longest_game_engine)
else:
    print("Could not find a full write_to_file for gameEngine.js in any logs.")
