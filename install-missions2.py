import os
import shutil
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())

game = r'D:\WT143\game'

# 1. wipe user missions
um = os.path.join(game, 'UserMissions')
shutil.rmtree(um, ignore_errors=True)
os.makedirs(um, exist_ok=True)

# 2. extract full gameData tree to disk so imports resolve
gd = os.path.join(game, 'gameData')
count = 0
for name, blob in files.items():
    if not name.startswith('gamedata/'):
        continue
    target = os.path.join(game, name.replace('/', os.sep))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, 'wb').write(blob)
    count += 1
print('extracted gamedata files:', count)

# 3. install the named official user missions (campaign=UserMissions, domination)
picks = [
    'gamedata/missions/cta/arcade/gs/korsun_gs.blk',
    'gamedata/missions/cta/arcade/gs/mozdok_gs.blk',
    'gamedata/missions/cta/arcade/gs/ruhr_gs.blk',
    'gamedata/missions/cta/arcade/gs/sicily_gs.blk',
    'gamedata/missions/cta/arcade/afd/berlin_afd.blk',
    'gamedata/missions/cta/arcade/afdn/berlin_afdn.blk',
    'gamedata/missions/cta/arcade/gsn/korsun_gsn.blk',
    'gamedata/missions/cta/arcade/gsn/mozdok_gsn.blk',
    'gamedata/missions/cta/arcade/gsn/ruhr_gsn.blk',
    'gamedata/missions/cta/arcade/gsn/sicily_gsn.blk',
    'gamedata/missions/cta/aerobatics/ruhr_aerobatics_mission.blk',
]
for name in picks:
    if name not in files:
        print('MISSING', name)
        continue
    out = os.path.join(um, os.path.basename(name))
    open(out, 'wb').write(files[name])
    print('installed', os.path.basename(name), len(files[name]))

print('\nUserMissions contents:', sorted(os.listdir(um)))
