import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

for i, m in enumerate(re.finditer(r'\.split\(', text)):
    start = max(0, m.start() - 60)
    end = min(len(text), m.end() + 60)
    line_no = text[:m.start()].count('\n') + 1
    print(f'Match {i} at line {line_no}: {text[start:end].replace(chr(10), " ")}')
