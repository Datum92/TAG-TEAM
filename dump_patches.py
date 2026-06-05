import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        idx = step.get('step_index')
        if idx > 4750: # Only care about before rollback at 4758
            break
            
        if step.get('source') == 'MODEL' and step.get('tool_calls'):
            for call in step['tool_calls']:
                args = call.get('args', {})
                name = call.get('name')
                
                if name in ['replace_file_content', 'multi_replace_file_content']:
                    target_file = args.get('TargetFile', '')
                    if 'gameEngine.js' in target_file:
                        print(f"--- STEP {idx} --- {name}")
                        if 'ReplacementChunks' in args:
                            for chunk in args['ReplacementChunks']:
                                print("REPLACEMENT:")
                                print(chunk.get('ReplacementContent', ''))
                                print("-" * 20)
                        else:
                            print("REPLACEMENT:")
                            print(args.get('ReplacementContent', ''))
                            print("-" * 20)
                elif name == 'write_to_file':
                    target_file = args.get('TargetFile', '')
                    if 'patch' in target_file and 'gameEngine.js' in args.get('CodeContent', ''):
                        print(f"--- STEP {idx} --- {name} ({target_file})")
                        print(args.get('CodeContent', ''))
                        print("-" * 20)
    except Exception as e:
        pass
