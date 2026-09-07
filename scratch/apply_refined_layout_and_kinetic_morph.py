# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# -----------------------------------------------------------------------------
# 1. Remove the separate vertical header section previously placed above track
# -----------------------------------------------------------------------------
separate_header_pattern = r'<!-- Vertical Header for Projects \(Smooth Transition\) -->\s*<section class="s".*?</section>\s*(?=<section data-gl-change-to)'
if re.search(separate_header_pattern, content, re.DOTALL):
    content = re.sub(separate_header_pattern, '', content, flags=re.DOTALL)
    print("Removed separate header section above horizontal track")

# -----------------------------------------------------------------------------
# 2. Rebuild the Horizontal Track with:
#    - Vertical Title Header Column at the very start (where red line was drawn)
#    - Achievement: Bizence Hackathon (is-home-1)
#    - Internship / Scraper: WhoMoved Crawler (is-home-2)
#    - Callout 1 (It doesn't matter where you start...)
#    - Freelance 1 (Ticket): Serverless Edge Ticketing (is-home-4)
#    - Freelance 2 (LLM Lite): LiteLLM Unified Gateway (is-5)
#    - Callout 2 (Obsessed with building high-throughput pipelines...)
# -----------------------------------------------------------------------------

new_horizontal_track = '''<div class="horizontal-track">
  <!-- Vertical Sidebar Header (Runs vertically along the left edge exactly where red line was drawn) -->
  <div class="horizontal-vertical-header-col">
    <div class="horizontal-vertical-tag">// HIGHLIGHTS</div>
    <div class="horizontal-vertical-title">
      MY ACHIEVEMENTS &amp; <span class="c-lime">ENGINEERED SYSTEMS</span>
    </div>
  </div>

  <div class="horizontal-grid-spacer quarter"></div>

  <!-- Column 1: Hackathon Win (Achievement) & WhoMoved Scraper (Internship) -->
  <div class="horizontal-grid-col">
    <!-- Item 1: Bizence Hackathon (Achievement) -->
    <div class="horizontal-item-w is-home-1">
      <div class="horizontal-item-layout is-home-1">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">ACHIEVEMENT // 1ST PLACE WINNER</div>
        </div>
        <div class="horizontal-item-img-w is-home-1">
          <img src="./images/projects/hackathon_bizence.webp" loading="lazy" alt="1st Place National Hackathon Winner" class="image is-horizontal-scroll"/>
        </div>
      </div>
      <!-- Speech bubble extends below image -->
      <div class="project-bubble-tooltip is-below">
        <div class="bubble-header">
          <span class="bubble-badge">1ST PLACE WINNER</span>
          <span class="bubble-date">2024</span>
        </div>
        <div class="bubble-title">Bizence National Hackathon</div>
        <ul class="bubble-bullets">
          <li>1st Place out of 100+ national teams in a 24-hr sprint.</li>
          <li>End-to-end automated business analytics prototype.</li>
          <li>Recognized for pragmatic architecture &amp; high speed.</li>
        </ul>
        <div class="bubble-footer">
          <div class="bubble-tags">
            <span class="bubble-tag">FastAPI</span>
            <span class="bubble-tag">Python</span>
            <span class="bubble-tag">Automation</span>
          </div>
          <a href="mailto:hello@raghav.dev?subject=Bizence%20Hackathon" class="bubble-link">EXPLORE &rarr;</a>
        </div>
      </div>
    </div>

    <!-- Item 2: WhoMoved Vision Crawler (Internship) -->
    <div class="horizontal-item-w is-home-2">
      <div class="horizontal-item-layout is-home-2">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">AUTONOMOUS SCRAPER // 2025</div>
        </div>
        <div class="horizontal-item-img-w is-home-2">
          <img src="./images/projects/whomoved_scraper.webp" loading="lazy" alt="WhoMoved Visual Scraping & Intelligence" class="image is-horizontal-scroll"/>
        </div>
      </div>
      <!-- Speech bubble extends above image -->
      <div class="project-bubble-tooltip is-above">
        <div class="bubble-header">
          <span class="bubble-badge">ACTIVE PRODUCTION</span>
          <span class="bubble-date">AWS EC2</span>
        </div>
        <div class="bubble-title">WhoMoved Vision Crawler</div>
        <ul class="bubble-bullets">
          <li>OS-level desktop bot with PyAutoGUI &amp; OpenCV matching.</li>
          <li>Bypasses bot detection feeding Gemini Flash strict JSON.</li>
          <li>24/7 background daemon pipeline running on AWS EC2.</li>
        </ul>
        <div class="bubble-footer">
          <div class="bubble-tags">
            <span class="bubble-tag">PyAutoGUI</span>
            <span class="bubble-tag">OpenCV</span>
            <span class="bubble-tag">Gemini API</span>
          </div>
          <a href="mailto:hello@raghav.dev?subject=WhoMoved%20Platform" class="bubble-link">EXPLORE &rarr;</a>
        </div>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer"></div>

  <!-- Column 2: Callout 1 -->
  <div class="horizontal-grid-col large-img is-home1">
    <div class="horizontal-item-w is-text-callout callout-1">
      <div class="horizontal-item-layout">
        <div class="horizontal-item-text-layout">
          <div split-text="lines" class="horizontal-item-text">It doesn’t matter <span class="span-green-off-white-1">where</span> you start, it’s <span class="span-green-off-white-1">how fast</span> you learn and what you build that counts.</div>
          <div class="horizontal-rive-placeholder"><span style="font-family: 'Brier', sans-serif; font-size: 2rem; color: var(--color--lime); letter-spacing: 0.1em;">// RAGHAV</span></div>
        </div>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer"></div>

  <!-- Column 3: Freelance 1 (Ticket) & Freelance 2 (LLM Lite) -->
  <div class="horizontal-grid-col is-home-flip neg-margin">
    <!-- Freelance 1: Serverless Edge Ticketing -->
    <div class="horizontal-item-w is-home-4 neg-margin">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">EDGE COMPUTING // 2024</div>
        </div>
        <div class="horizontal-item-img-w is-home-5">
          <img src="./images/projects/serverless_tickets.webp" loading="lazy" alt="Zero-Egress Serverless Ticketing" class="image is-horizontal-scroll"/>
        </div>
      </div>
      <!-- Speech bubble extends below image -->
      <div class="project-bubble-tooltip is-below">
        <div class="bubble-header">
          <span class="bubble-badge">$0 EGRESS</span>
          <span class="bubble-date">&lt;50MS EDGE</span>
        </div>
        <div class="bubble-title">Serverless Edge Ticketing</div>
        <ul class="bubble-bullets">
          <li>Edge API on Cloudflare Workers for &lt;50ms admission check.</li>
          <li>Client-side in-browser QR generation &amp; ZIP compression.</li>
          <li>Zero server bandwidth egress cost for high-volume events.</li>
        </ul>
        <div class="bubble-footer">
          <div class="bubble-tags">
            <span class="bubble-tag">Cloudflare</span>
            <span class="bubble-tag">KV</span>
            <span class="bubble-tag">WebCrypto</span>
          </div>
          <a href="mailto:hello@raghav.dev?subject=Serverless%20Ticketing" class="bubble-link">EXPLORE &rarr;</a>
        </div>
      </div>
    </div>

    <!-- Freelance 2: LiteLLM Unified Gateway -->
    <div class="horizontal-item-w is-5">
      <div class="horizontal-item-layout is-home-5">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">AI INFRASTRUCTURE // 2025</div>
        </div>
        <div class="horizontal-item-img-w is-home-4">
          <img src="./images/projects/litellm_gateway.webp" loading="lazy" alt="Unified LLM Gateway & Smart Cost Router" class="image is-horizontal-scroll"/>
        </div>
      </div>
      <!-- Speech bubble extends above image -->
      <div class="project-bubble-tooltip is-above">
        <div class="bubble-header">
          <span class="bubble-badge">HIGH AVAILABILITY</span>
          <span class="bubble-date">MULTI-MODEL</span>
        </div>
        <div class="bubble-title">LiteLLM Unified Gateway</div>
        <ul class="bubble-bullets">
          <li>Multi-provider routing: OpenAI, Anthropic, DeepSeek.</li>
          <li>Automated failover, token cost accounting, rate limiting.</li>
          <li>Reduced model API expenditures by over 40%.</li>
        </ul>
        <div class="bubble-footer">
          <div class="bubble-tags">
            <span class="bubble-tag">LiteLLM</span>
            <span class="bubble-tag">Redis</span>
            <span class="bubble-tag">FastAPI</span>
          </div>
          <a href="mailto:hello@raghav.dev?subject=LiteLLM%20Gateway" class="bubble-link">EXPLORE &rarr;</a>
        </div>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer"></div>

  <!-- Column 4: Callout 2 -->
  <div class="horizontal-grid-col large-img">
    <div class="horizontal-item-w is-text-callout is-home-callout-2">
      <div class="horizontal-item-layout">
        <div class="horizontal-item-text-layout">
          <div split-text="lines" class="horizontal-item-text c-dark-green-tint-1">Obsessed with building high-throughput pipelines, resilient architecture, and zero-overhead systems from concept to production.</div>
          <div class="horizontal-rive-placeholder"><span style="font-family: 'Brier', sans-serif; font-size: 2rem; color: var(--color--lime); letter-spacing: 0.1em;">// RAGHAV</span></div>
        </div>
      </div>
    </div>
  </div>
</div>'''

