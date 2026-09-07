# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# -----------------------------------------------------------------------------
# 1. Contact Section: Flush Email Pill Alignment (margin-left: 1.15rem)
# -----------------------------------------------------------------------------
content = re.sub(
    r'class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: [0-9.]+rem;"',
    'class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 1.15rem;"',
    content
)
print("1. Contact section updated with margin-left: 1.15rem")

# -----------------------------------------------------------------------------
# 2. Deck Section Background: Restore Transparent WebGL Contour Canvas
# -----------------------------------------------------------------------------
content = re.sub(
    r'<section id="projects-deck-section"[^>]*>',
    '<section id="projects-deck-section" class="s" style="background: transparent !important; position: relative; overflow: visible; padding: 7rem 0 10rem 0; border-top: 1px solid rgba(255,255,255,0.08);">',
    content,
    count=1
)
print("2. Deck section restored to transparent background with live WebGL contours")

# -----------------------------------------------------------------------------
# 3. Deck Header Typography: Bold Dark Forest Green on Light Contour Canvas
# -----------------------------------------------------------------------------
new_deck_header = '''      <div style="font-family: 'Brier', sans-serif; font-size: 1.05rem; color: #2d552e; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; font-weight: 700;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: var(--color--dark-green, #171f18); letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: #2b6127; text-decoration: underline; text-decoration-color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(23, 31, 24, 0.82); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55; font-weight: 500;">
        Interactive systems showcase &mdash; hover cards to lift from deck and inspect architectures, latencies, and production stacks.
      </p>'''

content = re.sub(
    r'<div style="[^"]*">// FEATURED SYSTEMS</div>\s*<h2[^>]*>.*?</h2>\s*<p[^>]*>.*?</p>',
    new_deck_header,
    content,
    count=1,
    flags=re.DOTALL
)
print("3. Deck header restored to crisp forest green typography with lime accents")

# -----------------------------------------------------------------------------
# 4. Horizontal Track Highlight Classes:
#    Col 1 (Bizence): is-stagger-top
#    Col 2 (MitKat): is-stagger-bottom
#    Col 3 (Hands In Tech): is-stagger-top is-theme-light
#    Col 4 (Freelance): is-stagger-bottom is-theme-light
# -----------------------------------------------------------------------------
# Col 1
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s*[^"]*(">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w c-green-off-white-2">\s*<div split-text="lines" class="text-eyebrow">COMPETITION // 1ST PLACE WINNER)',
    r'\1 is-stagger-top\2',
    content
)
# Col 2
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s*[^"]*(">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w c-green-off-white-2">\s*<div split-text="lines" class="text-eyebrow">INTERNSHIP // AI ENGINEER)',
    r'\1 is-stagger-bottom\2',
    content
)
# Col 3
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s*[^"]*(">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w">\s*<div split-text="lines" class="text-eyebrow">INTERNSHIP // DATA ENGINEER)',
    r'\1 is-stagger-top is-theme-light\2',
    content
)
# Col 4
content = re.sub(
    r'(<div class="horizontal-grid-col highlight-experience-col)\s*[^"]*(">\s*<div class="horizontal-item-w highlight-card-item">\s*<div class="horizontal-item-layout">\s*<div class="eyebrow-w">\s*<div split-text="lines" class="text-eyebrow">FREELANCE // CLIENT SYSTEMS)',
    r'\1 is-stagger-bottom is-theme-light\2',
    content
)
print("4. Column stagger classes verified and updated")

