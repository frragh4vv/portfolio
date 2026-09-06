with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('window.landoGL=')
if pos == -1:
    pos = text.find('window.landoGL =')
print(text[pos:pos+1500])
