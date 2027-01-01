"""fix_route_art.py: hand fixes of stray tree halves and leftover pieces on routes (re-runnable; run it after the
route generators, then gen_seam_tiles / gen_border_subst / gen_edge_extend).

Each entry: layout -> list of (x, y, metatile, collision). Found by the Jan 2027 art sweep (renders of every map).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from mapedit import Layout

G = 0x001      # General grass
FIX = {
    # Withered Walk's dead grove: the charred trees' half pieces at the grove's edges and a green leaf left over
    'LAYOUT_WITHERED_WALK': [(x, y, G, 0) for x, y in ((37, 11), (37, 12), (38, 11), (38, 12), (43, 11), (43, 12),
                                                       (44, 11), (36, 12), (42, 13), (42, 14), (43, 13), (43, 14),
                                                       (36, 15), (37, 15), (43, 15), (36, 16), (37, 16), (43, 16))],
    # Pylon Walk's east tree column: a lone tree top over the Skyway road, two trunks with no top above
    'LAYOUT_PYLON_WALK': [(48, 8, G, 0), (49, 8, G, 0), (48, 14, 0x1D6, 1), (49, 14, 0x1D7, 1)],
}
for lid, cells in FIX.items():
    L = Layout(lid)
    for x, y, m, c in cells:
        L.set(x, y, m, collision=c)
    L.save()
    print(lid, len(cells), 'cells')
