# -*- coding: utf-8 -*-
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

idx = js.find('data-social-callout="wrap"')
if idx != -1:
    print(js[idx+700:idx+2000])
