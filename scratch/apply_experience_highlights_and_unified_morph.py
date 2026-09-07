# -*- coding: utf-8 -*-
import re

html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# -----------------------------------------------------------------------------
# 1. Update Nav Brand Link: REMOVE duplicate RAGHAV text so only 1 element exists
# -----------------------------------------------------------------------------
old_nav_brand = '''<a title="Raghav Home" data-nav-group="brand" href="/" aria-current="page" class="nav-brand-link w-inline-block w--current">
  <div class="nav-brand w-embed" style="display:flex; align-items:center; height:100%;">
    <span style="font-family: 'Brier', 'MonaSans', sans-serif; font-weight: 900; font-size: 2.2rem; letter-spacing: -0.04em; color: var(--color--lime); text-transform: uppercase; text-shadow: 0 0 20px rgba(210,255,0,0.3);">RAGHAV</span>
  </div>
</a>'''

new_nav_brand = '''<a title="Raghav Home" data-nav-group="brand" href="/" aria-current="page" class="nav-brand-link w-inline-block w--current" style="pointer-events: auto;">
  <div class="nav-brand w-embed" style="display:flex; align-items:center; height:100%; width: 140px; height: 40px;">
    <!-- Single Unified Morph Target Placeholder -->
  </div>
</a>'''

if old_nav_brand in content:
    content = content.replace(old_nav_brand, new_nav_brand)
    print("1. Replaced duplicate navbar brand with target placeholder")
else:
    # Try regex match for nav-brand-link
    content = re.sub(
        r'<a title="Raghav Home" data-nav-group="brand".*?</a>',
        new_nav_brand,
        content,
        count=1,
        flags=re.DOTALL
    )
    print("1. Replaced duplicate navbar brand via regex")

# -----------------------------------------------------------------------------
# 2. Rebuild Horizontal Track:
#    - Vertical Title: "MY HIGHLIGHTS"
#    - Highlight 1: Competition (Bizence Hackathon 1st Place) + Image + Narrative
#    - Highlight 2: MitKat Internship (AI Engineer - WhoMoved & RAG) + Image + Narrative
#    - Callout 1: "It doesn't matter where you start..."
#    - Highlight 3: Hands In Tech Internship (Data Engineer - Scalable ETL) + Image + Narrative
#    - Highlight 4: Freelancing (Serverless Edge Ticketing & LiteLLM Gateway) + Image + Narrative
#    - Callout 2: "Obsessed with building high-throughput pipelines..."
# -----------------------------------------------------------------------------

