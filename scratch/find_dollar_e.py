with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function mM(A)')
print(text[idx-400:idx])
