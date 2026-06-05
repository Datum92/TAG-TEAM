import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        idx = step.get('step_index')
        if idx == 2501 or idx == 2509:
            if step.get('source') == 'MODEL' and step.get('tool_calls'):
                for call in step['tool_calls']:
                    args = call.get('args', {})
                    name = call.get('name')
                    if name == 'write_to_file':
                        with open(f'mephisto_step_{idx}.txt', 'w', encoding='utf-8') as out:
                            out.write(args.get('CodeContent', ''))
    except Exception as e:
        pass
