# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Bizence National Hackathon')
print(text[idx-400:idx+400])
