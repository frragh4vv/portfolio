# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/chk_pre.html', 'r', encoding='utf-8') as f:
    chk = f.read()

with open('scratch/idx_pre.html', 'r', encoding='utf-8') as f:
    idx = f.read()

import difflib

# find blocks in chk not in idx
diff = list(difflib.unified_diff(chk.splitlines(), idx.splitlines(), fromfile='chk', tofile='idx', n=2))
print("Diff lines count:", len(diff))
for line in diff[:120]:
    print(line)
