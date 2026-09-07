import json

path = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\.system_generated\logs\transcript.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if 2190 <= i <= 2210:
            obj = json.loads(line)
            source = obj.get('source')
            stype = obj.get('type')
            step = obj.get('step_index')
            content = str(obj.get('content', ''))
            print(f'Line {i}, step {step}, {source}, {stype}:')
            print(content[:300])
            print('='*50)
