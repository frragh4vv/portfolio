# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# -----------------------------------------------------------------------------
# 1. Update Contact Section (Section 4):
#    Shift the contact links slightly right (margin-left: 0.65rem)
#    so EMAIL pill aligns flush with the text starting point (Screenshot 3).
# -----------------------------------------------------------------------------
old_contact_1 = '''<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem;">
        <a href="mailto:hello@raghav.dev" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">email</div></div>
        </a>
        <a href="https://linkedin.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">linkedin</div></div>
        </a>
      </div>'''

new_contact_1 = '''<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 0.65rem;">
        <a href="mailto:hello@raghav.dev" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">email</div></div>
        </a>
        <a href="https://linkedin.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">linkedin</div></div>
        </a>
      </div>'''

old_contact_2 = '''<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem;">
        <a href="https://github.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">github</div></div>
        </a>
        <a href="https://instagram.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">instagram</div></div>
        </a>
      </div>'''

new_contact_2 = '''<div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem; margin-left: 0.65rem;">
        <a href="https://github.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">github</div></div>
        </a>
        <a href="https://instagram.com" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1);">instagram</div></div>
        </a>
      </div>'''

if old_contact_1 in content:
    content = content.replace(old_contact_1, new_contact_1, 1)
    print("Updated Contact 1 with margin-left: 0.65rem")
if old_contact_2 in content:
    content = content.replace(old_contact_2, new_contact_2, 1)
    print("Updated Contact 2 with margin-left: 0.65rem")


# -----------------------------------------------------------------------------
# 2. Update Horizontal Track HTML with Stagger Classes and Light Theme
# -----------------------------------------------------------------------------
old_track_pattern = r'<div class="horizontal-track">.*?<!-- Callout 2: Systems Quote -->.*?</div>\s*</div>\s*</div>\s*</div>'

