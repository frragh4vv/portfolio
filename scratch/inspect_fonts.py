with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
pos = text.find('assets.fonts')
while pos != -1:
    print('--- Font usage at', pos, '---')
    print(text[max(0, pos-200):pos+400])
    pos = text.find('assets.fonts', pos+1)

