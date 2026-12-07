import json
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

for name in ('ruhr_gs', 'sicily_gs', 'ruhr_aerobatics_mission'):
    tree = read_blk(open(r'D:\WT143\game\UserMissions' + '\\' + name + '.blk', 'rb').read())
    print('===', name)
    print(json.dumps(tree.get('imports'), ensure_ascii=False)[:800])
