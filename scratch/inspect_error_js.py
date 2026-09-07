# -*- coding: utf-8 -*-
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

lines = js.splitlines()
print('Total lines in gold.js:', len(lines))
# Let's find 5466
if len(lines) >= 5466:
    line_5466 = lines[5465] # 0-indexed
    print('Line 5466 length:', len(line_5466))
    idx = line_5466.find('transition-btn')
    print('Around transition-btn on line 5466:')
    print(line_5466[max(0, idx-200):min(len(line_5466), idx+200)])
