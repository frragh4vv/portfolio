with open('js/lando.OFF+BRAND.gold.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

target_line = 5463 - 1
if target_line < len(lines):
    line = lines[target_line]
    col = 3949
    start = max(0, col - 200)
    end = min(len(line), col + 200)
    print('Snippet at line 5463:')
    print(line[start:end])
