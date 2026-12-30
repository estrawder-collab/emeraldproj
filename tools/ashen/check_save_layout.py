#!/usr/bin/env python3
"""Ashen Requiem: compare every saved field of this source tree with the Build 46 reference.

    python3 tools/ashen/check_save_layout.py            check (run from the repo root, after a build)
    python3 tools/ashen/check_save_layout.py --dump F [--label "Build 47"]   write this tree's field list to F

Players' saves are read straight into SaveBlock1/2/3 and the PC boxes, so a field that moves, changes size or changes
type breaks every existing save. This asks the compiler itself (debug info of a tiny file that includes global.h) where
each field is and compares it with tools/ashen/save_layout_reference.txt (the last released build). Allowed: turning
bytes the reference marks as free (filler / padding / unused) into real fields, renaming a field, adding fields after
the end of a block. After a RELEASE that added saved fields, and only if this check passes, write a new reference
(--dump tools/ashen/save_layout_reference.txt --label "Build NN") so the new fields are pinned too.
Needs: pip install pyelftools; the generated headers (run make once). Rules: docs/ashen_requiem/save_layout.md."""
import sys, os, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, 'save_layout_reference.txt')
SRC = '''#include "global.h"
#include "save.h"
#include "pokemon_storage_system.h"
struct SaveBlock1 gProbe1;
struct SaveBlock2 gProbe2;
struct SaveBlock3 gProbe3;
struct PokemonStorage gProbe4;
'''
FLAGS = ['-Wno-trigraphs', '-DMODERN=1', '-DTESTING=0', '-DEMERALD', '-std=gnu17', '-mthumb', '-mthumb-interwork', '-O2', '-mabi=apcs-gnu',
         '-mtune=arm7tdmi', '-march=armv4t']

def dump(tree, extra_inc=()):
    """-> list of lines: 'OFFSET path size N [bit b width w]  type' for every saved field, recursively."""
    from elftools.elf.elffile import ELFFile
    with tempfile.TemporaryDirectory() as tmp:
        c = os.path.join(tmp, 'probe.c'); o = os.path.join(tmp, 'probe.o')
        open(c, 'w').write(SRC)
        inc = ['-iquote', 'include', '-I', 'tools/agbcc/include']
        for e in extra_inc: inc += ['-iquote', e]
        r = subprocess.run(['arm-none-eabi-gcc', '-g', '-c', '-o', o] + inc + FLAGS + [c], cwd=tree, capture_output=True, text=True)
        if r.returncode: sys.exit('could not compile the probe (run make once so the generated headers exist):\n' + r.stderr[:1500])
        f = open(o, 'rb'); dw = ELFFile(f).get_dwarf_info()
        cu = next(dw.iter_CUs()); dies = {d.offset: d for d in cu.iter_DIEs()}
        def ref(d):
            if 'DW_AT_type' not in d.attributes: return None
            at = d.attributes['DW_AT_type']
            return dies[at.value + (0 if at.form == 'DW_FORM_ref_addr' else cu.cu_offset)]
        def name(d): return d.attributes['DW_AT_name'].value.decode() if 'DW_AT_name' in d.attributes else ''
        def strip(d):
            while d is not None and d.tag in ('DW_TAG_typedef', 'DW_TAG_const_type', 'DW_TAG_volatile_type'): d = ref(d)
            return d
        def dims(d): return [(c.attributes['DW_AT_upper_bound'].value + 1) if 'DW_AT_upper_bound' in c.attributes else 0 for c in d.iter_children() if c.tag == 'DW_TAG_subrange_type']
        def size(d):
            d = strip(d)
            if d is None: return 0
            if d.tag == 'DW_TAG_array_type':
                n = 1
                for x in dims(d): n *= x
                return n * size(ref(d))
            if d.tag == 'DW_TAG_pointer_type': return 4
            return d.attributes['DW_AT_byte_size'].value if 'DW_AT_byte_size' in d.attributes else 0
        def tname(d):
            if d is None: return 'void'
            if d.tag == 'DW_TAG_typedef': return name(d)
            if d.tag in ('DW_TAG_const_type', 'DW_TAG_volatile_type'): return tname(ref(d))
            if d.tag == 'DW_TAG_array_type': return tname(ref(d)) + ''.join('[%d]' % x for x in dims(d))
            if d.tag == 'DW_TAG_pointer_type': return tname(ref(d)) + '*'
            k = {'DW_TAG_structure_type': 'struct ', 'DW_TAG_union_type': 'union ', 'DW_TAG_enumeration_type': 'enum '}.get(d.tag, '')
            return k + (name(d) or '<anon>')
        lines = []
        def walk(d, base, path):
            d = strip(d)
            if d is None: return
            if d.tag == 'DW_TAG_array_type':
                el = strip(ref(d))
                if el is not None and el.tag in ('DW_TAG_structure_type', 'DW_TAG_union_type'): walk(el, base, path + '[]')   # element 0 stands for all
                return
            if d.tag not in ('DW_TAG_structure_type', 'DW_TAG_union_type'): return
            for m in d.iter_children():
                if m.tag != 'DW_TAG_member': continue
                t = ref(m); off = m.attributes['DW_AT_data_member_location'].value if 'DW_AT_data_member_location' in m.attributes else 0
                bits = ''
                if 'DW_AT_bit_size' in m.attributes:
                    bo = m.attributes['DW_AT_data_bit_offset'].value; off = bo // 8; bits = ' bit %d width %d' % (bo % 8, m.attributes['DW_AT_bit_size'].value)
                p = path + '.' + (name(m) or '<anon>')
                lines.append('%06X %s size %d%s  %s' % (base + off, p, size(t), bits, tname(t)))
                walk(t, base + off, p)
        for vn in ('gProbe1', 'gProbe2', 'gProbe3', 'gProbe4'):
            v = next(d for d in dies.values() if d.tag == 'DW_TAG_variable' and name(d) == vn and 'DW_AT_type' in d.attributes)
            t = strip(ref(v)); lines.append('====== %s size %d' % (tname(t), size(t))); walk(t, 0, tname(t).split()[-1])
        f.close()
    return lines

