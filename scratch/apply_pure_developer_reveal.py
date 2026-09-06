import re

# 1. Update js/lando.OFF+BRAND.gold.js
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Backup
with open('js/lando.OFF+BRAND.gold.js.backup3', 'w', encoding='utf-8') as f:
    f.write(js)

# A. Disable wireframe helmet in F9
# Replace this.settings.scene.add(this.wireframeMesh) with // nothing
wire_target = "this.settings.scene.add(this.wireframeMesh)"
assert wire_target in js, "wireframeMesh add target not found in gold.js"
js = js.replace(wire_target, "/* disabled wireframe helmet */")

# B. Remove helmet model instantiation from O9 constructor
helmet_inst_target = "this.helmet=new F9({scene:this.defaultScene,camera:this.camera})"
dummy_helmet = "this.helmet={update:()=>{},instance:{rotation:new o(0,0,0),position:new o(0,0,0)},wireframeMesh:{position:new o(0,0,0)},wireframeMeshMaterial:{uniforms:{uOpacity:{value:0}}},renderTarget:{texture:null}}"
assert helmet_inst_target in js, "helmet instantiation target not found in gold.js"
js = js.replace(helmet_inst_target, dummy_helmet)

# C. Set displacementScale in W9 to 0.0 to prevent any mesh distortion/cutting off
disp_target = "displacementScale:0.25"
assert disp_target in js, "displacementScale target not found in gold.js"
js = js.replace(disp_target, "displacementScale:0.0")

# D. Update renderPlane fragment shader:
# Replace helmet blending with developer photo hover reveal + fluid cursor trail
old_frag_target = """              /* 
                Helmet
              */
              vec4 textureHelmet = texture2D(tHelmet, vUv);

              /* 
                Hover on helmet
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;

              cursorEffect += step(1.0 - hoverTransition, uHelmetHover);
              cursorEffect = clamp(cursorEffect * uCursorIntensity, 0.0, 1.0);

              background = mix(background, cursorBackground, step(1.0 - hoverTransition, uHelmetHover));
              // background -= fract(smoothstep(uHelmetHover - 0.1, uHelmetHover, 1.0 - hoverTransition)) * sin(uHelmetHover * PI) * 0.25;
            
              vec3 base = mix(background, textureDefaultDiffuse.rgb, textureDefaultDiffuse.a);

              // float hoverEffect = smoothstep(textureNoise.r, textureNoise.r + 0.05, uHelmetHover);
              // hoverEffect -= step(textureNoise.r, uHelmetHover);

              // textureHelmet.rgb -= hoverEffect * 0.5;
            
              vec3 final = mix(base, textureHelmet.rgb, step(1.0 - hoverTransition, uHelmetHover) * textureHelmet.a);
              // vec3 final = mix(base, textureHelmet.rgb, 0.0);

              if (SHOW_HELMET_PERMANENTLY) {
                // base = mix(background, textureShadowDiffuse.rgb, textureDefaultDiffuse.a);
                final = mix(base, textureHelmet.rgb, textureHelmet.a);
              }"""

new_frag = """              /* 
                Developer Photo Reveal (Hover & Mouse Fluid Cursor Ripple)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float waveReveal = smoothstep(1.0 - uHelmetHover - 0.08, 1.0 - uHelmetHover + 0.08, hoverTransition);
              
              float fluidTrail = clamp(textureCursorEffect.r * 2.5, 0.0, 1.0);
              float photoReveal = clamp(fluidTrail + waveReveal, 0.0, 1.0);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

assert old_frag_target in js, "old_frag_target not found in gold.js!"
js = js.replace(old_frag_target, new_frag)

# E. Clean helmetHover() implementation in O9
# Find helmetHover(){...}
pos_hh = js.find('helmetHover(){')
pos_hh_end = js.find('}', js.find('addEventListener("mouseleave"', pos_hh)) + 3 # close of method

old_hh = js[pos_hh:pos_hh_end]
print("Old helmetHover:\n", old_hh)

new_hh = """helmetHover(){
  this.helmetRevealValue = 1;
  const hero = document.querySelector('.home-hero');
  if (hero) {
    hero.addEventListener("mouseenter", () => {
      m.to(this.renderPlane.mesh.material.uniforms.uHelmetHover, {
        value: 1,
        duration: 1.0,
        ease: "power2.out",
        overwrite: true
      });
    });
    hero.addEventListener("mouseleave", () => {
      m.to(this.renderPlane.mesh.material.uniforms.uHelmetHover, {
        value: 0,
        duration: 0.8,
        ease: "power2.inOut",
        overwrite: true
      });
    });
  }
}"""

js = js[:pos_hh] + new_hh + js[pos_hh_end:]

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Updated js/lando.OFF+BRAND.gold.js successfully!")

# 2. Update index.html: clean data-gl-helmet attributes
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('data-gl-helmet="hover"', '')
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html successfully!")
