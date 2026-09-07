# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# -----------------------------------------------------------------------------
# 1. Update Contact Margin: 1.15rem for exact pixel-flush alignment with 'Available'
# -----------------------------------------------------------------------------
content = content.replace('margin-left: 0.65rem;', 'margin-left: 1.15rem;')
print("1. Updated contact links margin to 1.15rem")

# -----------------------------------------------------------------------------
# 2. Update Deck Section Title & Text for High Contrast on Light Contour Canvas
# -----------------------------------------------------------------------------
old_deck_header = '''      <div style="font-family: 'Brier', sans-serif; font-size: 1rem; color: var(--color--lime); letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: #ffffff; letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(255, 255, 255, 0.8); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55;">
        Interactive systems showcase &mdash; hover cards to lift from deck and inspect architectures, latencies, and production stacks.
      </p>'''

new_deck_header = '''      <div style="font-family: 'Brier', sans-serif; font-size: 1.05rem; color: #2d552e; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; font-weight: 700;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: var(--color--dark-green, #171f18); letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: #2b6127; text-decoration: underline; text-decoration-color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(23, 31, 24, 0.82); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55; font-weight: 500;">
        Interactive systems showcase &mdash; hover cards to lift from deck and inspect architectures, latencies, and production stacks.
      </p>'''

if old_deck_header in content:
    content = content.replace(old_deck_header, new_deck_header)
    print("2. Updated deck header to high-contrast dark green on light contour canvas")
else:
    print("WARNING: old_deck_header not found, trying regex")
    content = re.sub(
        r'<div style="[^"]*">// FEATURED SYSTEMS</div>\s*<h2[^>]*>.*?</h2>\s*<p[^>]*>.*?</p>',
        new_deck_header,
        content,
        count=1,
        flags=re.DOTALL
    )

# -----------------------------------------------------------------------------
# 3. Ensure Stagger Classes on Horizontal Columns:
#    Col 1 (Bizence): is-stagger-top
#    Col 2 (MitKat): is-stagger-bottom
#    Col 3 (Hands In Tech): is-stagger-top is-theme-light
#    Col 4 (Freelance): is-stagger-bottom is-theme-light
# -----------------------------------------------------------------------------
# Find and fix Col 2 (MitKat)
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s+is-stagger-[a-z]+(">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w c-green-off-white-2">\s*<div split-text="lines" class="text-eyebrow">INTERNSHIP // AI ENGINEER)',
    r'\1 is-stagger-bottom\2',
    content
)

# Find and fix Col 4 (Freelance)
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s+is-stagger-[a-z]+(\s+is-theme-light">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w">\s*<div split-text="lines" class="text-eyebrow">FREELANCE // CLIENT SYSTEMS)',
    r'\1 is-stagger-bottom\2',
    content
)
print("3. Applied alternating is-stagger-top and is-stagger-bottom to columns")

# -----------------------------------------------------------------------------
# 4. Update CSS:
#    Make sure .horizontal-track has height: 100% and flex alignment for stagger
# -----------------------------------------------------------------------------
old_stagger_css = '''.highlight-experience-col.is-stagger-top {
    align-self: flex-start;
    margin-top: 6vh;
  }
  .highlight-experience-col.is-stagger-bottom {
    align-self: flex-end;
    margin-bottom: 8vh;
  }'''

new_stagger_css = '''.horizontal-track {
    display: flex;
    height: 100%;
    align-items: stretch;
  }
  .highlight-experience-col.is-stagger-top {
    align-self: flex-start;
    margin-top: 4vh;
    margin-bottom: auto;
  }
  .highlight-experience-col.is-stagger-bottom {
    align-self: flex-end;
    margin-top: auto;
    margin-bottom: 7vh;
  }'''

if old_stagger_css in content:
    content = content.replace(old_stagger_css, new_stagger_css)
    print("4. Updated CSS for true vertical stagger rhythm")
else:
    # Try regex
    content = re.sub(
        r'\.highlight-experience-col\.is-stagger-top\s*\{[^}]*\}\s*\.highlight-experience-col\.is-stagger-bottom\s*\{[^}]*\}',
        new_stagger_css,
        content
    )
    print("4. Updated CSS via regex")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated index.html successfully!")
