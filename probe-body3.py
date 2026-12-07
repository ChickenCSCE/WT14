import struct

path = r'D:\WT143\kit\WT143-LocalKit\.state\bodies\cln_train_aircraft-1796534763470.bin'
data = open(path, 'rb').read()

assert data[:4] == b'\x00BBF'
version = struct.unpack_from('>H', data, 4)[0]
size = struct.unpack_from('>I', data, 8)[0]
print('version', version, 'size', size, 'len-12', len(data) - 12)

body = data[12:12 + size]
count, buckets = struct.unpack_from('>IH', body, 0)
print('count', count, 'buckets', buckets)

pos = 6
lengths = []
for bucket in range(buckets):
    n, = struct.unpack_from('>H', body, pos); pos += 2
    for index in range(n):
        ln, = struct.unpack_from('>H', body, pos); pos += 2
        lengths.append((bucket + index * 256, ln))
print('name lengths', lengths)

names = {}
for name_id, ln in lengths:
    names[name_id] = body[pos:pos + ln].decode('utf-8'); pos += ln
print('names', names)

pos = (pos + 3) & ~3
nstrings, = struct.unpack_from('>I', body, pos); pos += 4
print('strings', nstrings)
sizes = struct.unpack_from('>' + str(nstrings) + 'H', body, pos); pos += nstrings * 2
strings = []
for s in sizes:
    strings.append(body[pos:pos + s].decode('utf-8')); pos += s
print('string table', strings)

pos = (pos + 3) & ~3
flat, groups = struct.unpack_from('>HH', body, pos); pos += 4
print('flat', flat, 'groups', groups)
for _ in range(flat):
    header, = struct.unpack_from('>I', body, pos); pos += 4
    name = names[header & 0xffffff]
    tag = (header >> 24) & 127
    if tag == 1:
        v, = struct.unpack_from('>I', body, pos); pos += 4
        print('  ', name, '=', repr(strings[v]))
    elif tag == 2:
        v, = struct.unpack_from('>i', body, pos); pos += 4
        print('  ', name, '=', v)
    else:
        print('  ', name, 'tag', tag, 'unhandled')
print('remaining bytes', len(body) - pos)
