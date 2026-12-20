-- Ashen Requiem test harness for BizHawk (GBA).
-- Claude writes commands to cmd.txt; this script runs them, saves screenshots
-- to shots\ and writes results to log.txt / status.txt next to this file.
--
-- cmd.txt format: first line "id <number>", then one command per line:
--   press A+Up 20      hold buttons for N frames
--   tap A 5            tap a button N times (6 frames down, 10 up)
--   wait 120           advance N frames
--   shot name          save shots\name.png
--   state              log map, position, story vars and flags
--   save name / load name   BizHawk savestates in states\
--   fast on|off        unthrottled speed
--   warp G N X Y       warp to map group G number N at X,Y (debug ROM harness mailbox)
--   give SPECIES LV [ITEM]   give a POKeMON (numeric ids)
--   heal               heal the party
--   credits            play the credits roll from the overworld
--   item ID [QTY]      add a bag item (numeric id)
--   wild SPECIES LV [1]  start an ordinary wild battle (1 = shiny)
--   setvar 0x408B 39 / setflag 0x867 / clearflag 0x867   write save vars and flags
--   lead N             move party slot N (0-based) to the front
--   walk U3,L2[ FU]     walk tile by tile (path.py prints these), optional final facing
--   pos                log the player's live position
--   where              log "where MAP X Y free inbattle" (tools/ashen/go.sh parses it)
--   weaken             set every opponent POKeMON (party + active battlers) to 1 HP
--   advw N             like adv, but weakens the opponents while a battle runs
--   adv N              tap A (up to N times) until the player is free to move in the overworld
--   untilfree N        wait up to N frames until the harness ran the last command
--   opts               instant text, battle animations off, battle style SET
--   moves / foehp      log the lead's moves, ability, item, status / the opponent's HP
--   objs               log the active object events (player, NPCs) and their positions
--   getflag 0x26E / getvar 0x408B   read save flags and vars
--   wake               clear the lead's status in battle
--   watchw ADDR        log every write to a 4-byte RAM word (PC, LR, value)
-- In battle, advw also keeps the lead topped up, sets its met level to 1 (Gen 8 obedience) and picks a damaging
-- move (GOODMOVES). Paths for walk: tools/ashen/path.py (on foot) and surfpath.py (on the RAFT).

