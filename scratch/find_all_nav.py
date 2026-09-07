import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

for m in re.finditer(r'<nav[^>]*>.*?</nav>', text, re.DOTALL):
    print('Found nav tag:', m.group(0)[:300])

for m in re.finditer(r'<div[^>]*class="[^"]*nav[^"]*"[^>]*>', text):
    print('Found nav class div:', m.group(0))
