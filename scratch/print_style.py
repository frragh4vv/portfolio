import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'<style id="portfolio-project-pop">(.*?)</style>', text, re.DOTALL)
if m:
    with open('scratch/current_pop_style.css', 'w', encoding='utf-8') as out:
        out.write(m.group(1))
    print('Wrote scratch/current_pop_style.css, length:', len(m.group(1)))
