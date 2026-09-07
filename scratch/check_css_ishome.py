# -*- coding: utf-8 -*-
with open('css/lando-offbrand.shared.5b4e934f7.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = re.findall(r'(\.[^{]*is-home-[1234][^{]*\{[^}]*\})', css)
for m in matches[:10]:
    print(m)

matches2 = re.findall(r'(\.[^{]*horizontal-item-[^{]*\{[^}]*\})', css)
for m in matches2[:10]:
    print(m)
