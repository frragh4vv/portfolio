# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('test_checkpoint.html', 'r', encoding='utf-8') as f:
    chk = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

import re

# 1. Scripts at bottom
def get_bottom_scripts(html):
    pos = html.find('</body>')
    return html[pos-2500:pos]

print("=== BOTTOM OF TEST_CHECKPOINT ===")
print(get_bottom_scripts(chk)[:600])

print("\n=== BOTTOM OF INDEX.HTML ===")
print(get_bottom_scripts(idx)[:600])
