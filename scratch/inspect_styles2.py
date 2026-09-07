# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

matches = re.findall(r'(<style[^>]*>.*?</style>)', text, re.DOTALL)
for i, m in enumerate(matches):
    if 'interactive-cards-deck' in m:
        idx = m.find('/* Zero-Jitter')
        if idx != -1:
            print(m[idx:idx+3500])
