with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'helmetRevealValue', text)]
print('Occurrences of helmetRevealValue:', len(matches))
for pos in matches:
    print(text[max(0, pos-100):pos+150])
    print('---')
