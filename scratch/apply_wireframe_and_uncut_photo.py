import re
import subprocess

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# A. Remove <canvas data-rive-ln4></canvas>
html = re.sub(r'<canvas\s+data-rive-ln4[^>]*>\s*</canvas>', '', html)
print("Removed data-rive-ln4 canvas!")

# B. Update loading screen in index.html
old_trans = """<div class="transition-w"><div class="transition-rive w-embed"><canvas data-rive-primary></canvas></div><div class="transition-btn"><a data-btn-rive-rotate="false" data-anim="text-hover" data-btn-rive-hover="" data-theme="lime" data-wf--button-primary--variant="base" href="#" class="btn-w w-inline-block"><div class="btn-inner"><div class="btn-inner-text-w"><div split-text="chars" class="btn-text">Load Norris</div></div></div></a></div><div class="js__embed w-embed w-script"><!--
<script src="https://assets.itsoffbrand.io/lando/dev-js/transitions-rive-isolate.js"></script>
--></div></div>"""

new_trans = """<div class="transition-w">
  <div class="transition-rive w-embed" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1.5rem;">
    <div class="dev-loader-hub" style="position: relative; width: 120px; height: 120px; display: flex; align-items: center; justify-content: center;">
      <svg class="dev-spin-ring" width="120" height="120" viewBox="0 0 120 120" style="position: absolute; animation: devSpin 3s linear infinite;">
        <circle cx="60" cy="60" r="54" fill="none" stroke="rgba(210, 255, 0, 0.2)" stroke-width="2" />
        <circle cx="60" cy="60" r="54" fill="none" stroke="#D2FF00" stroke-width="3" stroke-dasharray="80 260" stroke-linecap="round" />
      </svg>
      <svg class="dev-spin-inner" width="80" height="80" viewBox="0 0 80 80" style="position: absolute; animation: devSpinRev 2s cubic-bezier(0.4, 0, 0.2, 1) infinite;">
        <circle cx="40" cy="40" r="34" fill="none" stroke="rgba(255, 255, 255, 0.15)" stroke-width="1.5" />
        <circle cx="40" cy="40" r="34" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="40 180" stroke-linecap="round" />
      </svg>
      <div style="font-family: 'MonaSans', monospace; font-size: 0.75rem; font-weight: 700; color: #D2FF00; letter-spacing: 0.15em; text-transform: uppercase;">DEV</div>
    </div>
    <div style="font-family: 'MonaSans', monospace; font-size: 0.85rem; letter-spacing: 0.25em; text-transform: uppercase; color: #FFFFFF; opacity: 0.9;">
      COMPILING DEV ENVIRONMENT<span class="dev-blink">...</span>
    </div>
    <style>
      @keyframes devSpin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
      @keyframes devSpinRev { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
      @keyframes devBlink { 0%, 100% { opacity: 1; } 50% { opacity: 0.2; } }
      .dev-blink { animation: devBlink 1.2s infinite; }
    </style>
  </div>
  <div class="transition-btn">
    <a data-btn-rive-rotate="false" data-anim="text-hover" data-btn-rive-hover="" data-theme="lime" data-wf--button-primary--variant="base" href="#" class="btn-w w-inline-block">
      <div class="btn-inner">
        <div class="btn-inner-text-w">
          <div class="btn-text">LOADING DEV...</div>
        </div>
      </div>
    </a>
  </div>
</div>"""

if old_trans in html:
    html = html.replace(old_trans, new_trans)
    print("Replaced loading screen!")
else:
    # Pattern replace
    html = re.sub(r'<div class="transition-w">.*?</div></div><div data-start="hidden"', new_trans + '<div data-start="hidden"', html, flags=re.DOTALL)
    print("Replaced loading screen via regex!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Saved index.html!")

# 2. Update js/lando.OFF+BRAND.gold.js
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

# A. In F9: Add this.settings.scene.add(this.wireframeMesh) back!
# Find wireframeMesh creation in F9
wire_target = "this.wireframeMesh=new OQ(this.wireframeMeshGeometry,this.wireframeMeshMaterial),this.wireframeMesh.position.copy(this.instance.position),this.wireframeMesh.scale.copy(this.instance.scale),"
wire_replacement = "this.wireframeMesh=new OQ(this.wireframeMeshGeometry,this.wireframeMeshMaterial),this.wireframeMesh.position.copy(this.instance.position),this.wireframeMesh.scale.copy(this.instance.scale),this.settings.scene.add(this.wireframeMesh),"

if wire_target in js and wire_replacement not in js:
    js = js.replace(wire_target, wire_replacement)
    print("Added wireframeMesh back into scene in F9!")
elif wire_replacement in js:
    print("wireframeMesh already in scene in F9.")

# B. In O9 constructor: Instantiate this.helmet = new F9({scene:this.defaultScene,camera:this.camera})
# and hide solid helmet mesh (this.helmet.instance.visible = false)
old_dummy_helmet = "this.helmet={update:()=>{},instance:{rotation:new o(0,0,0),position:new o(0,0,0)},wireframeMesh:{position:new o(0,0,0)},wireframeMeshMaterial:{uniforms:{uOpacity:{value:0}}},renderTarget:{texture:null}}"
new_helmet_inst = "this.helmet=new F9({scene:this.defaultScene,camera:this.camera}),this.helmet.instance.visible=!1"

if old_dummy_helmet in js:
    js = js.replace(old_dummy_helmet, new_helmet_inst)
    print("Instantiated helmet with wireframe animation and hidden solid model!")
else:
    print("old_dummy_helmet not matched exactly, checking...")
    m = re.search(r'this\.helmet=\{update:.*?renderTarget:\{texture:null\}\}', js)
    if m:
        js = js[:m.start()] + new_helmet_inst + js[m.end():]
        print("Replaced dummy helmet with F9 via regex!")

# C. In W9: Remove alpha cutout so the full uncut photo reveals under cursor
old_w9_mat = "this.material=new Y0({alphaMap:this.gl.assets.textures.head.alpha,transparent:!0,roughness:1.0,metalness:0.0})"
new_w9_mat = "this.material=new Y0({transparent:!1,roughness:1.0,metalness:0.0})"

if old_w9_mat in js:
    js = js.replace(old_w9_mat, new_w9_mat)
    print("Set W9 to full uncut photo (no alpha cutout)!")

# D. In renderPlane fragment shader:
# float photoReveal = clamp(blobReveal + hoverReveal, 0.0, 1.0);
# vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);
# Change to mix without textureDefaultDiffuse.a:
old_blend = "vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal * textureDefaultDiffuse.a);"
new_blend = "vec3 base = mix(background, textureDefaultDiffuse.rgb, photoReveal);"

if old_blend in js:
    js = js.replace(old_blend, new_blend)
    print("Updated renderPlane shader to reveal full uncut photo!")

with open('js/lando.OFF+BRAND.gold.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Saved js/lando.OFF+BRAND.gold.js!")

res = subprocess.run(['node', '-c', 'js/lando.OFF+BRAND.gold.js'], capture_output=True, text=True)
if res.returncode == 0:
    print("SUCCESS: node -c passed! No syntax errors!")
else:
    print("SYNTAX ERROR:\n", res.stderr[:500])
