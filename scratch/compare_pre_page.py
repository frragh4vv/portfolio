# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('test_checkpoint.html', 'r', encoding='utf-8') as f:
    chk = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

import re

def get_pre_page(html):
    # Find from </style> of portfolio-project-pop to class="page-w"
    pop_end = html.find('</style>', html.find('id="portfolio-project-pop"'))
    page_start = html.find('class="page-w"')
    return html[pop_end+8:page_start]

chk_pre = get_pre_page(chk)
idx_pre = get_pre_page(idx)

print('chk pre-page len:', len(chk_pre))
print('idx pre-page len:', len(idx_pre))

with open('scratch/chk_pre.html', 'w', encoding='utf-8') as f:
    f.write(chk_pre)

with open('scratch/idx_pre.html', 'w', encoding='utf-8') as f:
    f.write(idx_pre)

print('Saved scratch/chk_pre.html and scratch/idx_pre.html')