def parse(lines):
    blocks = {}; cur = None
    for l in lines:
        l = l.rstrip('\n')
        if l.startswith('#'): continue
        if l.startswith('======'):
            cur = l.split()[2]; blocks[cur] = {'size': int(l.split()[-1]), 'fields': []}; continue
        if not l.strip(): continue
        g = re.match(r'([0-9A-F]{6}) (\S+)\s+size\s+(\d+)( bit \d+ width \d+)?  (.*)$', l)
        blocks[cur]['fields'].append((int(g.group(1), 16), g.group(2), int(g.group(3)), (g.group(4) or '').strip(), g.group(5)))
    return blocks
FREE = re.compile(r'filler|padding|unused', re.I)

def compare(ref, cur):
    """-> (errors, notes)"""
    err, note = [], []
    for b, rb in ref.items():
        if b not in cur: err.append('%s is gone' % b); continue
        cb = cur[b]
        if cb['size'] < rb['size']: err.append('%s shrank: %d -> %d bytes' % (b, rb['size'], cb['size']))
        elif cb['size'] > rb['size']: note.append('%s grew at its end: %d -> %d bytes (older saves read the new bytes as zero)' % (b, rb['size'], cb['size']))
        at = {}
        for f in cb['fields']: at.setdefault((f[0], f[3], f[2]), []).append(f)
        refpaths = {f[1] for f in rb['fields']}
        for off, path, size, bits, typ in rb['fields']:
            leaf = path.rsplit('.', 1)[-1]
            hits = at.get((off, bits, size), [])
            same = [h for h in hits if h[4] == typ]
            if same:
                if not any(h[1] == path for h in same):
                    # a new name is harmless; the name of ANOTHER saved field means two fields were swapped or moved
                    if same[0][1] in refpaths: err.append('%s: %s (0x%X) is now where %s was: swapped or moved' % (b, same[0][1], off, path))
                    else: note.append('%s: renamed, %s -> %s' % (b, path, same[0][1]))
                continue
            if any(FREE.search(part) for part in path.split('.')[1:]):
                new = [f for f in cb['fields'] if off <= f[0] < off + size and not (f[0] == off and f[2] > size)]
                note.append('%s: free bytes 0x%X-0x%X (%s) now hold: %s' % (b, off, off + size - 1, leaf, ', '.join('%s (%d)' % (f[1].rsplit('.', 1)[-1], f[2]) for f in new) or 'nothing named'))
                continue
            if hits and (typ.startswith('enum ') or hits[0][4].startswith('enum ')):
                # same offset, size and bits, only the C type's name (u8 -> enum MoveSlot in expansion 1.18): the bytes read the same
                note.append('%s: %s same bits, type %s -> %s' % (b, path, typ, hits[0][4])); continue
            if hits: err.append('%s: %s changed type: %s -> %s' % (b, path, typ, hits[0][4]))
            else:
                moved = [f for f in cb['fields'] if f[1] == path]
                err.append('%s: %s (0x%X, %d bytes%s) %s' % (b, path, off, size, ', ' + bits if bits else '',
                           'is now at 0x%X, %d bytes%s' % (moved[0][0], moved[0][2], ', ' + moved[0][3] if moved[0][3] else '') if moved else 'is gone'))
    return err, note

if __name__ == '__main__':
    args = sys.argv[1:]
    tree = os.getcwd(); extra = []
    while '--inc' in args: i = args.index('--inc'); extra.append(args[i + 1]); del args[i:i + 2]
    if '--tree' in args: i = args.index('--tree'); tree = args[i + 1]; del args[i:i + 2]
    lines = dump(tree, extra)
    label = 'unlabelled'
    if '--label' in args: i = args.index('--label'); label = args[i + 1]; del args[i:i + 2]
    if args[:1] == ['--dump']:
        head = ['# Ashen Requiem save layout reference: ' + label, '# offset (hex), field, size in bytes, bit position for bitfields, type. Written by tools/ashen/check_save_layout.py --dump']
        open(args[1], 'w').write('\n'.join(head + lines) + '\n'); print('wrote', args[1], '(%d fields)' % (len(lines) - 4)); sys.exit(0)
    reflines = open(REF).read().split('\n'); ref = parse(reflines); cur = parse(lines)
    what = reflines[0][2:].split(': ', 1)[-1] if reflines[0].startswith('#') else 'the reference'
    err, note = compare(ref, cur)
    n = sum(len(b['fields']) for b in ref.values())
    for x in note: print('note :', x)
    for x in err: print('ERROR:', x)
    if err:
        print('\n%d saved field(s) moved or changed compared with %s: existing saves would break. See docs/ashen_requiem/save_layout.md.' % (len(err), what)); sys.exit(1)
    print('OK: all %d saved fields are where %s has them (%s).' % (n, what, ', '.join('%s %d bytes' % (k, v['size']) for k, v in cur.items())))