track_pattern = r'<div class="horizontal-track">.*?</div>\s*</div>\s*</div>\s*</div>\s*</div>\s*<div data-nav-theme-target="dark" class="sticky-track-theme-change">'
match = re.search(track_pattern, content, re.DOTALL)
if match:
    content = content[:match.start()] + new_horizontal_track + '</div></div></div></div><div data-nav-theme-target="dark" class="sticky-track-theme-change">' + content[match.end():]
    print("Rebuilt horizontal track with vertical title header & exact project allocation")

# -----------------------------------------------------------------------------
# 3. Replace the broken cards deck section with the authentic Lando Socials Deck
#    Matches site aesthetic:
#    - Background: var(--color--dark-green) with .footer-bg-gradient
#    - Classes: .callout-socials-layout, .callout-socials-card-layout, .callout-socials-card-w
#    - Contains the 4 other projects: VendorSpike RAG, B2B RL Engine, Snowflake Lakehouse, Finance Assistant
# -----------------------------------------------------------------------------

old_deck_pattern = r'<!-- 3D Interactive Cards Deck Section.*?<!-- END OF SECTION 4'
new_socials_deck_html = '''<!-- FEATURED SYSTEMS DECK (Authentic Lando Socials Aesthetic) -->
<section id="projects-deck-section" class="s" style="background-color: var(--color--dark-green); position: relative; overflow: hidden; padding: 6rem 0 7rem 0; border-top: 1px solid rgba(255,255,255,0.06);">
  <div class="footer-bg-gradient"></div>
  <div class="c">
    <div class="callout-socials-layout">
      <div>
        <div style="font-family: 'Brier', sans-serif; font-size: 1.1rem; color: var(--color--lime); letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 0.5rem;">// SHOWCASE DECK</div>
        <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5vw, 4.5rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: #ffffff; letter-spacing: -0.03em; margin: 0;">
          FEATURED <span style="color: var(--color--lime);">ENGINEERED SYSTEMS</span>
        </h2>
        <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(255,255,255,0.7); max-width: 620px; margin: 1rem auto 0 auto; line-height: 1.5;">
          Interactive systems deck — hover any card to inspect architecture, query latencies, and production stacks.
        </p>
      </div>

      <div class="callout-socials-card-layout systems-deck-grid" style="margin-top: 3.5rem; height: 38rem;">
        <!-- Card 1: VendorSpike RAG -->
        <div class="callout-socials-card-w system-deck-card is-card-1">
          <div class="system-card-inner">
            <div class="system-card-media">
              <img src="./images/projects/vendorspike_rag.webp" alt="VendorSpike Enterprise RAG" />
              <div class="system-card-badge">&lt;250MS // 1M+ VECTORS</div>
            </div>
            <div class="system-card-content">
              <div class="system-card-title">VendorSpike RAG Engine</div>
              <p class="system-card-desc">
                Dual-retrieval RAG pipeline combining semantic pgvector search (HNSW index) and BM25 search with PostgreSQL multi-tenant RLS.
              </p>
              <div class="system-card-stack">
                <span>FastAPI</span>
                <span>pgvector</span>
                <span>HNSW</span>
              </div>
              <a href="mailto:hello@raghav.dev?subject=VendorSpike%20RAG" class="system-card-link">INSPECT SYSTEM &rarr;</a>
            </div>
          </div>
        </div>

        <!-- Card 2: B2B RL Lead Engine -->
        <div class="callout-socials-card-w system-deck-card is-card-2">
          <div class="system-card-inner">
            <div class="system-card-media">
              <img src="./images/projects/b2b_rl_pipeline.webp" alt="B2B RL Lead Engine" />
              <div class="system-card-badge">RL BANDIT // 3X CONVERSION</div>
            </div>
            <div class="system-card-content">
              <div class="system-card-title">B2B RL Lead Engine</div>
              <p class="system-card-desc">
                Multi-threaded Maps &amp; web crawler scoring digital maturity + Thompson Sampling bandit algorithm dynamically prioritizing outreach.
              </p>
              <div class="system-card-stack">
                <span>Python</span>
                <span>Thompson</span>
                <span>Scrapy</span>
              </div>
              <a href="mailto:hello@raghav.dev?subject=B2B%20RL%20Engine" class="system-card-link">INSPECT SYSTEM &rarr;</a>
            </div>
          </div>
        </div>

        <!-- Card 3: Snowflake Lakehouse -->
        <div class="callout-socials-card-w system-deck-card is-card-3">
          <div class="system-card-inner">
            <div class="system-card-media">
              <img src="./images/projects/snowflake_bigdata.webp" alt="Snowflake Distributed Lakehouse" />
              <div class="system-card-badge">5GB DATA // SNOWFLAKE</div>
            </div>
            <div class="system-card-content">
              <div class="system-card-title">Distributed Lakehouse</div>
              <p class="system-card-desc">
                5GB+ Yelp review lakehouse pipeline with AWS S3 staging, distributed Snowflake transformations, and Python sentiment UDFs.
              </p>
              <div class="system-card-stack">
                <span>Snowflake</span>
                <span>AWS S3</span>
                <span>Python UDF</span>
              </div>
              <a href="mailto:hello@raghav.dev?subject=Snowflake%20Engine" class="system-card-link">INSPECT SYSTEM &rarr;</a>
            </div>
          </div>
        </div>

        <!-- Card 4: Smart Finance Assistant -->
        <div class="callout-socials-card-w system-deck-card is-card-4">
          <div class="system-card-inner">
            <div class="system-card-media">
              <img src="./images/projects/finance_assistant.webp" alt="Smart Finance Assistant" />
              <div class="system-card-badge">CONVERSATIONAL AI // RENDER</div>
            </div>
            <div class="system-card-content">
              <div class="system-card-title">Smart Finance Bot</div>
              <p class="system-card-desc">
                Telegram conversational assistant parsing unstructured income/expense entries with real-time budget telemetry on Render.
              </p>
              <div class="system-card-stack">
                <span>Telegram API</span>
                <span>Python</span>
                <span>PostgreSQL</span>
              </div>
              <a href="mailto:hello@raghav.dev?subject=Finance%20Bot" class="system-card-link">INSPECT SYSTEM &rarr;</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
<!-- END OF SECTION 4'''

