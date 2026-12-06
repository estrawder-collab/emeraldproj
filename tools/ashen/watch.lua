-- Ashen Requiem: watchpoint. Logs every write to a RAM address with the code address (PC/LR) that did it,
-- and pauses + savestates when the 32-bit value there becomes "bad". Edit WATCH/BAD for other bugs.
-- Map PC/LR to functions with pokeemerald.map. Load alongside ashen_test.lua in the Lua Console.
local DIR = debug.getinfo(1, "S").source:match("^@(.*[\\/])") or ".\\"
local WATCH = 0x02036b48                                  -- gFonts
local function BAD(v) return v < 0x08000000 end            -- gFonts must point into ROM
local hits, trip = 0, false
local function log(s)
  local f = io.open(DIR .. "watch_log.txt", "a"); f:write(s .. "\n"); f:close(); console.log(s)
end
local function reg(name) local ok, v = pcall(emu.getregister, name); if ok and v then return string.format("%08X", v) end return "?" end
local function onWrite(addr, val, flags)
  hits = hits + 1
  if hits <= 200 then
    log(string.format("frame %d write %08X = %s  PC %s LR %s", emu.framecount(), addr or 0, tostring(val), reg("R15"), reg("R14")))
  end
  trip = true -- check the final value after the write lands, on the next frame
end
for a = WATCH, WATCH + 3 do event.on_bus_write(onWrite, a, "watch_" .. a) end
log(string.format("watch armed on %08X (now %08X)", WATCH, memory.read_u32_le(WATCH, "System Bus")))
while true do
  emu.frameadvance()
  if trip then
    trip = false
    local now = memory.read_u32_le(WATCH, "System Bus")
    if BAD(now) then
      log(string.format("!!! %08X is now %08X - saved watch_tripped.State and paused", WATCH, now))
      savestate.save(DIR .. "states\\watch_tripped.State")
      client.pause()
    end
  end
end
