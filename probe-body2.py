import struct
import sys

sys.path.insert(0, r'D:\WT143\kit\WT143-LocalKit')
from wt143.formats import read_blk

path = r'D:\WT143\kit\WT143-LocalKit\.state\bodies\cln_train_aircraft-1796534763470.bin'
data = bytearray(open(path, 'rb').read())
size_field = struct.unpack_from('>I', data, 8)[0]
print('big-endian size field:', size_field, 'len-12 =', len(data) - 12)

patched = bytearray(data)
struct.pack_into('<I', patched, 8, len(data) - 12)
try:
    tree = read_blk(bytes(patched))
    print('parsed after fixing size field:', tree)
except Exception as exc:
    print('still failed:', exc)

# also try: maybe bytes 6..9 are a u32 BE size and 10.. is something else
print('bytes 4..24:', data[4:24].hex(' '))
