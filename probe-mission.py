import json
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk, vromfs

files, _ = vromfs(open(r'D:\WT143\game\mis.vromfs.bin', 'rb').read())
name = 'gamedata/missions/cta/arcade/gs/berlin_gs.blk'
blob = files[name]
print('bytes', len(blob))
try:
    tree = read_blk(blob)
except Exception as exc:
    print('read_blk failed:', exc)
    raise SystemExit(1)

print('top-level keys:', sorted(tree.keys()) if isinstance(tree, dict) else type(tree))
units = tree.get('units') or []
print('units entries:', len(units))
teams = {}
for unit in units[:400]:
    if isinstance(unit, dict):
        team = unit.get('team') or unit.get('player_team') or '?'
        teams[team] = teams.get(team, 0) + 1
print('team histogram:', teams)
if units:
    print('sample unit:', json.dumps(units[0], ensure_ascii=False)[:800])
print('mission_settings:', json.dumps(tree.get('mission_settings'), ensure_ascii=False)[:500])
print('level:', tree.get('level'), 'name:', tree.get('name'))
