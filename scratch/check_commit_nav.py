import subprocess
import re

cmd = ['git', 'show', 'c3690b8e05722a81a008195ec81c0f3086f5cce3:index.html']
content = subprocess.check_output(cmd).decode('utf-8', errors='ignore')

m = re.search(r'(<div[^>]*class="[^"]*transition-w[^"]*".*?)(?=<header|<nav|<main|<div class="nav|<div data-start)', content, re.DOTALL)
if m:
    with open('scratch/commit_transition_w.html', 'w', encoding='utf-8') as f:
        f.write(m.group(1))
    print('Wrote scratch/commit_transition_w.html, length:', len(m.group(1)))

nav_m = re.search(r'(<div[^>]*class="[^"]*nav-w[^"]*".*?)(?=<main|<div class="main)', content, re.DOTALL)
if nav_m:
    with open('scratch/commit_nav_w.html', 'w', encoding='utf-8') as f:
        f.write(nav_m.group(1))
    print('Wrote scratch/commit_nav_w.html, length:', len(nav_m.group(1)))