local DIR = debug.getinfo(1, "S").source:match("^@(.*[\\/])") or ".\\"
local BUS = "System Bus"
local SB1PTR, SB2PTR = 0x0300534c, 0x03005348
local OFF_LOC, OFF_FLAGS, OFF_VARS, OFF_PARTYCOUNT, OFF_SURNAME = 4, 4720, 5020, 564, 144
local MAPS = { [75*256+0]="AshenFerryDeck", [75*256+1]="SaltgateDocks", [75*256+2]="SaltgateDocks_PlayerFlat", [75*256+3]="SaltgateDocks_Clinic", [75*256+4]="SaltgateDocks_Mart", [75*256+5]="SaltgateDocks_Gym", [75*256+6]="OldRailBridge", [75*256+7]="Rustline", [75*256+8]="Rustline_Clinic", [75*256+9]="Rustline_Mart", [75*256+10]="Rustline_Workshop", [75*256+11]="Rustline_RailCar", [75*256+12]="Rustline_Gym", [75*256+13]="WitheredWalk", [75*256+14]="Gardenshade", [75*256+15]="Gardenshade_Clinic", [75*256+16]="Gardenshade_Mart", [75*256+17]="Gardenshade_Lab", [75*256+18]="Gardenshade_Gym", [75*256+19]="Glassfields", [75*256+20]="TheKiln", [75*256+21]="TheKiln_Clinic", [75*256+22]="TheKiln_Mart", [75*256+23]="TheKiln_WellnessOffice", [75*256+24]="FurnaceTunnels", [75*256+25]="TheKiln_Gym_1F", [75*256+26]="TheKiln_Gym_B1F", [75*256+27]="OldHighway", [75*256+28]="Lanternrow", [75*256+29]="Lanternrow_Clinic", [75*256+30]="Lanternrow_Mart", [75*256+31]="Lanternrow_Press", [75*256+32]="Lanternrow_Tutor", [75*256+33]="Lanternrow_Gym", [75*256+34]="CoreMemory", [75*256+35]="FloodgateRoad", [75*256+36]="Brineworks", [75*256+37]="Brineworks_Clinic", [75*256+38]="Brineworks_Mart", [75*256+39]="Brineworks_Gym", [75*256+40]="PurificationTower_1F", [75*256+41]="PurificationTower_2F", [75*256+42]="PurificationTower_3F", [75*256+43]="HollowRoad", [75*256+44]="HollowWood", [75*256+45]="OldQuarter", [75*256+46]="OldQuarter_Clinic", [75*256+47]="OldQuarter_Mart", [75*256+48]="OldQuarter_Gym", [75*256+49]="Catacombs_B1F", [75*256+50]="Catacombs_B2F", [75*256+51]="PylonWalk", [75*256+52]="Skyway", [75*256+53]="Skyway_Clinic", [75*256+54]="Skyway_Mart", [75*256+55]="Skyway_Station", [75*256+56]="Skyway_Car", [75*256+57]="Skyway_Hangar", [75*256+58]="Skyway_House", [75*256+59]="Skyway_Gym", [75*256+60]="SpireRoad", [75*256+61]="HalcyonSpire", [75*256+62]="HalcyonSpire_Clinic", [75*256+63]="HalcyonSpire_Mart", [75*256+64]="HalcyonSpire_Museum", [75*256+65]="HalcyonSpire_1F", [75*256+66]="HalcyonSpire_2F", [75*256+67]="HalcyonSpire_3F", [75*256+68]="HalcyonSpire_4F", [75*256+69]="HalcyonSpire_5F", [75*256+70]="HalcyonSpire_Roof", [75*256+71]="CoreLift_Spire", [75*256+72]="CoreLift_Rim", [75*256+73]="TheCore", [75*256+74]="HalcyonBay", [75*256+75]="HalcyonBay_Underwater", [75*256+76]="SunkenIntake_Underwater", [75*256+77]="SunkenIntake", [75*256+78]="Spillway", [75*256+79]="NorthReach", [75*256+80]="Mirewood", [75*256+81]="Mirewood_PumpHouse", [75*256+82]="Relay_Entrance", [75*256+83]="Relay_Inside", [75*256+84]="Meridian_1F", [75*256+85]="Meridian_2F", [75*256+86]="Meridian_3F", [75*256+87]="Meridian_4F", [75*256+88]="Meridian_Roof", [75*256+89]="OldCinderhall", [75*256+90]="HalcyonSpire_Circuit", [75*256+91]="Undertow", [75*256+92]="OldCinderhall_FamilyHome", [75*256+93]="ThaneResidence", [75*256+94]="HalcyonBreakwater", [75*256+95]="HalcyonNorthStrand", [75*256+96]="CoolingStack_Base", [75*256+97]="CoolingStack_Top", [75*256+98]="Grotto_WitheredWalk", [75*256+99]="Grotto_HollowWood", [75*256+100]="Grotto_SpireRoad", [75*256+101]="Grotto_FloodgateRoad", [75*256+102]="Grotto_HollowRoad", [75*256+103]="Grotto_PylonWalk", [75*256+104]="Grotto_OldRailBridge", [75*256+105]="Grotto_Glassfields", [75*256+106]="Grotto_OldHighway", [75*256+107]="SaltgateDocks_Hall", [75*256+108]="Brineworks_Hall", [75*256+109]="OldQuarter_Hall", [75*256+110]="Gardenshade_Hall", [75*256+111]="HalcyonSpire_Hall", [75*256+112]="Skyway_Hall", [75*256+113]="Rustline_EastYard", [75*256+114]="Lanternrow_LowerTown", [75*256+115]="Rustline_Hall", [75*256+116]="Lanternrow_Hall", [75*256+117]="TheKiln_Hall" }
local VARS = { VAR_ASHEN_STORY=0x408B, VAR_SALTGATE_STATE=0x4091, VAR_STARTER_MON=0x4023 }
local FLAGS = { FLAG_SYS_POKEMON_GET=0x860, FLAG_SYS_POKEDEX_GET=0x861, FLAG_BADGE01_GET=0x867,
  FLAG_EXP_SHARE_ON=0x22, FLAG_DEXNAV_GET=0x24, FLAG_HIDE_DOCKS_CORIN=0x29, FLAG_HIDE_DEX_OUTSIDE=0x2A,
  FLAG_HIDE_DEX_IN_GYM=0x2B, FLAG_RECEIVED_OLD_ROD_SALTGATE=0x2C, FLAG_RECEIVED_TM_WATER_PULSE=0xAC, FLAG_HIDE_FERRY_GRUNTS=0x2D,
  FLAG_DEFEATED_SALTGATE_GYM=0x2E }
