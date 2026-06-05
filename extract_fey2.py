import json
import re

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        if step.get('source') == 'MODEL' and step.get('tool_calls'):
            for call in step['tool_calls']:
                args = call.get('args', {})
                content = args.get('CodeContent', '') + args.get('ReplacementContent', '')
                if 'ReplacementChunks' in args:
                    for chunk in args['ReplacementChunks']:
                        content += chunk.get('ReplacementContent', '')
                
                if 'FEY_SUMMON' in content:
                    # Look for the JS block handling FEY_SUMMON
                    match = re.search(r'else if \(e.type === \'FEY_SUMMON\'\) \{.*?\}', content, re.DOTALL)
                    if match:
                        print(f"--- STEP {step.get('step_index')} ---")
                        print(match.group(0))
                        
                if 'HEAL_PARTNER_BY_SPIRITS' in content:
                    match2 = re.search(r'else if \(e.type === \'HEAL_PARTNER_BY_SPIRITS\'\) \{.*?\}', content, re.DOTALL)
                    if match2:
                        print(f"--- STEP {step.get('step_index')} ---")
                        print(match2.group(0))
    except Exception as e:
        pass
