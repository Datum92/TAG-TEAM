import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

patches = []
for line in lines:
    try:
        step = json.loads(line)
        if step.get('source') == 'MODEL' and step.get('tool_calls'):
            for call in step['tool_calls']:
                if call.get('name') in ['write_to_file', 'replace_file_content', 'multi_replace_file_content'] or 'patch' in call.get('args', {}).get('CommandLine', ''):
                    target_file = call.get('args', {}).get('TargetFile', '')
                    code_content = call.get('args', {}).get('CodeContent', '')
                    if 'gameEngine.js' in target_file or 'gameEngine.js' in code_content:
                        patches.append(f"Step: {step.get('step_index')} Tool: {call.get('name')}\nContent Snippet:\n{code_content[:200]}...")
    except Exception as e:
        pass

for p in patches[-20:]:
    print(p)
    print("-" * 40)
