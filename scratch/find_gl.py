with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
matches = re.findall(r'data-gl[a-zA-Z0-9_\-]*="[^"]*"', text)
for m in sorted(set(matches)):
    print(m)
