"""Convert a transparent PNG to an OS/2 icon (bitmap array of 24-bit 'CI' icons).

OS/2 icons have no alpha channel: a pixel is either transparent or opaque, so
alpha is cut at 50%.

With a third argument it also writes the icon as a compiled resource file
(RT_POINTER 1), ready for "rc file.res program.exe".

usage: python png2ico.py dooble.png dooble.ico [dooble.res]
"""
import struct
import sys

from PIL import Image

SIZES = (64, 40, 32, 20, 16)


def stride(width, bits):
    return (width * bits + 31) // 32 * 4


def file_header(width, height, bits, data_offset, size):
    # 'CI' file header + BITMAPINFOHEADER (12 byte form)
    return struct.pack('<2sIhhIIHHHH', b'CI', 26, size // 2, size // 2,
                       data_offset, 12, width, height, 1, bits)


def bitmaps(source, size):
    """Return (mask bytes, colour bytes), rows bottom-up."""
    image = source.resize((size, size), Image.LANCZOS)
    xor_rows, and_rows, colour = [], [], bytearray()
    for y in range(size - 1, -1, -1):
        and_row = bytearray(stride(size, 1))
        line = bytearray()
        for x in range(size):
            r, g, b, a = image.getpixel((x, y))
            if a < 128:
                and_row[x // 8] |= 0x80 >> (x % 8)
                line += b'\0\0\0'
            else:
                line += bytes((b, g, r))
        colour += line + bytes(stride(size, 24) - len(line))
        xor_rows.append(bytes(stride(size, 1)))
        and_rows.append(bytes(and_row))
    # in file order the XOR mask comes first, then the AND mask
    return b''.join(xor_rows) + b''.join(and_rows), bytes(colour)


def main(png, ico, res=None):
    source = Image.open(png).convert('RGBA')
    images = [(size,) + bitmaps(source, size) for size in SIZES]
    # one entry: array header 14, mono header 26, its palette 6, colour header 26
    entry = 14 + 26 + 6 + 26
    data_offset = entry * len(images)
    headers, data = b'', b''
    for index, (size, mask, colour) in enumerate(images):
        following = entry * (index + 1) if index + 1 < len(images) else 0
        headers += struct.pack('<2sIIHH', b'BA', 40, following, 0, 0)
        headers += file_header(size, size * 2, 1, data_offset + len(data), size)
        headers += b'\0\0\0\xff\xff\xff'
        data += mask
        headers += file_header(size, size, 24, data_offset + len(data), size)
        data += colour
    with open(ico, 'wb') as out:
        out.write(headers + data)
    if res:
        icon = headers + data
        # FF type=1 (pointer), FF id=1, memory flags, length
        with open(res, 'wb') as out:
            out.write(struct.pack('<BHBHHI', 0xFF, 1, 0xFF, 1, 0x0030,
                                  len(icon)) + icon)


if __name__ == '__main__':
    main(*sys.argv[1:])
