# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos_pop = idx.find('</style>', idx.find('id="portfolio-project-pop"'))
pos_page = idx.find('class="page-w"')
print("Between pop style and page-w in index.html:")
print(idx[pos_pop+8:pos_page])
