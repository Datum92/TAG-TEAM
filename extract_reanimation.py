import json
import re

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    try:
        step = json.loads(line)
        if step.get('type') == 'USER_INPUT':
            if '再活化' in step.get('content', ''):
                print(f"--- USER INPUT at {step.get('created_at')} ---")
                print(step.get('content'))
    except Exception as e:
        pass
