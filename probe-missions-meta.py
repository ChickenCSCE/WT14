import glob
import json
import os
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

folder = r'D:\WT143\game\UserMissions'
print('%-46s %-24s %-14s %s' % ('file', 'uniqueName', 'name', 'top-level keys'))
for path in sorted(glob.glob(os.path.join(folder, '*.blk'))):
    name = os.path.basename(path)
    try:
        tree = read_blk(open(path, 'rb').read())
    except Exception as exc:
        print('%-46s PARSE FAIL %s' % (name, exc))
        continue
    un = tree.get('uniqueName', tree.get('name', ''))
    nm = tree.get('name', '')
    keys = ','.join(sorted(tree.keys())[:8])
    print('%-46s %-24s %-14s %s' % (name, str(un)[:22], str(nm)[:12], keys))
