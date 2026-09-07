# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8') as f:
    text = f.read()

import re
for term in ['is-home-1', 'is-home-2', 'horizontal-grid-col', 'horizontal-track']:
    m = re.search(r'([^\n]*' + term + r'[^\n]*)', text)
    if m:
        print(f'Term {term}: {m.group(1)[:120]}')

# Find original track in index.html.backup
idx = text.find('class="horizontal-track"')
if idx != -1:
    print('Found track snippet:')
    print(text[idx:idx+2500])
