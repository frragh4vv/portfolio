# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

m = re.search(r'(<div[^>]*class="[^"]*gl-canvas[^"]*"[^>]*>.*?</div>)', html, re.DOTALL)
if m:
    print("gl-canvas in index.html:")
    print(m.group(0))

with open('css/lando-offbrand.shared.5b4e934f7.css', 'r', encoding='utf-8', errors='ignore') as f:
    css = f.read()

matches = re.findall(r'(\.[^{]*gl-canvas[^{]*\{[^}]*\})', css)
for m in matches:
    print(m)

matches2 = re.findall(r'(\.gl[^{]*\{[^}]*\})', css)
for m in matches2:
    print(m)
