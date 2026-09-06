with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('textures.helmet.diffuseLime=')
if pos == -1:
    pos = text.find('diffuseLime')
print(text[pos-200:pos+600])
