"""Small helpers shared by gen_edge_extend.py: read a file as it was in the vanilla base commit, and split a layout's
block data into a grid of (metatile, collision, elevation)."""
import struct, subprocess

BASE = '9c2c090d'


def git_blob(path, rev=BASE):
    """The file's bytes at `rev` (the vanilla base), or b'' if it didn't exist there."""
    r = subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True)
    return r.stdout if r.returncode == 0 else b''


def grid(blob, W, H):
    """grid[y][x] = (metatile id, collision, elevation) for a map.bin blob."""
    a = struct.unpack('<%dH' % (W * H), blob[:W * H * 2])
    return [[(v & 0x3FF, (v >> 10) & 3, v >> 12) for v in a[y * W:(y + 1) * W]] for y in range(H)]
