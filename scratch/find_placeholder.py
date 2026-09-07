import json

path = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\.system_generated\logs\transcript.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if 'Single Unified Morph Target Placeholder' in line:
            obj = json.loads(line)
            print(f'Line {i}, step {obj.get("step_index")}, type {obj.get("type")}')
            calls = obj.get('tool_calls', [])
            for c in calls:
                print(' ', c.get('name'), str(c.get('args'))[:200])
