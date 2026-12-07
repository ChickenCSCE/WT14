import json
import os
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk, vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())

print('=== korsun_gs import records ===')
tree = read_blk(files['gamedata/missions/cta/arcade/gs/korsun_gs.blk'])
print(json.dumps(tree.get('imports'), ensure_ascii=False, indent=1)[:1500])

print('\n=== templates folder in archive ===')
for name in sorted(files):
    if name.startswith('gamedata/missions/templates/'):
        print('  %-70s %7d' % (name, len(files[name])))

print('\n=== includes folder ===')
for name in sorted(files):
    if name.startswith('gamedata/missions/includes/'):
        print('  %-70s %7d' % (name, len(files[name])))
