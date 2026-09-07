# -*- coding: utf-8 -*-
html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem;">'
replacement = '<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 0.65rem;">'

count = content.count(target)
if count > 0:
    content = content.replace(target, replacement)
    print(f"Replaced {count} instances of contact-links-layout with margin-left: 0.65rem")
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
else:
    print("Target not found!")
