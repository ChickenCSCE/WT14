import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

def show(path, label):
    tree = read_blk(open(path, 'rb').read())
    ms = tree.get('mission_settings') or {}
    m = ms.get('mission')
    if isinstance(m, dict):
        print('%-24s type=%-12s missionType=%-16s name=%-22s level=%s' % (
            label, m.get('type'), m.get('missionType'), m.get('name'), m.get('level')))
    else:
        print('%-24s mission = %r' % (label, m))

print('--- shown before (pacific set) ---')
show(r'D:\WT143\game\gameData\missions\airshow_malta.blk', 'airshow_malta')
show(r'D:\WT143\game\gameData\missions\apex_test_mission.blk', 'apex_test')
show(r'D:\WT143\game\gameData\missions\bridges\berlin_bridges.blk', 'berlin_bridges')

print('--- hidden (CTA, now self-contained) ---')
show(r'D:\WT143\game\UserMissions\korsun_gs.blk', 'korsun_gs')
show(r'D:\WT143\game\UserMissions\berlin_afd.blk', 'berlin_afd')