new_horizontal_track = '''<div class="horizontal-track">
  <!-- Vertical Sidebar Header: Simply "MY HIGHLIGHTS" -->
  <div class="horizontal-vertical-header-col">
    <div class="horizontal-vertical-tag">// HIGHLIGHTS</div>
    <div class="horizontal-vertical-title">
      MY <span class="c-lime">HIGHLIGHTS</span>
    </div>
  </div>

  <div class="horizontal-grid-spacer quarter"></div>

  <!-- Highlight 1: Competition // Bizence Hackathon 1st Place -->
  <div class="horizontal-grid-col highlight-experience-col">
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
    <!-- Subtler narrative text directly adjacent to image, eliminating dead space -->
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

  <!-- Highlight 2: MitKat Advisory Services Internship -->
  <div class="horizontal-grid-col highlight-experience-col">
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

  <div class="horizontal-grid-spacer half"></div>

  <!-- Highlight 3: Hands In Technology Internship -->
  <div class="horizontal-grid-col highlight-experience-col">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w c-green-off-white-2">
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

  <!-- Highlight 4: Freelance Client Work (Ticket + LiteLLM) -->
  <div class="horizontal-grid-col highlight-experience-col">
    <div class="horizontal-item-w highlight-card-item">
      <div class="horizontal-item-layout">
        <div class="eyebrow-w c-green-off-white-2">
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
    print("2. Rebuilt horizontal track with the 4 core experience highlights and inline descriptions")

# -----------------------------------------------------------------------------
# 3. Systems Deck: White/Off-White Background matching site aesthetic with ZERO bugginess
# -----------------------------------------------------------------------------
new_deck_section = '''<!-- FEATURED SYSTEMS DECK (Clean Off-White Aesthetic & Non-Buggy Grid) -->
<section id="projects-deck-section" class="s" style="background-color: var(--color--white, #f4f5f0); color: var(--color--dark-green, #171f18); position: relative; overflow: hidden; padding: 6.5rem 0 8.5rem 0; border-top: 1px solid rgba(0,0,0,0.06);">
  <div class="c">
    <div class="callout-socials-layout" style="text-align: center;">
      <div>
        <div style="font-family: 'Brier', sans-serif; font-size: 1.1rem; color: var(--color--dark-green); letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 0.5rem; opacity: 0.85;">// SHOWCASE SYSTEMS</div>
        <h2 style="font-family: 'Brier', 'MonaSans', sans-serif; font-size: clamp(2.4rem, 5vw, 4.5rem); font-weight: 900; line-height: 0.95; text-transform: uppercase; color: var(--color--dark-green); letter-spacing: -0.03em; margin: 0;">
          FEATURED <span style="color: #2b6127; text-decoration: underline; text-decoration-color: var(--color--lime);">ENGINEERED SYSTEMS</span>
        </h2>
        <p style="font-family: 'MonaSans', sans-serif; font-size: 1.05rem; color: rgba(23, 31, 24, 0.75); max-width: 620px; margin: 1rem auto 0 auto; line-height: 1.5;">
          Interactive systems showcase — inspect architecture, query latencies, and production stacks built for scale.
        </p>
      </div>

      <!-- Rock-Solid, Non-Buggy Grid (No Hitbox Jitter or Z-index fighting) -->
      <div class="systems-grid-showcase" style="margin-top: 3.5rem;">
        <!-- Card 1: VendorSpike RAG -->
        <div class="system-showcase-card">
          <div class="system-card-media">
            <img src="./images/projects/vendorspike_rag.webp" alt="VendorSpike Enterprise RAG" />
            <div class="system-card-badge">&lt;250MS // 1M+ VECTORS</div>
          </div>
          <div class="system-card-content">
            <div class="system-card-title">VendorSpike RAG Engine</div>
            <p class="system-card-desc">
              Dual-retrieval enterprise RAG pipeline combining semantic pgvector search (HNSW index) and BM25 search with PostgreSQL multi-tenant RLS.
            </p>
            <div class="system-card-stack">
              <span>FastAPI</span>
              <span>pgvector</span>
              <span>HNSW</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=VendorSpike%20RAG" class="system-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>

        <!-- Card 2: B2B RL Lead Engine -->
        <div class="system-showcase-card">
          <div class="system-card-media">
            <img src="./images/projects/b2b_rl_pipeline.webp" alt="B2B RL Lead Engine" />
            <div class="system-card-badge">RL BANDIT // 3X CONVERSION</div>
          </div>
          <div class="system-card-content">
            <div class="system-card-title">B2B RL Lead Engine</div>
            <p class="system-card-desc">
              Multi-threaded Maps &amp; web crawler scoring digital maturity + Thompson Sampling bandit algorithm dynamically prioritizing highest-yield outreach.
            </p>
            <div class="system-card-stack">
              <span>Python</span>
              <span>Thompson</span>
              <span>Scrapy</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=B2B%20RL%20Engine" class="system-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>

        <!-- Card 3: Snowflake Lakehouse -->
        <div class="system-showcase-card">
          <div class="system-card-media">
            <img src="./images/projects/snowflake_bigdata.webp" alt="Snowflake Distributed Lakehouse" />
            <div class="system-card-badge">5GB DATA // SNOWFLAKE</div>
          </div>
          <div class="system-card-content">
            <div class="system-card-title">Distributed Lakehouse</div>
            <p class="system-card-desc">
              5GB+ Yelp review lakehouse pipeline with AWS S3 staging, distributed Snowflake transformations, and Python sentiment classification UDFs.
            </p>
            <div class="system-card-stack">
              <span>Snowflake</span>
              <span>AWS S3</span>
              <span>Python UDF</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=Snowflake%20Engine" class="system-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>

        <!-- Card 4: Smart Finance Assistant -->
        <div class="system-showcase-card">
          <div class="system-card-media">
            <img src="./images/projects/finance_assistant.webp" alt="Smart Finance Assistant" />
            <div class="system-card-badge">CONVERSATIONAL AI // RENDER</div>
          </div>
          <div class="system-card-content">
            <div class="system-card-title">Smart Finance Bot</div>
            <p class="system-card-desc">
              Telegram conversational assistant parsing unstructured income/expense entries with real-time budget telemetry, limits, and web dashboard.
            </p>
            <div class="system-card-stack">
              <span>Telegram API</span>
              <span>Python</span>
              <span>Render</span>
            </div>
            <a href="mailto:hello@raghav.dev?subject=Finance%20Bot" class="system-card-link">INSPECT ARCHITECTURE &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''

old_deck_pattern = r'<section id="projects-deck-section".*?</section>'
content = re.sub(old_deck_pattern, new_deck_section, content, count=1, flags=re.DOTALL)
print("3. Replaced deck section with white/off-white non-buggy showcase layout")

