# -*- coding: utf-8 -*-
with open('css/lando-offbrand.shared.5b4e934f7.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = re.findall(r'(\.[^{]*callout-socials[^{]*\{[^}]*\})', css)
for m in matches:
    print(m)