new_track_html = '''<div class="horizontal-track">
  <!-- Vertical Sidebar Header: Simply "MY HIGHLIGHTS" -->
  <div class="horizontal-vertical-header-col">
    <div class="horizontal-vertical-tag">// HIGHLIGHTS</div>
    <div class="horizontal-vertical-title">
      MY <span class="c-lime">HIGHLIGHTS</span>
    </div>
  </div>

  <div class="horizontal-grid-spacer quarter"></div>

  <!-- Highlight 1: Competition // Bizence Hackathon (Staggered HIGH) -->
  <div class="horizontal-grid-col highlight-experience-col is-stagger-top">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">COMPETITION // 1ST PLACE WINNER</div>
        </div>
        <div class="horizontal-item-img-w highlight-img-w">
          <img src="./images/projects/hackathon_bizence.webp" loading="lazy" alt="Bizence National Hackathon 1st Place" class="image is-horizontal-scroll"/>
        </div>
      </div>
    </div>
    <div class="highlight-inline-desc">
      <div class="highlight-inline-tag">NATIONAL SPRINT &bull; 2024</div>
      <h3 class="highlight-inline-title">Bizence Hackathon</h3>
      <p class="highlight-inline-text">
        1st place winner out of 100+ national teams in a high-intensity 24-hr sprint. Architected an end-to-end automated business analytics platform recognized for speed, reliability, and pragmatic architecture.
      </p>
      <div class="highlight-inline-pills">
        <span>FastAPI</span><span>Python</span><span>Analytics</span>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer half"></div>

  <!-- Highlight 2: MitKat Advisory Services Internship (Staggered LOW) -->
  <div class="horizontal-grid-col highlight-experience-col is-stagger-bottom">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w c-green-off-white-2">
          <div split-text="lines" class="text-eyebrow">INTERNSHIP // AI ENGINEER</div>
        </div>
        <div class="horizontal-item-img-w highlight-img-w">
          <img src="./images/projects/whomoved_scraper.webp" loading="lazy" alt="MitKat Advisory Services AI Internship" class="image is-horizontal-scroll"/>
        </div>
      </div>
    </div>
    <div class="highlight-inline-desc">
      <div class="highlight-inline-tag">MITKAT ADVISORY &bull; 2026</div>
      <h3 class="highlight-inline-title">WhoMoved &amp; RAG Systems</h3>
      <p class="highlight-inline-text">
        Built OS-level visual scrapers using PyAutoGUI &amp; OpenCV bypassing bot detection. Orchestrated async Django daemons and integrated Google Gemini Flash with strict JSON schemas, plus &lt;250ms pgvector RAG.
      </p>
      <div class="highlight-inline-pills">
        <span>PyAutoGUI</span><span>OpenCV</span><span>Gemini API</span><span>Django</span>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer half"></div>

  <!-- Callout 1: Philosophy -->
  <div class="horizontal-grid-col large-img is-home1" style="align-self: flex-start; margin-top: 14vh;">
    <div class="horizontal-item-w is-text-callout callout-1">
      <div class="horizontal-item-layout">
        <div class="horizontal-item-text-layout">
          <div split-text="lines" class="horizontal-item-text">It doesn’t matter <span class="span-green-off-white-1">where</span> you start, it’s <span class="span-green-off-white-1">how fast</span> you learn and what you build that counts.</div>
          <div class="horizontal-rive-placeholder"><span style="font-family: 'Brier', sans-serif; font-size: 2rem; color: var(--color--lime); letter-spacing: 0.1em;">// RAGHAV</span></div>
        </div>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer half"></div>

  <!-- Highlight 3: Hands In Technology Internship (Staggered HIGH, Light Theme) -->
  <div class="horizontal-grid-col highlight-experience-col is-stagger-top is-theme-light">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w">
          <div split-text="lines" class="text-eyebrow">INTERNSHIP // DATA ENGINEER</div>
        </div>
        <div class="horizontal-item-img-w highlight-img-w">
          <img src="./images/projects/snowflake_bigdata.webp" loading="lazy" alt="Hands In Technology Data Internship" class="image is-horizontal-scroll"/>
        </div>
      </div>
    </div>
    <div class="highlight-inline-desc">
      <div class="highlight-inline-tag">HANDS IN TECH &bull; 2025–2026</div>
      <h3 class="highlight-inline-title">Scalable ETL &amp; Pipelines</h3>
      <p class="highlight-inline-text">
        Engineered scalable ETL data pipelines and REST APIs using Python &amp; SQL to process, clean, and standardize high-volume datasets. Optimized database schemas and automated cloud storage ingestion with high fault tolerance.
      </p>
      <div class="highlight-inline-pills">
        <span>Python</span><span>SQL</span><span>ETL</span><span>Schema Design</span>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer half"></div>

  <!-- Highlight 4: Freelance Client Work (Staggered LOW, Light Theme) -->
  <div class="horizontal-grid-col highlight-experience-col is-stagger-bottom is-theme-light">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w">
          <div split-text="lines" class="text-eyebrow">FREELANCE // CLIENT SYSTEMS</div>
        </div>
        <div class="horizontal-item-img-w highlight-img-w">
          <img src="./images/projects/serverless_tickets.webp" loading="lazy" alt="Serverless Ticketing & LiteLLM Gateway" class="image is-horizontal-scroll"/>
        </div>
      </div>
    </div>
    <div class="highlight-inline-desc">
      <div class="highlight-inline-tag">PRODUCTION CLIENT WORK &bull; 2024–2025</div>
      <h3 class="highlight-inline-title">Edge Ticketing &amp; LiteLLM</h3>
      <p class="highlight-inline-text">
        Built zero-egress serverless event ticketing on Cloudflare Workers (&lt;50ms admission check) with in-browser QR generation. Architected LiteLLM multi-provider gateway balancing OpenAI, Claude, and DeepSeek to cut API costs.
      </p>
      <div class="highlight-inline-pills">
        <span>Cloudflare</span><span>LiteLLM</span><span>FastAPI</span><span>$0 Egress</span>
      </div>
    </div>
  </div>

  <div class="horizontal-grid-spacer half"></div>

  <!-- Callout 2: Systems Quote -->
  <div class="horizontal-grid-col large-img" style="align-self: flex-end; margin-bottom: 12vh;">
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

# Replace horizontal track using regex
track_match = re.search(r'<div class="horizontal-track">.*?(?=<div data-nav-theme-target="dark")', content, re.DOTALL)
if track_match:
    content = content[:track_match.start()] + new_track_html + '\n</div></div></div></div>' + content[track_match.end():]
    print("Replaced Horizontal Track HTML with Staggered layout & Light Theme classes")
else:
    print("WARNING: could not find track match by regex")


# -----------------------------------------------------------------------------
# 3. Replace Projects Deck Section with Authentic 3D Fanned Deck & Transparent Canvas
# -----------------------------------------------------------------------------
new_deck_section = '''<section id="projects-deck-section" class="s" style="background: transparent !important; position: relative; overflow: visible; padding: 7rem 0 10rem 0; border-top: 1px solid rgba(255,255,255,0.08);">
  <div class="c" style="position: relative; z-index: 2;">
    <div style="text-align: center; margin-bottom: 2.5rem;">
      <div style="font-family: 'Brier', sans-serif; font-size: 1rem; color: var(--color--lime); letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem;">// FEATURED SYSTEMS</div>
      <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5.5vw, 4.8rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: #ffffff; letter-spacing: -0.03em; margin: 0;">
        ENGINEERED <span style="color: var(--color--lime);">SYSTEMS DECK</span>
      </h2>
      <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(255, 255, 255, 0.8); max-width: 640px; margin: 1.25rem auto 0 auto; line-height: 1.55;">
        Interactive systems showcase &mdash; hover cards to lift from deck and inspect architectures, latencies, and production stacks.
      </p>
    </div>

    <!-- Authentic 3D Fanned Cards Deck (Zero-Jitter Hitbox Architecture) -->
    <div class="interactive-cards-deck">
      <!-- Card 1: VendorSpike RAG -->
      <div class="deck-card card-1">
        <div class="deck-card-media">
          <img src="./images/projects/vendorspike_rag.webp" alt="VendorSpike Enterprise RAG" />
          <div class="deck-card-badge">&lt;250MS // 1M+ VECTORS</div>
        </div>
        <div class="deck-card-content">
          <div>
            <div class="deck-card-title">VendorSpike RAG Engine</div>
            <p class="deck-card-desc">
              Dual-retrieval enterprise RAG pipeline combining semantic pgvector search (HNSW index) and BM25 search with PostgreSQL multi-tenant RLS.
            </p>
          </div>
          <div>
            <div class="deck-card-stack">
              <span>FastAPI</span>
              <span>pgvector</span>
              <span>HNSW</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=VendorSpike%20RAG" class="deck-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>
      </div>

      <!-- Card 2: B2B RL Lead Engine -->
      <div class="deck-card card-2">
        <div class="deck-card-media">
          <img src="./images/projects/b2b_rl_pipeline.webp" alt="B2B RL Lead Engine" />
          <div class="deck-card-badge">RL BANDIT // 3X CONVERSION</div>
        </div>
        <div class="deck-card-content">
          <div>
            <div class="deck-card-title">B2B RL Lead Engine</div>
            <p class="deck-card-desc">
              Multi-threaded Maps &amp; web crawler scoring digital maturity + Thompson Sampling bandit algorithm dynamically prioritizing highest-yield outreach.
            </p>
          </div>
          <div>
            <div class="deck-card-stack">
              <span>Python</span>
              <span>Thompson</span>
              <span>Scrapy</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=B2B%20RL%20Engine" class="deck-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>
      </div>

      <!-- Card 3: Distributed Lakehouse -->
      <div class="deck-card card-3">
        <div class="deck-card-media">
          <img src="./images/projects/snowflake_bigdata.webp" alt="Snowflake Distributed Lakehouse" />
          <div class="deck-card-badge">5GB DATA // SNOWFLAKE</div>
        </div>
        <div class="deck-card-content">
          <div>
            <div class="deck-card-title">Distributed Lakehouse</div>
            <p class="deck-card-desc">
              5GB+ Yelp review lakehouse pipeline with AWS S3 staging, distributed Snowflake transformations, and Python sentiment classification UDFs.
            </p>
          </div>
          <div>
            <div class="deck-card-stack">
              <span>Snowflake</span>
              <span>AWS S3</span>
              <span>Python UDF</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=Snowflake%20Engine" class="deck-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>
      </div>

      <!-- Card 4: Smart Finance Bot -->
      <div class="deck-card card-4">
        <div class="deck-card-media">
          <img src="./images/projects/finance_assistant.webp" alt="Smart Finance Assistant" />
          <div class="deck-card-badge">CONVERSATIONAL AI // RENDER</div>
        </div>
        <div class="deck-card-content">
          <div>
            <div class="deck-card-title">Smart Finance Bot</div>
            <p class="deck-card-desc">
              Telegram conversational assistant parsing unstructured income/expense entries with real-time budget telemetry, limits, and web dashboard.
            </p>
          </div>
          <div>
            <div class="deck-card-stack">
              <span>Telegram API</span>
              <span>Python</span>
              <span>Render</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=Finance%20Bot" class="deck-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''

