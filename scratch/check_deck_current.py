import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'<section id="projects-deck-section".*?</section>', text, re.DOTALL)
if m:
    print('DECK SECTION FOUND: length', len(m.group(0)))
    print(m.group(0)[:500])
else:
    print('DECK SECTION NOT FOUND')

for c in re.findall(r'<div class="contact-links-layout"[^>]*>', text):
    print('CONTACT:', c)

style_m = re.search(r'\.highlight-experience-col.*?\.deck-card.*?\}', text, re.DOTALL)
if style_m:
    print('STYLE FOUND: length', len(style_m.group(0)))
    print(style_m.group(0)[:500])
