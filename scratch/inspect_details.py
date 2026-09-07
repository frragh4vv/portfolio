# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# 1. Contact section around email
m_contact = re.search(r'(<!-- START OF SECTION 4.*?<!-- END OF SECTION 4)', text, re.DOTALL)
if not m_contact:
    m_contact = re.search(r'(<section[^>]*id=["\']contact["\'].*?</section>)', text, re.DOTALL)
if not m_contact:
    m_contact = re.search(r'(LET\'S CONNECT.*?</section>)', text, re.DOTALL | re.IGNORECASE)

print("=== CONTACT SECTION ===")
if m_contact:
    print(m_contact.group(0)[:2500])
else:
    # search around "mailto:"
    idx = text.find('mailto:')
    if idx != -1:
        print(text[idx-500:idx+1500])

# 2. Deck section
m_deck = re.search(r'(<section[^>]*id=["\']projects-deck-section["\'].*?</section>)', text, re.DOTALL)
print("\n=== DECK SECTION ===")
if m_deck:
    print(m_deck.group(0)[:3500])

# 3. Horizontal track
m_track = re.search(r'(<div class="horizontal-track">.*?</div>\s*</div>\s*</div>\s*</div>)', text, re.DOTALL)
print("\n=== HORIZONTAL TRACK (start) ===")
if m_track:
    print(m_track.group(0)[:2500])