# -----------------------------------------------------------------------------
# 5. Restore CSS in #portfolio-project-pop:
#    - True Stagger rhythm (Highlight 1: 4vh, Highlight 2: 7vh)
#    - Crisp .is-theme-light styling
#    - Authentic 3D Fanned Deck (-9deg, -3deg, +3deg, +9deg)
#    - Zero-jitter elevation (translateY(-2.8rem) rotate(0deg))
# -----------------------------------------------------------------------------
verified_css_block = '''  /* Highlights Experience Columns with Inline Descriptions */
  .highlight-experience-col {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-start;
    gap: 1.15rem;
    width: 26rem;
    flex-shrink: 0;
    transition: transform 0.3s ease;
  }
  /* Staggered Vertical Rhythm */
  .horizontal-track {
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
  }

  .highlight-card-item {
    width: 100%;
  }
  .highlight-img-w {
    width: 100%;
    height: 16.5rem;
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(210, 255, 0, 0.25);
    background: #111712;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6);
    transition: transform 0.4s ease, border-color 0.4s ease, box-shadow 0.4s ease;
  }
  .highlight-card-item:hover .highlight-img-w {
    transform: scale(1.025);
    border-color: var(--color--lime);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 25px rgba(210, 255, 0, 0.3);
  }
  .highlight-img-w img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
  .highlight-inline-desc {
    padding: 0.25rem 0.25rem 0 0.25rem;
    width: 100%;
  }
  .highlight-inline-tag {
    font-family: 'MonaSans', monospace;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--color--lime);
    margin-bottom: 0.35rem;
  }
  .highlight-inline-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.01em;
    line-height: 1.1;
    margin: 0 0 0.5rem 0;
  }
  .highlight-inline-text {
    font-family: 'MonaSans', sans-serif;
    font-size: 0.85rem;
    color: rgba(255, 255, 255, 0.82);
    line-height: 1.45;
    margin: 0 0 0.75rem 0;
  }
  .highlight-inline-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }
  .highlight-inline-pills span {
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    color: rgba(255, 255, 255, 0.75);
    background: rgba(255, 255, 255, 0.08);
    padding: 0.2rem 0.55rem;
    border-radius: 4px;
  }

  /* --- LIGHT THEME STYLING FOR HIGHLIGHTS 3 & 4 (ON WHITE BACKGROUND) --- */
  .highlight-experience-col.is-theme-light .text-eyebrow {
    color: #1a291b !important;
    font-weight: 700 !important;
  }
  .highlight-experience-col.is-theme-light .highlight-img-w {
    border: 1px solid rgba(22, 35, 23, 0.22) !important;
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.12) !important;
    background: #eef2ed !important;
  }
  .highlight-experience-col.is-theme-light:hover .highlight-img-w {
    border-color: #274728 !important;
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.18), 0 0 20px rgba(39, 71, 40, 0.2) !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-tag {
    color: #2d552e !important;
    font-weight: 800 !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-title {
    color: #121d13 !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-text {
    color: #203022 !important;
    font-weight: 500 !important;
    opacity: 0.92 !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-pills span {
    background: rgba(18, 29, 19, 0.08) !important;
    color: #121d13 !important;
    border: 1px solid rgba(18, 29, 19, 0.22) !important;
    font-weight: 700 !important;
  }

  /* --- AUTHENTIC 3D FANNED CARDS DECK (ZERO-JITTER HITBOX ARCHITECTURE) --- */
  .interactive-cards-deck {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    width: 100%;
    min-height: 38rem;
    padding: 3rem 0;
    perspective: 1200px;
    perspective-origin: center center;
  }
  .deck-card {
    position: absolute;
    width: 20.5rem;
    height: 32rem;
    background: #111713;
    border-radius: 1.5rem;
    overflow: hidden;
    border: 1px solid rgba(210, 255, 0, 0.22);
    box-shadow: 0 22px 50px rgba(0, 0, 0, 0.75), 0 0 20px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    cursor: pointer;
    text-align: left;
    transform-origin: center 85%;
    transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.35s ease;
    user-select: none;
    will-change: transform;
  }
  /* Natural Fanned Rest Positions */
  .deck-card.card-1 {
    transform: translateX(-19rem) rotate(-9deg) translateY(1.4rem);
    z-index: 1;
  }
  .deck-card.card-2 {
    transform: translateX(-6.5rem) rotate(-3deg) translateY(0.2rem);
    z-index: 2;
  }
  .deck-card.card-3 {
    transform: translateX(6.5rem) rotate(3deg) translateY(0.2rem);
    z-index: 3;
  }
  .deck-card.card-4 {
    transform: translateX(19rem) rotate(9deg) translateY(1.4rem);
    z-index: 4;
  }

  /* Zero-Jitter Elevation on Hover */
  .deck-card:hover {
    z-index: 30 !important;
    box-shadow: 0 35px 75px rgba(0, 0, 0, 0.9), 0 0 35px rgba(210, 255, 0, 0.45) !important;
    border-color: var(--color--lime) !important;
  }
  .deck-card.card-1:hover {
    transform: translateX(-19rem) translateY(-2.8rem) rotate(0deg);
  }
  .deck-card.card-2:hover {
    transform: translateX(-6.5rem) translateY(-2.8rem) rotate(0deg);
  }
  .deck-card.card-3:hover {
    transform: translateX(6.5rem) translateY(-2.8rem) rotate(0deg);
  }
  .deck-card.card-4:hover {
    transform: translateX(19rem) translateY(-2.8rem) rotate(0deg);
  }

  .deck-card-media {
    position: relative;
    height: 180px;
    width: 100%;
    overflow: hidden;
    background: #090d0a;
  }
  .deck-card-media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
  }
  .deck-card:hover .deck-card-media img {
    transform: scale(1.05);
  }
  .deck-card-badge {
    position: absolute;
    bottom: 0.65rem;
    left: 0.85rem;
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color--lime);
    background: rgba(12, 16, 13, 0.92);
    padding: 0.2rem 0.55rem;
    border-radius: 4px;
    border: 1px solid rgba(210, 255, 0, 0.35);
  }
  .deck-card-content {
    padding: 1.35rem 1.4rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
  }
  .deck-card-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-size: 1.25rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.01em;
    line-height: 1.15;
  }
  .deck-card-desc {
    font-family: 'MonaSans', sans-serif;
    font-size: 0.84rem;
    color: rgba(255, 255, 255, 0.8);
    line-height: 1.45;
    margin: 0.65rem 0 1rem 0;
  }
  .deck-card-stack {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-bottom: 1rem;
  }
  .deck-card-stack span {
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    color: rgba(255, 255, 255, 0.75);
    background: rgba(255, 255, 255, 0.07);
    padding: 0.2rem 0.5rem;
    border-radius: 3px;
  }
  .deck-card-link {
    font-family: 'MonaSans', monospace;
    font-size: 0.75rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color--lime) !important;
    text-decoration: none;
    transition: color 0.2s ease, text-shadow 0.2s ease;
  }
  .deck-card-link:hover {
    color: #ffffff !important;
    text-shadow: 0 0 12px var(--color--lime);
  }'''

# Replace from /* Highlights Experience Columns through to </style> of #portfolio-project-pop
content = re.sub(
    r'/\*\s*Highlights Experience Columns.*?(?=</style>)',
    verified_css_block.strip() + '\n',
    content,
    count=1,
    flags=re.DOTALL
)
print("5. CSS in #portfolio-project-pop replaced with verified clean styles")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated index.html successfully!")
