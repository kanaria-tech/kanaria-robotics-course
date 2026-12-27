"""A small serial protocol that notices damage. Lecture C1, part 2, C1.G16.

    0xAA | number | v (mm/s, 2 bytes) | w (mrad/s, 2 bytes) | CRC-16 (2 bytes)      8 bytes together

python part2_serial_frame.py      shows one frame, and what happens to damaged ones
"""
import random
import struct

START = 0xAA


def crc16(data):
    """CRC-16/MCRF4XX, the checksum that MAVLink uses too"""
    c = 0xFFFF
    for byte in data:
        c ^= byte
        for _ in range(8):
            c = (c >> 1) ^ (0x8408 if c & 1 else 0)
    return c


def pack(number, v, w):
    body = struct.pack('<Bhh', number & 255, round(1000 * v), round(1000 * w))
    return bytes([START]) + body + struct.pack('<H', crc16(body))


class Reader:
    """takes single bytes, gives back whole and undamaged commands"""

    def __init__(self):
        self.buffer = bytearray()

    def put(self, byte):
        self.buffer.append(byte)
        while self.buffer and self.buffer[0] != START:
            del self.buffer[0]                       # look for the next start byte
        if len(self.buffer) < 8:
            return None
        body, crc = bytes(self.buffer[1:6]), struct.unpack('<H', self.buffer[6:8])[0]
        if crc16(body) != crc:
            del self.buffer[0]                       # damaged, or a data byte that looked like a start: search on
            return None
        self.buffer.clear()
        number, v, w = struct.unpack('<Bhh', body)
        return number, v / 1000, w / 1000


if __name__ == '__main__':
    f = pack(7, 0.3, -0.5)
    print(f.hex(' '))
    r = random.Random(1)
    reader, good, wrong, untouched, sent, n = Reader(), 0, 0, 0, [], 20000
    for i in range(n):
        order = (i % 256, r.randrange(-1000, 1001) / 1000, r.randrange(-2000, 2001) / 1000)
        sent.append(order)
        f = bytearray(pack(*order))
        whole = bytes(f)
        if r.random() < 0.1:                         # one frame in ten gets a damaged byte
            f[r.randrange(8)] ^= r.randrange(1, 256)
        if r.random() < 0.05:                        # and sometimes a byte is missing
            del f[r.randrange(len(f))]
        untouched += f == whole
        for b in f:
            a = reader.put(b)
            if a:
                good += a in sent[-3:]                   # number and both speeds, compared with what was sent
                wrong += a not in sent[-3:]
    print(f'{n} frames sent, {untouched} of them undamaged, {good} commands accepted as sent, {wrong} wrong commands accepted')
