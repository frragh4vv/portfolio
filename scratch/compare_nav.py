# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos_style = idx.find('</style>')
pos_main = idx.find('<main')
content = idx[pos_style+8:pos_main]
print('Length between style and main in index.html:', len(content))
print(content[:2500])
