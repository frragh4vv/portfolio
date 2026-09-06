with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('helmet:{diffuseLime')
if pos == -1:
    pos = text.find('Norris_Helmet_mat_BaseColor')
if pos == -1:
    pos = text.find('textures/helmet')
print(text[pos-100:pos+600])
