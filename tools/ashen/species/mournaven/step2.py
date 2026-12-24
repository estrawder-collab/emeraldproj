"""The two frames of the front picture: the draft, and the crow straightened up with its ember flaring."""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crowlib import *

def front_frames():
    f1 = load_idx('crow_v2')
    # ---- frame 2: the crow straightens up and the ember flares ----
    f2 = copy.deepcopy(f1)
    # 1) ember flare (region of the chest ember only)
    X0, X1, Y0, Y1 = 22, 41, 30, 45
    up = {10: 11, 11: 12, 12: 13, 13: 14, 14: 15}
    ember = [[f1[y][x] >= 10 for x in range(64)] for y in range(64)]
    for y in range(Y0, Y1):
        for x in range(X0, X1):
            v = f1[y][x]
            if v in up:
                f2[y][x] = up[v]
            elif v >= 2 and v <= 7:
                near = any(ember[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if near:
                    f2[y][x] = 11 if v >= 5 else 10
    # 2) straighten up: everything above the legs moves up 2, the thighs stretch
    SPLIT = 48           # first row that stays (legs)
    g = [[0] * 64 for _ in range(64)]
    for y in range(64):
        if y >= SPLIT:
            g[y] = list(f2[y])
        elif y >= SPLIT - 2:
            # two new thigh rows: the old first leg row, legs only (x 29..47)
            g[y] = [f2[SPLIT][x] if 29 <= x <= 47 else 0 for x in range(64)]
        else:
            g[y] = list(f2[y + 2])
    # the strand tip of the right drape (x 49..53) lived on rows 43-48: keep it attached
    for y in range(SPLIT - 2, SPLIT + 1):
        for x in range(49, 54):
            g[y][x] = 0
    return f1, g

if __name__ == '__main__':
    f1, f2 = front_frames()
    print('f1', bbox(f1), 'f2', bbox(f2))
    preview([f1, f2], os.path.join(TMP, 'mournaven_front_frames.png'), scale=7)
