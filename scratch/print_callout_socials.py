# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    backup = f.read()

import re

m = re.search(r'(<section[^>]*class="[^"]*is-callout-socials[^"]*"[^>]*>.*?</section>)', backup, re.DOTALL)
if m:
    print("Found is-callout-socials:")
    print(m.group(0))
else:
    print("Not found")
