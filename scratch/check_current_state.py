# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

print("Length:", len(text))
for m in re.finditer(r'<section[^>]*id=["\']([^"\']+)["\']', text):
    print("Section id:", m.group(1))

# Check horizontal section / track
m_track = re.search(r'(<div[^>]*class=["\'][^"\']*horizontal-track[^"\']*["\'].*?<!-- END OF SECTION)', text, re.DOTALL)
if not m_track:
    m_track = re.search(r'(<div[^>]*class=["\'][^"\']*horizontal-track[^"\']*["\'].*?</div>\s*</div>\s*</div>)', text, re.DOTALL)
if m_track:
    print("\n--- TRACK SNIPPET (first 1000 chars) ---")
    print(m_track.group(1)[:1000])

# Check deck section
m_deck = re.search(r'(<section[^>]*id=["\']projects-deck-section["\'].*?</section>)', text, re.DOTALL)
if m_deck:
    print("\n--- DECK SECTION (first 1000 chars) ---")
    print(m_deck.group(1)[:1000])

# Check contact / footer / email
m_contact = re.search(r'(<section[^>]*id=["\']contact["\'].*?</section>)', text, re.DOTALL)
if not m_contact:
    m_contact = re.search(r'(<div[^>]*class=["\'][^"\']*contact[^"\']*["\'].*?</div>)', text, re.DOTALL)
    if not m_contact:
        m_contact = re.search(r'(LET\'S CONNECT.*?</div>\s*</div>)', text, re.DOTALL | re.IGNORECASE)
if m_contact:
    print("\n--- CONTACT SNIPPET ---")
    print(m_contact.group(1)[:1000])
