# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re

m = re.search(r'(<section[^>]*class=["\'][^"\']*is-callout-socials[^"\']*["\'].*?</section>)', text, re.DOTALL)
if m:
    print("=== CALLOUT SOCIALS IN BACKUP ===")
    print(m.group(1)[:3000])

# Check CSS for is-callout-socials and callout-socials-card
with open('css/lando-offbrand.shared.5b4e934f7.css', 'r', encoding='utf-8', errors='ignore') as f:
    css = f.read()

matches = re.findall(r'(\.[^{]*callout-socials[^{]*\{[^}]*\})', css)
print("\n=== CALLOUT SOCIALS CSS RULES ===")
for rule in matches[:25]:
    print(rule)
