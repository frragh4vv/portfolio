# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('test_checkpoint.html', 'r', encoding='utf-8') as f:
    html = f.read()

pos = html.find('class="nav')
while pos != -1:
    print("Found class=\"nav at", pos, ":", html[pos:pos+100])
    pos = html.find('class="nav', pos+1)
