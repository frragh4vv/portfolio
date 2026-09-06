with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('hover(){')
print(text[pos:pos+1200])
