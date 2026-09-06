with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
matches = re.findall(r'textures\.helmet\.[a-zA-Z0-9_]+', text)
for m in sorted(set(matches)):
    print(m)

pos = text.find('diffuseLime')
print(text[pos-100:pos+300])
