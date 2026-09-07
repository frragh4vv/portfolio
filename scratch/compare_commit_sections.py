# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('test_checkpoint.html', 'r', encoding='utf-8') as f:
    chk = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

import re

print("=== CHECKING SECTIONS IN IDX ===")
# 1. Deck section
has_deck = 'projects-deck-section' in idx
print("idx has projects-deck-section:", has_deck)
if has_deck:
    m = re.search(r'<section id="projects-deck-section".*?</section>', idx, re.DOTALL)
    print("  deck section length:", len(m.group(0)) if m else 'None')

# 2. Horizontal track
m_chk_track = re.search(r'<div class="horizontal-track".*?<!-- END OF SECTION 3', chk, re.DOTALL)
if not m_chk_track:
    m_chk_track = re.search(r'<div class="horizontal-track".*?</div>\s*</div>\s*</div>', chk, re.DOTALL)

m_idx_track = re.search(r'<div class="horizontal-track".*?<!-- END OF SECTION 3', idx, re.DOTALL)
if not m_idx_track:
    m_idx_track = re.search(r'<div class="horizontal-track".*?</div>\s*</div>\s*</div>', idx, re.DOTALL)

print("chk track length:", len(m_chk_track.group(0)) if m_chk_track else 'None')
print("idx track length:", len(m_idx_track.group(0)) if m_idx_track else 'None')

# 3. Section 4 (Contact)
m_chk_s4 = re.search(r'(<!-- SECTION 4: CONTACT & REACH OUT.*?</section>)', chk, re.DOTALL)
m_idx_s4 = re.search(r'(<!-- SECTION 4: CONTACT & REACH OUT.*?</section>)', idx, re.DOTALL)
if not m_idx_s4:
    m_idx_s4 = re.search(r'(<section[^>]*id="contact-reach-out".*?</section>)', idx, re.DOTALL)
if not m_idx_s4:
    m_idx_s4 = re.search(r'(data-otot-section.*?</div>\s*</div>\s*</div>)', idx, re.DOTALL)

print("chk s4 length:", len(m_chk_s4.group(0)) if m_chk_s4 else 'None')
print("idx s4 length:", len(m_idx_s4.group(0)) if m_idx_s4 else 'None')

# 4. Hero section
m_chk_hero = re.search(r'<section data-section="home-hero".*?</section>', chk, re.DOTALL)
m_idx_hero = re.search(r'<section data-section="home-hero".*?</section>', idx, re.DOTALL)
print("chk hero length:", len(m_chk_hero.group(0)) if m_chk_hero else 'None')
print("idx hero length:", len(m_idx_hero.group(0)) if m_idx_hero else 'None')

# 5. Head styles
m_chk_pop = re.search(r'<style id="portfolio-project-pop">.*?</style>', chk, re.DOTALL)
m_idx_pop = re.search(r'<style id="portfolio-project-pop">.*?</style>', idx, re.DOTALL)
print("chk pop style length:", len(m_chk_pop.group(0)) if m_chk_pop else 'None')
print("idx pop style length:", len(m_idx_pop.group(0)) if m_idx_pop else 'None')
