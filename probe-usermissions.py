import os
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk, vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())
results = []
for name, blob in files.items():
    if not name.startswith('gamedata/missions/') or not name.endswith('.blk'):
        continue
    try:
        tree = read_blk(blob)
    except Exception:
        continue
    ms = tree.get('mission_settings') or {}
    mission = ms.get('mission') or {}
    campaign = mission.get('campaign')
    mtype = mission.get('type')
    if campaign == 'UserMissions':
        results.append((name, mtype, mission.get('name'), mission.get('level'), len(blob)))
        print('%-72s type=%-14s name=%-40s level=%s size=%d' % (name, mtype, mission.get('name'), mission.get('level'), len(blob)))
print('\ntotal UserMissions-campaign missions:', len(results))
