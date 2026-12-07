import struct
import sys
import zlib

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

path = r'D:\WT143\kit\WT143-LocalKit\.state\bodies\cln_train_aircraft-1796534763470.bin'
data = open(path, 'rb').read()
print('len', len(data))
print('magic', data[:4], 'ver', struct.unpack_from('<H', data, 4)[0])
print('u16@6', hex(struct.unpack_from('<H', data, 6)[0]))
print('u32@8', hex(struct.unpack_from('<I', data, 8)[0]))
print('u32@12', hex(struct.unpack_from('<I', data, 12)[0]))
print('u32@16', hex(struct.unpack_from('<I', data, 16)[0]))

for start in (8, 10, 12, 16, 20):
    for wbits in (zlib.MAX_WBITS, -zlib.MAX_WBITS):
        try:
            out = zlib.decompressobj(wbits).decompress(data[start:])
        except Exception as exc:
            continue
        if out[:4] == b'\x00BBF':
            print('inflated at', start, 'wbits', wbits, '->', len(out), 'bytes, BBF2')
            try:
                tree = read_blk(out)
                print('parsed:', tree)
            except Exception as exc:
                print('  read_blk failed:', exc)
            break
