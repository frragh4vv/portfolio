with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import time
v = int(time.time())
html = html.replace('./js/lando.OFF+BRAND.gold.js', f'./js/lando.OFF+BRAND.gold.js?v={v}')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Updated index.html with cache buster ?v={v}")
