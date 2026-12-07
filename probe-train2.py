import json
import os
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.session import be_fields  # noqa: E402

folder = r'D:\WT143\kit\WT143-LocalKit\.state\bodies'
for name in ('cln_train_aircraft-1796536119969.bin', 'cln_train_aircraft-1796536151113.bin'):
    data = open(os.path.join(folder, name), 'rb').read()
    print(name, '->', be_fields(data))

# What does wpcost.blk look like?
sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk  # noqa: E402
blk = read_blk(open(r'D:\WT143\kit\WT143-LocalKit\.state\extracted\char\config\wpcost.blk', 'rb').read())
print('\nwpcost.blk top-level:', list(blk.keys())[:10])
print(json.dumps(blk, ensure_ascii=False)[:400])
