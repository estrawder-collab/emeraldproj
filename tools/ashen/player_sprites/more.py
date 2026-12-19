# Ashen Requiem male player: bikes, surfing, diving, fishing, field move, watering, decorating.
# Same slots as ow.py. Every frame is composed from the standing frames in ow.py plus props drawn here.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ow
D, U, L = ow.DOWN, ow.UP, ow.LEFT

def canvas(w=32): return [['.'] * w for _ in range(32)]
def put(c, x, y, ch):
    if 0 <= y < 32 and 0 <= x < len(c[0]): c[y][x] = ch
def paste(c, frame, dx, dy=0, r0=0, r1=32):
    for y in range(r0, r1):
        for x, ch in enumerate(frame[y]):
            if ch != '.': put(c, x + dx, y + dy, ch)
def rows(c, y0, dx, lines):
    for i, s in enumerate(lines):
        for x, ch in enumerate(s):
            if ch == ' ': continue
            put(c, x + dx, y0 + i, ch)
def line(c, x0, y0, x1, y1, ch):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1): put(c, round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), ch)
def outlined(c, ch='8'):
    h, w = 32, len(c[0]); o = [r[:] for r in c]
    for y in range(h):
        for x in range(w):
            if c[y][x] == '.' and any(0 <= y + b < h and 0 <= x + a < w and c[y + b][x + a] != '.' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): o[y][x] = ch
    return o
def merge(base, top):
    for y in range(32):
        for x in range(len(base[0])):
            if top[y][x] != '.': base[y][x] = top[y][x]
    return base
def S(c): return [''.join(r) for r in c]
def edit(frame, changes):       # frame: 16x32 strings; changes: {row: string with ' ' = keep}
    f = [list(r) for r in frame]
    for y, s in changes.items():
        for x, ch in enumerate(s):
            if ch != ' ': f[y][x] = ch
    return [''.join(r) for r in f]

# ---------------------------------------------------------------- bikes
WHEEL = ["   888   ", " 88   88 ", " 8     8 ", "8       8", "8       8", "8       8", " 8     8 ", " 88   88 ", "   888   "]
def wheel(c, x, y, spin):
    rows(c, y, x, WHEEL); put(c, x + 4, y + 4, '5')
    for a, b in (((4, 2), (4, 6), (2, 4), (6, 4)) if spin else ((2, 2), (6, 6), (6, 2), (2, 6))): put(c, x + a, y + b, '5')
