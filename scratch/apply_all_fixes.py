# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update the deck section background:
# Change transparent/white background to dark site aesthetic matching Lando Norris
html = html.replace(
    '<section id="projects-deck-section" class="s" style="background: transparent !important; position: relative; overflow: visible; padding: 7rem 0 10rem 0; border-top: 1px solid rgba(255,255,255,0.08);">',
    '<section id="projects-deck-section" class="s" style="background: #0d130e !important; position: relative; overflow: hidden; padding: 7rem 0 9rem 0; border-top: 1px solid rgba(210, 255, 0, 0.15); border-bottom: 1px solid rgba(210, 255, 0, 0.15);">'
)

# Also update the heading colors inside deck section so they stand out boldly on the dark background
old_deck_header = '''      <div style="font-family: 'Brier', sans-serif; font-size: 1.05rem; color: #2d552e; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; font-weight: 700;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: var(--color--dark-green, #171f18); letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: #2b6127; text-decoration: underline; text-decoration-color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(23, 31, 24, 0.82); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55; font-weight: 500;">
        Interactive systems showcase : hover cards to lift from deck and inspect architectures, latencies, and production stacks.
      </p>'''

new_deck_header = '''      <div style="font-family: 'Brier', sans-serif; font-size: 1.05rem; color: var(--color--lime); letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; font-weight: 700;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: #ffffff; letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: var(--color--lime); text-decoration: underline; text-decoration-color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(255, 255, 255, 0.78); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55; font-weight: 500;">
        Interactive systems showcase : hover cards to fan out and inspect architectures, latencies, and production stacks.
      </p>'''

html = html.replace(old_deck_header, new_deck_header)

# 2. Update deck card CSS to be an authentic, overlapping fanned deck (like Lando socials) instead of wide tabs:
old_deck_css = '''  /* Natural Fanned Rest Positions */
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
  }'''

new_deck_css = '''  /* Authentic Overlapping Lando-Style Fanned Deck */
  .interactive-cards-deck {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    width: 100%;
    min-height: 40rem;
    padding: 3rem 0;
    perspective: 1400px;
    perspective-origin: center center;
  }
  .deck-card {
    position: absolute;
    width: 21.5rem;
    height: 33rem;
    background: #131b14;
    border-radius: 2.25rem;
    overflow: hidden;
    border: 1px solid rgba(210, 255, 0, 0.28);
    box-shadow: -8px 18px 45px rgba(0, 0, 0, 0.85);
    display: flex;
    flex-direction: column;
    cursor: pointer;
    text-align: left;
    transform-origin: center bottom;
    transition: transform 0.42s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.35s ease;
    user-select: none;
    will-change: transform;
  }
  /* Overlapping fan like real cards */
  .deck-card.card-1 {
    transform: translateX(-9.5rem) translateY(1.5rem) rotate(-11deg) scale(0.94);
    z-index: 1;
  }
  .deck-card.card-2 {
    transform: translateX(-3.2rem) translateY(0.3rem) rotate(-3.5deg) scale(0.98);
    z-index: 2;
  }
  .deck-card.card-3 {
    transform: translateX(3.2rem) translateY(0.3rem) rotate(3.5deg) scale(0.98);
    z-index: 3;
  }
  .deck-card.card-4 {
    transform: translateX(9.5rem) translateY(1.5rem) rotate(11deg) scale(0.94);
    z-index: 4;
  }

  /* Interactive Spread on Deck Hover */
  .interactive-cards-deck:hover .deck-card.card-1 {
    transform: translateX(-15.5rem) translateY(1rem) rotate(-14deg) scale(0.95);
  }
  .interactive-cards-deck:hover .deck-card.card-2 {
    transform: translateX(-5.2rem) translateY(0.1rem) rotate(-4.5deg) scale(0.98);
  }
  .interactive-cards-deck:hover .deck-card.card-3 {
    transform: translateX(5.2rem) translateY(0.1rem) rotate(4.5deg) scale(0.98);
  }
  .interactive-cards-deck:hover .deck-card.card-4 {
    transform: translateX(15.5rem) translateY(1rem) rotate(14deg) scale(0.95);
  }

  /* Single Card Hover: Elevate & Spotlight */
  .interactive-cards-deck .deck-card:hover {
    z-index: 50 !important;
    transform: translateY(-3.8rem) rotate(0deg) scale(1.06) !important;
    box-shadow: 0 35px 80px rgba(0, 0, 0, 0.95), 0 0 45px rgba(210, 255, 0, 0.5) !important;
    border-color: var(--color--lime) !important;
  }'''

