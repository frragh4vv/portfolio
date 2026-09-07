import json

path = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\.system_generated\logs\transcript.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if 2790 <= i <= 2860:
            obj = json.loads(line)
            calls = obj.get('tool_calls', [])
            if calls:
                for c in calls:
                    name = c.get('name')
                    args = str(c.get('args', {}))[:120]
                    print(f'Line {i}: {name} -> {args}')
            if obj.get('type') == 'USER_INPUT':
                print(f'USER INPUT at line {i}: {obj.get("content", "")[:100]}')
            if obj.get('type') == 'PLANNER_RESPONSE' and not calls:
                print(f'RESPONSE at line {i}: {obj.get("content", "")[:150]}')
