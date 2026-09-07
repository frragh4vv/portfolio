# -*- coding: utf-8 -*-
with open('index.html.backup', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('class="horizontal-track"')
if idx != -1:
    end_s3 = text.find('</section>', idx)
    print("Backup closing tags for horizontal track:")
    print(text[end_s3-300:end_s3+100])
