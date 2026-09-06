import subprocess

with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update helmetHover()
pos1 = js.find('helmetHover(){')
pos1_end = js.find('}hoverAnimation(', pos1) + 1

old_hh = js[pos1:pos1_end]
print("Found old helmetHover:\n", old_hh)

new_hh = """helmetHover(){
  this.helmetRevealValue = 1;
  let targets = document.querySelectorAll('[data-gl-helmet="hover"]');
  if (targets.length > 0) {
    targets.forEach((el) => {
      el.addEventListener("mouseenter", () => {
        if (this.isDisco) return;
        this.hoverAnimation(1, true);
      });
      el.addEventListener("mouseleave", () => {
        if (this.isDisco) return;
        this.hoverAnimation(0);
      });
    });
  }
}"""

js = js[:pos1] + new_hh + js[pos1_end:]
print("Replaced helmetHover!")

# 2. Update shader reveal formula
pos2 = js.find('/* \n                Developer Photo Reveal')
pos2_end = js.find('vec3 final = base;', pos2) + len('vec3 final = base;')

old_shader = js[pos2:pos2_end]
print("Found old shader block:\n", old_shader)

new_shader = """/* 
                Developer Photo Reveal (Fluid Blobs & Hover Wave)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float hoverReveal = uHelmetHover < 0.01 ? 0.0 : step(1.0 - hoverTransition, uHelmetHover);
              
              // Old golden helmet behavior: revealed strictly by the fluid cursor blobs
              float blobReveal = cursorEffect * uCursorIntensity;
              float photoReveal = clamp(blobReveal + hoverReveal, 0.0, 1.0);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

js = js[:pos2] + new_shader + js[pos2_end:]
print("Replaced shader reveal block!")

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Saved js/lando.OFF+BRAND.gold.js!")

res = subprocess.run(['node', '-c', 'js/lando.OFF+BRAND.gold.js'], capture_output=True, text=True)
if res.returncode == 0:
    print("SUCCESS: node -c passed cleanly!")
else:
    print("ERROR:\n", res.stderr[:500])
