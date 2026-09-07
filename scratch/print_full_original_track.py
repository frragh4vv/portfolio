# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    backup = f.read()

import re

# Find horizontal-track
start = backup.find('class="horizontal-track"')
if start != -1:
    end = backup.find('<!-- END OF SECTION', start)
    if end == -1:
        end = backup.find('</section>', start)
    print("Full original track:")
    print(backup[start:start+4000])
