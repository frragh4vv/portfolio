with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [(m.start(), text[:m.start()].count('\n')+1) for m in re.finditer(r'<script', text)]
for pos, line_no in matches:
    snippet = text[pos:pos+120].replace('\n', ' ')
    print(f'Script at line {line_no}: {snippet}')
