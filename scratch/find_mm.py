with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    text = f.read()

# search for 'Missing KTX 2.0 identifier'
idx = text.find('Missing KTX 2.0 identifier')
if idx != -1:
    print('Found at:', idx)
    start = max(0, idx - 500)
    end = min(len(text), idx + 500)
    print(text[start:end])
