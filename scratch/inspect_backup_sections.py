# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    backup = f.read()

import re

for m in re.finditer(r'<section([^>]*)>', backup):
    attrs = m.group(1)
    print("SECTION:", attrs.strip())
