import json

path = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\.system_generated\logs\transcript.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if 2810 <= i <= 2860:
            obj = json.loads(line)
            calls = obj.get('tool_calls', [])
            for c in calls:
                if c.get('name') in ['write_to_file', 'replace_file_content', 'run_command']:
                    print(f'Line {i}: {c.get("name")}')
                    print(str(c.get('args'))[:200])
