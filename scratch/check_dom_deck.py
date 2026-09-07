# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
# Let's inspect the tags around horizontal track and projects-deck-section
idx = text.find('projects-deck-section')
print(text[idx-400:idx+300])
