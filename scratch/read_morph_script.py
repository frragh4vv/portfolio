# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos_body = idx.find('</body>')
last_scripts = idx[max(0, pos_body-4000):pos_body]
print("Last 4000 bytes before </body> in index.html:")
print(last_scripts)