local TRAINERS = { CORIN_LITWICK=855, CORIN_SHROODLE=856, CORIN_TINKATINK=857, DEX=858, BOONE=859, RIKA=860, TACK=861, MAEVE=862, OTTO=863 }

local HARNESS = 0x02000004  -- gAshenHarness in pokeemerald.map
local PARTIES, PARTYCOUNTS = 0x020368a8, 0x02036898  -- gParties[4][6] (struct Pokemon 100 bytes, hp at +86), gPartiesCount
local BATTLEMONS = 0x020007a0  -- gBattleMons (struct BattlePokemon 140 bytes, hp at +42)
local BATTLETYPE = 0x0200037c  -- gBattleTypeFlags
local GMAIN_CB2, BATTLE_CB2 = 0x0300684c, 0x0808f431  -- gMain.callback2, BattleMainCB2 | 1 (thumb)
-- These addresses move when code or EWRAM changes: refresh them with tools/ashen/harness_addrs.py after a build.
local function log(s)
  local f = io.open(DIR .. "log.txt", "a"); f:write(s .. "\n"); f:close(); console.log(s)
end
local function sb(ptr) return memory.read_u32_le(ptr, BUS) end
local function flag(id) local b = memory.read_u8(sb(SB1PTR) + OFF_FLAGS + math.floor(id / 8), BUS); return math.floor(b / 2 ^ (id % 8)) % 2 == 1 end
local function var(id) return memory.read_u16_le(sb(SB1PTR) + OFF_VARS + (id - 0x4000) * 2, BUS) end
local function gbastr(addr, n)
  local out = ""
  for i = 0, n - 1 do
    local c = memory.read_u8(addr + i, BUS)
    if c == 0xFF then break end
    if c >= 0xBB and c <= 0xD4 then out = out .. string.char(65 + c - 0xBB)
    elseif c >= 0xD5 and c <= 0xEE then out = out .. string.char(97 + c - 0xD5)
    elseif c >= 0xA1 and c <= 0xAA then out = out .. string.char(48 + c - 0xA1)
    elseif c == 0 then out = out .. " " else out = out .. string.format("<%02X>", c) end
  end
  return out
end

