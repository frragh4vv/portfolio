with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    orig = f.read()

import re
matches = re.findall(r'data-gl[a-zA-Z0-9_\-]*="[^"]*"', orig)
for m in sorted(set(matches)):
    print('ORIG:', m)
