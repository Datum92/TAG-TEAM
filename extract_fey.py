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
                
                if 'FEY_SUMMON' in content or 'HEAL_PARTNER_BY_SPIRITS' in content:
                    print(f"--- STEP {step.get('step_index')} ---")
                    # Extract the block containing FEY_SUMMON
                    match = re.search(r'.{0,200}FEY_SUMMON.{0,500}', content, re.DOTALL)
                    if match:
                        print(match.group(0))
                    match2 = re.search(r'.{0,200}HEAL_PARTNER_BY_SPIRITS.{0,500}', content, re.DOTALL)
                    if match2:
                        print("HEAL_PARTNER_BY_SPIRITS:")
                        print(match2.group(0))
    except Exception as e:
        pass
