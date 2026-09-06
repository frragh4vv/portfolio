with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

target = "vec3 final = mix(base, textureHelmet.rgb, cursorEffect * textureHelmet.a);"
replacement = "vec3 final = mix(base, textureHelmet.rgb, step(1.0 - hoverTransition, uHelmetHover) * textureHelmet.a);"

assert target in js, "Target line not found in gold.js"
js = js.replace(target, replacement)

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Updated gold.js shader blend successfully!")
