import json
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.session import be_fields  # noqa: E402

for name in ('cln_train_aircraft-1796535025630.bin', 'cln_train_aircraft-1796535031829.bin'):
    data = open(r'D:\WT143\kit\WT143-LocalKit\.state\bodies' + '\\' + name, 'rb').read()
    print(name, '->', be_fields(data))

state = r'D:\WT143\kit\WT143-LocalKit\.state'
profile = json.load(open(state + r'\profile.json', encoding='utf-8'))
crews = profile['crews']
print('\ncrews in profile:', len(crews))
for key, crew in crews.items():
    aircrafts = crew.get('aircrafts')
    current = ''
    if isinstance(aircrafts, list):
        current = next((a['current'] for a in aircrafts if 'current' in a), '')
    elif isinstance(aircrafts, dict):
        current = aircrafts.get('current', '')
    print('  %-4s country=%-10s current=%s' % (key, crew.get('country'), current))

catalog = json.load(open(state + r'\catalog.json', encoding='utf-8'))
for unit in ('ussr_su_100_1945',):
    print('\n', unit, '->', catalog.get(unit))
