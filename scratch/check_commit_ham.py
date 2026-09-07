import subprocess
import re

cmd = ['git', 'show', 'c3690b8e05722a81a008195ec81c0f3086f5cce3:index.html']
content = subprocess.check_output(cmd).decode('utf-8', errors='ignore')

matches = [m.start() for m in re.finditer(r'hamburger', content, re.IGNORECASE)]
print('Hamburger matches in commit:', len(matches))
for m in matches:
    print(content[m-40:m+120].replace('\n', ' '))
