import json
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk, vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())

for name in ('gamedata/missions/singlemissions/berlin/dlc_newbie_fight.blk',
             'gamedata/missions/singlemissions/britain/single_britain_channel_battles.blk',
             'gamedata/missions/singlemissions/benchmark/benchmark_tanks_and_planes_playerground.blk'):
    tree = read_blk(files[name])
    print('===', name)
    for key in ('uniqueName', 'name', 'missionBriefing', 'mission_settings', 'level', 'campaign'):
        print('  %s = %r' % (key, tree.get(key)))
    print('  keys:', sorted(tree.keys())[:14])
    print()
