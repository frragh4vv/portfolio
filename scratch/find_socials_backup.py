# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8') as f:
    text = f.read()

import re
idx = text.find('callout-socials-layout')
if idx != -1:
    print('Found callout-socials-layout in backup:')
    print(text[idx-200:idx+2500])
else:
    print('callout-socials-layout not found in backup')
