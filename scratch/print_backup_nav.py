import re

with open('index.html.backup', 'r', encoding='utf-8') as f:
    backup = f.read()

m = re.search(r'(<div data-nav-wrap="".*?)(?=<main|<div class="main|<div data-start)', backup, re.DOTALL)
if m:
    print('Backup Nav HTML:')
    print(m.group(1))
