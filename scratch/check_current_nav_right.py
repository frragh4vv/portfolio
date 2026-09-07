import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'<div class="nav-right-layout".*?</div>\s*</div>\s*</div>', text, re.DOTALL)
if m:
    print('Current nav-right-layout:')
    print(m.group(0))
