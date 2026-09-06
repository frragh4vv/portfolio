with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

# Let's inspect F9 or how helmet materials are assigned (gold, disco, lime, etc.)
pos = text.find('class F9')
if pos == -1:
    pos = text.find('F9=class')
if pos == -1:
    pos = text.find('F9')
print('Helmet class pos:', pos)
print(text[pos:pos+1500])
