import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'(<div data-nav-wrap="".*?)(?=<main|<div class="main)', text, re.DOTALL)
if m:
    print('Current Nav HTML:')
    print(m.group(1))
