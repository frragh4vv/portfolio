with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

pos = js.find('gl_FragColor = vec4(transition, 1.0);')
print('Found at', pos)
print(js[pos-100:pos+100])
