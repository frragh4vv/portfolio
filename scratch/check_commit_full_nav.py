import subprocess
import re

cmd = ['git', 'show', 'c3690b8e05722a81a008195ec81c0f3086f5cce3:index.html']
content = subprocess.check_output(cmd).decode('utf-8', errors='ignore')

m = re.search(r'(<div data-nav-wrap="".*?)(?=<main|<div class="main|<div data-start)', content, re.DOTALL)
if m:
    print('Commit Nav HTML length:', len(m.group(1)))
    with open('scratch/commit_full_nav.html', 'w', encoding='utf-8') as out:
        out.write(m.group(1))
    print('Wrote scratch/commit_full_nav.html')
