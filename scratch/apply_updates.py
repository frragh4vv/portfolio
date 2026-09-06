import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Backup index.html before edits
with open('index.html.backup2', 'w', encoding='utf-8') as f:
    f.write(html)

# A. Remove signature rive canvas
signature_regex = r'<div class="marquee-gl-rive-target"><div class="marquee-gl-rive-w w-embed"><canvas data-rive-object[\s\S]*?data-rive-file="signature"[\s\S]*?</canvas></div></div>'
assert re.search(signature_regex, html), "Signature rive canvas not found!"
html = re.sub(signature_regex, '<div class="marquee-gl-rive-target"></div>', html)

# B. Remove reef rive canvas in impact-icon-w
reef_impact_regex = r'<div class="impact-icon-w"><div class="base-helmet-rive-w"><div data-rive-placeholder="" class="base-helmet-rive w-embed"><svg id="Layer_1"[\s\S]*?</svg></div><div class="base-helmet-rive w-embed"><canvas data-rive-object[\s\S]*?data-rive-file="reef"[\s\S]*?</canvas></div></div>'
assert re.search(reef_impact_regex, html), "Reef impact canvas not found!"
html = re.sub(reef_impact_regex, '<div class="impact-icon-w"><div style="font-family: \'Brier\', sans-serif; font-size: 1.25rem; color: var(--color--lime); letter-spacing: 0.1em; padding-bottom: 0.5rem;">// CREATIVE TECH</div>', html)

# C. Remove reef rive in hero next-race row
reef_hero_regex = r'<div data-gl-helmet="hover" class="home-hero-next-race-row is-2"><div class="base-helmet-rive-w"><div class="base-helmet-rive w-embed"><canvas data-rive-object[\s\S]*?data-rive-file="reef"[\s\S]*?</canvas></div></div>'
if re.search(reef_hero_regex, html):
    html = re.sub(reef_hero_regex, '<div data-gl-helmet="hover" class="home-hero-next-race-row is-2">', html)

# D. Remove otot-home-img elements (lando helmet & lando head)
otot_imgs_regex = r'<div class="otot-home-bg"><div class="otot-home-img-w is-1"><img src="./images/67d18655b032045a4dc78e53_ln4-hp-lando-helmet\.webp"[\s\S]*?</div><div class="otot-home-img-w is-2"><img src="./images/67d18655b032045a4dc78e56_ln4-hp-lando-head\.webp"[\s\S]*?</div></div>'
assert re.search(otot_imgs_regex, html), "OTOT profile images not found!"
html = re.sub(otot_imgs_regex, '<div class="otot-home-bg"></div>', html)

# E. Add data-gl-helmet="hover" to hero canvas
html = html.replace('<div data-gl="head" data-sticky-hero="canvas" class="gl-canvas"></div>', '<div data-gl="head" data-gl-helmet="hover" data-sticky-hero="canvas" class="gl-canvas"></div>')
html = html.replace('<section data-hero-animation-container="" class="s home-hero">', '<section data-hero-animation-container="" data-gl-helmet="hover" class="s home-hero">')

# F. Inject Pop on Hover CSS for project cards
pop_css = """
<style id="portfolio-project-pop">
  /* Project Cards Interactive Pop on Hover */
  .horizontal-item-w {
    transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1), filter 0.45s ease !important;
    cursor: pointer;
    position: relative;
  }
  .horizontal-item-w:hover {
    transform: translateY(-12px) scale(1.03) !important;
    z-index: 25 !important;
  }
  .horizontal-item-img-w {
    border-radius: 8px !important;
    overflow: hidden !important;
    border: 1px solid rgba(210, 255, 0, 0.15) !important;
    transition: border-color 0.4s ease, box-shadow 0.4s ease, transform 0.4s ease !important;
    background-color: #12140d;
  }
  .horizontal-item-w:hover .horizontal-item-img-w {
    border-color: rgba(210, 255, 0, 0.85) !important;
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.7), 0 0 35px rgba(210, 255, 0, 0.28) !important;
  }
  .horizontal-item-img-w img.image.is-horizontal-scroll {
    transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), filter 0.4s ease !important;
    filter: brightness(0.92) contrast(1.02);
  }
  .horizontal-item-w:hover .horizontal-item-img-w img.image.is-horizontal-scroll {
    filter: brightness(1.08) contrast(1.08) !important;
  }
  .horizontal-item-w .eyebrow-w .text-eyebrow {
    transition: color 0.35s ease, text-shadow 0.35s ease, transform 0.35s ease !important;
  }
  .horizontal-item-w:hover .eyebrow-w .text-eyebrow {
    color: var(--color--lime) !important;
    text-shadow: 0 0 14px rgba(210, 255, 0, 0.7) !important;
    transform: translateX(4px);
  }
</style>
"""

html = html.replace('</head>', pop_css + '\n</head>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html successfully!")


# 2. Update js/lando.OFF+BRAND.gold.js
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Backup js
with open('js/lando.OFF+BRAND.gold.js.backup2', 'w', encoding='utf-8') as f:
    f.write(js)

# A. Update background flowing text in carouselScene
orig_carousel = 'TEXT_TOP:"WE DID IT AT HOME WE DID IT AT HOME",TEXT_BOTTOM:"A BRITISH GP WEEKEND I WILL REMEMBER FOREVER"'
new_carousel = 'TEXT_TOP:"RAGHAV // FULL STACK 3D DEVELOPER // ARCHITECTURE // 2026",TEXT_BOTTOM:"FAST MODERN INTERACTIVE EXPERIENCES"'
assert orig_carousel in js, "Original carousel text not found in gold.js!"
js = js.replace(orig_carousel, new_carousel)

# B. Update helmetHover() to listen to hero and head canvas
orig_helmet_hover = 'helmetHover(){this.helmetRevealValue=1;let A=document.querySelectorAll(\'[data-gl-helmet="hover"]\'),Q=null;'
new_helmet_hover = 'helmetHover(){this.helmetRevealValue=1;let A=document.querySelectorAll(\'[data-gl-helmet="hover"], .home-hero, [data-gl="head"], .gl-canvas\'),Q=null;'
assert orig_helmet_hover in js, "Original helmetHover function not found in gold.js!"
js = js.replace(orig_helmet_hover, new_helmet_hover)

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Updated js/lando.OFF+BRAND.gold.js successfully!")
