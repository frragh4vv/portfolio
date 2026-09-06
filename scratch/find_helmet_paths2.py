with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('diffuseLime:vQ+`/textures/helmet/')
print(text[pos-100:pos+800])
