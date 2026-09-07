# -*- coding: utf-8 -*-
with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    js = f.read()

target = 'async function BL(){return new Promise((A,Q)=>{let B=new xU.default.Rive'
if target in js:
    print("Found exact target for BL in gold.js!")
else:
    print("Searching partial:")
    pos = js.find('async function BL')
    print(js[pos:pos+100])
