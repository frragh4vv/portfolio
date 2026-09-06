with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('carouselScene')
while pos != -1:
    print('--- carouselScene at', pos, '---')
    print(text[max(0, pos-100):pos+300])
    pos = text.find('carouselScene', pos+1)
