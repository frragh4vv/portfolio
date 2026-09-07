# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re

for m in re.finditer(r'([^<\n]*social[^>\n]*)', text, re.IGNORECASE):
    line = m.group(0).strip()
    if len(line) > 5 and len(line) < 150:
        print("Backup line:", line)

# Also search git diff or git log
