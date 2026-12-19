# Overworld 16x32 frames, overworld palette slots: .=0 1-3 skin, 4 brown (hair/boots/bag), 5 ash dark, 6 coat, 7 coat dark/trousers,
# 8 outline, 9 ash (scarf), a ember, b ember dark, c mustard, d mustard dark, e white, f black
E = '.' * 16
DOWN = [E] * 9 + [
"......8.88......",
"....88488448....",
"...8444444448...",
"..844444444448..",
"..84aa8448aa48..",
"..848888888848..",
"..844222222448..",
"..842f2222f248..",
"..822f2222f228..",
"..832222222238..",
"...8322332238...",
"....88222288....",
"...8999999998...",
"..8669ccc99668..",
".86676accc76668.",
".8676aaccc7a678.",
".8676caccc7a678.",
".8276ccacc7a628.",
".8376ccca44a638.",
"..8768888848678.",
"..86a7777777a68.",
"...8687887868...",
"....84488448...."]
UP = [E] * 9 + [
"......8.88......",
"....88488448....",
"...8444444448...",
"..844444444448..",
"..844444444448..",
"..888888888888..",
"..844444444448..",
"..844444444448..",
"..834444444438..",
"...8444444448...",
"...8844444488...",
"....88222288....",
"...8999999998...",
"..866999996668..",
".86666a66666668.",
".8676666a666678.",
".86766666a66678.",
".82766666644628.",
".83766666644638.",
"..876666666678..",
"..867666666768..",
"...8687887868...",
"....84488448...."]
LEFT = [E] * 9 + [
"......88.8......",
".....8448488....",
"....844444448...",
"...84444444448..",
"..8aa844444448..",
"..8888444444448.",
"..8222244444448.",
"..82f2223444448.",
".82222222344448.",
"..8322222344448.",
"...83222234448..",
"....882222888...",
"....89999999998.",
"...869cc9666998.",
"...86accc76668..",
"...86caac76668..",
"...86ccca76668..",
"...8a6cc762448..",
"...8a6888873448.",
"...8a677777668..",
"...8a677777768..",
"....868778868...",
".....8448448...."]
for name, f in (('DOWN', DOWN), ('UP', UP), ('LEFT', LEFT)):
    assert len(f) == 32, (name, len(f))
    for i, r in enumerate(f): assert len(r) == 16, (name, i, r, len(r))
def setrow(f, y, x0, s):
    r = list(f[y]); r[x0:x0 + len(s)] = s; f[y] = ''.join(r)
def walk_front(stand, which):
    f = list(stand)
    if which == 1:   # left foot down, right foot lifted
        setrow(f, 31, 8, '....'); setrow(f, 30, 8, '8448')
    else:
        setrow(f, 31, 4, '....'); setrow(f, 30, 4, '8448')
    return f
def walk_side(stand, which):
    f = list(stand)
    if which == 1:   # stride: front boot forward, back boot behind
        f[30] = "...86877.8868..."; f[31] = "...8448..8448..."
    else:            # passing: legs together, body a pixel lower feel via feet
        f[30] = ".....8687868...."; f[31] = "......844448...."
    return f
def run_front(stand, which):
    f = walk_front(stand, which)
    # coat swings out at the hem and the lifted foot comes higher
    f[29] = f[29].replace('..86a', '.86a6', 1) if which == 1 else f[29][::-1].replace('..86a', '.86a6', 1)[::-1]
    if which == 1: setrow(f, 30, 8, '....'); setrow(f, 29, 9, '448')
    else: setrow(f, 30, 4, '....'); setrow(f, 29, 4, '844')
    return f
def run_side(stand, which):
    f = walk_side(stand, which)
    if which == 1: f[30] = "..868777..8868.."; f[31] = "..8448....8448.."
    f[21] = "....899999999999"; f[22] = "...869cc96669998"   # scarf streams back
    return f
def lean(f):   # running: head and chest one pixel forward (left)
    return [r[1:] + '.' if 9 <= i <= 22 else r for i, r in enumerate(f)]
WALK = [DOWN, UP, LEFT, walk_front(DOWN, 1), walk_front(DOWN, 2), walk_front(UP, 1), walk_front(UP, 2), walk_side(LEFT, 1), walk_side(LEFT, 2)]
RUN = [DOWN, UP, lean(run_side(LEFT, 2)), run_front(DOWN, 1), run_front(DOWN, 2), run_front(UP, 1), run_front(UP, 2), lean(run_side(LEFT, 1)), lean(run_side(LEFT, 2))]
for sheet in (WALK, RUN):
    for f in sheet:
        assert len(f) == 32 and all(len(r) == 16 for r in f), [len(r) for r in f]