html = html.replace(old_deck_css, new_deck_css)

# 3. Horizontal track text contrast & staggered off-alignment:
# Make sure is-theme-light has prominent dark typography and dark pill backgrounds
# and ensure dark mode items have vibrant white & lime styling
old_light_theme = '''  /* --- LIGHT THEME STYLING FOR HIGHLIGHTS 3 & 4 (ON WHITE BACKGROUND) --- */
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
  }'''

new_light_theme = '''  /* --- LIGHT THEME STYLING FOR HIGHLIGHTS 3 & 4 (CRISP CONTRAST ON LIGHT TRACK) --- */
  .highlight-experience-col.is-theme-light .text-eyebrow {
    color: #1b261c !important;
    font-weight: 800 !important;
    letter-spacing: 0.08em;
  }
  .highlight-experience-col.is-theme-light .highlight-img-w {
    border: 1px solid rgba(20, 32, 21, 0.3) !important;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.18) !important;
    background: #d8ded5 !important;
  }
  .highlight-experience-col.is-theme-light:hover .highlight-img-w {
    border-color: #18331a !important;
    box-shadow: 0 24px 50px rgba(0, 0, 0, 0.25), 0 0 25px rgba(27, 61, 29, 0.25) !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-tag {
    color: #1f4f21 !important;
    font-weight: 900 !important;
    letter-spacing: 0.12em;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-title {
    color: #0c140d !important;
    font-weight: 900 !important;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-text {
    color: #1a251b !important;
    font-weight: 600 !important;
    line-height: 1.5;
  }
  .highlight-experience-col.is-theme-light .highlight-inline-pills span {
    background: #1c2e1e !important;
    color: #d2ff00 !important;
    border: 1px solid #1c2e1e !important;
    font-weight: 800 !important;
  }'''

html = html.replace(old_light_theme, new_light_theme)

# Staggered offsets for the 4 highlights to give the dynamic off-aligned rhythm:
# 1: is-stagger-top (high)
# 2: is-stagger-bottom (low)
# 3: is-stagger-top (high)
# 4: is-stagger-bottom (low)
html = html.replace(
    '/* Staggered Vertical Rhythm */\n  .horizontal-track {\n    display: flex;\n    height: 100%;\n    align-items: stretch;\n  }\n  .highlight-experience-col.is-stagger-top {\n    align-self: flex-start;\n    margin-top: 4vh;\n    margin-bottom: auto;\n  }\n  .highlight-experience-col.is-stagger-bottom {\n    align-self: flex-end;\n    margin-top: auto;\n    margin-bottom: 7vh;\n  }',
    '/* Staggered Vertical Rhythm (Authentic Off-Aligned Flow) */\n  .horizontal-track {\n    display: flex;\n    height: 100%;\n    align-items: stretch;\n  }\n  .highlight-experience-col.is-stagger-top {\n    align-self: flex-start;\n    margin-top: 5vh;\n    margin-bottom: auto;\n    transform: translateY(0);\n  }\n  .highlight-experience-col.is-stagger-bottom {\n    align-self: flex-end;\n    margin-top: auto;\n    margin-bottom: 9vh;\n    transform: translateY(2.5vh);\n  }'
)

# 4. Email button alignment in contact section:
# Move it slightly to the right to line up with the text's starting point:
# Replace margin-left: 1.15rem with margin-left: 2rem or whatever aligns with the text
html = html.replace(
    'class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 1.15rem;"',
    'class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 1.85rem;"'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html successfully!")
