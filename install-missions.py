import os
import re
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())

dst = r'D:\WT143\game\UserMissions'
os.makedirs(dst, exist_ok=True)

# prefer self-contained single missions (no imports) first, then a few cta battles
picked = []
for name in sorted(files):
    if not name.startswith('gamedata/missions/'):
        continue
    blob = files[name]
    if not blob.startswith(b'\x00BBF'):
        continue
    if b'base_logic_template' in blob:
        continue  # needs template import; add separately below
    picked.append(name)

print('self-contained candidates:', len(picked))
chosen = picked[:18]

# add three known battle missions that do import the shared template
for extra in ('gamedata/missions/cta/arcade/gs/berlin_gs.blk',
              'gamedata/missions/cta/arcade/gs/korsun_gs.blk'):
    if extra in files:
        chosen.append(extra)

written = []
for name in chosen:
    out = os.path.join(dst, os.path.basename(name))
    open(out, 'wb').write(files[name])
    written.append((os.path.basename(name), len(files[name])))

# also ship the imported template so the cta missions can resolve it
tpl = 'gamedata/missions/templates/base_logic_template.blk'
if tpl in files:
    open(os.path.join(dst, 'base_logic_template.blk'), 'wb').write(files[tpl])
    written.append(('base_logic_template.blk', len(files[tpl])))

print('written %d files' % len(written))
for n, s in written:
    print('  %-58s %7d' % (n, s))
