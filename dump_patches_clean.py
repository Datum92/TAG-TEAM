import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        idx = step.get('step_index')
        if idx > 4750: # Only care about before rollback
            break
            
        if step.get('source') == 'MODEL' and step.get('tool_calls'):
            for call in step['tool_calls']:
                args = call.get('args', {})
                name = call.get('name')
                
                if name in ['replace_file_content', 'multi_replace_file_content']:
                    if 'gameEngine.js' in args.get('TargetFile', ''):
                        print(f"\n--- STEP {idx} --- {name}")
                        if 'ReplacementChunks' in args:
                            for chunk in args['ReplacementChunks']:
                                print(chunk.get('ReplacementContent', ''))
                        else:
                            print(args.get('ReplacementContent', ''))
                elif name == 'write_to_file':
                    target = args.get('TargetFile', '')
                    content = args.get('CodeContent', '')
                    if 'patch' in target and 'gameEngine.js' in content:
                        print(f"\n--- STEP {idx} --- {name} ({target})")
                        print(content)
    except Exception as e:
        pass
