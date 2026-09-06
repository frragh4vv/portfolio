with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('this.headDefault=new W9')
start = text.rfind('class ', 0, pos)
print('Class name context:')
print(text[start:start+400])

print('\nUsage of this.helmet in this class:')
end = text.find('class ', pos)
class_text = text[start:end]

import re
for m in re.finditer(r'this\.helmet[a-zA-Z0-9_\.]*', class_text):
    print(m.group(0))
