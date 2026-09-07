# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
idx = text.find('class="otot-home-layout"')
if idx != -1:
    end_idx = text.find('<!-- END OF SECTION 4', idx)
    section_html = text[idx:end_idx]
    print("Found contact section HTML:")
    print(section_html)
