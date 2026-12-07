import glob
import os
import re

logdir = r'D:\WT143\game\.game_logs'
files = sorted(glob.glob(os.path.join(logdir, '*')), key=os.path.getmtime)
print('log files:', len(files))
for f in files[-3:]:
    print('\n===', os.path.basename(f), os.path.getsize(f), 'bytes ===')
    data = open(f, 'rb').read()
    for enc in ('utf-8', 'mbcs', 'latin1'):
        try:
            text = data.decode(enc)
            break
        except Exception:
            continue
    lines = text.splitlines()
    # errors / mission / match related
    pat = re.compile(r'error|fail|mission|match|UserMissions|unavail|timeout|timed out', re.I)
    hits = [ln for ln in lines if pat.search(ln)]
    print('total lines:', len(lines), '| matched:', len(hits))
    for ln in hits[-40:]:
        print('  ', ln[:220])
