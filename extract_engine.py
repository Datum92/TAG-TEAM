import json
import sys

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'

latest_game_engine = None

try:
    with open(log_path, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                entry = json.loads(line)
                if 'tool_calls' in entry and entry['tool_calls']:
                    for tc in entry['tool_calls']:
                        if tc.get('function', {}).get('name') == 'default_api:write_to_file':
                            args = tc.get('function', {}).get('arguments', {})
                            if isinstance(args, str):
                                try:
                                    args = json.loads(args)
                                except:
                                    continue
                            
                            target = args.get('TargetFile', '')
                            if 'gameEngine.js' in target:
                                latest_game_engine = args.get('CodeContent', '')
            except:
                pass
except Exception as e:
    print("Error:", e)

if latest_game_engine:
    print(f"Found gameEngine.js in logs, length {len(latest_game_engine)}! Writing to disk...")
    with open('js/gameEngine_recovered.js', 'w', encoding='utf-8') as f:
        f.write(latest_game_engine)
else:
    print("Could not find a full write_to_file for gameEngine.js in logs.")