# Replace projects-deck-section
content = re.sub(
    r'<section id="projects-deck-section".*?</section>',
    new_deck_section,
    content,
    count=1,
    flags=re.DOTALL
)
print("Replaced deck section with 3D Fanned Cards Deck")


# -----------------------------------------------------------------------------
# 4. Update CSS in #portfolio-project-pop:
#    - Add Stagger styling (.is-stagger-top, .is-stagger-bottom)
#    - Add Light Theme styles (.is-theme-light) for high contrast text on white
#    - Add Authentic 3D Fanned Deck styles (.interactive-cards-deck, .deck-card)
# -----------------------------------------------------------------------------
new_styles = '''
  /* Highlights Experience Columns with Inline Descriptions */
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
  .highlight-experience-col.is-stagger-top {
    align-self: flex-start;
    margin-top: 6vh;
  }
  .highlight-experience-col.is-stagger-bottom {
    align-self: flex-end;
    margin-bottom: 8vh;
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
  }
'''

# Replace old highlight-experience-col style block through to end of style tag
content = re.sub(
    r'\.highlight-experience-col\s*\{.*?(?=</style>)',
    new_styles.strip() + '\n',
    content,
    count=1,
    flags=re.DOTALL
)
print("Updated CSS in #portfolio-project-pop")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated index.html successfully!")
