import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        if step.get('source') == 'MODEL' and step.get('tool_calls'):
            for call in step['tool_calls']:
                args = call.get('args', {})
                content = str(args)
                if 'MEP_TWIN_SERPENTS' in content:
                    with open('mephisto_extracted.txt', 'a', encoding='utf-8') as out:
                        out.write(content + "\n\n")
    except Exception as e:
        pass