content = re.sub(r'<!-- 3D Interactive Cards Deck Section.*?<!-- END OF SECTION 4', new_socials_deck_html, content, flags=re.DOTALL)
print("Replaced deck section with Authentic Lando Socials Deck")

# -----------------------------------------------------------------------------
# 4. Update CSS: Vertical Header Column & Smooth Socials Deck Cards
# -----------------------------------------------------------------------------
new_css = '''<style id="portfolio-project-pop">
  /* Hero Center Lockup - Positioned Fixed & Scroll-Interpolated */
  .hero-center-lockup {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    z-index: 99;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    pointer-events: auto;
    cursor: pointer;
    will-change: transform, opacity;
    transform-origin: center center;
  }
  .hero-brand-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-weight: 900;
    font-size: clamp(3.8rem, 9.5vw, 8.5rem);
    letter-spacing: -0.04em;
    color: var(--color--lime);
    text-transform: uppercase;
    line-height: 0.9;
    text-shadow: 0 0 35px rgba(210, 255, 0, 0.45), 0 0 70px rgba(210, 255, 0, 0.2);
    transition: text-shadow 0.3s ease;
    user-select: none;
    white-space: nowrap;
    display: inline-block;
    will-change: transform;
    transform-origin: center center;
  }
  .hero-brand-title:hover {
    text-shadow: 0 0 50px rgba(210, 255, 0, 0.75), 0 0 95px rgba(210, 255, 0, 0.35);
  }
  .hero-role-rotator {
    margin-top: 1.25rem;
    height: 2.2rem;
    overflow: hidden;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 380px;
    max-width: 90vw;
    will-change: opacity, transform;
  }
  .hero-role-word {
    position: absolute;
    font-family: 'MonaSans', monospace;
    font-size: clamp(0.95rem, 2.2vw, 1.35rem);
    font-weight: 700;
    letter-spacing: 0.25em;
    color: #ffffff;
    opacity: 0;
    transform: translateY(100%);
    transition: opacity 0.45s ease, transform 0.45s cubic-bezier(0.16, 1, 0.3, 1);
    white-space: nowrap;
    text-shadow: 0 2px 12px rgba(0,0,0,0.9);
  }
  .hero-role-word.is-active {
    opacity: 0.95;
    transform: translateY(0);
  }
  .hero-role-word.is-prev {
    opacity: 0;
    transform: translateY(-100%);
  }

  /* Nav Brand Link (Initial state hidden while hero is active, takes over smoothly) */
  .nav-brand-link {
    opacity: 0;
    pointer-events: none;
    cursor: pointer;
    transition: opacity 0.2s ease;
  }

  /* Vertical Sidebar Header in Horizontal Track */
  .horizontal-vertical-header-col {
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
  }
  .horizontal-vertical-title .c-lime {
    color: var(--color--lime);
  }

  /* Horizontal Track Items */
  .horizontal-item-w {
    transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1), filter 0.45s ease !important;
    cursor: pointer;
    position: relative !important;
    overflow: visible !important;
  }
  .horizontal-item-w:hover {
    transform: translateY(-8px) scale(1.025) !important;
    z-index: 60 !important;
  }
  .horizontal-item-img-w {
    border-radius: 8px !important;
    overflow: hidden !important;
    border: 1px solid rgba(210, 255, 0, 0.2) !important;
    transition: border-color 0.4s ease, box-shadow 0.4s ease, transform 0.4s ease !important;
    background-color: #12140d;
    position: relative;
  }
  .horizontal-item-w:hover .horizontal-item-img-w {
    border-color: rgba(210, 255, 0, 0.9) !important;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.75), 0 0 30px rgba(210, 255, 0, 0.3) !important;
  }
  .horizontal-item-img-w img.image.is-horizontal-scroll {
    transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), filter 0.4s ease !important;
    filter: brightness(0.95) contrast(1.02);
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
  .horizontal-item-w:hover .horizontal-item-img-w img.image.is-horizontal-scroll {
    filter: brightness(1.08) contrast(1.05) !important;
    transform: scale(1.04);
  }

  /* Extended Small Speech Bubble Tooltip - DOES NOT COVER THE IMAGE */
  .project-bubble-tooltip {
    position: absolute;
    left: 50%;
    transform: translateX(-50%) translateY(8px);
    width: 290px;
    background: rgba(12, 16, 13, 0.97);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(210, 255, 0, 0.6);
    border-radius: 8px;
    padding: 0.85rem 1rem;
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.9), 0 0 25px rgba(210, 255, 0, 0.25);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.3s cubic-bezier(0.16, 1, 0.3, 1), transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    z-index: 100;
  }
  .project-bubble-tooltip::after {
    content: '';
    position: absolute;
    width: 10px;
    height: 10px;
    background: rgba(12, 16, 13, 0.97);
    border: 1px solid rgba(210, 255, 0, 0.6);
    transform: rotate(45deg);
  }
  .project-bubble-tooltip.is-below {
    top: calc(100% + 12px);
  }
  .project-bubble-tooltip.is-below::after {
    top: -6px;
    left: calc(50% - 5px);
    border-right: none;
    border-bottom: none;
  }
  .project-bubble-tooltip.is-above {
    bottom: calc(100% + 12px);
  }
  .project-bubble-tooltip.is-above::after {
    bottom: -6px;
    left: calc(50% - 5px);
    border-left: none;
    border-top: none;
  }
  .horizontal-item-w:hover .project-bubble-tooltip {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
    pointer-events: auto;
  }

  .bubble-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.35rem;
  }
  .bubble-badge {
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--color--lime);
    background: rgba(210, 255, 0, 0.12);
    padding: 0.2rem 0.5rem;
    border-radius: 3px;
    border: 1px solid rgba(210, 255, 0, 0.3);
  }
  .bubble-date {
    font-family: 'MonaSans', monospace;
    font-size: 0.7rem;
    color: rgba(255, 255, 255, 0.45);
  }
  .bubble-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-size: 1.08rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.01em;
    margin-bottom: 0.35rem;
  }
  .bubble-bullets {
    list-style: none;
    padding: 0;
    margin: 0 0 0.5rem 0;
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
  }
  .bubble-bullets li {
    font-family: 'MonaSans', sans-serif;
    font-size: 0.74rem;
    line-height: 1.3;
    color: rgba(255, 255, 255, 0.88);
    position: relative;
    padding-left: 0.85rem;
  }
  .bubble-bullets li::before {
    content: "▹";
    position: absolute;
    left: 0;
    color: var(--color--lime);
    font-size: 0.75rem;
  }
  .bubble-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding-top: 0.45rem;
  }
  .bubble-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.25rem;
  }
  .bubble-tag {
    font-family: 'MonaSans', monospace;
    font-size: 0.6rem;
    color: rgba(255, 255, 255, 0.75);
    background: rgba(255, 255, 255, 0.08);
    padding: 0.15rem 0.4rem;
    border-radius: 2px;
  }
  .bubble-link {
    font-family: 'MonaSans', monospace;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--color--lime) !important;
    text-decoration: none;
    white-space: nowrap;
    transition: color 0.2s ease, text-shadow 0.2s ease;
  }
  .bubble-link:hover {
    color: #ffffff !important;
    text-shadow: 0 0 10px var(--color--lime);
  }

  /* Authentic Lando Socials Deck Cards (Matching Site Design Tokens) */
  .systems-deck-grid {
    position: relative;
    width: 100%;
    max-width: 76rem;
    margin: 3.5rem auto 0 auto;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .system-deck-card {
    position: absolute;
    width: 19.5rem;
    height: 33.5rem;
    border-radius: 2.2rem;
    background: #0f1610;
    border: 1px solid rgba(210, 255, 0, 0.22);
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.75);
    transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.4s ease, box-shadow 0.4s ease, z-index 0s;
    overflow: hidden;
    cursor: pointer;
    transform-origin: center bottom;
  }
  .system-deck-card.is-card-1 {
    transform: rotate(-10deg) translateX(-270px) translateY(12px);
    z-index: 1;
  }
  .system-deck-card.is-card-2 {
    transform: rotate(-3.5deg) translateX(-90px) translateY(0px);
    z-index: 2;
  }
  .system-deck-card.is-card-3 {
    transform: rotate(3.5deg) translateX(90px) translateY(0px);
    z-index: 3;
  }
  .system-deck-card.is-card-4 {
    transform: rotate(10deg) translateX(270px) translateY(12px);
    z-index: 4;
  }
  .system-deck-card:hover {
    transform: translateY(-38px) scale(1.07) rotate(0deg) !important;
    z-index: 50 !important;
    border-color: var(--color--lime) !important;
    box-shadow: 0 35px 70px rgba(0, 0, 0, 0.95), 0 0 35px rgba(210, 255, 0, 0.35) !important;
  }
  .system-card-inner {
    display: flex;
    flex-direction: column;
    height: 100%;
    width: 100%;
  }
  .system-card-media {
    position: relative;
    height: 190px;
    width: 100%;
    overflow: hidden;
    background: #090c09;
    border-bottom: 1px solid rgba(210, 255, 0, 0.18);
  }
  .system-card-media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
  }
  .system-deck-card:hover .system-card-media img {
    transform: scale(1.06);
  }
  .system-card-badge {
    position: absolute;
    bottom: 0.65rem;
    left: 0.85rem;
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color--lime);
    background: rgba(12, 16, 13, 0.9);
    padding: 0.2rem 0.55rem;
    border-radius: 4px;
    border: 1px solid rgba(210, 255, 0, 0.35);
  }
  .system-card-content {
    padding: 1.25rem 1.4rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
    text-align: left;
  }
  .system-card-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-size: 1.25rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.01em;
    line-height: 1.1;
  }
  .system-card-desc {
    font-family: 'MonaSans', sans-serif;
    font-size: 0.82rem;
    color: rgba(255, 255, 255, 0.78);
    line-height: 1.45;
    margin: 0.65rem 0;
  }
  .system-card-stack {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-bottom: 0.85rem;
  }
  .system-card-stack span {
    font-family: 'MonaSans', monospace;
    font-size: 0.65rem;
    color: rgba(255, 255, 255, 0.75);
    background: rgba(255, 255, 255, 0.07);
    padding: 0.2rem 0.5rem;
    border-radius: 3px;
  }
  .system-card-link {
    font-family: 'MonaSans', monospace;
    font-size: 0.75rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color--lime) !important;
    text-decoration: none;
    transition: color 0.2s ease, text-shadow 0.2s ease;
  }
  .system-card-link:hover {
    color: #ffffff !important;
    text-shadow: 0 0 12px var(--color--lime);
  }
</style>'''

