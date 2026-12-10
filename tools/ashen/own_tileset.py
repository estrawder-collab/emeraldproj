"""Give a map its own layout + its own copy of its secondary tileset, so its art can change without touching other maps.

    from own_tileset import ensure_own_tileset
    layout_id, tileset_label = ensure_own_tileset('Glassfields')

Idempotent. Creates data/tilesets/secondary/<map_snake>/ (copy), data/layouts/<Map>/ (copy of the blocks, if the map
was on a shared/vanilla layout), registers gTileset_<Map> in src/data/tilesets/{graphics,metatiles,headers}.h and
include/tilesets.h (same animation callback as the original), adds it to field_door.c's sAshenTilesetCopies (so door
animations still match), and points the map at the new layout.
"""
import json, os, re, shutil

def snake(name):
    return re.sub(r'(?<!^)([A-Z])', r'_\1', name).lower()


def _tileset_dir(label):
    name = label.replace('gTileset_', '')
    for kind in ('secondary', 'primary'):
        d = os.path.join('data/tilesets', kind, snake(name))
        if os.path.isdir(d):
            return d
    raise SystemExit('no dir for ' + label)


def callback_of(label):
    h = open('src/data/tilesets/headers.h').read()
    m = re.search(r'const struct Tileset %s =\s*\{(.*?)\};' % re.escape(label), h, re.S)
    cb = re.search(r'\.callback = (\w+)', m.group(1)).group(1)
    return cb


def ensure_own_tileset(map_name):
    mj_path = f'data/maps/{map_name}/map.json'
    mj = json.load(open(mj_path))
    lj = json.load(open('data/layouts/layouts.json'))
    lay = {l['id']: l for l in lj['layouts'] if 'id' in l}
    label = 'gTileset_' + map_name
    layout_id = 'LAYOUT_' + snake(map_name).upper()
    cur = lay[mj['layout']]
    if cur['secondary_tileset'] == label:
        return mj['layout'], label

    src_label = cur['secondary_tileset']
    src_dir = _tileset_dir(src_label)
    dst_dir = os.path.join('data/tilesets/secondary', snake(map_name))
    if not os.path.isdir(dst_dir):
        os.makedirs(os.path.join(dst_dir, 'palettes'))
        for f in ('tiles.png', 'metatiles.bin', 'metatile_attributes.bin'):
            shutil.copy(os.path.join(src_dir, f), os.path.join(dst_dir, f))
        for f in os.listdir(os.path.join(src_dir, 'palettes')):
            if f.endswith('.pal'):
                shutil.copy(os.path.join(src_dir, 'palettes', f), os.path.join(dst_dir, 'palettes', f))

    # layout copy (new id) unless the map already has its own layout dir under its name
    if layout_id not in lay:
        ldir = os.path.join('data/layouts', map_name)
        os.makedirs(ldir, exist_ok=True)
        shutil.copy(cur['blockdata_filepath'], os.path.join(ldir, 'map.bin'))
        shutil.copy(cur['border_filepath'], os.path.join(ldir, 'border.bin'))
        lj['layouts'].append({'id': layout_id, 'name': map_name + '_Layout', 'width': cur['width'],
                              'height': cur['height'], 'primary_tileset': cur['primary_tileset'],
                              'secondary_tileset': label, 'border_filepath': os.path.join(ldir, 'border.bin'),
                              'blockdata_filepath': os.path.join(ldir, 'map.bin'), 'layout_version': 'emerald'})
    else:
        for l in lj['layouts']:
            if l.get('id') == layout_id:
                l['secondary_tileset'] = label
    open('data/layouts/layouts.json', 'w').write(json.dumps(lj, indent=2) + '\n')
    mj['layout'] = layout_id
    open(mj_path, 'w').write(json.dumps(mj, indent=2) + '\n')

    # C registration
    cb = callback_of(src_label)
    sym = map_name
    rel = dst_dir
    g = open('src/data/tilesets/graphics.h').read()
    if 'gTilesetTiles_%s[]' % sym not in g:
        pals = ''.join('    INCGFX_U16("%s/palettes/%02d.pal", ".gbapal"),\n' % (rel, i) for i in range(16))
        g += ('\n// Ashen Requiem: %s\'s own copy of %s (tools/ashen/own_tileset.py)\n'
              'const u32 gTilesetTiles_%s[] = INCGFX_U32("%s/tiles.png", ".4bpp.fastSmol", "-num_tiles 512 -Wnum_tiles");\n\n'
              'const u16 gTilesetPalettes_%s[][16] =\n{\n%s};\n') % (map_name, src_label, sym, rel, sym, pals)
        open('src/data/tilesets/graphics.h', 'w').write(g)
    mt = open('src/data/tilesets/metatiles.h').read()
    if 'gMetatiles_%s[]' % sym not in mt:
        mt += ('const u16 gMetatiles_%s[] = INCBIN_U16("%s/metatiles.bin");\n'
               'const u16 gMetatileAttributes_%s[] = INCBIN_U16("%s/metatile_attributes.bin");\n') % (sym, rel, sym, rel)
        open('src/data/tilesets/metatiles.h', 'w').write(mt)
    hd = open('src/data/tilesets/headers.h').read()
    if 'const struct Tileset %s =' % label not in hd:
        hd += ('\nconst struct Tileset %s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = TRUE,\n'
               '    .tiles = gTilesetTiles_%s,\n    .palettes = gTilesetPalettes_%s,\n    .metatiles = gMetatiles_%s,\n'
               '    .metatileAttributes = gMetatileAttributes_%s,\n    .callback = %s, // copy of %s\n};\n') % (
            label, sym, sym, sym, sym, cb, src_label)
        open('src/data/tilesets/headers.h', 'w').write(hd)
    fd = open('src/field_door.c').read()
    line = '    {&%s, &%s},\n' % (label, src_label)
    if line not in fd:
        fd = fd.replace('    // ASHEN_TILESET_COPIES', line + '    // ASHEN_TILESET_COPIES', 1)
        open('src/field_door.c', 'w').write(fd)
    th = open('include/tilesets.h').read()
    if 'extern const struct Tileset %s;' % label not in th:
        th = th.replace('extern const struct Tileset gTileset_Rustline;\n',
                        'extern const struct Tileset gTileset_Rustline;\nextern const struct Tileset %s;\n' % label, 1)
        open('include/tilesets.h', 'w').write(th)
    return layout_id, label


if __name__ == '__main__':
    import sys
    for m in sys.argv[1:]:
        print(m, ensure_own_tileset(m))
