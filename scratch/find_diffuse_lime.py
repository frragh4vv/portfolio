with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
matches = re.finditer(r'diffuseLime:([^\,\}]+)', text)
for m in matches:
    print(m.group(0))
