import re

d = open(r'D:\WT143\game\aces.exe', 'rb').read()
i = d.find(b'minUserMissionsToShowBtn')
print('offset 0x%X' % i)
ctx = d[max(0, i - 300):i + 200]
print(repr(ctx))

# look for similar setting names that hint at the config section
for name in (b'userMissions', b'UserMission', b'minUserMissions'):
    idxs = [m.start() for m in re.finditer(re.escape(name), d)]
    print(name, '->', [hex(x) for x in idxs[:6]])

print('\n--- config.blk ---')
print(open(r'D:\WT143\game\config.blk', 'r', encoding='utf-8', errors='replace').read())
