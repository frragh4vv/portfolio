with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

target = "gl_FragColor = vec4(transition, 1.0);"
replacement = "gl_FragColor = vec4(1.0, 0.0, 0.0, 1.0);"

js = js.replace(target, replacement)
with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Updated to red")