# -----------------------------------------------------------------------------
# 4. Section 4: 2 links underneath LET'S CONNECT and 2 underneath GET IN TOUCH
# -----------------------------------------------------------------------------
old_otot_pattern = r'<div data-otot-section="".*?</div></div></section></div></div>'
new_otot_html = '''<div data-otot-section="" class="sticky-track is-home-otot"><div class="sticky-item"><section data-otot-top="" data-designmode-white="" class="s is-otot-home"><div class="c is-otot-home"><div class="otot-home-inner"><div class="otot-home-layout">
  <!-- Left Side: LET'S CONNECT with Email & LinkedIn -->
  <div class="otot-home-text-col is-1">
    <div class="otot-home-text-w">
      <h2 data-anim-high="right, dark-green-tint-1" split-text="lines" class="text-impact-reg-brier">LET'S<br/></h2>
      <h2 data-anim-high="right, dark-green-tint-1" split-text="lines" class="text-impact-reg-mona line-increase">CONNECT</h2>
    </div>
    <div class="otot-home-p-w">
      <p split-text="lines" data-anim-high="right, dark-green-tint-1, 200" class="text-body-reg-mona">Available for <strong>AI engineering</strong>, high-throughput data systems, and pragmatic intelligence platforms.</p>
      <div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem;">
        <a href="mailto:hello@raghav.dev" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1); font-weight: 700;">email</div></div>
        </a>
        <a href="https://linkedin.com/in/rraghavv" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1); font-weight: 700;">linkedin</div></div>
        </a>
      </div>
    </div>
  </div>

  <!-- Right Side: GET IN TOUCH with GitHub & Instagram -->
  <div class="otot-home-text-col is-2">
    <div class="otot-home-text-w">
      <h2 data-anim-high="left, dark-green-tint-1" split-text="lines" class="text-impact-reg-brier">GET IN<br/></h2>
      <h2 data-anim-high="left, dark-green-tint-1" split-text="lines" class="text-impact-reg-mona line-increase">TOUCH</h2>
    </div>
    <div class="otot-home-p-w is-2">
      <p split-text="lines" data-anim-high="left, dark-green-tint-1, 200" class="text-body-reg-mona">Reach out directly via <strong>email</strong> or connect across developer networks below.</p>
      <div class="contact-links-layout" style="display: flex; gap: 0.85rem; flex-wrap: wrap; margin-top: 1.5rem;">
        <a href="https://github.com/frragh4vv" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1); font-weight: 700;">github</div></div>
        </a>
        <a href="https://instagram.com/rraghavv" target="_blank" class="text-link-w w-inline-block" style="padding: 0.5rem 1.35rem; border: 1px solid var(--color--dark-green-tint-2); border-radius: 9999px; text-decoration: none; transition: all 0.25s ease;">
          <div class="text-clip-w"><div class="btn-text" style="font-family: 'MonaSans', monospace; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color--dark-green-tint-1); font-weight: 700;">instagram</div></div>
        </a>
      </div>
    </div>
  </div>
</div></div></div><div class="otot-home-bg"></div></div></section></div></div>'''

content = re.sub(old_otot_pattern, new_otot_html, content, count=1, flags=re.DOTALL)
print("4. Updated Section 4 with 2 links under LET'S CONNECT and 2 under GET IN TOUCH")

