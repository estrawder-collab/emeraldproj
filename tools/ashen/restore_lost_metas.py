#!/usr/bin/env python3
"""Ashen Requiem: put back metatiles that a layout shows but that are blank (all-zero entries) in its secondary tileset,
from an older commit (round 17: gen_seam_tiles reused the slots of window metatiles gen_window_lights had swapped out).
Tiles whose pixels changed since then are re-added (reusing any identical tile, else a free slot).
Usage: restore_lost_metas.py REV [SECONDARY ...]"""
import io, json, struct, subprocess, sys
sys.path.insert(0, 'tools/ashen')
from PIL import Image
from mapedit import Layout
from tsedit import TilesetEditor

def blob(rev, path):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, check=True).stdout

def main():
    rev = sys.argv[1]
    only = set(sys.argv[2:])
    lj = json.load(open('data/layouts/layouts.json'))['layouts']
    mg = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    lids = {json.load(open('data/maps/%s/map.json' % m))['layout'] for m in mg}
    bysec = {}
    for l in lj:
        if l.get('id') in lids:
            bysec.setdefault(l['secondary_tileset'], []).append(l)
    for sec, ls in sorted(bysec.items()):
        if only and sec not in only:
            continue
        ed = TilesetEditor(ls[0]['primary_tileset'], sec)
        used = set()
        for l in ls:
            used.update(v & 0x3FF for v in Layout(l['id']).a if (v & 0x3FF) >= 512)
        lost = [m for m in sorted(used) if not any(ed.smeta[m - 512])]
        if not lost:
            continue
        d = ed.sdir if hasattr(ed, 'sdir') else None
        tdir = [x for x in ['data/tilesets/secondary/' + sec[len('gTileset_'):].lower()] ][0]
        import re
        tdir = 'data/tilesets/secondary/' + re.sub(r'(?<!^)([A-Z])', r'_\1', sec[len('gTileset_'):]).lower()
        old_m = blob(rev, tdir + '/metatiles.bin')
        old_a = blob(rev, tdir + '/metatile_attributes.bin')
        old_t = Image.open(io.BytesIO(blob(rev, tdir + '/tiles.png')))
        op = old_t.load()
        tw = old_t.size[0] // 8
        for m in lost:
            i = m - 512
            ent = list(struct.unpack('<8H', old_m[i * 16:i * 16 + 16]))
            attr = struct.unpack('<H', old_a[i * 2:i * 2 + 2])[0]
            new = []
            for e in ent:
                t = e & 0x3FF
                if t < 512:
                    new.append(e)
                    continue
                t -= 512
                hf, vf, pal = (e >> 10) & 1, (e >> 11) & 1, e >> 12
                pix = [[op[(t % tw) * 8 + x, (t // tw) * 8 + y] & 15 for x in range(8)] for y in range(8)]
                if hf: pix = [r[::-1] for r in pix]
                if vf: pix = pix[::-1]
                new.append(ed.put_tile(pal, pix))
            ed.smeta[i] = new
            ed.sattr[i] = attr
            print('%s %s restored' % (sec, hex(m)))
        ed.save()

if __name__ == '__main__':
    main()
