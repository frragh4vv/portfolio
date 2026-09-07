# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

# 1. Look at the body background and section backgrounds in index.html
m_body = re.search(r'<body[^>]*>', html)
print("Body tag:", m_body.group(0) if m_body else "None")

# Look for site background assets
for m in re.finditer(r'(background[^;}\n]*url\([^)]+\)[^;}\n]*)', html):
    print("BG URL in HTML:", m.group(1))

# Check CSS file for body and site background
with open('css/lando-offbrand.shared.5b4e934f7.css', 'r', encoding='utf-8', errors='ignore') as f:
    css = f.read()

for m in re.finditer(r'body\s*\{([^}]+)\}', css):
    print("Body CSS:", m.group(1).strip())

for m in re.finditer(r'(background(-image)?:\s*url\([^)]+\)[^;}]*)', css):
    print("CSS BG URL:", m.group(1))
