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

local DIR = debug.getinfo(1, "S").source:match("^@(.*[\\/])") or ".\\"
local BUS = "System Bus"
local SB1PTR, SB2PTR = 0x030051c4, 0x030051c0
local OFF_LOC, OFF_FLAGS, OFF_VARS, OFF_PARTYCOUNT, OFF_SURNAME = 4, 4720, 5020, 564, 144
local MAPS = { [75*256+0]="AshenFerryDeck", [75*256+1]="SaltgateDocks", [75*256+2]="SaltgateDocks_PlayerFlat",
  [75*256+3]="SaltgateDocks_Clinic", [75*256+4]="SaltgateDocks_Mart", [75*256+5]="SaltgateDocks_Gym" }
local VARS = { VAR_ASHEN_STORY=0x408B, VAR_SALTGATE_STATE=0x4091, VAR_STARTER_MON=0x4023 }
local FLAGS = { FLAG_SYS_POKEMON_GET=0x860, FLAG_SYS_POKEDEX_GET=0x861, FLAG_BADGE01_GET=0x867,
  FLAG_EXP_SHARE_ON=0x22, FLAG_DEXNAV_GET=0x24, FLAG_HIDE_DOCKS_CORIN=0x29, FLAG_HIDE_DEX_OUTSIDE=0x2A,
  FLAG_HIDE_DEX_IN_GYM=0x2B, FLAG_RECEIVED_OLD_ROD_SALTGATE=0x2C, FLAG_RECEIVED_TM_WATER_PULSE=0xAC, FLAG_HIDE_FERRY_GRUNTS=0x2D,
  FLAG_DEFEATED_SALTGATE_GYM=0x2E }
local TRAINERS = { CORIN_LITWICK=855, CORIN_SHROODLE=856, CORIN_TINKATINK=857, DEX=858, BOONE=859, RIKA=860, TACK=861, MAEVE=862, OTTO=863 }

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
  log(string.format("map %s (%d.%d) pos %d,%d  party %d  name %s %s", MAPS[g * 256 + n] or "?", g, n, x, y,
    memory.read_u8(b1 + OFF_PARTYCOUNT, BUS), gbastr(sb(SB2PTR), 8), gbastr(sb(SB2PTR) + OFF_SURNAME, 8)))
  for k, v in pairs(VARS) do log(string.format("  %s = %d", k, var(v))) end
  local on = {}
  for k, v in pairs(FLAGS) do if flag(v) then on[#on + 1] = k end end
  table.sort(on); log("  flags set: " .. table.concat(on, ", "))
  local beat = {}
  for k, v in pairs(TRAINERS) do if flag(0x500 + v) then beat[#beat + 1] = k end end
  table.sort(beat); log("  trainers beaten: " .. table.concat(beat, ", "))
end

local function frames(n, buttons)
  for _ = 1, n do if buttons then joypad.set(buttons) end; emu.frameadvance() end
end
local function btns(spec) local t = {}; for b in spec:gmatch("[^+]+") do t[b] = true end; return t end

local function run(cmd)
  local op, a, b = cmd:match("^(%S+)%s*(%S*)%s*(%S*)")
  if op == "press" then frames(tonumber(b) or 6, btns(a))
  elseif op == "tap" then for _ = 1, (tonumber(b) or 1) do frames(6, btns(a)); frames(10) end
  elseif op == "wait" then frames(tonumber(a) or 60)
  elseif op == "shot" then client.screenshot(DIR .. "shots\\" .. a .. ".png"); log("shot " .. a)
  elseif op == "state" then dumpstate()
  elseif op == "save" then savestate.save(DIR .. "states\\" .. a .. ".State"); log("saved " .. a)
  elseif op == "load" then savestate.load(DIR .. "states\\" .. a .. ".State"); log("loaded " .. a)
  elseif op == "fast" then client.speedmode(a == "on" and 800 or 100)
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
