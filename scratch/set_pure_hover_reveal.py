with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Update the fragment shader in renderPlane so photoReveal is strictly controlled by uHelmetHover
old_frag = """              /* 
                Developer Photo Reveal (Hover & Mouse Fluid Cursor Ripple)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float waveReveal = smoothstep(1.0 - uHelmetHover - 0.08, 1.0 - uHelmetHover + 0.08, hoverTransition);
              
              float fluidTrail = clamp(textureCursorEffect.r * 2.5, 0.0, 1.0);
              float photoReveal = clamp(fluidTrail + waveReveal, 0.0, 1.0);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

new_frag = """              /* 
                Developer Photo Reveal (Reveals on Mouse Hover)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float photoReveal = step(1.0 - hoverTransition, uHelmetHover);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

assert old_frag in js, "old_frag not found in gold.js"
js = js.replace(old_frag, new_frag)

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Updated photoReveal to pure hover reveal!")
