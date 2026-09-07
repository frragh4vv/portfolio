# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = list(re.finditer(r'<div class="[^"]*highlight-experience-col[^"]*">', text))
for i, m in enumerate(matches):
    print(f"Col {i+1}:", m.group(0))

# Let's replace:
# 1st: is-stagger-top
# 2nd: is-stagger-bottom
# 3rd: is-stagger-top is-theme-light
# 4th: is-stagger-bottom is-theme-light
if len(matches) == 4:
    new_classes = [
        '<div class="horizontal-grid-col highlight-experience-col is-stagger-top">',
        '<div class="horizontal-grid-col highlight-experience-col is-stagger-bottom">',
        '<div class="horizontal-grid-col highlight-experience-col is-stagger-top is-theme-light">',
        '<div class="horizontal-grid-col highlight-experience-col is-stagger-bottom is-theme-light">'
    ]
    # Replace from back to front so indices don't shift
    for i in reversed(range(4)):
        m = matches[i]
        text = text[:m.start()] + new_classes[i] + text[m.end():]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Directly assigned staggered classes to all 4 columns!")
