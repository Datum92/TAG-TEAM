import json
import re

log_path = r'C:\Users\user\.gemini\antigravity\brain\8f6bfcc7-eeb5-4d23-a358-1faff90f9dea\.system_generated\logs\transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    content = f.read()

matches = re.findall(r'.{0,300}MEP_SOUL_SIPHON.{0,300}', content)
with open('soul_siphon.txt', 'w', encoding='utf-8') as f:
    for m in matches:
        f.write(m.replace('\\n', '\n') + '\n\n')
