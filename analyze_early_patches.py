import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        idx = step.get('step_index')
        if idx in [4188, 4270, 4297, 4315, 4383, 4454]:
            print(f"--- STEP {idx} ---")
            for call in step.get('tool_calls', []):
                args = call.get('args', {})
                print(f"Tool: {call.get('name')}")
                if 'ReplacementChunks' in args:
                    for chunk in args['ReplacementChunks']:
                        print("Target:\n", chunk['TargetContent'])
                        print("Replacement:\n", chunk['ReplacementContent'])
                elif 'ReplacementContent' in args:
                    print("Target:\n", args['TargetContent'])
                    print("Replacement:\n", args['ReplacementContent'])
    except:
        pass
