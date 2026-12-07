import os
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

def dump(path, label):
    tree = read_blk(open(path, 'rb').read())
    ms = tree.get('mission_settings') or {}
    mission = ms.get('mission')
    if isinstance(mission, dict):
        keys = sorted(mission.keys())
        print('%-28s type=%-16s campaign=%-14s name=%-24s level=%s restoreType=%s' % (
            label, mission.get('type'), mission.get('campaign'), mission.get('name'),
            mission.get('level'), mission.get('restoreType')))
        print('    mission keys: %s' % ','.join(keys[:16]))
    else:
        print('%-28s mission_settings.mission = %r' % (label, type(mission).__name__))
    print('    top keys: %s' % ','.join(sorted(tree.keys())[:12]))
    print('    has imports: %s  units: %d' % (bool(tree.get('imports')), len(tree.get('units') or [])))

print('=== previously SHOWN (18-batch) ===')
dump(r'D:\WT143\game\gameData\missions\airshow_malta.blk', 'airshow_malta')
dump(r'D:\WT143\game\gameData\missions\apex_test_mission.blk', 'apex_test')
dump(r'D:\WT143\game\gameData\missions\bridges\africa_seashore_bridges.blk', 'africa_bridges')

print('\n=== now HIDDEN (CTA official) ===')
dump(r'D:\WT143\game\UserMissions\korsun_gs.blk', 'korsun_gs')
dump(r'D:\WT143\game\UserMissions\berlin_afd.blk', 'berlin_afd')
dump(r'D:\WT143\game\UserMissions\ruhr_aerobatics_mission.blk', 'ruhr_aerobatics')
