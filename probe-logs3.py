import glob
import os
import re
import zlib

logdir = r'D:\WT143\game\.game_logs'
f = sorted(glob.glob(os.path.join(logdir, '*')), key=os.path.getmtime)[-1]
data = open(f, 'rb').read()
print('file:', os.path.basename(f), len(data), 'bytes')

# try zlib streams at every 0x78 marker
found = 0
texts = []
for m in re.finditer(b'\x78[\x01\x5e\x9c\xda]', data):
    pos = m.start()
    try:
        out = zlib.decompressobj().decompress(data[pos:pos + 0x20000])
    except Exception:
        continue
    if len(out) > 40:
        texts.append(out)
        found += 1
        if found >= 400:
            break
print('inflated streams:', len(texts))
blob = b'\n'.join(texts)
try:
    text = blob.decode('utf-8', 'replace')
except Exception:
    text = blob.decode('mbcs', 'replace')
lines = text.splitlines()
print('lines:', len(lines))
pat = re.compile(r'error|fail|mission|match|UserMissions|unavail|timeout', re.I)
hits = [ln for ln in lines if pat.search(ln)]
print('--- matched', len(hits), '---')
for ln in hits[-60:]:
    print(' ', ln.strip()[:240])
