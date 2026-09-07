# -*- coding: utf-8 -*-
with open('test_checkpoint.html', 'r', encoding='utf-8') as f:
    chk = f.read()

import re

# check sections in test_checkpoint.html
sections = re.findall(r'<section[^>]*id="([^"]*)"[^>]*>', chk)
print('Sections in test_checkpoint.html:', sections)

# check horizontal track
m_track = re.search(r'class="[^"]*horizontal-track[^"]*"', chk)
print('Horizontal track present:', bool(m_track))

# check projects in test_checkpoint.html
print('Has projects/deck in test_checkpoint.html:', 'projects' in chk.lower())
