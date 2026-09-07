# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('is-callout-socials')
end_idx = text.find('</section>', idx)
print("After is-callout-socials:")
print(text[end_idx:end_idx+600])