def bike_side(col, front, rear, rider, legs, spin):
    """front/rear: wheel top-left corners (9x9 wheels); rider: (dx, dy) of the LEFT frame; legs 0 stand, 1/2 pedalling."""
    c = canvas(); fx, fy = front; rx, ry = rear; dx, dy = rider
    fh, rh = (fx + 4, fy + 4), (rx + 4, ry + 4)
    seat = (dx + 10, dy + 25); head = (fh[0] + 3 + (ry - fy) // 3, min(fh[1], rh[1]) - 5 + (fy - ry) // 2)
    crank = ((fh[0] + rh[0]) // 2 + 1, (fh[1] + rh[1]) // 2 + 1)
    for p, q in ((rh, seat), (rh, crank), (seat, crank), (seat, head), (crank, head), (head, fh)): line(c, *p, *q, col)
    wheel(c, fx, fy, spin); wheel(c, rx, ry, spin)
    grip = (head[0] - 1, head[1] - 2); line(c, head[0], head[1], grip[0], grip[1], '8'); put(c, grip[0] - 1, grip[1], '8')
    paste(c, L, dx, dy, 9, 26)
    rows(c, dy + 26, dx + 5, ["88888888"])                                  # coat hem over the saddle
    line(c, dx + 6, dy + 23, grip[0] + 2, grip[1] + 1, '6'); line(c, dx + 6, dy + 24, grip[0] + 2, grip[1] + 2, '8')
    put(c, grip[0] + 1, grip[1], '2'); put(c, grip[0] + 1, grip[1] - 1, '8')
    px_, py_ = crank[0] + (0, -2, 1)[legs], crank[1] + (1, -1, 2)[legs]     # pedal
    line(c, dx + 8, dy + 26, px_, py_ - 1, '7'); line(c, dx + 9, dy + 26, px_ + 1, py_ - 1, '7')
    put(c, px_ - 1, py_, '4'); put(c, px_, py_, '4'); put(c, px_ + 1, py_, '4'); put(c, px_ - 2, py_, '8'); put(c, px_ + 2, py_, '8')
    return S(c)
def bike_front(col, base, legs, dy=0, wheel_up=0, back=False):
    c = canvas(16); dy -= 1
    paste(c, base, 0, dy, 9, 26)
    if back: rows(c, 26 + dy, 0, [" 88888888888888 "])
    else: rows(c, 25 + dy, 0, ["8229999999999228"]); rows(c, 26 + dy, 0, ["8888 8    8 8888"])
    wy = 26 + dy - wheel_up
    rows(c, wy, 6, ["8%s%s8" % (('b', 'b') if back else (col, col)), "f55f", "f55f", "f55f", "f55f", " ff "])
    for side, x in ((0, 1), (1, 11)):
        low = (legs == 1 and side == 0) or (legs == 2 and side == 1); high = legs and not low
        top = 26 + dy; foot = top + (4 if low else 2 if high else 3)
        for y in range(top, foot): rows(c, y, x, ["8778"])
        rows(c, foot, x, ["8448"]); rows(c, foot + 1, x, [" 88 "])
    return S(c)
def wide(f16, dx=8):
    c = canvas(); paste(c, f16, dx); return S(c)
def bike_sheet(col, acro):
    F, R = (2, 23), (19, 23)
    fr = [wide(bike_front(col, D, 0)), wide(bike_front(col, U, 0, back=True)), bike_side(col, F, R, (8, -1), 0, 0),
          wide(bike_front(col, D, 1)), wide(bike_front(col, D, 2)), wide(bike_front(col, U, 1, back=True)), wide(bike_front(col, U, 2, back=True)),
          bike_side(col, F, R, (8, -1), 1, 1), bike_side(col, F, R, (8, -1), 2, 0)]
    if not acro: return fr
    fr += [wide(bike_front(col, D, 0, -1, 2)), wide(bike_front(col, D, 0, -4, 3)),             # 9,10 south: back-wheel hop
           wide(bike_front(col, D, 0, 2, 0)), wide(bike_front(col, D, 0, 1, 0)),               # 11,12 south: front-wheel hop
           wide(bike_front(col, U, 0, -1, 0, True)), wide(bike_front(col, U, 0, -2, 0, True)), # 13,14 north: back wheel
           wide(bike_front(col, U, 0, 0, 1, True)), wide(bike_front(col, U, 0, 1, 2, True)),   # 15,16 north: front wheel
           bike_side(col, (3, 20), R, (9, -1), 0, 0), bike_side(col, (5, 16), (18, 23), (9, -3), 0, 1),   # 17,18 west: wheelie
           bike_side(col, F, (18, 20), (7, -2), 0, 0), bike_side(col, (3, 23), (17, 17), (6, -4), 0, 1),  # 19,20 west: endo
           wide(bike_front(col, D, 1, -4, 3)), wide(bike_front(col, D, 2, -4, 3)),             # 21,22 south: moving wheelie
           wide(bike_front(col, U, 1, -2, 0, True)), wide(bike_front(col, U, 2, -2, 0, True)), # 23,24 north
           bike_side(col, (5, 16), (18, 23), (9, -3), 1, 1), bike_side(col, (5, 16), (18, 23), (9, -3), 2, 0)]  # 25,26 west
    return fr

# ---------------------------------------------------------------- surfing
def arms_out(base):
    f = edit(base, {26: " 86          68 ", 27: " 86          68 "}) if base is D else edit(base, {26: " 87          78 ", 27: " 83          38 "})
    c = canvas(); paste(c, f, 8, 1, 9, 30)
    rows(c, 23, 5, ["8888", "8266", "8888"]); rows(c, 23, 23, ["8888", "6628", "8888"])
    rows(c, 30, 8, ["...84488448....".replace('.', ' ')])
    return S(c)
def surf_sheet():
    out = []
    for base in (D, U):
        c = canvas(); paste(c, base, 8, 2, 9, 28); rows(c, 30, 8, ["  877777777778  ".replace(' ', '.') if False else " 87777777777778 "]); rows(c, 31, 8, ["  844888888448  "])
        c2 = [r[:] for r in c]; out += [S(c2), arms_out(base)]
    c = canvas(); paste(c, L, 8, 2, 9, 27); rows(c, 29, 8, ["  8777777768    ", " 84477777768    ", " 8448888888     "]); out.append(S(c))
    c = canvas(); paste(c, L, 8, 0, 9, 28); rows(c, 28, 8, ["   8777768      ", "  84477768      ", "  8448888       "])
    line(c, 14, 23, 10, 20, '6'); put(c, 9, 19, '2'); put(c, 9, 18, '8'); put(c, 8, 19, '8'); out.append(S(c))
    return out   # 0 down, 1 down jump, 2 up, 3 up jump, 4 left, 5 left jump

# ---------------------------------------------------------------- diving (dark silhouette, as vanilla's is)
DARK = {'1': '9', '2': '9', '3': '8', '9': '9', 'e': '9', 'a': '8', 'c': '8', 'd': '8', '6': '8', '5': '8', '7': 'f', '4': 'f', '8': 'f', 'b': 'f', 'f': 'f'}
def dive(base):
    c = canvas()
    for y in range(32):
        for x in range(32):
            if ((x - 15.5) / 10.2) ** 2 + ((y - 21.0) / 5.6) ** 2 <= 1: c[y][x] = 'f'
    for x in range(8, 24):                                           # a rim of light along the creature's back
        y = min(yy for yy in range(32) if c[yy][x] == 'f')
        if x % 5 != 2: put(c, x, y, '8')
    put(c, 9, 21, '5'); put(c, 22, 21, '5')
    r = canvas(); paste(r, base, 8, -3, 9, 27)
    for y in range(32):
        for x in range(32):
            if r[y][x] != '.': c[y][x] = DARK[r[y][x]]
    return S(c)

# ---------------------------------------------------------------- fishing
def fish(base, dx, rod, dy=0, front=False):
    c = canvas(); r = canvas(); line(r, *rod, '8')
    if not front: merge(c, r)
    paste(c, base, dx, dy)
    if front:                                                       # the rod passes in front of him: light where it crosses the body
        for y in range(32):
            for x in range(32):
                if r[y][x] != '.': c[y][x] = '9' if c[y][x] != '.' else '8'
    return S(c)
def fishing_sheet():
    return [fish(L, 9, (14, 24, 31, 5)), fish(L, 15, (19, 25, 27, 4)), fish(L, 13, (16, 24, 4, 10), front=True), fish(L, 15, (18, 24, 3, 21), front=True),   # west 0-3
            fish(U, 8, (22, 22, 22, 30), front=True), fish(U, 8, (22, 20, 24, 27), 2, front=True), fish(U, 8, (21, 21, 24, 6)), fish(U, 8, (16, 12, 16, 3)),  # north 4-7
            fish(D, 8, (9, 24, 9, 2)), fish(D, 8, (10, 25, 7, 9)), fish(D, 8, (12, 23, 8, 29), front=True), fish(D, 8, (16, 25, 16, 31), front=True)]        # south 8-11

# ---------------------------------------------------------------- field move, watering, decorating
NOHAND = {26: " 86             ", 27: " 87             "}
def field_sheet():
    out = [wide(D)]
    for hx, hy, ball in ((9, 24, 0), (8, 22, 0), (6, 21, 1), (5, 19, 1)):
        c = canvas(); paste(c, edit(D, NOHAND), 8)
        line(c, 10, 24, hx + 1, hy + 1, '6'); r = canvas(); line(r, 10, 24, hx + 1, hy + 1, '6'); put(r, hx, hy, '2')
        o = outlined(r)
        for y in range(32):
            for x in range(32):
                if o[y][x] != '.' and (c[y][x] == '.' or r[y][x] != '.'): c[y][x] = o[y][x]
        if ball: rows(c, hy - 3, hx - 2, [" 88 ", "8ae8", "8ea8", " 88 "])
        out.append(S(c))
    return out
CAN = ["  888 ", "88998 ", "859958", "859958", " 8888 "]
CAN_T = [" 888  ", "89998 ", "8599 8", "85998 ", "8888  "]
def water_sheet():
    out = []
    c = canvas(); paste(c, D, 8); rows(c, 25, 9, CAN); out.append(S(c))
    c = canvas(); paste(c, D, 8); rows(c, 26, 8, CAN_T); put(c, 8, 31, 'e'); put(c, 9, 30, 'e'); out.append(S(c))
    c = canvas(); paste(c, U, 8); rows(c, 25, 20, ["88 ", "958", "88 "]); out.append(S(c))
    c = canvas(); paste(c, U, 8); rows(c, 26, 20, ["88 ", "958", "88 "]); put(c, 23, 29, 'e'); put(c, 22, 30, 'e'); out.append(S(c))
    c = canvas(); paste(c, L, 8); rows(c, 23, 4, CAN); line(c, 13, 25, 10, 25, '6'); put(c, 9, 25, '2'); out.append(S(c))
    c = canvas(); paste(c, L, 8); rows(c, 24, 3, CAN_T); line(c, 13, 25, 9, 26, '6'); put(c, 8, 26, '2'); put(c, 2, 29, 'e'); put(c, 1, 30, 'e'); put(c, 3, 31, 'e'); out.append(S(c))
    return out   # 0 down, 1 down pour, 2 up, 3 up pour, 4 left, 5 left pour
def decorating():
    f = edit(D, {26: " 86             ", 27: " 87             "})
    f = edit(f, {21: " 8              ", 22: "82              ", 23: "86              ", 24: "86              ", 25: "88              "})
    return [f]

SHEETS = {'mach_bike': bike_sheet('a', False), 'acro_bike': bike_sheet('9', True), 'surfing': surf_sheet(), 'underwater': [dive(D), dive(U), dive(L), dive(L)],
          'fishing': fishing_sheet(), 'field_move': field_sheet(), 'watering': water_sheet(), 'decorating': decorating()}
if __name__ == '__main__':
    from palio import readpal, save_indexed
    pal = readpal(sys.argv[1]); out = sys.argv[2]
    M = {c: int(c, 16) for c in '123456789abcdef'}; M['.'] = 0
    for name, frames in SHEETS.items():
        for f in frames: assert len(f) == 32 and len({len(r) for r in f}) == 1, name
        save_indexed([''.join(f[y] for f in frames) for y in range(32)], M, pal, os.path.join(out, name + '.png'))
        print(name, len(frames), 'frames')