style_pattern = r'<style id="portfolio-project-pop">.*?</style>'
content = re.sub(style_pattern, new_css, content, flags=re.DOTALL)
print("Updated CSS with vertical header and authentic Lando socials deck styling")

# -----------------------------------------------------------------------------
# 5. Continuous Scroll-Driven Morph Script (Shrink & Move to Top-Left Nav)
# -----------------------------------------------------------------------------
interactive_script = '''
<!-- Raghav Portfolio Interactive Logic -->
<script>
(function() {
  // 1. Kinetic Role Rotator
  const words = document.querySelectorAll('#hero-role-rotator .hero-role-word');
  if (words.length > 0) {
    let currentIndex = 0;
    setInterval(() => {
      words[currentIndex].classList.remove('is-active');
      words[currentIndex].classList.add('is-prev');
      
      const prevIndex = currentIndex;
      currentIndex = (currentIndex + 1) % words.length;
      
      words[currentIndex].classList.remove('is-prev');
      words[currentIndex].classList.add('is-active');
      
      setTimeout(() => {
        words[prevIndex].classList.remove('is-prev');
      }, 500);
    }, 2400);
  }

  // 2. Smooth Continuous Scroll-Driven Morph: Centered Hero Title -> Top-Left Navbar
  const heroLockup = document.getElementById('hero-brand-lockup');
  const heroTitle = heroLockup ? heroLockup.querySelector('.hero-brand-title') : null;
  const roleRotator = document.getElementById('hero-role-rotator');
  const navBrandLink = document.querySelector('.nav-brand-link');

  let ticking = false;

  function updateHeroTitleScroll() {
    ticking = false;
    if (!heroLockup || !heroTitle || !navBrandLink) return;

    const scrollY = window.scrollY || document.documentElement.scrollTop || 0;
    const maxScroll = Math.max(350, window.innerHeight * 0.55);
    const p = Math.min(1, Math.max(0, scrollY / maxScroll));

    // Smooth cubic easing
    const ease = p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;

    const startCenterX = window.innerWidth / 2;
    const startCenterY = window.innerHeight / 2;

    // Target position of nav brand link
    const navRect = navBrandLink.getBoundingClientRect();
    const targetCenterX = navRect.left + navRect.width / 2;
    const targetCenterY = navRect.top + navRect.height / 2;

    // Scale calculation
    const heroRect = heroTitle.getBoundingClientRect();
    // Use stored initial title dimensions
    if (!window._heroTitleOrigHeight) {
      window._heroTitleOrigHeight = heroTitle.offsetHeight || 120;
    }
    const targetScale = Math.max(0.24, Math.min(0.38, (navRect.height || 36) / window._heroTitleOrigHeight));
    const currentScale = 1 - (1 - targetScale) * ease;

    // Interpolated translation
    const currentX = (targetCenterX - startCenterX) * ease;
    const currentY = (targetCenterY - startCenterY) * ease;

    heroLockup.style.transform = `translate3d(calc(-50% + ${currentX}px), calc(-50% + ${currentY}px), 0) scale(${currentScale})`;

    // Fade out role rotator smoothly in first 35% of scroll
    if (roleRotator) {
      const rotatorOpacity = Math.max(0, 1 - p * 2.8);
      roleRotator.style.opacity = rotatorOpacity;
      roleRotator.style.transform = `translateY(${p * 25}px) scale(${Math.max(0.7, 1 - p * 0.35)})`;
      roleRotator.style.pointerEvents = rotatorOpacity < 0.1 ? 'none' : 'auto';
    }

    // When fully docked, navbar link is active for click/interaction
    if (p >= 0.98) {
      navBrandLink.style.opacity = '1';
      navBrandLink.style.pointerEvents = 'auto';
      heroLockup.style.opacity = '0';
      heroLockup.style.pointerEvents = 'none';
    } else {
      navBrandLink.style.opacity = '0';
      navBrandLink.style.pointerEvents = 'none';
      heroLockup.style.opacity = '1';
      heroLockup.style.pointerEvents = 'auto';
    }
  }

  function onScroll() {
    if (!ticking) {
      requestAnimationFrame(updateHeroTitleScroll);
      ticking = true;
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll, { passive: true });
  if (window.lenis && typeof window.lenis.on === 'function') {
    window.lenis.on('scroll', onScroll);
  }
  updateHeroTitleScroll();

  // 3. Click-to-Top Handlers
  function scrollToHero(e) {
    if (e) e.preventDefault();
    if (window.lenis && typeof window.lenis.scrollTo === 'function') {
      window.lenis.scrollTo(0, { duration: 1.2 });
    } else {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }

  if (navBrandLink) {
    navBrandLink.addEventListener('click', scrollToHero);
  }
  if (heroLockup) {
    heroLockup.addEventListener('click', scrollToHero);
  }
})();
</script>
'''

old_script_pattern = r'<!-- Raghav Portfolio Interactive Logic -->.*?</body>'
content = re.sub(old_script_pattern, interactive_script + '\n</body>', content, flags=re.DOTALL)
print("Updated interactive script with continuous scroll morph")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully applied refined vertical title, project distribution, authentic socials deck, and continuous hero morph!")
