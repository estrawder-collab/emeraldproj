#!/usr/bin/env python3
"""Make (and check) a BPS patch of the Ashen Requiem ROM against a clean Pokemon Emerald (USA) ROM.

    python3 tools/ashen/make_bps.py CLEAN_EMERALD.gba pokeemerald.gba out.bps
    python3 tools/ashen/make_bps.py --apply CLEAN_EMERALD.gba patch.bps out.gba     (check a patch)

Players patch with any BPS tool (Floating IPS, Rom Patcher JS, UniPatcher on Android). The encoder is simple and
needs only numpy: SourceRead where the ROMs agree, TargetCopy for runs of one repeated byte, TargetRead for the
rest, and a CRC32 of source, target and patch as the format asks. The base must be the clean US Emerald ROM
(SHA-1 f3ae088181bf583e55daf962a92bb46f4f1d07b7); the script refuses anything else unless --any-base is given.
"""
import hashlib, sys, zlib
import numpy as np

EMERALD_SHA1 = 'f3ae088181bf583e55daf962a92bb46f4f1d07b7'
SOURCE_READ, TARGET_READ, SOURCE_COPY, TARGET_COPY = range(4)


def varint(n):
    out = bytearray()
    while True:
        x = n & 0x7F
        n >>= 7
        if n == 0:
            out.append(0x80 | x)
            return bytes(out)
        out.append(x)
        n -= 1


def read_varint(b, i):
    data, shift = 0, 1
    while True:
        x = b[i]; i += 1
        data += (x & 0x7F) * shift
        if x & 0x80:
            return data, i
        shift <<= 7
        data += shift


def runs(mask):
    """(start, end) of each run of True in a boolean array."""
    m = np.concatenate(([False], mask, [False])).astype(np.int8)
    d = np.diff(m)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def encode(src, tgt, min_same=4, min_fill=12):
    s = np.frombuffer(src, np.uint8)
    t = np.frombuffer(tgt, np.uint8)
    n = len(t)
    same = np.zeros(n, bool)
    k = min(len(s), n)
    same[:k] = s[:k] == t[:k]
    pos = 0
    def emit(kind, length):
        out.extend(varint(((length - 1) << 2) | kind))
    # TargetCopy offsets are relative to the previous TargetCopy's end, so keep them correct: we always copy from
    # outputOffset - 1, i.e. relative = (outputOffset - 1) - lastTargetCopyEnd.
    out = bytearray(b'BPS1' + varint(len(src)) + varint(len(tgt)) + varint(0))
    last_tc = 0
    def emit_tc(at, length):
        nonlocal last_tc
        emit(TARGET_COPY, length)
        rel = (at - 1) - last_tc
        out.extend(varint((abs(rel) << 1) | (1 if rel < 0 else 0)))
        last_tc = at - 1 + length
    def target_read2(a, b):
        seg = t[a:b]
        fills = []
        if len(seg) >= min_fill:
            eq = np.concatenate(([False], seg[1:] == seg[:-1]))
            fills = [(int(x) + a, int(y) + a) for x, y in runs(eq) if y - x >= min_fill]
        cur = a
        for x, y in fills:
            if x > cur:
                emit(TARGET_READ, x - cur); out.extend(tgt[cur:x])
            emit_tc(x, y - x)
            cur = y
        if b > cur:
            emit(TARGET_READ, b - cur); out.extend(tgt[cur:b])
    good = [(int(a), int(b)) for a, b in runs(same) if b - a >= min_same]
    for a, b in good:
        if a > pos:
            target_read2(pos, a)
        emit(SOURCE_READ, b - a)
        pos = b
    if pos < n:
        target_read2(pos, n)
    out.extend(zlib.crc32(src).to_bytes(4, 'little'))
    out.extend(zlib.crc32(tgt).to_bytes(4, 'little'))
    out.extend(zlib.crc32(bytes(out)).to_bytes(4, 'little'))
    return bytes(out)


def apply(src, patch):
    assert patch[:4] == b'BPS1'
    i = 4
    ss, i = read_varint(patch, i)
    ts, i = read_varint(patch, i)
    ms, i = read_varint(patch, i)
    i += ms
    assert ss == len(src), 'wrong base size'
    out = bytearray(ts)
    o = sc = tc = 0
    end = len(patch) - 12
    while i < end:
        d, i = read_varint(patch, i)
        kind, length = d & 3, (d >> 2) + 1
        if kind == SOURCE_READ:
            out[o:o + length] = src[o:o + length]; o += length
        elif kind == TARGET_READ:
            out[o:o + length] = patch[i:i + length]; i += length; o += length
        else:
            v, i = read_varint(patch, i)
            rel = -(v >> 1) if v & 1 else v >> 1
            if kind == SOURCE_COPY:
                sc += rel
                out[o:o + length] = src[sc:sc + length]; sc += length; o += length
            else:
                tc += rel
                for _ in range(length):
                    out[o] = out[tc]; o += 1; tc += 1
    assert zlib.crc32(src) == int.from_bytes(patch[-12:-8], 'little'), 'base CRC mismatch'
    assert zlib.crc32(bytes(out)) == int.from_bytes(patch[-8:-4], 'little'), 'result CRC mismatch'
    assert zlib.crc32(patch[:-4]) == int.from_bytes(patch[-4:], 'little'), 'patch CRC mismatch'
    return bytes(out)


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--apply' in sys.argv:
        src = open(a[0], 'rb').read()
        open(a[2], 'wb').write(apply(src, open(a[1], 'rb').read()))
        print('applied ->', a[2], hashlib.sha1(open(a[2], 'rb').read()).hexdigest())
        sys.exit()
    src, tgt = open(a[0], 'rb').read(), open(a[1], 'rb').read()
    sha = hashlib.sha1(src).hexdigest()
    if sha != EMERALD_SHA1 and '--any-base' not in sys.argv:
        sys.exit('base ROM SHA-1 %s is not the clean US Emerald ROM (%s)' % (sha, EMERALD_SHA1))
    p = encode(src, tgt)
    assert apply(src, p) == tgt, 'round trip failed'
    open(a[2], 'wb').write(p)
    print('wrote', a[2], len(p), 'bytes; round trip OK; target sha1', hashlib.sha1(tgt).hexdigest())
