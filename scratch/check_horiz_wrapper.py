# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('class="horizontal-track"')
end_idx = text.find('</section>', idx)
print("index.html closing divs for horizontal track:")
print(repr(text[end_idx-100:end_idx+30]))
