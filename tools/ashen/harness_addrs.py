"""harness_addrs.py — refresh the RAM/ROM addresses in tools/ashen/ashen_test.lua from pokeemerald.map (run after a build),
and its MAPS name table from data/maps/map_groups.json (gMapGroup_AshenRequiem)."""
import json, re
syms = {}
for line in open('pokeemerald.map'):
    m = re.match(r'\s+0x([0-9a-f]{8})\s+(\w+)\s*$', line)
    if m: syms[m.group(2)] = int(m.group(1), 16)
p = 'tools/ashen/ashen_test.lua'
s = open(p).read()
def sub(pattern, value):
    global s
    s, n = re.subn(pattern, lambda m: m.group(1) + value, s)
    assert n, pattern
sub(r'(local SB1PTR, SB2PTR = )0x[0-9a-fA-F]+, 0x[0-9a-fA-F]+', f"0x{syms['gSaveBlock1Ptr']:08x}, 0x{syms['gSaveBlock2Ptr']:08x}")
sub(r'(local HARNESS = )0x[0-9a-fA-F]+', f"0x{syms['gAshenHarness']:08x}")
sub(r'(local PARTIES, PARTYCOUNTS = )0x[0-9a-fA-F]+, 0x[0-9a-fA-F]+', f"0x{syms['gParties']:08x}, 0x{syms['gPartiesCount']:08x}")
sub(r'(local BATTLETYPE = )0x[0-9a-fA-F]+', f"0x{syms['gBattleTypeFlags']:08x}")
sub(r'(local BATTLEMONS = )0x[0-9a-fA-F]+', f"0x{syms['gBattleMons']:08x}")
sub(r'(local GMAIN_CB2, BATTLE_CB2 = )0x[0-9a-fA-F]+, 0x[0-9a-fA-F]+', f"0x{syms['gMain'] + 4:08x}, 0x{syms['BattleMainCB2'] | 1:08x}")
sub(r'(local AVATAR, OBJEVENTS = )0x[0-9a-fA-F]+, 0x[0-9a-fA-F]+', f"0x{syms['gPlayerAvatar']:08x}, 0x{syms['gObjectEvents']:08x}")
s = re.sub(r'memory\.write_u8\(0x[0-9a-fA-F]+, 0, BUS\)( +-- gActionSelectionCursor)', f"memory.write_u8(0x{syms['gActionSelectionCursor']:08x}, 0, BUS)\\1", s)
s = re.sub(r'memory\.write_u8\(0x[0-9a-fA-F]+, best, BUS\)( +-- gMoveSelectionCursor)', f"memory.write_u8(0x{syms['gMoveSelectionCursor']:08x}, best, BUS)\\1", s)
groups = json.load(open('data/maps/map_groups.json'))
gi = groups['group_order'].index('gMapGroup_AshenRequiem')
names = ', '.join('[%d*256+%d]="%s"' % (gi, i, n) for i, n in enumerate(groups['gMapGroup_AshenRequiem']))
s, n = re.subn(r'^local MAPS = \{.*\}$', lambda m: 'local MAPS = { ' + names + ' }', s, flags=re.M)
assert n == 1
open(p, 'w').write(s)
print('updated', p)
