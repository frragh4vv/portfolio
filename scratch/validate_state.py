import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Deck section tag
deck_tag = re.search(r'<section id="projects-deck-section"[^>]*>', text)
print('1. DECK TAG:', deck_tag.group(0) if deck_tag else 'NOT FOUND')

# 2. Deck header
deck_header = re.search(r'// FEATURED SYSTEMS.*?ENGINEERED.*?SYSTEMS DECK', text, re.DOTALL)
print('2. DECK HEADER:', 'FOUND' if deck_header else 'NOT FOUND')
if deck_header:
    print('   Header text sample:', deck_header.group(0)[:120])

# 3. Highlight columns
cols = re.findall(r'<div class="horizontal-grid-col highlight-experience-col[^>]*>', text)
print('3. HIGHLIGHT COLS (count =', len(cols), '):')
for c in cols:
    print('  ', c)

# 4. Stagger CSS
stagger_css = re.search(r'\.highlight-experience-col\.is-stagger-top\s*\{[^}]*\}', text)
print('4. STAGGER TOP CSS:', stagger_css.group(0).replace('\n', ' ') if stagger_css else 'NOT FOUND')
stagger_bot_css = re.search(r'\.highlight-experience-col\.is-stagger-bottom\s*\{[^}]*\}', text)
print('   STAGGER BOTTOM CSS:', stagger_bot_css.group(0).replace('\n', ' ') if stagger_bot_css else 'NOT FOUND')

# 5. Deck card transforms
deck_cards = re.findall(r'\.deck-card\.card-[1-4]\s*\{[^}]*\}', text)
print('5. DECK CARD CSS (count =', len(deck_cards), '):')
for dc in deck_cards:
    print('  ', dc.replace('\n', ' '))

# 6. Hover transform
hovers = re.findall(r'\.deck-card\.card-[1-4]:hover\s*\{[^}]*\}', text)
print('6. HOVER CSS (count =', len(hovers), '):')
for h in hovers:
    print('  ', h.replace('\n', ' '))

# 7. Contact links
contacts = re.findall(r'<div class="contact-links-layout"[^>]*>', text)
print('7. CONTACT LINKS:')
for cl in contacts:
    print('  ', cl)

# 8. Check is-theme-light styles
light_style = re.search(r'\.highlight-experience-col\.is-theme-light\s+\.highlight-inline-title\s*\{[^}]*\}', text)
print('8. LIGHT THEME TITLE CSS:', light_style.group(0).replace('\n', ' ') if light_style else 'NOT FOUND')
