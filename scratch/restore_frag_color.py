with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

red_target = "gl_FragColor = vec4(1.0, 0.0, 0.0, 1.0);"
normal_target = "gl_FragColor = vec4(transition, 1.0);"

if red_target in js:
    js = js.replace(red_target, normal_target)
    with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("Restored gl_FragColor = vec4(transition, 1.0)")
else:
    print("Already normal")
