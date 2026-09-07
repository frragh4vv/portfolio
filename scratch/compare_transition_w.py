import re

with open('index.html.backup', 'r', encoding='utf-8') as f:
    backup = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    curr = f.read()

m_backup = re.search(r'(<div[^>]*class="[^"]*transition-w[^"]*".*?)(?=<header|<nav|<main|<div class="nav)', backup, re.DOTALL)
if m_backup:
    print('=== BACKUP TRANSITION-W ===')
    print(m_backup.group(1))

m_curr = re.search(r'(<div[^>]*class="[^"]*transition-w[^"]*".*?)(?=<header|<nav|<main|<div class="nav)', curr, re.DOTALL)
if m_curr:
    print('=== CURRENT TRANSITION-W ===')
    print(m_curr.group(1))