local function dumpstate()
  local b1 = sb(SB1PTR)
  local g, n = memory.read_s8(b1 + OFF_LOC, BUS), memory.read_s8(b1 + OFF_LOC + 1, BUS)
  local x, y = memory.read_s16_le(b1 + 0, BUS), memory.read_s16_le(b1 + 2, BUS)
  log(string.format("free %d frame %d cb2 %08X battle %08X", memory.read_u8(HARNESS + 19, BUS), memory.read_u32_le(HARNESS + 20, BUS),
    memory.read_u32_le(GMAIN_CB2, BUS), memory.read_u32_le(BATTLETYPE, BUS)))
  log(string.format("map %s (%d.%d) pos %d,%d  party %d  name %s %s", MAPS[g * 256 + n] or "?", g, n, x, y,
    memory.read_u8(PARTYCOUNTS, BUS), gbastr(sb(SB2PTR), 8), gbastr(sb(SB2PTR) + OFF_SURNAME, 8)))
  for k, v in pairs(VARS) do log(string.format("  %s = %d", k, var(v))) end
  local on = {}
  for k, v in pairs(FLAGS) do if flag(v) then on[#on + 1] = k end end
  table.sort(on); log("  flags set: " .. table.concat(on, ", "))
  local beat = {}
  for k, v in pairs(TRAINERS) do if flag(0x500 + v) then beat[#beat + 1] = k end end
  table.sort(beat); log("  trainers beaten: " .. table.concat(beat, ", "))
end

local function setflag(id, on)
  local a = sb(SB1PTR) + OFF_FLAGS + math.floor(id / 8)
  local b, bit = memory.read_u8(a, BUS), 2 ^ (id % 8)
  local isOn = math.floor(b / bit) % 2 == 1
  if on and not isOn then b = b + bit elseif not on and isOn then b = b - bit end
  memory.write_u8(a, b, BUS)
end
local function harness(cmd, fill)
  memory.write_u32_le(HARNESS, 0x41534854, BUS)
  fill()
  memory.write_u8(HARNESS + 4, cmd, BUS)
end
local function frames(n, buttons)
  for _ = 1, n do if buttons then joypad.set(buttons) end; emu.frameadvance() end
end
local function num(s) return tonumber(s) end
local AVATAR, OBJEVENTS = 0x02001878, 0x020018a8  -- gPlayerAvatar (objectEventId at +5), gObjectEvents (36 bytes, currentCoords at +16)
local function ppos()
  local b1 = memory.read_u32_le(SB1PTR, BUS)
  return memory.read_s16_le(b1, BUS), memory.read_s16_le(b1 + 2, BUS)
end
local function objdump()
  local id = memory.read_u8(AVATAR + 5, BUS)
  local t = { "avatar id " .. id }
  for i = 0, 15 do
    local o = OBJEVENTS + i * 36
    if memory.read_u8(o, BUS) % 2 == 1 then
      t[#t + 1] = string.format("[%d] gfx %d local %d cur %d,%d", i, memory.read_u8(o + 5, BUS), memory.read_u8(o + 8, BUS),
        memory.read_s16_le(o + 16, BUS) - 7, memory.read_s16_le(o + 18, BUS) - 7)
    end
  end
  return table.concat(t, " | ")
end
local function hfree() return memory.read_u8(HARNESS + 19, BUS) == 1 end
local DIRS = { U = "Up", D = "Down", L = "Left", R = "Right" }
-- walk U3,L2,... [Fx]: one tile at a time, stops if blocked or a script takes over
local function walk(spec, face)
  for seg in spec:gmatch("[^,]+") do
    local d, n = DIRS[seg:sub(1, 1)], tonumber(seg:sub(2)) or 1
    for _ = 1, n do
      local x0, y0 = ppos()
      local moved = false
      for try = 1, 4 do
        for _ = 1, 40 do
          joypad.set({ [d] = true }); emu.frameadvance()
          local x, y = ppos()
          if x ~= x0 or y ~= y0 then moved = true; break end
          if not hfree() then break end
        end
        if moved or not hfree() then break end
        frames(30)   -- a wandering NPC in the way: give it time to move on
      end
      if not moved or not hfree() then
        frames(10)
        local x, y = ppos()
        log(string.format("walk stopped at %d,%d (%s)%s", x, y, seg, hfree() and " blocked" or " script"))
        return false
      end
    end
  end
  frames(8)
  if face and face ~= "" then frames(5, { [DIRS[face:sub(2, 2)]] = true }); frames(12) end
  local x, y = ppos(); log(string.format("walk done at %d,%d", x, y))
  return true
end
local GOODMOVES = { 491, 620, 245, 19, 542, 200, 242, 403, 246, 406, 63 }
local function pickmove()
  local best, bestRank = nil, 99
  for slot = 0, 3 do
    local mv = memory.read_u16_le(BATTLEMONS + 12 + slot * 2, BUS)
    if memory.read_u8(BATTLEMONS + 37 + slot, BUS) < 5 then memory.write_u8(BATTLEMONS + 37 + slot, 30, BUS) end  -- test lead never runs dry
    for r, g in ipairs(GOODMOVES) do if mv == g and r < bestRank then best, bestRank = slot, r end end
  end
  if best then
    memory.write_u8(0x020004f8, 0, BUS)          -- gActionSelectionCursor[0] = FIGHT
    memory.write_u8(0x020004fc, best, BUS)       -- gMoveSelectionCursor[0]
  end
end
local function weaken()
  -- test lead obeys (Gen 8+ obedience goes by met level): met level 1 on the player's battlers
  for _, bt in ipairs({0, 2}) do
    local m = BATTLEMONS + bt * 140 + 136
    local v = memory.read_u8(m, BUS)
    if v % 128 > 1 then memory.write_u8(m, v - (v % 128) + 1, BUS) end
    local hp = BATTLEMONS + bt * 140 + 42
    local cur, mx = memory.read_u16_le(hp, BUS), memory.read_u16_le(hp + 4, BUS)
    if cur > 0 and cur < mx then memory.write_u16_le(hp, mx, BUS) end   -- test lead stays topped up
  end
  for _, t in ipairs({1, 3}) do
    for i = 0, 5 do
      local a2 = PARTIES + t * 600 + i * 100 + 86
      if memory.read_u16_le(a2, BUS) > 1 then memory.write_u16_le(a2, 1, BUS) end
    end
  end
  for _, bt in ipairs({1, 3}) do
    local a2 = BATTLEMONS + bt * 140 + 42
    if memory.read_u16_le(a2, BUS) > 1 then memory.write_u16_le(a2, 1, BUS) end
  end
end

local function btns(spec) local t = {}; for b in spec:gmatch("[^+]+") do t[b] = true end; return t end

local function run(cmd)
  local op, a, b, c, d = cmd:match("^(%S+)%s*(%S*)%s*(%S*)%s*(%S*)%s*(%S*)")
  if op == "press" then frames(tonumber(b) or 6, btns(a))
  elseif op == "tap" then for _ = 1, (tonumber(b) or 1) do frames(6, btns(a)); frames(10) end
  elseif op == "wait" then frames(tonumber(a) or 60)
  elseif op == "shot" then client.screenshot(DIR .. "shots\\" .. a .. ".png"); log("shot " .. a)
  elseif op == "state" then dumpstate()
  elseif op == "save" then savestate.save(DIR .. "states\\" .. a .. ".State"); log("saved " .. a)
  elseif op == "load" then savestate.load(DIR .. "states\\" .. a .. ".State"); log("loaded " .. a)
  elseif op == "fast" then client.speedmode(a == "on" and 800 or 100)
  elseif op == "warp" then harness(1, function()
      memory.write_s8(HARNESS + 5, num(a), BUS); memory.write_s8(HARNESS + 6, num(b), BUS)
      memory.write_s16_le(HARNESS + 8, num(c), BUS); memory.write_s16_le(HARNESS + 10, num(d), BUS) end)
  elseif op == "give" then harness(2, function()
      memory.write_u16_le(HARNESS + 12, num(a), BUS); memory.write_u8(HARNESS + 7, num(b), BUS)
      memory.write_u16_le(HARNESS + 14, num(c) or 0, BUS) end)
  elseif op == "heal" then harness(3, function() end)
  elseif op == "credits" then harness(4, function() end)
  elseif op == "item" then harness(5, function()
      memory.write_u16_le(HARNESS + 14, num(a), BUS); memory.write_u8(HARNESS + 7, num(b) or 1, BUS) end)
  elseif op == "wild" then harness(6, function()   -- wild SPECIES LV [1 = shiny]: an ordinary wild battle
      memory.write_u16_le(HARNESS + 12, num(a), BUS); memory.write_u8(HARNESS + 7, num(b), BUS)
      memory.write_u16_le(HARNESS + 14, num(c) or 0, BUS) end)
  elseif op == "weaken" then weaken(); log("weaken")
  elseif op == "walk" then walk(a, b)
  elseif op == "objs" then log(objdump())
  elseif op == "foehp" then log(string.format("foe hp %d/%d", memory.read_u16_le(BATTLEMONS + 140 + 42, BUS), memory.read_u16_le(BATTLEMONS + 140 + 46, BUS)))
  elseif op == "getflag" then log("flag " .. a .. " = " .. tostring(flag(num(a))))
  elseif op == "getvar" then log("var " .. a .. " = " .. var(num(a)))
  elseif op == "wake" then memory.write_u32_le(BATTLEMONS + 80, 0, BUS); log("wake")
  elseif op == "watchw" then  -- log writes to address a (4 bytes): PC, LR, new value
    local addr = num(a)
    local function reg(name) local ok, v = pcall(emu.getregister, name); if ok and v then return string.format("%08X", v) end return "?" end
    for x = addr, addr + 3 do
      event.on_bus_write(function() log(string.format("write %08X val %08X PC %s LR %s", x, memory.read_u32_le(addr, BUS), reg("R15"), reg("R14"))) end, x, "w" .. x)
    end
    log("watching " .. a)
  elseif op == "opts" then
    local o = sb(SB2PTR) + 0x14
    local v = memory.read_u16_le(o, BUS)
    v = v - (v % 8) + 3                     -- instant text
    if math.floor(v / 1024) % 2 == 0 then v = v + 1024 end  -- battle animations off
    if math.floor(v / 512) % 2 == 0 then v = v + 512 end    -- battle style SET (no switch prompt)
    memory.write_u16_le(o, v, BUS); log("opts set")
  elseif op == "moves" then local t = {}; for i = 0, 3 do t[#t + 1] = memory.read_u16_le(BATTLEMONS + 12 + i * 2, BUS) end; log("moves " .. table.concat(t, ",") .. string.format(" ability %d item %d status %08X | foe ability %d item %d", memory.read_u16_le(BATTLEMONS + 32, BUS), memory.read_u16_le(BATTLEMONS + 48, BUS), memory.read_u32_le(BATTLEMONS + 80, BUS), memory.read_u16_le(BATTLEMONS + 140 + 32, BUS), memory.read_u16_le(BATTLEMONS + 140 + 48, BUS)))
  elseif op == "where" then
    local b1 = sb(SB1PTR)
    local g, n = memory.read_s8(b1 + OFF_LOC, BUS), memory.read_s8(b1 + OFF_LOC + 1, BUS)
    local x, y = ppos()
    local inbattle = memory.read_u32_le(GMAIN_CB2, BUS) == BATTLE_CB2
    log(string.format("where %s %d %d %s %s", MAPS[g * 256 + n] or (g .. "." .. n), x, y, tostring(hfree()), tostring(inbattle)))
  elseif op == "pos" then local x, y = ppos(); log(string.format("pos %d,%d free %s", x, y, tostring(hfree())))
  elseif op == "lead" then  -- move party slot N to the front
    local n = num(a)
    local slot = memory.read_bytes_as_array(PARTIES + n * 100, 100, BUS)
    for i = n, 1, -1 do
      memory.write_bytes_as_array(PARTIES + i * 100, memory.read_bytes_as_array(PARTIES + (i - 1) * 100, 100, BUS), BUS)
    end
    memory.write_bytes_as_array(PARTIES, slot, BUS); log("lead " .. n)
  elseif op == "adv" or op == "advw" then
    -- tap A until the player has been free in the overworld for 40 frames
    local n, t, stable, lastf = 0, num(a) or 200, 0, memory.read_u32_le(HARNESS + 20, BUS)
    frames(2)
    while n < t do
      local inbattle = memory.read_u32_le(GMAIN_CB2, BUS) == BATTLE_CB2
      if op == "advw" and inbattle then weaken(); pickmove() end
      local f = memory.read_u32_le(HARNESS + 20, BUS)
      if not inbattle and f ~= lastf and hfree() then stable = stable + 4 else stable = 0 end
      lastf = f
      if stable >= 40 then break end
      if stable == 0 then frames(4, {A = true}); frames(4); n = n + 1 else frames(4) end
    end
    log("adv " .. n .. (n >= t and " TIMEOUT" or ""))
  elseif op == "untilfree" then
    local n = 0
    while memory.read_u8(HARNESS + 4, BUS) ~= 0 and n < (num(a) or 600) do frames(1); n = n + 1 end
    log("untilfree " .. n .. (memory.read_u8(HARNESS + 4, BUS) ~= 0 and " TIMEOUT" or ""))
  elseif op == "setvar" then memory.write_u16_le(sb(SB1PTR) + OFF_VARS + (num(a) - 0x4000) * 2, num(b), BUS); log("setvar " .. a .. " " .. b)
  elseif op == "setflag" then setflag(num(a), true); log("setflag " .. a)
  elseif op == "clearflag" then setflag(num(a), false); log("clearflag " .. a)
  else log("unknown command: " .. cmd) end
end

local lastId = nil
local function readStatus() local f = io.open(DIR .. "status.txt", "r"); if f then local s = f:read("*a"); f:close(); return s:match("done (%d+)") end end
lastId = readStatus()
log("ashen_test.lua ready")
while true do
  local f = io.open(DIR .. "cmd.txt", "r")
  if f then
    local text = f:read("*a"); f:close()
    local id = text:match("^id%s+(%d+)")
    if id and id ~= lastId then
      log("== run " .. id)
      for line in text:gmatch("[^\r\n]+") do
        if not line:match("^id%s") and not line:match("^%s*%-%-") and line:match("%S") then run(line) end
      end
      lastId = id
      local s = io.open(DIR .. "status.txt", "w"); s:write("done " .. id .. "\n"); s:close()
      log("== done " .. id)
    end
  end
  frames(15)
end
