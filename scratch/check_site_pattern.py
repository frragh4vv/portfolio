# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

# Look for otot-home-bg in index.html
m = re.search(r'(<div[^>]*class="[^"]*otot-home-bg[^"]*"[^>]*>.*?</div>)', html, re.DOTALL)
if m:
    print("otot-home-bg in index.html:")
    print(m.group(0)[:1000])

# Look for section 3 / section 4 background in index.html.backup
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    backup = f.read()

m2 = re.search(r'(<div[^>]*class="[^"]*otot-home-bg[^"]*"[^>]*>.*?</div>)', backup, re.DOTALL)
if m2:
    print("\notot-home-bg in backup:")
    print(m2.group(0)[:1000])

# Also check WebGL or three.js or canvas in the site
print("\nCanvases / WebGL in index.html:")
for c in re.finditer(r'<canvas[^>]*>', html):
    print(" ", c.group(0))

for c in re.finditer(r'<div[^>]*class="[^"]*(?:webgl|three|canvas|rive)[^"]*"[^>]*>', html):
    print(" ", c.group(0))
