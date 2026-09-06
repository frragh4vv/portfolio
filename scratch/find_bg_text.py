import os, glob

with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
print("--- Textures / assets in gold.js ---")
for m in re.finditer(r'assets\.[a-zA-Z0-9_\.]+', text):
    print(m.group(0))

print("\n--- Searching for .glb / .gltf files ---")
for m in re.finditer(r'[\w\-/\\]+\.(glb|gltf|webp|svg|png)', text):
    val = m.group(0)
    if 'text' in val.lower() or 'track' in val.lower() or 'font' in val.lower() or 'mona' in val.lower() or 'brier' in val.lower():
        print(val)
