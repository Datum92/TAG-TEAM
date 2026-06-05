import json
import sys

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'

longest_content = ""

try:
    with open(log_path, 'r', encoding='utf-8') as f:
        for line in f:
            if "const GameEngine = (function() {" in line:
                try:
                    entry = json.loads(line)
                    # Search inside all string values in the json object recursively
                    def search_strings(obj):
                        global longest_content
                        if isinstance(obj, str):
                            if "const GameEngine = (function() {" in obj:
                                if len(obj) > len(longest_content):
                                    longest_content = obj
                        elif isinstance(obj, dict):
                            for v in obj.values():
                                search_strings(v)
                        elif isinstance(obj, list):
                            for v in obj:
                                search_strings(v)
                                
                    search_strings(entry)
                except Exception as e:
                    pass
except Exception as e:
    print("Error:", e)

if longest_content:
    print(f"Found code! Length: {len(longest_content)}")
    with open('js/gameEngine_recovered.js', 'w', encoding='utf-8') as f:
        f.write(longest_content)
else:
    print("Could not find it.")
