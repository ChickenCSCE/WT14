import glob
import os
import re

logdir = r'D:\WT143\game\.game_logs'
files = sorted(glob.glob(os.path.join(logdir, '*')), key=os.path.getmtime)
f = files[-1]
print('file:', os.path.basename(f), os.path.getsize(f))
data = open(f, 'rb').read()
print('first bytes:', data[:80])

if data[:2] in (b'\xff\xfe', b'\xfe\xff'):
    text = data.decode('utf-16')
elif data[:3] == b'\xef\xbb\xbf':
    text = data.decode('utf-8-sig')
else:
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        text = data.decode('mbcs', 'replace')

lines = text.splitlines()
print('lines:', len(lines))
print('--- first 5 ---')
for ln in lines[:5]:
    print(' ', ln[:200])

pat = re.compile(r'error|fail|mission|match|UserMissions|unavail|timeout|timed out|eula|char', re.I)
hits = [ln for ln in lines if pat.search(ln)]
print('--- matched', len(hits), '---')
for ln in hits[-50:]:
    print(' ', ln[:240])
