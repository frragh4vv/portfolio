# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Refine Vertical Sidebar Title CSS
old_vtitle_css = '''  .horizontal-vertical-header-col {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    writing-mode: vertical-rl;
    transform: rotate(180deg);
    padding: 0 3.5rem 0 1.5rem;
    height: 100%;
    flex-shrink: 0;
    user-select: none;
  }
  .horizontal-vertical-tag {
    font-family: 'Brier', sans-serif;
    font-size: 1.05rem;
    letter-spacing: 0.2em;
    color: var(--color--lime);
    text-transform: uppercase;
    margin-bottom: 1.25rem;
  }
  .horizontal-vertical-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-weight: 900;
    font-size: clamp(2.2rem, 5.2vh, 3.8rem);
    text-transform: uppercase;
    color: #ffffff;
    letter-spacing: -0.02em;
    line-height: 0.92;
    white-space: nowrap;
  }'''

new_vtitle_css = '''  .horizontal-vertical-header-col {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    writing-mode: vertical-rl;
    transform: rotate(180deg);
    padding: 2rem 3rem 2rem 1.5rem;
    height: 100%;
    flex-shrink: 0;
    user-select: none;
  }
  .horizontal-vertical-tag {
    font-family: 'Brier', sans-serif;
    font-size: 0.95rem;
    letter-spacing: 0.18em;
    color: var(--color--lime);
    text-transform: uppercase;
    margin-bottom: 1rem;
  }
  .horizontal-vertical-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-weight: 900;
    font-size: clamp(1.7rem, 4.2vh, 2.7rem);
    text-transform: uppercase;
    color: #ffffff;
    letter-spacing: -0.02em;
    line-height: 0.95;
    white-space: nowrap;
  }'''

if old_vtitle_css in content:
    content = content.replace(old_vtitle_css, new_vtitle_css)
    print("Updated vertical title CSS for comfortable viewport fit")

# 2. Refine Deck Section styling to blend seamlessly with the site aesthetic
old_deck_section_tag = '''<section id="projects-deck-section" class="s" style="background-color: var(--color--dark-green); position: relative; overflow: hidden; padding: 6rem 0 7rem 0; border-top: 1px solid rgba(255,255,255,0.06);">
  <div class="footer-bg-gradient"></div>'''

new_deck_section_tag = '''<section id="projects-deck-section" class="s" style="background: radial-gradient(circle at 50% 0%, rgba(210, 255, 0, 0.07) 0%, rgba(26, 35, 26, 1) 50%, rgba(16, 22, 16, 1) 100%); position: relative; overflow: hidden; padding: 6rem 0 8rem 0; border-top: 1px solid rgba(255,255,255,0.08);">'''

if old_deck_section_tag in content:
    content = content.replace(old_deck_section_tag, new_deck_section_tag)
    print("Replaced harsh gradient with soft ambient dark-green site background on deck")

# 3. Restore Clean Section 4 (Contact / Let's Connect)
section_4_html = '''<div data-otot-section="" class="sticky-track is-home-otot"><div class="sticky-item"><section data-otot-top="" data-designmode-white="" class="s is-otot-home"><div class="c is-otot-home"><div class="otot-home-inner"><div class="otot-home-layout"><div class="otot-home-text-col is-1"><div class="otot-home-text-w"><h2 data-anim-high="right, dark-green-tint-1" split-text="lines" class="text-impact-reg-brier">LET'S<br/></h2><h2 data-anim-high="right, dark-green-tint-1" split-text="lines" class="text-impact-reg-mona line-increase">CONNECT</h2></div><div class="otot-home-p-w"><p split-text="lines" data-anim-high="right, dark-green-tint-1, 200" class="text-body-reg-mona">Available for <strong>AI engineering</strong>, high-throughput data systems, and pragmatic intelligence platforms.</p></div></div><div class="otot-home-text-col is-2"><div class="otot-home-text-w"><h2 data-anim-high="left, dark-green-tint-1" split-text="lines" class="text-impact-reg-brier">GET IN<br/></h2><h2 data-anim-high="left, dark-green-tint-1" split-text="lines" class="text-impact-reg-mona line-increase">TOUCH</h2></div><div class="otot-home-p-w is-2"><p split-text="lines" data-anim-high="left, dark-green-tint-1, 200" class="text-body-reg-mona">Reach out directly via <strong>email</strong> or connect across developer networks below.</p><div class="contact-links-layout" style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: 1.5rem;">
  <a href="mailto:hello@raghav.dev" class="text-link-w w-inline-block" style="padding: 0.5rem 1.25rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none;">
    <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.875rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--color--dark-green-tint-1);">email</div></div>
  </a>
  <a href="https://github.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.25rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none;">
    <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.875rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--color--dark-green-tint-1);">github</div></div>
  </a>
  <a href="https://linkedin.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.25rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none;">
    <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.875rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--color--dark-green-tint-1);">linkedin</div></div>
  </a>
</div></div></div></div></div><div class="otot-home-bg"></div></div></section></div></div>'''

target_end = '<!-- END OF SECTION 4 (ON TRACK / OFF TRACK) -->'
if 'data-otot-section' not in content:
    content = content.replace(target_end, section_4_html + '\n' + target_end)
    print("Restored clean Section 4 (Contact / Let's Connect)")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Finalized layout refinements successfully!")
