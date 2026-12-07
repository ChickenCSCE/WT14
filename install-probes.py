import os
import shutil
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk, pack_blk, vromfs

game = r'D:\WT143\game'
um = os.path.join(game, 'UserMissions')
shutil.rmtree(um, ignore_errors=True)
os.makedirs(um, exist_ok=True)

files, _ = vromfs(open(os.path.join(game, 'mis.vromfs.bin'), 'rb').read())

def put(name, blob):
    open(os.path.join(um, name), 'wb').write(blob)
    print('  wrote %-34s %7d' % (name, len(blob)))

# 1: original airshow (was SHOWN before)
put('01_airshow_original.blk', files['gamedata/missions/airshow_malta.blk'])

# 2: airshow repacked through OUR packer (tests whether repacked bytes are accepted)
t = read_blk(files['gamedata/missions/airshow_malta.blk'])
put('02_airshow_repacked.blk', pack_blk(t))

# 3: original bridges (was SHOWN before)
put('03_bridges_original.blk', files['gamedata/missions/bridges/berlin_bridges.blk'])

# 4: CTA original with imports (was HIDDEN)
put('04_korsun_original.blk', files['gamedata/missions/cta/arcade/gs/korsun_gs.blk'])

# 5: CTA self-contained (current build, HIDDEN)
put('05_korsun_self.blk', open(r'D:\WT143\kit\WT143-LocalKit\_korsun_self_keep.blk', 'rb').read() if os.path.exists(r'D:\WT143\kit\WT143-LocalKit\_korsun_self_keep.blk') else b'')

print('\ndone. list order in UI is alphabetical: 01,02,03,04,05')
