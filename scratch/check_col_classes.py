# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m1 = re.search(r'(<div class="[^"]*highlight-experience-col[^"]*">.*?Bizence Hackathon)', text, re.DOTALL)
if m1:
    print("Col 1 class:", m1.group(1)[:80])

m2 = re.search(r'(<div class="[^"]*highlight-experience-col[^"]*">.*?WhoMoved)', text, re.DOTALL)
if m2:
    print("Col 2 class:", m2.group(1)[:80])

m3 = re.search(r'(<div class="[^"]*highlight-experience-col[^"]*">.*?Scalable ETL)', text, re.DOTALL)
if m3:
    print("Col 3 class:", m3.group(1)[:80])

m4 = re.search(r'(<div class="[^"]*highlight-experience-col[^"]*">.*?Edge Ticketing)', text, re.DOTALL)
if m4:
    print("Col 4 class:", m4.group(1)[:80])
