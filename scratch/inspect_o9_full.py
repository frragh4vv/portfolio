with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pos = text.find('class O9')
end = text.find('class ', pos+10)
print(text[pos:end])
