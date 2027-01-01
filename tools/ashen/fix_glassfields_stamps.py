"""fix_glassfields_stamps.py: tidy two stamps gen_glassfields.py copied from the old Route 111 layout (re-runnable;
run it after gen_glassfields.py / gen_desert_fix.py, then gen_border_subst).

SEALED RUINS (28,84): the old platform's corner rocks floated on the sand and its dune-edge pieces drew a faint
outline round the mound: plain sand now. OASIS (26-36,110-121): a rock column and broken rock tops round the pool
and a rock plinth under the survey station's corners: plain sand, so the pool sits in the sand with its own rim.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from mapedit import Layout

SAND = 0x251
L = Layout('LAYOUT_GLASSFIELDS')
def sand(x, y):
    _, _, e = L.get(x, y)
    L.set(x, y, SAND, collision=0, elevation=e)
# ruins
for x, y in ((28, 84), (34, 84), (28, 85), (29, 85), (33, 85), (34, 85), (28, 86), (34, 86), (28, 87), (34, 87),
             (28, 88), (34, 88)):
    sand(x, y)
for x in range(29, 34):
    sand(x, 84)
# oasis
for y in range(112, 121):
    sand(26, y)
    sand(31, y)
for x, y in ((28, 112), (29, 112), (32, 118), (32, 119), (36, 118), (36, 119), (31, 121)):
    sand(x, y)
L.save()
print('Glassfields stamps tidied')
