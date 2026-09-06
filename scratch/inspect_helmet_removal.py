with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect where F9 is instantiated in O9
pos = text.find('this.helmet=new F9')
print('Context around this.helmet=new F9:')
print(text[pos-100:pos+300])

# Let's inspect where wireframeMesh is added
pos_wire = text.find('this.settings.scene.add(this.wireframeMesh)')
print('\nContext around wireframeMesh add:')
print(text[pos_wire-100:pos_wire+200])

# Let's inspect W9 displacementScale
pos_disp = text.find('displacementScale:0.25')
print('\nContext around displacementScale:')
print(text[pos_disp-100:pos_disp+200])
