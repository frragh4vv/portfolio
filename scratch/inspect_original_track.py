# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8', errors='ignore') as f:
    backup = f.read()

import re

m = re.search(r'(<div[^>]*class="[^"]*horizontal-track[^"]*"[^>]*>.*?</div>\s*</div>\s*</div>)', backup, re.DOTALL)
if m:
    track_html = m.group(1)
    print("Original track HTML length:", len(track_html))
    # Print each child column inside horizontal-track
    cols = re.findall(r'(<div[^>]*class="[^"]*horizontal-grid-col[^"]*"[^>]*>.*?</div>\s*</div>)', track_html, re.DOTALL)
    print("Found original columns:", len(cols))
    for i, c in enumerate(cols[:6]):
        print(f"\n--- ORIGINAL COL {i} ---")
        print(c[:500])
