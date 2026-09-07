# -*- coding: utf-8 -*-
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

import re
print("Matches for 'ZK' and 'Z$':")
for m in re.finditer(r'[^a-zA-Z0-9_](ZK|Z\$)[^a-zA-Z0-9_]', js):
    start = max(0, m.start() - 40)
    end = min(len(js), m.end() + 60)
    print(m.group(1), ':', js[start:end])
