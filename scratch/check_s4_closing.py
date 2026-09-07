# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('is-otot-home')
end_idx = text.find('</section>', idx)
print("Section 4 closing in backup:")
print(text[end_idx-100:end_idx+200])