# -----------------------------------------------------------------------------
# 5. CSS Updates:
#    - Highlight Experience layout with inline descriptions
#    - Rock-solid white/off-white systems showcase cards
#    - Single unified hero morph
# -----------------------------------------------------------------------------
new_css = '''<style id="portfolio-project-pop">
  /* Single Unified Hero Brand Lockup */
  .hero-center-lockup {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    z-index: 999;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    pointer-events: auto;
    cursor: pointer;
    will-change: transform;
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

  /* Vertical Sidebar Header in Horizontal Track: Simply "MY HIGHLIGHTS" */
  .horizontal-vertical-header-col {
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
    font-size: clamp(1.8rem, 4.2vh, 2.8rem);
    text-transform: uppercase;
    color: #ffffff;
    letter-spacing: -0.02em;
    line-height: 0.95;
    white-space: nowrap;
  }
  .horizontal-vertical-title .c-lime {
    color: var(--color--lime);
  }

  /* Highlights Experience Columns with Inline Descriptions (Eliminates dead space) */
  .highlight-experience-col {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: flex-start;
    gap: 1.25rem;
    width: 25rem;
    flex-shrink: 0;
  }
  .highlight-card-item {
    width: 100%;
  }
  .highlight-img-w {
    width: 100%;
    height: 17rem;
    border-radius: 12px;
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
    padding: 0.25rem 0.5rem 0 0.5rem;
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

  /* Systems Showcase Grid on Off-White Background (No Overlap Jitter) */
  .systems-grid-showcase {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
    max-width: 1300px;
    margin: 3.5rem auto 0 auto;
    width: 100%;
    padding: 0 1.5rem;
  }
  .system-showcase-card {
    background: #111712;
    border-radius: 1.5rem;
    overflow: hidden;
    border: 1px solid rgba(23, 31, 24, 0.15);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
    display: flex;
    flex-direction: column;
    transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.35s ease;
    cursor: pointer;
    text-align: left;
  }
  .system-showcase-card:hover {
    transform: translateY(-12px);
    box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25), 0 0 25px rgba(210, 255, 0, 0.2);
    border-color: rgba(210, 255, 0, 0.6);
  }
  .system-card-media {
    position: relative;
    height: 180px;
    width: 100%;
    overflow: hidden;
    background: #090d0a;
  }
  .system-card-media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
  }
  .system-showcase-card:hover .system-card-media img {
    transform: scale(1.05);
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
    background: rgba(12, 16, 13, 0.92);
    padding: 0.2rem 0.55rem;
    border-radius: 4px;
    border: 1px solid rgba(210, 255, 0, 0.35);
  }
  .system-card-content {
    padding: 1.35rem 1.4rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
  }
  .system-card-title {
    font-family: 'Brier', 'MonaSans', sans-serif;
    font-size: 1.25rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.01em;
    line-height: 1.15;
  }
  .system-card-desc {
    font-family: 'MonaSans', sans-serif;
    font-size: 0.84rem;
    color: rgba(255, 255, 255, 0.78);
    line-height: 1.45;
    margin: 0.65rem 0 1rem 0;
  }
  .system-card-stack {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-bottom: 1rem;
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
print("5. Updated CSS with highlights inline layout, off-white systems grid, and single hero brand")

# -----------------------------------------------------------------------------
# 6. Slower, Graceful Single-Element Scroll Morph Logic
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

  // 2. Slower, Single-Element Scroll Morph: Centered Hero Title -> Top-Left Navbar
  // Only ONE element stays and moves directly into place; no element handoff / flickering!
  const heroLockup = document.getElementById('hero-brand-lockup');
  const heroTitle = heroLockup ? heroLockup.querySelector('.hero-brand-title') : null;
  const roleRotator = document.getElementById('hero-role-rotator');
  const navBrandLink = document.querySelector('.nav-brand-link');

  let ticking = false;

  function updateHeroTitleScroll() {
    ticking = false;
    if (!heroLockup || !heroTitle || !navBrandLink) return;

    const scrollY = window.scrollY || document.documentElement.scrollTop || 0;
    // Slower speed: morph takes ~750px of scroll distance
    const maxScroll = Math.max(680, window.innerHeight * 0.95);
    const p = Math.min(1, Math.max(0, scrollY / maxScroll));

    // Smooth easeInOutCubic curve for slow, graceful start and stop
    const ease = p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;

    const startCenterX = window.innerWidth / 2;
    const startCenterY = window.innerHeight / 2;

    // Target position of nav brand link
    const navRect = navBrandLink.getBoundingClientRect();
    const targetCenterX = navRect.left + navRect.width / 2;
    const targetCenterY = navRect.top + navRect.height / 2;

    // Scale calculation
    if (!window._heroTitleOrigHeight) {
      window._heroTitleOrigHeight = heroTitle.offsetHeight || 120;
    }
    const targetScale = Math.max(0.24, Math.min(0.36, (navRect.height || 36) / window._heroTitleOrigHeight));
    const currentScale = 1 - (1 - targetScale) * ease;

    // Interpolated translation
    const currentX = (targetCenterX - startCenterX) * ease;
    const currentY = (targetCenterY - startCenterY) * ease;

    heroLockup.style.transform = `translate3d(calc(-50% + ${currentX}px), calc(-50% + ${currentY}px), 0) scale(${currentScale})`;

    // Fade out role rotator smoothly in the first 40% of scroll
    if (roleRotator) {
      const rotatorOpacity = Math.max(0, 1 - p * 2.2);
      roleRotator.style.opacity = rotatorOpacity;
      roleRotator.style.transform = `translateY(${p * 25}px) scale(${Math.max(0.7, 1 - p * 0.35)})`;
      roleRotator.style.pointerEvents = rotatorOpacity < 0.1 ? 'none' : 'auto';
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

  // 3. Click-to-Top Handler on the Single Unified Brand
  function scrollToHero(e) {
    if (e) e.preventDefault();
    if (window.lenis && typeof window.lenis.scrollTo === 'function') {
      window.lenis.scrollTo(0, { duration: 1.2 });
    } else {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }

  if (heroLockup) {
    heroLockup.addEventListener('click', scrollToHero);
  }
  if (navBrandLink) {
    navBrandLink.addEventListener('click', scrollToHero);
  }
})();
</script>
'''

old_script_pattern = r'<!-- Raghav Portfolio Interactive Logic -->.*?</body>'
content = re.sub(old_script_pattern, interactive_script + '\n</body>', content, flags=re.DOTALL)
print("6. Updated interactive script with unified single-element morph and slower speed")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("All refinements successfully applied to index.html!")
