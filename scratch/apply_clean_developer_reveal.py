import re
import subprocess

with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Fix the syntax error at line 4426-4427: "})}hoverAnimation" -> "}hoverAnimation"
syntax_target = '    });\n  }\n})}hoverAnimation(A,Q=!1){'
if syntax_target in js:
    js = js.replace(syntax_target, '    });\n  }\n}hoverAnimation(A,Q=!1){')
    print("Fixed syntax target 1!")
else:
    # Try pattern match
    js = re.sub(r'(\s*\}\);\s*\}\s*)\)\}(\s*hoverAnimation\s*\(A,\s*Q\s*=\s*!1\)\s*\{)', r'\1}\2', js)
    print("Applied regex fix for syntax target 1!")

# 2. In W9: Ensure clean material for Raghav's photo (no Lando normalMap, roughnessMap, metalnessMap or displacement)
# Find W9 constructor material creation
old_w9_mat = "this.material=new Y0({displacementMap:this.gl.assets.textures.head.depth,displacementScale:0.0,alphaMap:this.gl.assets.textures.head.alpha,transparent:!0,normalMap:this.gl.assets.textures.head.normal,roughnessMap:this.gl.assets.textures.head.roughness,metalnessMap:this.gl.assets.textures.head.roughness})"
new_w9_mat = "this.material=new Y0({alphaMap:this.gl.assets.textures.head.alpha,transparent:!0,roughness:1.0,metalness:0.0})"

if old_w9_mat in js:
    js = js.replace(old_w9_mat, new_w9_mat)
    print("Cleaned W9 material properties!")
else:
    # Check if displacementScale:0.25 was there or if it's already modified
    m = re.search(r'this\.material=new Y0\(\{[^}]*head\.alpha[^}]*\}\)', js)
    if m:
        print("Found W9 material:", m.group(0))
        js = js[:m.start()] + new_w9_mat + js[m.end():]
        print("Replaced W9 material via regex!")

# 3. In W9 onBeforeCompile fragment shader: Remove blending with tShadowDiffuse (Lando Norris shadow)
old_w9_mix = "vec3 color = mix(textureDefaultDiffuse.rgb, textureShadowDiffuse.rgb, min(cursorEffect + step(1.0 - hoverTransition, uHelmetHover), 1.0));"
new_w9_mix = "vec3 color = textureDefaultDiffuse.rgb;"
if old_w9_mix in js:
    js = js.replace(old_w9_mix, new_w9_mix)
    print("Cleaned W9 color mix (no foreign shadow blending)!")

# 4. In renderPlane fragment shader: Ensure smooth photo reveal and fluid trail
old_render_plane_blend = """              /* 
                Developer Photo Reveal (Reveals on Mouse Hover)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float photoReveal = step(1.0 - hoverTransition, uHelmetHover);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

new_render_plane_blend = """              /* 
                Developer Photo Reveal (Smooth Hover Wave & Fluid Ripple)
              */
              float hoverTransition = vUv.y + sin(vUv.x * PI) * sin(uHelmetHover * PI) * 0.2;
              float waveReveal = smoothstep(1.0 - uHelmetHover - 0.08, 1.0 - uHelmetHover + 0.08, hoverTransition);
              
              float fluidTrail = clamp(textureCursorEffect.r * 2.5, 0.0, 1.0);
              float photoReveal = clamp(waveReveal + fluidTrail, 0.0, 1.0);
              
              vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
              vec3 final = base;"""

if old_render_plane_blend in js:
    js = js.replace(old_render_plane_blend, new_render_plane_blend)
    print("Updated renderPlane fragment shader with smooth wave reveal & fluid trail!")

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Saved js/lando.OFF+BRAND.gold.js!")

# Validate syntax with Node.js
res = subprocess.run(['node', '-c', 'js/lando.OFF+BRAND.gold.js'], capture_output=True, text=True)
if res.returncode == 0:
    print("SUCCESS: node -c passed! No syntax errors!")
else:
    print("SYNTAX ERROR:\n", res.stderr[:500])
