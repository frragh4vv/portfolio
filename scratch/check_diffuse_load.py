with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'landoGL\.assets', text)]
print("landoGL.assets occurrences:", len(matches))
for pos in matches[:10]:
    print(text[max(0, pos-20):min(len(text), pos+300)])
    print('---')
