import json

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        idx = step.get('step_index')
        if idx >= 2480 and idx <= 2520:
            if step.get('source') == 'MODEL' and step.get('tool_calls'):
                for call in step['tool_calls']:
                    args = call.get('args', {})
                    name = call.get('name')
                    if name in ['replace_file_content', 'multi_replace_file_content']:
                        if 'gameEngine.js' in args.get('TargetFile', ''):
                            print(f"\n--- STEP {idx} --- {name}")
                            if 'ReplacementChunks' in args:
                                chunks = args['ReplacementChunks']
                                if isinstance(chunks, str):
                                    chunks = json.loads(chunks)
                                for chunk in chunks:
                                    print(chunk.get('ReplacementContent', ''))
                            else:
                                print(args.get('ReplacementContent', ''))
                    elif name == 'write_to_file' and 'patch' in args.get('TargetFile', ''):
                        print(f"\n--- STEP {idx} --- {name}")
                        print(args.get('CodeContent', ''))
    except Exception as e:
        print(f"Error on step {idx}: {e}")
