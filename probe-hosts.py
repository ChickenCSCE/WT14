import re
import struct

path = r'D:\WT143\game\aces.exe'
data = open(path, 'rb').read()
pe = struct.unpack_from('<I', data, 0x3c)[0]
nsec = struct.unpack_from('<H', data, pe + 6)[0]
optsz = struct.unpack_from('<H', data, pe + 20)[0]
sec = pe + 24 + optsz
sections = []
for i in range(nsec):
    o = sec + i * 40
    name = data[o:o + 8].rstrip(b'\0').decode()
    vsize, va, rsize, rptr = struct.unpack_from('<IIII', data, o + 8)
    sections.append((name, va, vsize, rptr, rsize))
print('sections:', [(n, hex(va), hex(rptr)) for n, va, _, rptr, _ in sections])

def rva_to_off(rva):
    for name, va, vsize, rptr, rsize in sections:
        if va <= rva < va + max(vsize, rsize):
            return rptr + (rva - va), name
    return None, None

hosts = [b'api.gaijinent.com', b'netscore.gaijinent.com', b'online.gaijinent.com',
         b'purch.gaijinent.com', b'client-stats.warthunder.com']

for host in hosts:
    prefix = b'https://' + host
    print('\n==', prefix.decode(), '==')
    for m in re.finditer(re.escape(prefix), data):
        off = m.start()
        # show 40 chars after prefix to see the path start
        tail = data[off:off + 60]
        printable = ''.join(chr(c) if 32 <= c < 127 else '.' for c in tail)
        print('  file_off 0x%X  tail=%s' % (off, printable))
