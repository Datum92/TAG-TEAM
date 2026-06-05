import json
import re

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

found = False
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
                    print(f"--- STEP {step.get('step_index')} ---")
                    matches = re.finditer(r'.{0,100}FEY_SUMMON.{0,100}', content, re.DOTALL)
                    for m in matches:
                        print(m.group(0))
                        print("----")
                    found = True
    except Exception as e:
        pass
