# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

matches = re.findall(r'(<style[^>]*>.*?</style>)', text, re.DOTALL)
for i, m in enumerate(matches):
    if any(k in m for k in ['interactive-cards-deck', 'highlight-experience-col', 'is-stagger']):
        print(f"=== STYLE BLOCK {i} ===")
        print(m[:4000])
        if len(m) > 4000:
            print("... (truncated, total length: " + str(len(m)) + ")")
            print(m[4000:8000])
